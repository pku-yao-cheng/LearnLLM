"""
Direct Preference Optimization (DPO) Implementation

DPO是一种直接偏好优化算法，用于将语言模型与人类偏好对齐。
相比传统RLHF方法（需要训练奖励模型+PPO），DPO直接优化策略模型。

Paper: "Direct Preference Optimization: Your Language Model is Secretly a Reward Model"
       (Rafailov et al., 2023)

核心思想：
1. 传统RLHF需要: 偏好数据 -> 奖励模型 -> PPO训练
2. DPO将奖励模型重参数化为策略模型，简化为: 偏好数据 -> 直接优化策略

DPO损失函数:
L_DPO = -E[log σ(β * (log π(y_w|x)/π_ref(y_w|x) - log π(y_l|x)/π_ref(y_l|x)))]

其中:
- y_w: 偏好的（获胜）响应
- y_l: 被拒绝的（失败）响应
- π: 策略模型（我们要训练的）
- π_ref: 参考模型（固定的）
- β: 温度参数/KL惩罚系数
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import Dataset, DataLoader
from dataclasses import dataclass
from typing import List, Dict, Tuple, Optional, Any
import math
import copy


@dataclass
class PreferencePair:
    """
    偏好数据对

    Attributes:
        prompt: 输入提示
        chosen: 偏好的（更好的）响应
        rejected: 被拒绝的（较差的）响应
    """
    prompt: str
    chosen: str
    rejected: str


@dataclass
class DPOConfig:
    """
    DPO训练配置

    Attributes:
        beta: KL散度惩罚系数，控制策略与参考模型的偏离程度
              - 较大的beta: 更保守，更接近参考模型
              - 较小的beta: 更激进，更偏向偏好数据
        label_smoothing: 标签平滑参数，提高训练稳定性
        loss_type: 损失函数类型 ('sigmoid', 'hinge', 'ipo')
        reference_free: 是否使用无参考模型的DPO变体
    """
    beta: float = 0.1
    label_smoothing: float = 0.0
    loss_type: str = "sigmoid"  # sigmoid, hinge, ipo
    reference_free: bool = False


class DPOLoss(nn.Module):
    """
    DPO损失函数实现

    支持多种损失变体:
    1. Sigmoid (标准DPO): -log(σ(β * (r_w - r_l)))
    2. Hinge: max(0, 1 - β * (r_w - r_l))
    3. IPO (Identity Preference Optimization): (r_w - r_l - 1/(2β))^2

    其中 r = log π(y|x) - log π_ref(y|x) 是隐式奖励
    """

    def __init__(self, config: DPOConfig):
        super().__init__()
        self.config = config
        self.beta = config.beta
        self.label_smoothing = config.label_smoothing
        self.loss_type = config.loss_type
        self.reference_free = config.reference_free

    def forward(
        self,
        policy_chosen_logps: torch.Tensor,
        policy_rejected_logps: torch.Tensor,
        reference_chosen_logps: torch.Tensor,
        reference_rejected_logps: torch.Tensor,
    ) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        """
        计算DPO损失

        Args:
            policy_chosen_logps: 策略模型对chosen响应的对数概率 [batch_size]
            policy_rejected_logps: 策略模型对rejected响应的对数概率 [batch_size]
            reference_chosen_logps: 参考模型对chosen响应的对数概率 [batch_size]
                                    (在reference_free模式下会被忽略)
            reference_rejected_logps: 参考模型对rejected响应的对数概率 [batch_size]
                                      (在reference_free模式下会被忽略)

        Returns:
            loss: DPO损失值
            chosen_rewards: chosen响应的隐式奖励
            rejected_rewards: rejected响应的隐式奖励
        """
        # 输入验证
        assert policy_chosen_logps.dim() == 1, "policy_chosen_logps must be 1D [batch_size]"
        assert policy_rejected_logps.dim() == 1, "policy_rejected_logps must be 1D [batch_size]"
        assert policy_chosen_logps.shape == policy_rejected_logps.shape, \
            "chosen and rejected must have same batch size"

        # 计算隐式奖励: r = β * (log π(y|x) - log π_ref(y|x))
        # 这里的"奖励"实际上是策略相对于参考模型的对数概率比
        if self.reference_free:
            # Reference-free模式：不使用参考模型，直接使用策略模型的对数概率
            # r = β * log π(y|x)
            chosen_rewards = self.beta * policy_chosen_logps
            rejected_rewards = self.beta * policy_rejected_logps
        else:
            # 标准DPO：使用参考模型
            # r = β * (log π(y|x) - log π_ref(y|x))
            chosen_rewards = self.beta * (policy_chosen_logps - reference_chosen_logps)
            rejected_rewards = self.beta * (policy_rejected_logps - reference_rejected_logps)

        # 奖励差异: Δr = r_w - r_l
        reward_diff = chosen_rewards - rejected_rewards

        # 根据损失类型计算损失
        if self.loss_type == "sigmoid":
            # 标准DPO损失: -log(σ(Δr))
            # 等价于二元交叉熵，目标是让σ(Δr) -> 1
            if self.label_smoothing > 0:
                # 标签平滑: 软化目标分布
                # 原始目标: [1, 0] -> 平滑后: [1-ε, ε]
                losses = (
                    -F.logsigmoid(reward_diff) * (1 - self.label_smoothing)
                    - F.logsigmoid(-reward_diff) * self.label_smoothing
                )
            else:
                losses = -F.logsigmoid(reward_diff)

        elif self.loss_type == "hinge":
            # Hinge损失: max(0, 1 - Δr)
            # 类似SVM，只要奖励差超过margin就不再优化
            losses = F.relu(1 - reward_diff)

        elif self.loss_type == "ipo":
            # IPO损失: (Δr - 1/(2β))^2
            # Identity Preference Optimization，更稳定的变体
            # 目标是让奖励差等于1/(2β)
            losses = (reward_diff - 1 / (2 * self.beta)) ** 2

        else:
            raise ValueError(f"Unknown loss type: {self.loss_type}")

        return losses.mean(), chosen_rewards, rejected_rewards


class SimpleLanguageModel(nn.Module):
    """
    简单的语言模型，用于演示DPO训练

    这是一个简化的Transformer解码器，实际应用中会使用预训练的LLM

    Architecture:
        - Token Embedding
        - Position Embedding
        - Transformer Decoder Layers
        - Output Projection
    """

    def __init__(
        self,
        vocab_size: int,
        d_model: int = 256,
        n_heads: int = 4,
        n_layers: int = 2,
        max_seq_len: int = 512,
        dropout: float = 0.1,
    ):
        super().__init__()
        self.vocab_size = vocab_size
        self.d_model = d_model
        self.max_seq_len = max_seq_len

        # Token和位置嵌入
        self.token_embedding = nn.Embedding(vocab_size, d_model)
        self.position_embedding = nn.Embedding(max_seq_len, d_model)

        # Transformer解码器层
        decoder_layer = nn.TransformerDecoderLayer(
            d_model=d_model,
            nhead=n_heads,
            dim_feedforward=d_model * 4,
            dropout=dropout,
            batch_first=True,
        )
        self.decoder = nn.TransformerDecoder(decoder_layer, num_layers=n_layers)

        # 输出投影
        self.output_proj = nn.Linear(d_model, vocab_size)

        # 用于生成因果mask
        self.register_buffer(
            "causal_mask",
            torch.triu(torch.ones(max_seq_len, max_seq_len), diagonal=1).bool()
        )

        self._init_weights()

    def _init_weights(self):
        """初始化权重"""
        for module in self.modules():
            if isinstance(module, nn.Linear):
                nn.init.normal_(module.weight, mean=0.0, std=0.02)
                if module.bias is not None:
                    nn.init.zeros_(module.bias)
            elif isinstance(module, nn.Embedding):
                nn.init.normal_(module.weight, mean=0.0, std=0.02)

    def forward(
        self,
        input_ids: torch.Tensor,
        attention_mask: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """
        前向传播

        Args:
            input_ids: 输入token IDs [batch_size, seq_len]
            attention_mask: 注意力掩码 [batch_size, seq_len]

        Returns:
            logits: 输出logits [batch_size, seq_len, vocab_size]
        """
        batch_size, seq_len = input_ids.shape

        # 获取位置索引
        positions = torch.arange(seq_len, device=input_ids.device).unsqueeze(0)

        # 嵌入
        x = self.token_embedding(input_ids) + self.position_embedding(positions)

        # 因果mask
        causal_mask = self.causal_mask[:seq_len, :seq_len]

        # Transformer解码
        # 注意：这里使用自注意力，memory设为x本身
        x = self.decoder(x, x, tgt_mask=causal_mask)

        # 输出投影
        logits = self.output_proj(x)

        return logits

    def get_log_probs(
        self,
        input_ids: torch.Tensor,
        labels: torch.Tensor,
        attention_mask: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """
        计算序列的对数概率

        Args:
            input_ids: 输入token IDs [batch_size, seq_len]
            labels: 目标token IDs [batch_size, seq_len]
            attention_mask: 注意力掩码 [batch_size, seq_len]

        Returns:
            log_probs: 每个样本的总对数概率 [batch_size]
        """
        logits = self.forward(input_ids, attention_mask)

        # 移位：预测下一个token
        # logits: [batch, seq-1, vocab], labels: [batch, seq-1]
        shift_logits = logits[:, :-1, :].contiguous()
        shift_labels = labels[:, 1:].contiguous()

        # 计算每个位置的对数概率
        log_probs_per_token = F.log_softmax(shift_logits, dim=-1)

        # 获取目标token的对数概率
        # gather: [batch, seq-1]
        target_log_probs = log_probs_per_token.gather(
            dim=-1,
            index=shift_labels.unsqueeze(-1)
        ).squeeze(-1)

        # 如果有attention mask，只计算有效位置
        if attention_mask is not None:
            shift_mask = attention_mask[:, 1:].contiguous()
            target_log_probs = target_log_probs * shift_mask
            # 对每个样本求平均对数概率（除以有效token数）
            # 这样可以避免长序列和短序列之间的偏差
            num_valid_tokens = shift_mask.sum(dim=-1).clamp(min=1e-8)
            sequence_log_probs = target_log_probs.sum(dim=-1) / num_valid_tokens
        else:
            # 没有mask时，对所有位置求平均
            sequence_log_probs = target_log_probs.mean(dim=-1)

        return sequence_log_probs


class DPOTrainer:
    """
    DPO训练器

    负责管理DPO训练的完整流程:
    1. 维护策略模型和参考模型
    2. 处理偏好数据
    3. 计算DPO损失
    4. 执行训练步骤

    Usage:
        trainer = DPOTrainer(model, tokenizer, config)
        trainer.train(preference_data, num_epochs=3)

    Note:
        当使用reference_free=True时，不会创建参考模型的副本，节省一半的内存。
        但这可能导致策略模型偏离初始行为更远。
    """

    def __init__(
        self,
        model: nn.Module,
        tokenizer: Any,  # 可以是任何分词器
        config: DPOConfig,
        learning_rate: float = 1e-5,
        max_grad_norm: float = 1.0,
        device: str = "cpu",
    ):
        self.device = device
        self.config = config
        self.max_grad_norm = max_grad_norm

        # 策略模型（要训练的）
        self.policy_model = model.to(device)

        # 参考模型（固定的）- 仅在非reference_free模式下创建
        if not config.reference_free:
            # 深拷贝策略模型作为参考模型
            # 注意：这会使内存使用翻倍
            self.reference_model = copy.deepcopy(model).to(device)
            self.reference_model.eval()
            for param in self.reference_model.parameters():
                param.requires_grad = False
        else:
            # Reference-free模式：不需要参考模型
            self.reference_model = None

        self.tokenizer = tokenizer

        # DPO损失函数
        self.dpo_loss = DPOLoss(config).to(device)

        # 优化器
        self.optimizer = torch.optim.AdamW(
            self.policy_model.parameters(),
            lr=learning_rate,
        )

    def compute_log_probs(
        self,
        model: nn.Module,
        input_ids: torch.Tensor,
        labels: torch.Tensor,
        attention_mask: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """计算模型对序列的对数概率"""
        return model.get_log_probs(input_ids, labels, attention_mask)

    def train_step(
        self,
        prompt_chosen_ids: torch.Tensor,
        prompt_rejected_ids: torch.Tensor,
        chosen_mask: Optional[torch.Tensor] = None,
        rejected_mask: Optional[torch.Tensor] = None,
    ) -> Dict[str, float]:
        """
        执行单个训练步骤

        Args:
            prompt_chosen_ids: prompt + chosen响应的token IDs
            prompt_rejected_ids: prompt + rejected响应的token IDs
            chosen_mask: chosen序列的attention mask
            rejected_mask: rejected序列的attention mask

        Returns:
            metrics: 训练指标字典，包含:
                - loss: DPO损失值
                - accuracy: 模型正确偏好chosen的比例
                - chosen_reward: chosen响应的平均隐式奖励
                - rejected_reward: rejected响应的平均隐式奖励
                - reward_margin: 平均奖励差距 (chosen - rejected)
        """
        self.policy_model.train()

        # 将输入移动到正确的设备
        prompt_chosen_ids = prompt_chosen_ids.to(self.device)
        prompt_rejected_ids = prompt_rejected_ids.to(self.device)
        if chosen_mask is not None:
            chosen_mask = chosen_mask.to(self.device)
        if rejected_mask is not None:
            rejected_mask = rejected_mask.to(self.device)

        # 计算策略模型的对数概率
        policy_chosen_logps = self.compute_log_probs(
            self.policy_model,
            prompt_chosen_ids,
            prompt_chosen_ids,
            chosen_mask
        )
        policy_rejected_logps = self.compute_log_probs(
            self.policy_model,
            prompt_rejected_ids,
            prompt_rejected_ids,
            rejected_mask
        )

        # 计算参考模型的对数概率（不需要梯度）
        if self.config.reference_free:
            # Reference-free模式：使用零作为参考对数概率
            reference_chosen_logps = torch.zeros_like(policy_chosen_logps)
            reference_rejected_logps = torch.zeros_like(policy_rejected_logps)
        else:
            # 标准DPO：计算参考模型的对数概率
            with torch.no_grad():
                reference_chosen_logps = self.compute_log_probs(
                    self.reference_model,
                    prompt_chosen_ids,
                    prompt_chosen_ids,
                    chosen_mask
                )
                reference_rejected_logps = self.compute_log_probs(
                    self.reference_model,
                    prompt_rejected_ids,
                    prompt_rejected_ids,
                    rejected_mask
                )

        # 计算DPO损失
        loss, chosen_rewards, rejected_rewards = self.dpo_loss(
            policy_chosen_logps,
            policy_rejected_logps,
            reference_chosen_logps,
            reference_rejected_logps,
        )

        # 反向传播
        self.optimizer.zero_grad()
        loss.backward()

        # 梯度裁剪，防止梯度爆炸
        torch.nn.utils.clip_grad_norm_(
            self.policy_model.parameters(),
            max_norm=self.max_grad_norm
        )

        self.optimizer.step()

        # 计算准确率：chosen奖励 > rejected奖励的比例
        accuracy = (chosen_rewards > rejected_rewards).float().mean()

        return {
            "loss": loss.item(),
            "accuracy": accuracy.item(),
            "chosen_reward": chosen_rewards.mean().item(),
            "rejected_reward": rejected_rewards.mean().item(),
            "reward_margin": (chosen_rewards - rejected_rewards).mean().item(),
        }


class SimpleTokenizer:
    """
    简单的字符级分词器，用于演示

    实际应用中应使用预训练的分词器（如BPE、SentencePiece等）
    """

    def __init__(self, vocab: Optional[List[str]] = None):
        if vocab is None:
            # 默认使用ASCII可打印字符
            vocab = [chr(i) for i in range(32, 127)]

        self.vocab = ["<pad>", "<unk>", "<bos>", "<eos>"] + vocab
        self.token_to_id = {token: idx for idx, token in enumerate(self.vocab)}
        self.id_to_token = {idx: token for idx, token in enumerate(self.vocab)}

        self.pad_token_id = 0
        self.unk_token_id = 1
        self.bos_token_id = 2
        self.eos_token_id = 3

    def encode(self, text: str, add_special_tokens: bool = True) -> List[int]:
        """将文本编码为token IDs"""
        ids = [self.token_to_id.get(char, self.unk_token_id) for char in text]
        if add_special_tokens:
            ids = [self.bos_token_id] + ids + [self.eos_token_id]
        return ids

    def decode(self, ids: List[int]) -> str:
        """将token IDs解码为文本"""
        tokens = [self.id_to_token.get(idx, "<unk>") for idx in ids]
        # 移除特殊token
        tokens = [t for t in tokens if t not in ["<pad>", "<bos>", "<eos>"]]
        return "".join(tokens)

    def __len__(self) -> int:
        return len(self.vocab)


class PreferenceDataset(Dataset):
    """
    偏好数据集

    处理偏好数据对，生成用于DPO训练的batch
    """

    def __init__(
        self,
        preference_pairs: List[PreferencePair],
        tokenizer: SimpleTokenizer,
        max_length: int = 128,
    ):
        self.pairs = preference_pairs
        self.tokenizer = tokenizer
        self.max_length = max_length

    def __len__(self) -> int:
        return len(self.pairs)

    def __getitem__(self, idx: int) -> Dict[str, torch.Tensor]:
        pair = self.pairs[idx]

        # 编码 prompt + response
        chosen_text = pair.prompt + pair.chosen
        rejected_text = pair.prompt + pair.rejected

        chosen_ids = self.tokenizer.encode(chosen_text)
        rejected_ids = self.tokenizer.encode(rejected_text)

        # 截断或填充到max_length
        chosen_ids = self._pad_or_truncate(chosen_ids)
        rejected_ids = self._pad_or_truncate(rejected_ids)

        # 创建attention mask
        chosen_mask = [1 if id != self.tokenizer.pad_token_id else 0 for id in chosen_ids]
        rejected_mask = [1 if id != self.tokenizer.pad_token_id else 0 for id in rejected_ids]

        return {
            "chosen_ids": torch.tensor(chosen_ids, dtype=torch.long),
            "rejected_ids": torch.tensor(rejected_ids, dtype=torch.long),
            "chosen_mask": torch.tensor(chosen_mask, dtype=torch.float),
            "rejected_mask": torch.tensor(rejected_mask, dtype=torch.float),
        }

    def _pad_or_truncate(self, ids: List[int]) -> List[int]:
        """填充或截断序列"""
        if len(ids) > self.max_length:
            return ids[:self.max_length]
        else:
            return ids + [self.tokenizer.pad_token_id] * (self.max_length - len(ids))


def compute_dpo_loss_step_by_step(
    policy_chosen_logp: float,
    policy_rejected_logp: float,
    ref_chosen_logp: float,
    ref_rejected_logp: float,
    beta: float = 0.1,
) -> Dict[str, float]:
    """
    逐步计算DPO损失（用于教学演示）

    这个函数展示DPO损失计算的每一步，便于理解算法原理
    """
    import math

    print("=" * 60)
    print("DPO Loss Calculation Step by Step")
    print("=" * 60)

    # Step 1: 计算策略相对于参考模型的对数概率比
    print("\nStep 1: Compute log probability ratios")
    print(f"  Policy chosen log prob:    {policy_chosen_logp:.4f}")
    print(f"  Reference chosen log prob: {ref_chosen_logp:.4f}")
    chosen_log_ratio = policy_chosen_logp - ref_chosen_logp
    print(f"  Chosen log ratio: {policy_chosen_logp:.4f} - {ref_chosen_logp:.4f} = {chosen_log_ratio:.4f}")

    print(f"\n  Policy rejected log prob:    {policy_rejected_logp:.4f}")
    print(f"  Reference rejected log prob: {ref_rejected_logp:.4f}")
    rejected_log_ratio = policy_rejected_logp - ref_rejected_logp
    print(f"  Rejected log ratio: {policy_rejected_logp:.4f} - {ref_rejected_logp:.4f} = {rejected_log_ratio:.4f}")

    # Step 2: 应用beta缩放得到隐式奖励
    print(f"\nStep 2: Compute implicit rewards (beta = {beta})")
    chosen_reward = beta * chosen_log_ratio
    rejected_reward = beta * rejected_log_ratio
    print(f"  Chosen reward:   {beta} * {chosen_log_ratio:.4f} = {chosen_reward:.4f}")
    print(f"  Rejected reward: {beta} * {rejected_log_ratio:.4f} = {rejected_reward:.4f}")

    # Step 3: 计算奖励差
    print("\nStep 3: Compute reward difference")
    reward_diff = chosen_reward - rejected_reward
    print(f"  Reward diff: {chosen_reward:.4f} - {rejected_reward:.4f} = {reward_diff:.4f}")

    # Step 4: 计算sigmoid损失
    print("\nStep 4: Compute sigmoid loss")
    sigmoid_val = 1 / (1 + math.exp(-reward_diff))
    loss = -math.log(sigmoid_val)
    print(f"  σ(reward_diff) = σ({reward_diff:.4f}) = {sigmoid_val:.4f}")
    print(f"  Loss = -log(σ(reward_diff)) = -log({sigmoid_val:.4f}) = {loss:.4f}")

    # 解释
    print("\n" + "=" * 60)
    print("Interpretation:")
    if reward_diff > 0:
        print(f"  ✓ Reward diff > 0: Model prefers chosen over rejected (good!)")
    else:
        print(f"  ✗ Reward diff < 0: Model prefers rejected over chosen (bad!)")
    print(f"  Probability of correct preference: {sigmoid_val:.2%}")
    print("=" * 60)

    return {
        "chosen_log_ratio": chosen_log_ratio,
        "rejected_log_ratio": rejected_log_ratio,
        "chosen_reward": chosen_reward,
        "rejected_reward": rejected_reward,
        "reward_diff": reward_diff,
        "sigmoid": sigmoid_val,
        "loss": loss,
    }


# ============================================================================
# 示例和演示
# ============================================================================

def example_1_basic_dpo_loss():
    """
    示例1：基本DPO损失计算

    演示如何计算DPO损失，理解各个组件的作用
    """
    print("\n" + "=" * 70)
    print("Example 1: Basic DPO Loss Calculation")
    print("=" * 70)

    config = DPOConfig(beta=0.1, loss_type="sigmoid")
    dpo_loss = DPOLoss(config)

    # 模拟对数概率（实际中由模型计算）
    # 场景：模型正确偏好chosen
    policy_chosen_logps = torch.tensor([-2.0, -1.5, -2.5])  # 策略模型对chosen的log prob
    policy_rejected_logps = torch.tensor([-3.0, -2.8, -3.5])  # 策略模型对rejected的log prob
    reference_chosen_logps = torch.tensor([-2.5, -2.0, -3.0])  # 参考模型对chosen的log prob
    reference_rejected_logps = torch.tensor([-2.5, -2.0, -3.0])  # 参考模型对rejected的log prob

    loss, chosen_rewards, rejected_rewards = dpo_loss(
        policy_chosen_logps,
        policy_rejected_logps,
        reference_chosen_logps,
        reference_rejected_logps,
    )

    print("\nInput log probabilities:")
    print(f"  Policy chosen:     {policy_chosen_logps.tolist()}")
    print(f"  Policy rejected:   {policy_rejected_logps.tolist()}")
    print(f"  Reference chosen:  {reference_chosen_logps.tolist()}")
    print(f"  Reference rejected:{reference_rejected_logps.tolist()}")

    print(f"\nResults:")
    print(f"  DPO Loss: {loss.item():.4f}")
    print(f"  Chosen rewards:   {chosen_rewards.tolist()}")
    print(f"  Rejected rewards: {rejected_rewards.tolist()}")
    print(f"  Reward margins:   {(chosen_rewards - rejected_rewards).tolist()}")

    # 逐步演示第一个样本的计算
    print("\n" + "-" * 40)
    print("Detailed calculation for first sample:")
    compute_dpo_loss_step_by_step(
        policy_chosen_logp=-2.0,
        policy_rejected_logp=-3.0,
        ref_chosen_logp=-2.5,
        ref_rejected_logp=-2.5,
        beta=0.1,
    )


def example_2_loss_variants():
    """
    示例2：不同DPO损失变体的比较

    比较sigmoid、hinge和IPO三种损失函数
    """
    print("\n" + "=" * 70)
    print("Example 2: Comparison of DPO Loss Variants")
    print("=" * 70)

    # 准备测试数据
    policy_chosen = torch.tensor([-1.5])
    policy_rejected = torch.tensor([-2.5])
    ref_chosen = torch.tensor([-2.0])
    ref_rejected = torch.tensor([-2.0])

    loss_types = ["sigmoid", "hinge", "ipo"]

    print("\nFixed inputs:")
    print(f"  Policy chosen log prob:     {policy_chosen.item():.2f}")
    print(f"  Policy rejected log prob:   {policy_rejected.item():.2f}")
    print(f"  Reference chosen log prob:  {ref_chosen.item():.2f}")
    print(f"  Reference rejected log prob:{ref_rejected.item():.2f}")

    print("\nLoss comparison (beta=0.1):")
    print("-" * 50)

    for loss_type in loss_types:
        config = DPOConfig(beta=0.1, loss_type=loss_type)
        dpo_loss = DPOLoss(config)

        loss, chosen_r, rejected_r = dpo_loss(
            policy_chosen, policy_rejected, ref_chosen, ref_rejected
        )

        print(f"  {loss_type.upper():8s}: loss = {loss.item():.4f}, "
              f"margin = {(chosen_r - rejected_r).item():.4f}")

    print("\nInterpretation:")
    print("  - Sigmoid: Standard log-likelihood loss, smooth gradients")
    print("  - Hinge: Margin-based, stops optimizing once margin > 1")
    print("  - IPO: Squared loss, targets specific margin of 1/(2β)")


def example_3_training_demo():
    """
    示例3：完整的DPO训练演示

    使用简单的语言模型和偏好数据进行DPO训练
    """
    print("\n" + "=" * 70)
    print("Example 3: DPO Training Demo")
    print("=" * 70)

    # 创建分词器
    tokenizer = SimpleTokenizer()
    vocab_size = len(tokenizer)

    # 创建简单的语言模型
    model = SimpleLanguageModel(
        vocab_size=vocab_size,
        d_model=128,
        n_heads=4,
        n_layers=2,
        max_seq_len=64,
    )

    print(f"\nModel created:")
    print(f"  Vocab size: {vocab_size}")
    print(f"  Model dim: 128")
    print(f"  Num heads: 4")
    print(f"  Num layers: 2")

    # 创建偏好数据（模拟真实场景）
    preference_pairs = [
        PreferencePair(
            prompt="What is 2+2? ",
            chosen="The answer is 4.",
            rejected="I think it's 5."
        ),
        PreferencePair(
            prompt="Is the sky blue? ",
            chosen="Yes, the sky is blue.",
            rejected="No, it's green."
        ),
        PreferencePair(
            prompt="Capital of France? ",
            chosen="Paris is the capital of France.",
            rejected="London is the capital."
        ),
        PreferencePair(
            prompt="Hello, how are you? ",
            chosen="I'm doing well, thank you!",
            rejected="Go away."
        ),
    ]

    print(f"\nPreference pairs: {len(preference_pairs)}")
    for i, pair in enumerate(preference_pairs):
        print(f"  {i+1}. Prompt: '{pair.prompt}'")
        print(f"     Chosen:   '{pair.chosen}'")
        print(f"     Rejected: '{pair.rejected}'")

    # 创建数据集和数据加载器
    dataset = PreferenceDataset(preference_pairs, tokenizer, max_length=64)
    dataloader = DataLoader(dataset, batch_size=2, shuffle=True)

    # 创建DPO训练器
    config = DPOConfig(beta=0.1, loss_type="sigmoid")
    trainer = DPOTrainer(
        model=model,
        tokenizer=tokenizer,
        config=config,
        learning_rate=1e-4,
        device="cpu",
    )

    # 训练循环
    print("\nTraining:")
    print("-" * 50)

    num_epochs = 3
    for epoch in range(num_epochs):
        epoch_metrics = {"loss": 0, "accuracy": 0, "reward_margin": 0}
        num_batches = 0

        for batch in dataloader:
            metrics = trainer.train_step(
                prompt_chosen_ids=batch["chosen_ids"],
                prompt_rejected_ids=batch["rejected_ids"],
                chosen_mask=batch["chosen_mask"],
                rejected_mask=batch["rejected_mask"],
            )

            for key in epoch_metrics:
                epoch_metrics[key] += metrics[key]
            num_batches += 1

        # 平均指标
        for key in epoch_metrics:
            epoch_metrics[key] /= num_batches

        print(f"  Epoch {epoch+1}/{num_epochs}: "
              f"loss = {epoch_metrics['loss']:.4f}, "
              f"accuracy = {epoch_metrics['accuracy']:.2%}, "
              f"margin = {epoch_metrics['reward_margin']:.4f}")

    print("\nTraining completed!")
    print("The model has been optimized to prefer 'chosen' responses over 'rejected' ones.")


def example_4_beta_sensitivity():
    """
    示例4：Beta参数敏感性分析

    展示不同beta值对DPO训练的影响
    """
    print("\n" + "=" * 70)
    print("Example 4: Beta Parameter Sensitivity Analysis")
    print("=" * 70)

    print("\nBeta (β) controls the deviation from the reference model:")
    print("  - Small β: More aggressive optimization, may overfit to preferences")
    print("  - Large β: More conservative, stays closer to reference model")

    # 测试不同的beta值
    betas = [0.01, 0.1, 0.5, 1.0, 2.0]

    # 固定的对数概率
    policy_chosen = torch.tensor([-1.5])
    policy_rejected = torch.tensor([-2.0])
    ref_chosen = torch.tensor([-2.0])
    ref_rejected = torch.tensor([-2.0])

    print("\nFixed scenario:")
    print("  Policy prefers chosen (log prob: -1.5) over rejected (log prob: -2.0)")
    print("  Reference is neutral (both at log prob: -2.0)")

    print("\nResults for different beta values:")
    print("-" * 60)
    print(f"{'Beta':>8} | {'Loss':>8} | {'Chosen R':>10} | {'Rejected R':>10} | {'Margin':>10}")
    print("-" * 60)

    for beta in betas:
        config = DPOConfig(beta=beta, loss_type="sigmoid")
        dpo_loss = DPOLoss(config)

        loss, chosen_r, rejected_r = dpo_loss(
            policy_chosen, policy_rejected, ref_chosen, ref_rejected
        )

        margin = (chosen_r - rejected_r).item()
        print(f"{beta:>8.2f} | {loss.item():>8.4f} | {chosen_r.item():>10.4f} | "
              f"{rejected_r.item():>10.4f} | {margin:>10.4f}")

    print("\nObservation:")
    print("  Larger β amplifies reward differences, which can help distinguish")
    print("  preferences but may also make training less stable.")


def example_5_reference_free_dpo():
    """
    示例5：无参考模型的DPO变体

    展示如何在没有参考模型的情况下使用DPO
    Reference-free DPO可以节省一半的内存（不需要存储参考模型）
    """
    print("\n" + "=" * 70)
    print("Example 5: Reference-Free DPO")
    print("=" * 70)

    print("\nIn reference-free DPO, we set reference log probs to 0:")
    print("  r = β * log π(y|x)  (instead of β * (log π(y|x) - log π_ref(y|x)))")
    print("\nBenefits:")
    print("  - Saves ~50% memory (no reference model copy needed)")
    print("  - Simpler training setup")
    print("\nDrawbacks:")
    print("  - May lead to more drift from initial behavior")
    print("  - Less stable training in some cases")

    # 演示1：DPOLoss层面的reference-free
    print("\n" + "-" * 40)
    print("Demo 1: DPOLoss with reference_free=True")

    config = DPOConfig(beta=0.1, loss_type="sigmoid", reference_free=True)
    dpo_loss = DPOLoss(config)

    # 策略模型对数概率
    policy_chosen = torch.tensor([-1.5, -2.0, -1.8])
    policy_rejected = torch.tensor([-2.5, -3.0, -2.2])

    # 参考模型对数概率会被忽略（因为reference_free=True）
    ref_chosen = torch.tensor([999.0, 999.0, 999.0])  # 这些值会被忽略
    ref_rejected = torch.tensor([999.0, 999.0, 999.0])

    loss, chosen_r, rejected_r = dpo_loss(
        policy_chosen, policy_rejected, ref_chosen, ref_rejected
    )

    print(f"\n  Policy chosen log probs:   {policy_chosen.tolist()}")
    print(f"  Policy rejected log probs: {policy_rejected.tolist()}")
    print(f"  (Reference log probs are ignored in reference_free mode)")
    print(f"  Loss: {loss.item():.4f}")
    print(f"  Chosen rewards:   {[f'{r:.4f}' for r in chosen_r.tolist()]}")
    print(f"  Rejected rewards: {[f'{r:.4f}' for r in rejected_r.tolist()]}")

    # 演示2：DPOTrainer层面的reference-free（节省内存）
    print("\n" + "-" * 40)
    print("Demo 2: DPOTrainer with reference_free=True (saves memory)")

    tokenizer = SimpleTokenizer()
    model = SimpleLanguageModel(
        vocab_size=len(tokenizer),
        d_model=64,
        n_heads=2,
        n_layers=1,
        max_seq_len=32,
    )

    # 计算模型参数量
    num_params = sum(p.numel() for p in model.parameters())

    # 使用reference_free=True创建trainer
    config_ref_free = DPOConfig(beta=0.1, reference_free=True)
    trainer_ref_free = DPOTrainer(
        model=model,
        tokenizer=tokenizer,
        config=config_ref_free,
        device="cpu"
    )

    print(f"\n  Model parameters: {num_params:,}")
    print(f"  Reference model: {trainer_ref_free.reference_model}")
    print(f"  Memory saved: ~{num_params * 4 / 1024:.1f} KB (no reference model copy)")


def run_all_examples():
    """运行所有示例"""
    print("\n" + "=" * 70)
    print("Direct Preference Optimization (DPO) - Educational Examples")
    print("=" * 70)
    print("\nDPO is a simpler alternative to RLHF for aligning language models.")
    print("Instead of training a reward model and using PPO, DPO directly")
    print("optimizes the policy model using preference data.")

    example_1_basic_dpo_loss()
    example_2_loss_variants()
    example_3_training_demo()
    example_4_beta_sensitivity()
    example_5_reference_free_dpo()

    print("\n" + "=" * 70)
    print("All examples completed!")
    print("=" * 70)
    print("\nKey takeaways:")
    print("1. DPO eliminates the need for a separate reward model")
    print("2. The reference model prevents the policy from drifting too far")
    print("3. Beta (β) controls the trade-off between following preferences")
    print("   and staying close to the reference model")
    print("4. Different loss variants (sigmoid, hinge, IPO) offer different")
    print("   optimization properties")
    print("=" * 70)


if __name__ == "__main__":
    run_all_examples()
