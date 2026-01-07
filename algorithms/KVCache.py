import time
import math
import torch
import torch.nn.functional as F

torch.manual_seed(0)

# ======================
# 超参数（可以改着玩）
# ======================
d_model   = 256      # hidden size
num_heads = 8
head_dim  = d_model // num_heads

prompt_len = 64      # prompt 长度
gen_len    = 64      # 生成长度

device = "cpu"       # 有 GPU 可以改成 "cuda"

# 随机初始化参数
W_Q = torch.randn(d_model, d_model, device=device)
W_K = torch.randn(d_model, d_model, device=device)
W_V = torch.randn(d_model, d_model, device=device)

# 简单起见，不做输出投影 W_O 了，只看注意力本身


def split_heads(x):
    """
    x: [T, d_model]
    return: [H, T, Dh]
    """
    T = x.size(0)
    x = x.view(T, num_heads, head_dim)      # [T, H, Dh]
    x = x.permute(1, 0, 2).contiguous()     # [H, T, Dh]
    return x


def combine_heads(x):
    """
    x: [H, T, Dh]
    return: [T, d_model]
    """
    H, T, Dh = x.shape
    x = x.permute(1, 0, 2).contiguous()     # [T, H, Dh]
    x = x.view(T, H * Dh)                   # [T, d_model]
    return x


# 模拟一个 prompt 的 embedding
prompt_x = torch.randn(prompt_len, d_model, device=device)


# ============================
# 单步解码函数：给定当前token的hidden，计算下一个token的hidden
# ============================
def decode_one_step(h_t, K_cache, V_cache):
    """
    单步解码：给定当前token的hidden和KV cache，计算下一个token的hidden
    
    Args:
        h_t: [d_model] - 当前token的hidden state
        K_cache: [H, T, Dh] - 历史tokens的keys cache
        V_cache: [H, T, Dh] - 历史tokens的values cache
    
    Returns:
        new_hidden: [d_model] - 下一个token的hidden state
        K_cache_new: [H, T+1, Dh] - 更新后的K cache（包含当前token）
        V_cache_new: [H, T+1, Dh] - 更新后的V cache（包含当前token）
    """
    # 1) 计算当前token的Q/K/V
    q_t = h_t @ W_Q  # [d_model]
    k_t = h_t @ W_K  # [d_model]
    v_t = h_t @ W_V  # [d_model]
    
    # 2) 拆多头
    q_t = split_heads(q_t.unsqueeze(0))[:, 0, :]  # [H, Dh]
    k_t = split_heads(k_t.unsqueeze(0))           # [H, 1, Dh]
    v_t = split_heads(v_t.unsqueeze(0))           # [H, 1, Dh]
    
    # 3) 优化：先追加当前token的K/V到cache（更自然的self-attention流程）
    # 这样K和V就包含所有tokens（包括当前），query可以attend到所有tokens
    K = torch.cat([K_cache, k_t], dim=1)  # [H, T+1, Dh]
    V = torch.cat([V_cache, v_t], dim=1)  # [H, T+1, Dh]
    
    # 4) 计算attention scores
    # 方法1: 使用 @ 操作符（Python矩阵乘法，推荐，简洁）
    # q_t: [H, Dh], K: [H, T+1, Dh] -> scores: [H, T+1]
    scores = (q_t.unsqueeze(1) @ K.transpose(1, 2)).squeeze(1) / math.sqrt(head_dim)
    
    # 5) Softmax得到attention权重
    attn = F.softmax(scores, dim=-1)  # [H, T+1]
    
    # 6) 加权求和得到context
    # 方法1: 使用 @ 操作符（推荐）
    # attn: [H, T+1], V: [H, T+1, Dh] -> context: [H, Dh]
    context = (attn.unsqueeze(1) @ V).squeeze(1)
    
    # 7) 合并多头 -> [d_model]
    # context: [H, Dh] -> [H, 1, Dh] -> [1, d_model] -> [d_model]
    new_hidden = combine_heads(context.unsqueeze(1))[0]
    
    return new_hidden, K, V


# ============================
# 情况一：没有 KV cache（每次重算全序列）
# ============================
def decode_without_kv_cache(prompt_x, gen_len):
    """
    prompt_x: [T_prompt, d_model]
    return: 生成的完整序列
    """
    x = prompt_x.clone()  # [T, d_model]
    
    for step in range(gen_len):
        # 对历史tokens做Q/K/V投影（不包括当前token）
        # x[:-1]: [T-1, d_model] - 只包含历史tokens
        k_all = x[:-1] @ W_K  # [T-1, d_model]
        v_all = x[:-1] @ W_V  # [T-1, d_model]
        
        # 拆成多头
        K_cache = split_heads(k_all)  # [H, T-1, Dh] - 历史tokens的keys
        V_cache = split_heads(v_all)  # [H, T-1, Dh] - 历史tokens的values
        
        # 使用单步解码函数
        # decode_one_step会将当前token的k_t, v_t追加到cache，然后计算attention
        h_t = x[-1]  # [d_model] - 当前token的hidden
        new_hidden, _, _ = decode_one_step(h_t, K_cache, V_cache)
        
        # 追加新token
        x = torch.cat([x, new_hidden.unsqueeze(0)], dim=0)
    
    return x


# ============================
# 情况二：使用 KV cache（优化版本）
# - prompt 阶段一次性算好 K/V cache
# - 解码阶段使用单步解码函数，先追加K/V到cache再计算attention
# ============================
def decode_with_kv_cache(prompt_x, gen_len):
    """
    prompt_x: [T_prompt, d_model]
    return: 生成的完整序列
    """
    x = prompt_x.clone()  # [T_prompt, d_model]
    
    # 初始化：对prompt一次性算K/V并建立cache
    k_prompt = x @ W_K  # [T_prompt, d_model]
    v_prompt = x @ W_V  # [T_prompt, d_model]
    
    K_cache = split_heads(k_prompt)  # [H, T_prompt, Dh]
    V_cache = split_heads(v_prompt)  # [H, T_prompt, Dh]
    
    for step in range(gen_len):
        # 使用单步解码函数
        h_t = x[-1]  # [d_model] - 当前token的hidden
        new_hidden, K_cache, V_cache = decode_one_step(h_t, K_cache, V_cache)
        
        # 追加新token
        x = torch.cat([x, new_hidden.unsqueeze(0)], dim=0)
    
    return x


if __name__ == "__main__":
    prompt_x = prompt_x.to(device)

    # 预热
    decode_without_kv_cache(prompt_x, 2)
    decode_with_kv_cache(prompt_x, 2)

    # 不使用 KV cache
    t0 = time.time()
    decode_without_kv_cache(prompt_x, gen_len)
    t1 = time.time()

    # 使用 KV cache
    t2 = time.time()
    decode_with_kv_cache(prompt_x, gen_len)
    t3 = time.time()

    print(f"Without KV cache (multi-head): {t1 - t0:.4f} s")
    print(f"With KV cache    (multi-head): {t3 - t2:.4f} s")
