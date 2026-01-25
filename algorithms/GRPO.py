"""
GRPO (Group Relative Policy Optimization)

A reinforcement learning algorithm for fine-tuning language models, introduced by
DeepSeek in "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via
Reinforcement Learning" (2024).

Key ideas:
1. Unlike PPO, GRPO does NOT require a separate critic/value network
2. For each prompt, sample multiple responses (a "group")
3. Use the group's mean reward as baseline to compute advantages
4. This eliminates value function approximation errors

Algorithm:
    For each prompt x_i:
        1. Sample G responses {y_i^1, ..., y_i^G} from current policy
        2. Compute rewards r_i^j for each response using reward model
        3. Normalize rewards within group: A_i^j = (r_i^j - mean(r_i)) / std(r_i)
        4. Update policy using PPO-style clipped objective with group advantages

Advantages over PPO:
    - Simpler: no need to train/maintain a value network
    - More stable: group-based baseline reduces variance
    - Memory efficient: no critic forward/backward passes
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
from typing import Optional, Tuple, List, Callable
from dataclasses import dataclass


@dataclass
class GRPOConfig:
    """Configuration for GRPO training."""
    group_size: int = 4              # Number of responses per prompt (G)
    clip_eps: float = 0.2            # PPO clipping epsilon
    kl_coef: float = 0.01            # KL divergence penalty coefficient
    entropy_coef: float = 0.01       # Entropy bonus coefficient
    max_grad_norm: float = 1.0       # Gradient clipping norm
    normalize_advantages: bool = True # Whether to normalize advantages
    eps: float = 1e-8                # Small constant for numerical stability


class GRPO:
    """
    Group Relative Policy Optimization trainer.

    Unlike PPO which uses a learned value function as baseline,
    GRPO uses the mean reward of sampled responses as baseline.

    Args:
        policy_model: The language model to be fine-tuned
        ref_model: Reference model for KL penalty (frozen copy of initial policy)
        reward_fn: Function that computes rewards for responses
        config: GRPO configuration
        optimizer: Optimizer for policy model
    """

    def __init__(
        self,
        policy_model: nn.Module,
        ref_model: nn.Module,
        reward_fn: Callable[[List[str], List[str]], torch.Tensor],
        config: GRPOConfig,
        optimizer: torch.optim.Optimizer,
    ):
        self.policy_model = policy_model
        self.ref_model = ref_model
        self.reward_fn = reward_fn
        self.config = config
        self.optimizer = optimizer

        # Freeze reference model
        for param in self.ref_model.parameters():
            param.requires_grad = False

    def compute_log_probs(
        self,
        model: nn.Module,
        input_ids: torch.Tensor,
        attention_mask: torch.Tensor,
        labels: torch.Tensor,
    ) -> torch.Tensor:
        """
        Compute log probabilities of sequences under the model.

        Args:
            model: Language model
            input_ids: [batch_size, seq_len] input token IDs
            attention_mask: [batch_size, seq_len] attention mask
            labels: [batch_size, seq_len] target token IDs (-100 for masked positions)

        Returns:
            log_probs: [batch_size] log probability of each sequence
        """
        with torch.set_grad_enabled(model.training):
            outputs = model(input_ids=input_ids, attention_mask=attention_mask)
            logits = outputs.logits if hasattr(outputs, 'logits') else outputs

            # Shift for next-token prediction
            shift_logits = logits[:, :-1, :].contiguous()
            shift_labels = labels[:, 1:].contiguous()

            # Compute per-token log probs
            log_probs = F.log_softmax(shift_logits, dim=-1)

            # Mask out padding tokens (labels == -100) before gather
            mask = (shift_labels != -100)
            # Replace -100 with 0 for gather (will be masked anyway)
            gather_labels = shift_labels.clone()
            gather_labels[~mask] = 0

            # Gather log probs for actual tokens
            # [batch_size, seq_len-1]
            token_log_probs = torch.gather(
                log_probs,
                dim=-1,
                index=gather_labels.unsqueeze(-1)
            ).squeeze(-1)

            # Apply mask
            token_log_probs = token_log_probs * mask.float()

            # Sum log probs across sequence
            seq_log_probs = token_log_probs.sum(dim=-1)

        return seq_log_probs

    def compute_group_advantages(
        self,
        rewards: torch.Tensor,
        group_size: int,
    ) -> torch.Tensor:
        """
        Compute advantages using group-relative baseline.

        For each group of G responses to the same prompt:
            A_i = (r_i - mean(r)) / std(r)

        Args:
            rewards: [batch_size] rewards for each response
            group_size: Number of responses per prompt (G)

        Returns:
            advantages: [batch_size] normalized advantages
        """
        batch_size = rewards.shape[0]
        num_groups = batch_size // group_size

        # Reshape to [num_groups, group_size]
        rewards_grouped = rewards.view(num_groups, group_size)

        # Compute group statistics
        group_mean = rewards_grouped.mean(dim=1, keepdim=True)
        group_std = rewards_grouped.std(dim=1, keepdim=True)

        # Normalize within each group
        advantages = (rewards_grouped - group_mean) / (group_std + self.config.eps)

        # Flatten back to [batch_size]
        advantages = advantages.view(batch_size)

        return advantages

    def compute_kl_divergence(
        self,
        policy_log_probs: torch.Tensor,
        ref_log_probs: torch.Tensor,
    ) -> torch.Tensor:
        """
        Compute KL divergence between policy and reference model.

        KL(policy || ref) = policy_log_prob - ref_log_prob
        (approximation using log prob difference)

        Args:
            policy_log_probs: [batch_size] log probs under policy
            ref_log_probs: [batch_size] log probs under reference

        Returns:
            kl: [batch_size] KL divergence estimates
        """
        return policy_log_probs - ref_log_probs

    def compute_loss(
        self,
        input_ids: torch.Tensor,
        attention_mask: torch.Tensor,
        labels: torch.Tensor,
        rewards: torch.Tensor,
        old_log_probs: torch.Tensor,
    ) -> Tuple[torch.Tensor, dict]:
        """
        Compute GRPO loss with PPO-style clipping.

        L_GRPO = -E[min(ratio * A, clip(ratio, 1-eps, 1+eps) * A)] + kl_coef * KL

        Args:
            input_ids: [batch_size, seq_len] input token IDs
            attention_mask: [batch_size, seq_len] attention mask
            labels: [batch_size, seq_len] target labels
            rewards: [batch_size] rewards for each response
            old_log_probs: [batch_size] log probs from sampling policy

        Returns:
            loss: Scalar loss tensor
            metrics: Dictionary of training metrics
        """
        # Compute current policy log probs
        new_log_probs = self.compute_log_probs(
            self.policy_model, input_ids, attention_mask, labels
        )

        # Compute reference model log probs (for KL penalty)
        with torch.no_grad():
            ref_log_probs = self.compute_log_probs(
                self.ref_model, input_ids, attention_mask, labels
            )

        # Compute group-relative advantages
        advantages = self.compute_group_advantages(rewards, self.config.group_size)

        if self.config.normalize_advantages:
            advantages = (advantages - advantages.mean()) / (advantages.std() + self.config.eps)

        # Compute probability ratio
        ratio = torch.exp(new_log_probs - old_log_probs)

        # PPO clipped objective
        clipped_ratio = torch.clamp(
            ratio,
            1 - self.config.clip_eps,
            1 + self.config.clip_eps
        )

        # Policy loss (negative because we maximize)
        policy_loss_1 = ratio * advantages
        policy_loss_2 = clipped_ratio * advantages
        policy_loss = -torch.min(policy_loss_1, policy_loss_2).mean()

        # KL penalty
        kl = self.compute_kl_divergence(new_log_probs, ref_log_probs)
        kl_loss = self.config.kl_coef * kl.mean()

        # Total loss
        total_loss = policy_loss + kl_loss

        # Collect metrics
        metrics = {
            "policy_loss": policy_loss.item(),
            "kl_loss": kl_loss.item(),
            "kl_mean": kl.mean().item(),
            "total_loss": total_loss.item(),
            "ratio_mean": ratio.mean().item(),
            "advantages_mean": advantages.mean().item(),
            "advantages_std": advantages.std().item(),
            "rewards_mean": rewards.mean().item(),
            "rewards_std": rewards.std().item(),
        }

        return total_loss, metrics

    def train_step(
        self,
        input_ids: torch.Tensor,
        attention_mask: torch.Tensor,
        labels: torch.Tensor,
        rewards: torch.Tensor,
        old_log_probs: torch.Tensor,
    ) -> dict:
        """
        Perform one GRPO training step.

        Args:
            input_ids: [batch_size, seq_len] input token IDs
            attention_mask: [batch_size, seq_len] attention mask
            labels: [batch_size, seq_len] target labels
            rewards: [batch_size] rewards for each response
            old_log_probs: [batch_size] log probs from sampling policy

        Returns:
            metrics: Dictionary of training metrics
        """
        self.policy_model.train()

        # Compute loss
        loss, metrics = self.compute_loss(
            input_ids, attention_mask, labels, rewards, old_log_probs
        )

        # Backward pass
        self.optimizer.zero_grad()
        loss.backward()

        # Gradient clipping
        if self.config.max_grad_norm > 0:
            grad_norm = torch.nn.utils.clip_grad_norm_(
                self.policy_model.parameters(),
                self.config.max_grad_norm
            )
            metrics["grad_norm"] = grad_norm.item()

        # Update parameters
        self.optimizer.step()

        return metrics


class SimplePolicyModel(nn.Module):
    """
    A simple policy model for demonstration purposes.
    In practice, this would be a pretrained language model like GPT-2, LLaMA, etc.
    """

    def __init__(self, vocab_size: int, d_model: int, num_heads: int, num_layers: int):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, d_model)
        self.pos_embedding = nn.Embedding(512, d_model)  # Max seq len 512

        encoder_layer = nn.TransformerEncoderLayer(
            d_model=d_model,
            nhead=num_heads,
            dim_feedforward=4 * d_model,
            batch_first=True,
        )
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=num_layers)
        self.lm_head = nn.Linear(d_model, vocab_size)

    def forward(
        self,
        input_ids: torch.Tensor,
        attention_mask: Optional[torch.Tensor] = None
    ):
        batch_size, seq_len = input_ids.shape
        positions = torch.arange(seq_len, device=input_ids.device).unsqueeze(0)

        x = self.embedding(input_ids) + self.pos_embedding(positions)

        # Create causal mask
        causal_mask = torch.triu(
            torch.ones(seq_len, seq_len, device=input_ids.device),
            diagonal=1
        ).bool()

        x = self.transformer(x, mask=causal_mask)
        logits = self.lm_head(x)

        return logits


def simple_reward_fn(prompts: List[str], responses: List[str]) -> torch.Tensor:
    """
    A simple reward function for demonstration.
    In practice, this would be a trained reward model or rule-based evaluator.

    This example rewards:
    - Longer responses (up to a limit)
    - Responses that don't repeat the prompt too much
    """
    rewards = []
    for prompt, response in zip(prompts, responses):
        # Length reward (diminishing returns)
        length_reward = min(len(response) / 100, 1.0)

        # Diversity reward (penalize repetition)
        prompt_words = set(prompt.lower().split())
        response_words = response.lower().split()
        if len(response_words) > 0:
            new_words = sum(1 for w in response_words if w not in prompt_words)
            diversity_reward = new_words / len(response_words)
        else:
            diversity_reward = 0.0

        reward = 0.5 * length_reward + 0.5 * diversity_reward
        rewards.append(reward)

    return torch.tensor(rewards, dtype=torch.float32)


if __name__ == "__main__":
    # ============================
    # Demo: GRPO Training
    # ============================

    print("="*60)
    print("GRPO (Group Relative Policy Optimization) Demo")
    print("="*60)

    # Hyperparameters
    vocab_size = 1000
    d_model = 128
    num_heads = 4
    num_layers = 2
    batch_size = 8  # Must be divisible by group_size
    seq_len = 32
    group_size = 4

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"\nUsing device: {device}")

    # Create models
    print("\n1. Creating policy and reference models...")
    policy_model = SimplePolicyModel(vocab_size, d_model, num_heads, num_layers).to(device)
    ref_model = SimplePolicyModel(vocab_size, d_model, num_heads, num_layers).to(device)

    # Copy policy weights to reference model
    ref_model.load_state_dict(policy_model.state_dict())

    # Create optimizer
    optimizer = torch.optim.AdamW(policy_model.parameters(), lr=1e-4)

    # Create GRPO config and trainer
    config = GRPOConfig(
        group_size=group_size,
        clip_eps=0.2,
        kl_coef=0.01,
    )

    grpo = GRPO(
        policy_model=policy_model,
        ref_model=ref_model,
        reward_fn=simple_reward_fn,
        config=config,
        optimizer=optimizer,
    )

    print(f"   - Policy model parameters: {sum(p.numel() for p in policy_model.parameters()):,}")
    print(f"   - Group size: {group_size}")
    print(f"   - Clip epsilon: {config.clip_eps}")
    print(f"   - KL coefficient: {config.kl_coef}")

    # ============================
    # Simulate training data
    # ============================
    print("\n2. Simulating training data...")

    # In practice, you would:
    # 1. Sample prompts from a dataset
    # 2. Generate G responses per prompt using the policy
    # 3. Compute rewards using reward model
    # 4. Run GRPO update

    # Here we simulate with random data
    torch.manual_seed(42)

    # Simulated input (prompt + response tokens)
    input_ids = torch.randint(0, vocab_size, (batch_size, seq_len), device=device)
    attention_mask = torch.ones_like(input_ids)
    labels = input_ids.clone()
    labels[:, :seq_len//2] = -100  # Mask prompt tokens

    # Simulated rewards (in practice from reward model)
    # Group responses: [prompt1_resp1, prompt1_resp2, ..., prompt2_resp1, ...]
    rewards = torch.tensor([
        0.8, 0.3, 0.6, 0.9,  # Group 1: responses to prompt 1
        0.2, 0.7, 0.4, 0.5,  # Group 2: responses to prompt 2
    ], device=device)

    # Old log probs (from sampling)
    with torch.no_grad():
        old_log_probs = grpo.compute_log_probs(
            policy_model, input_ids, attention_mask, labels
        )

    print(f"   - Batch size: {batch_size}")
    print(f"   - Sequence length: {seq_len}")
    print(f"   - Number of groups: {batch_size // group_size}")

    # ============================
    # Demonstrate advantage computation
    # ============================
    print("\n3. Computing group-relative advantages...")

    advantages = grpo.compute_group_advantages(rewards, group_size)

    print(f"   Rewards:     {rewards.tolist()}")
    print(f"   Advantages:  {[f'{a:.3f}' for a in advantages.tolist()]}")

    # Show group-wise breakdown
    print("\n   Group breakdown:")
    for g in range(batch_size // group_size):
        start = g * group_size
        end = start + group_size
        group_rewards = rewards[start:end]
        group_advantages = advantages[start:end]
        print(f"   Group {g+1}: rewards={group_rewards.tolist()}, "
              f"mean={group_rewards.mean():.3f}, std={group_rewards.std():.3f}")
        print(f"            advantages={[f'{a:.3f}' for a in group_advantages.tolist()]}")

    # ============================
    # Training loop demo
    # ============================
    print("\n4. Running GRPO training steps...")

    num_steps = 5
    for step in range(num_steps):
        metrics = grpo.train_step(
            input_ids, attention_mask, labels, rewards, old_log_probs
        )

        print(f"\n   Step {step + 1}:")
        print(f"     - Total loss:   {metrics['total_loss']:.4f}")
        print(f"     - Policy loss:  {metrics['policy_loss']:.4f}")
        print(f"     - KL loss:      {metrics['kl_loss']:.4f}")
        print(f"     - KL mean:      {metrics['kl_mean']:.4f}")
        print(f"     - Ratio mean:   {metrics['ratio_mean']:.4f}")

        # Update old_log_probs for next iteration (simulating new sampling)
        with torch.no_grad():
            old_log_probs = grpo.compute_log_probs(
                policy_model, input_ids, attention_mask, labels
            )

    # ============================
    # Compare with PPO
    # ============================
    print("\n" + "="*60)
    print("GRPO vs PPO Comparison")
    print("="*60)
    print("""
    Feature                    GRPO                    PPO
    -------                    ----                    ---
    Value Network              Not required            Required
    Baseline                   Group mean reward       Learned value function
    Memory Usage               Lower                   Higher (critic params)
    Training Stability         High (group baseline)   Depends on critic quality
    Hyperparameters            Fewer                   More (critic LR, etc.)

    GRPO is particularly effective when:
    - You want to avoid training a separate value network
    - You can generate multiple responses per prompt efficiently
    - You want simpler training dynamics
    """)

    print("="*60)
    print("Demo complete!")
    print("="*60)
