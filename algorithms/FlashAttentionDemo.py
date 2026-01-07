import torch
import math

def flash_attention_demo_torch(q, k, v, causal=False, block_q=64, block_k=64):
    """
    FlashAttention (educational, PyTorch)

    Core idea:
    - Compute attention in Q/K blocks (no NxN materialization)
    - Use online softmax to accumulate results stably

    For each query row i, maintain:
        m_i = running max of logits
        l_i = running sum of exp(logits - m_i)

    Final output:
        o_i = sum_j softmax(q_i·k_j) * v_j
    """

    N, D = q.shape
    scale = 1.0 / math.sqrt(D)
    o = torch.zeros((N, D), device=q.device, dtype=torch.float32)

    # Loop over query blocks
    for qs in range(0, N, block_q):
        qe = min(qs + block_q, N)
        q_blk = q[qs:qe].float()

        # Online softmax state (per query row)
        m = torch.full((qe - qs,), -float("inf"), device=q.device)
        l = torch.zeros((qe - qs,), device=q.device)
        o_blk = torch.zeros((qe - qs, D), device=q.device)

        # Stream key/value blocks
        for ks in range(0, N, block_k):
            ke = min(ks + block_k, N)
            k_blk = k[ks:ke].float()
            v_blk = v[ks:ke].float()

            # Tile attention scores
            scores = (q_blk @ k_blk.T) * scale

            # Optional causal mask
            if causal:
                i = torch.arange(qs, qe, device=q.device)[:, None]
                j = torch.arange(ks, ke, device=q.device)[None, :]
                scores = scores.masked_fill(j > i, -float("inf"))

            # Online softmax update
            row_max = scores.max(dim=1).values
            new_m = torch.maximum(m, row_max)

            exp_scores = torch.exp(scores - new_m[:, None])
            alpha = torch.exp(m - new_m)
            new_l = alpha * l + exp_scores.sum(dim=1)

            # Update output accumulator
            o_blk = (
                (alpha * l / new_l)[:, None] * o_blk
                + (exp_scores @ v_blk) / new_l[:, None]
            )

            m, l = new_m, new_l

        o[qs:qe] = o_blk

    return o.to(q.dtype)


if __name__ == "__main__":
    # Simple test data
    torch.manual_seed(42)
    N, D = 8, 4  # 8 tokens, 4 dimensions
    
    # Create random Q, K, V tensors
    q = torch.randn(N, D)
    k = torch.randn(N, D)
    v = torch.randn(N, D)
    
    print("Test data:")
    print(f"Q shape: {q.shape}")
    print(f"K shape: {k.shape}")
    print(f"V shape: {v.shape}")
    print(f"\nQ:\n{q}")
    print(f"\nK:\n{k}")
    print(f"\nV:\n{v}")
    
    # Test causal attention
    print("\n" + "="*50)
    print("Testing causal FlashAttention:")
    output_c = flash_attention_demo_torch(q, k, v, causal=True)
    print(f"Output shape: {output_c.shape}")
    print(f"Output:\n{output_c}")
