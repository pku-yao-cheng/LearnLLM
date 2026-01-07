import torch

class MultiHeadAttention(torch.nn.Module):
    def __init__(self, d_model, num_heads):
        super(MultiHeadAttention, self).__init__()
        assert d_model % num_heads == 0
        self.d_model = d_model
        self.num_heads = num_heads
        self.d_head = d_model // num_heads
        self.W_Q = torch.nn.Linear(d_model, d_model)
        self.W_K = torch.nn.Linear(d_model, d_model)
        self.W_V = torch.nn.Linear(d_model, d_model)
        self.W_O = torch.nn.Linear(d_model, d_model)

    def forward(self, Q, K, V, mask=None):
        batch_size = Q.size(0)
        seq_len = Q.size(1)

        Q = self.W_Q(Q)
        K = self.W_K(K)
        V = self.W_V(V)

        Q = Q.view(batch_size, -1, self.num_heads, self.d_model // self.num_heads).transpose(1, 2)
        K = K.view(batch_size, -1, self.num_heads, self.d_model // self.num_heads).transpose(1, 2)
        V = V.view(batch_size, -1, self.num_heads, self.d_model // self.num_heads).transpose(1, 2)

        attn_scores = torch.matmul(Q, K.transpose(-2, -1)) / (self.d_head ** 0.5)
        if mask is not None:
            attn_scores = attn_scores.masked_fill(mask == 0, -torch.inf)
        attn_probs = torch.softmax(attn_scores, dim=-1)
        attn_output = torch.matmul(attn_probs, V)
        attn_output = attn_output.transpose(1, 2).reshape(batch_size, seq_len, -1)
        attn_output = self.W_O(attn_output)
        return attn_output, attn_probs


class GroupedQueryAttention(torch.nn.Module):
    """
    Grouped Query Attention (GQA) - Multiple query heads share the same key/value heads.
    This reduces memory usage for KV cache compared to standard Multi-Head Attention.
    
    Args:
        d_model: Model dimension
        num_heads: Number of query heads
        num_kv_heads: Number of key/value heads (must divide num_heads)
    """
    def __init__(self, d_model, num_heads, num_kv_heads=None):
        super(GroupedQueryAttention, self).__init__()
        assert d_model % num_heads == 0
        if num_kv_heads is None:
            num_kv_heads = num_heads  # Default to MHA if not specified
        
        assert num_heads % num_kv_heads == 0, f"num_heads ({num_heads}) must be divisible by num_kv_heads ({num_kv_heads})"
        
        self.d_model = d_model
        self.num_heads = num_heads
        self.num_kv_heads = num_kv_heads
        self.d_head = d_model // num_heads
        self.num_queries_per_kv = num_heads // num_kv_heads
        
        # Query projection: full dimension (num_heads * d_head)
        self.W_Q = torch.nn.Linear(d_model, d_model)
        # Key/Value projections: reduced dimension (num_kv_heads * d_head)
        kv_dim = num_kv_heads * self.d_head
        self.W_K = torch.nn.Linear(d_model, kv_dim)
        self.W_V = torch.nn.Linear(d_model, kv_dim)
        # Output projection: full dimension
        self.W_O = torch.nn.Linear(d_model, d_model)

    def forward(self, Q, K, V, mask=None):
        batch_size = Q.size(0)
        seq_len = Q.size(1)
        kv_len = K.size(1)

        # Project to query/key/value spaces
        Q = self.W_Q(Q)  # [batch, seq_len, d_model]
        K = self.W_K(K)  # [batch, kv_len, num_kv_heads * d_head]
        V = self.W_V(V)  # [batch, kv_len, num_kv_heads * d_head]

        # Reshape Q: [batch, num_heads, seq_len, d_head]
        Q = Q.view(batch_size, seq_len, self.num_heads, self.d_head).transpose(1, 2)
        
        # Reshape K, V: [batch, num_kv_heads, kv_len, d_head]
        K = K.view(batch_size, kv_len, self.num_kv_heads, self.d_head).transpose(1, 2)
        V = V.view(batch_size, kv_len, self.num_kv_heads, self.d_head).transpose(1, 2)
        
        # Repeat K and V to match number of query heads
        # [batch, num_kv_heads, kv_len, d_head] -> [batch, num_heads, kv_len, d_head]
        K = K.repeat_interleave(self.num_queries_per_kv, dim=1)
        V = V.repeat_interleave(self.num_queries_per_kv, dim=1)

        # Compute attention scores: [batch, num_heads, seq_len, kv_len]
        attn_scores = torch.matmul(Q, K.transpose(-2, -1)) / (self.d_head ** 0.5)
        
        if mask is not None:
            # Mask should be [seq_len, kv_len] or broadcastable
            if mask.dim() == 2:
                mask = mask.unsqueeze(0).unsqueeze(0)  # [1, 1, seq_len, kv_len]
            attn_scores = attn_scores.masked_fill(mask == 0, -torch.inf)
        
        attn_probs = torch.softmax(attn_scores, dim=-1)
        attn_output = torch.matmul(attn_probs, V)  # [batch, num_heads, seq_len, d_head]
        
        # Reshape and project output
        attn_output = attn_output.transpose(1, 2).reshape(batch_size, seq_len, self.d_model)
        attn_output = self.W_O(attn_output)
        
        return attn_output, attn_probs


if __name__ == "__main__":
    d_model = 512
    num_heads = 8
    batch_size = 32
    Q_len = 10
    K_len = 10
    V_len = 10
    Q = torch.randn(batch_size, Q_len, d_model)
    K = torch.randn(batch_size, K_len, d_model)
    V = torch.randn(batch_size, V_len, d_model)
    mask = torch.tril(torch.ones(Q_len, K_len))
    
    # Test Multi-Head Attention
    print("Testing Multi-Head Attention:")
    mha = MultiHeadAttention(d_model, num_heads)
    output, attn_probs = mha(Q, K, V, mask)
    print(f"Output shape: {output.shape}")
    print(f"Attention probabilities shape: {attn_probs.shape}")
    
    # Test Grouped Query Attention
    print("\nTesting Grouped Query Attention:")
    num_kv_heads = 2  # 8 query heads share 2 KV heads
    gqa = GroupedQueryAttention(d_model, num_heads, num_kv_heads)
    output_gqa, attn_probs_gqa = gqa(Q, K, V, mask)
    print(f"Output shape: {output_gqa.shape}")
    print(f"Attention probabilities shape: {attn_probs_gqa.shape}")
    print(f"GQA uses {num_kv_heads} KV heads instead of {num_heads}, reducing KV cache by {1 - num_kv_heads/num_heads:.1%}")