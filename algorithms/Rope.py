import math
import warnings

# Torch may emit a UserWarning if NumPy is not installed; silence that specific notice
warnings.filterwarnings(
    "ignore",
    message="Failed to initialize NumPy",
    category=UserWarning,
    module="torch._subclasses.functional_tensor",
)

import torch
from torch import Tensor


# ========= Core RoPE cache (no scaling) =========

def build_rope_cache(
    seq_len: int,
    head_dim: int,
    base: float = 10000.0,
    device=None,
    dtype=None,
):
    """
    Build standard RoPE cos/sin cache.

    Args:
        seq_len: maximum sequence length (L)
        head_dim: head dimension (D), must be even
        base: RoPE base (usually 10000.0)
        device: torch device
        dtype: torch dtype

    Returns:
        cos, sin: tensors of shape [1, 1, L, D]
    """
    if device is None:
        device = "cpu"
    if dtype is None:
        dtype = torch.float32

    # Each complex dimension uses two real dims → D/2 frequencies
    half_dim = head_dim // 2
    freq_seq = torch.arange(half_dim, dtype=dtype, device=device)

    # inv_freq[j] = base^{-2j / D}
    inv_freq = base ** (-2.0 * freq_seq / head_dim)  # [D/2]

    # positions: 0, 1, ..., L-1
    t = torch.arange(seq_len, dtype=dtype, device=device)  # [L]

    # freqs[m, j] = t[m] * inv_freq[j] = position * frequency = angle θ
    freqs = torch.einsum("m,d->md", t, inv_freq)  # [L, D/2]

    # Duplicate frequencies to match [L, D]
    emb = torch.cat([freqs, freqs], dim=-1)  # [L, D]

    cos = emb.cos()[None, None, :, :]  # [1, 1, L, D]
    sin = emb.sin()[None, None, :, :]  # [1, 1, L, D]
    return cos, sin


# ========= Test helpers =========

def _dummy_qk(
    batch: int = 1,
    heads: int = 2,
    seq_len: int = 4,
    head_dim: int = 8,
    device: str = "cpu",
    dtype=torch.float32,
):
    """Create small dummy q/k tensors for local tests."""
    q = torch.randn(batch, heads, seq_len, head_dim, device=device, dtype=dtype)
    k = torch.randn(batch, heads, seq_len, head_dim, device=device, dtype=dtype)
    return q, k, seq_len, head_dim, device, dtype


# ========= Apply RoPE (full-dim) =========

def apply_rope_full(x: Tensor, cos: Tensor, sin: Tensor) -> Tensor:
    """
    Apply RoPE rotation on all head dimensions.

    Args:
        x:   [B, H, L, D]
        cos: [1, 1, L, D]
        sin: [1, 1, L, D]

    Returns:
        rotated x with same shape as input.
    """
    # Split into even and odd dimensions
    x_even = x[..., ::2]   # [B, H, L, D/2]
    x_odd  = x[..., 1::2]  # [B, H, L, D/2]

    # Construct the 90-degree rotated vector: (x, y) -> (-y, x)
    x_rot = torch.stack([-x_odd, x_even], dim=-1)  # [B, H, L, D/2, 2]
    x_rot = x_rot.reshape_as(x)                    # [B, H, L, D]

    # Standard 2D rotation:
    # x' = x*cos + x_rot*sin
    return x * cos + x_rot * sin


# ========= Apply RoPE (partial-dim, LLaMA-style) =========

def apply_rope_partial(
    x: Tensor,
    cos: Tensor,
    sin: Tensor,
    rope_dim: int,
) -> Tensor:
    """
    Apply RoPE only on the first rope_dim dimensions, keep the rest unchanged.
    This matches LLaMA-style partial RoPE.

    Args:
        x:        [B, H, L, D]
        cos, sin: [1, 1, L, D] (from build_rope_cache)
        rope_dim: how many dims to rotate (typically D // 2)

    Returns:
        x with RoPE applied on first rope_dim dims.
    """
    # Split into RoPE-applied part and passthrough part
    x_rope = x[..., :rope_dim]        # [B, H, L, rope_dim]
    x_pass = x[..., rope_dim:]        # [B, H, L, D - rope_dim]

    cos_slice = cos[..., :rope_dim]   # [1, 1, L, rope_dim]
    sin_slice = sin[..., :rope_dim]   # [1, 1, L, rope_dim]

    # Same rotation logic but only on rope_dim
    x_even = x_rope[..., ::2]
    x_odd  = x_rope[..., 1::2]

    x_rot = torch.stack([-x_odd, x_even], dim=-1)
    x_rot = x_rot.reshape_as(x_rope)

    x_rope_out = x_rope * cos_slice + x_rot * sin_slice

    # Concatenate back
    return torch.cat([x_rope_out, x_pass], dim=-1)

# ========= NTK-scaled RoPE cache =========

def build_rope_cache_ntk(
    seq_len: int,
    head_dim: int,
    base: float = 10000.0,
    ntk_scale: float = 1.0,
    device=None,
    dtype=None,
):
    """
    Build NTK-scaled RoPE cos/sin cache.

    Idea:
      - Adjust RoPE base to slow down phase growth:
        base' = base^(1 / ntk_scale)
      - ntk_scale > 1.0 → longer context, slower frequency.

    Common choice:
      ntk_scale = target_ctx_len / train_ctx_len

    Args:
        seq_len:   maximum sequence length
        head_dim:  head dimension
        base:      original RoPE base
        ntk_scale: NTK scaling factor > 1.0
        device, dtype: same as build_rope_cache

    Returns:
        cos, sin: [1, 1, L, D]
    """
    if ntk_scale <= 0:
        raise ValueError("ntk_scale must be > 0")

    if ntk_scale == 1.0:
        # Fallback to standard RoPE
        return build_rope_cache(seq_len, head_dim, base, device, dtype)

    # Equivalent to scaling frequencies: inv_freq' = inv_freq / ntk_scale
    # Implemented by shrinking the base:
    #   base' = base ** (1 / ntk_scale)
    scaled_base = base ** (1.0 / ntk_scale)
    return build_rope_cache(seq_len, head_dim, base=scaled_base, device=device, dtype=dtype)

# ========= YaRN helpers =========

def yarn_scaled_theta(
    dim: int,
    base: float,
    orig_ctx_len: int,   # L_train
    scale: float,        # s = L_target / L_train
    alpha: float = 1.0,  # frequency lower threshold
    beta: float = 32.0,  # frequency upper threshold
    device=None,
    dtype=None,
) -> Tensor:
    """
    Compute per-dimension scaled RoPE frequencies (theta_d') for YaRN.

    We treat theta_d as the "frequency" used in angle = pos * theta_d.

    Args:
        dim:          head_dim (D)
        base:         original RoPE base
        orig_ctx_len: training context length (L_train)
        scale:        s = target_ctx_len / orig_ctx_len
        alpha, beta:  thresholds for ramp function gamma(r)
        device, dtype: torch device / dtype

    Returns:
        theta_scaled: [D/2], per-frequency scaled theta_d'
    """
    if device is None:
        device = "cpu"
    if dtype is None:
        dtype = torch.float32

    half_dim = dim // 2
    d = torch.arange(0, half_dim, dtype=dtype, device=device)  # [D/2]

    # Original RoPE frequency: theta_d = base^{-2d / D}
    theta = base ** (-2.0 * d / dim)     # [D/2]

    # Wavelength lambda_d = 2π / theta_d
    lam = 2.0 * math.pi / theta          # [D/2]

    # r(d) = how many "rotations" per training context
    r = orig_ctx_len / lam               # [D/2]

    # Ramp function gamma(r):
    #   r < alpha  -> 0  (do not scale)
    #   r > beta   -> 1  (fully scaled)
    #   else       -> linear in [0, 1]
    gamma = torch.zeros_like(r)
    gamma = torch.where(r >= beta, torch.ones_like(gamma), gamma)
    mid = (r >= alpha) & (r < beta)
    gamma[mid] = (r[mid] - alpha) / (beta - alpha)

    # NTK-like scaling candidate: theta / scale
    # Final blended frequency:
    #   theta_d' = (1-gamma) * theta_d        + gamma * (theta_d / scale)
    theta_scaled = (1.0 - gamma) * theta + gamma * (theta / scale)

    return theta_scaled


def build_rope_cache_yarn(
    seq_len: int,
    head_dim: int,
    base: float = 10000.0,
    orig_ctx_len: int = 4096,  # L_train
    target_ctx_len: int = 65536,
    alpha: float = 1.0,
    beta: float = 32.0,
    device=None,
    dtype=None,
):
    """
    Build YaRN-scaled RoPE cos/sin + attention scaling factor.

    Args:
        seq_len:        target sequence length (L_target)
        head_dim:       head dimension (D)
        base:           RoPE base
        orig_ctx_len:   training context length (L_train)
        target_ctx_len: target context length (L_target)
        alpha, beta:    YaRN thresholds
        device, dtype:  torch device / dtype

    Returns:
        cos, sin:    [1, 1, L, D]
        attn_scale: scalar (float), multiply q/k by this after RoPE
    """
    if device is None:
        device = "cpu"
    if dtype is None:
        dtype = torch.float32

    scale = float(target_ctx_len) / float(orig_ctx_len)  # s
    if scale <= 1.0:
        # No need for YaRN if not extending context
        cos, sin = build_rope_cache(seq_len, head_dim, base, device, dtype)
        return cos, sin, 1.0

    # 1) Compute per-dimension scaled frequencies (theta_d')
    theta_scaled = yarn_scaled_theta(
        dim=head_dim,
        base=base,
        orig_ctx_len=orig_ctx_len,
        scale=scale,
        alpha=alpha,
        beta=beta,
        device=device,
        dtype=dtype,
    )  # [D/2]

    # 2) Build angles: angle[m, j] = pos[m] * theta_scaled[j]
    positions = torch.arange(seq_len, dtype=dtype, device=device)  # [L]
    freqs = torch.einsum("m,d->md", positions, theta_scaled)       # [L, D/2]

    # Duplicate to [L, D] to match even/odd pairing
    emb = torch.cat([freqs, freqs], dim=-1)  # [L, D]

    cos = emb.cos()[None, None, :, :]        # [1, 1, L, D]
    sin = emb.sin()[None, None, :, :]        # [1, 1, L, D]

    # 3) Attention temperature scaling
    # Empirical formula: 1/t = 0.1 * ln(s) + 1
    inv_t = 0.1 * math.log(scale) + 1.0
    attn_scale = math.sqrt(inv_t)  # multiply q,k by this => logits / t

    return cos, sin, attn_scale


def rope_with_yarn(
    q: Tensor,
    k: Tensor,
    cos: Tensor,
    sin: Tensor,
    attn_scale: float,
    rope_dim: int = None,
):
    """
    Apply YaRN-scaled RoPE to q and k, then apply attention scaling.

    Args:
        q, k:       [B, H, L, D]
        cos, sin:   [1, 1, L, D] from build_rope_cache_yarn
        attn_scale: scalar, multiply q/k after RoPE
        rope_dim:   if None -> full RoPE, else partial RoPE on first rope_dim

    Returns:
        q_out, k_out with RoPE + scaling applied.
    """
    L = q.size(-2)
    cos_slice = cos[:, :, :L, :]
    sin_slice = sin[:, :, :L, :]

    if rope_dim is None:
        q_out = apply_rope_full(q, cos_slice, sin_slice)
        k_out = apply_rope_full(k, cos_slice, sin_slice)
    else:
        q_out = apply_rope_partial(q, cos_slice, sin_slice, rope_dim)
        k_out = apply_rope_partial(k, cos_slice, sin_slice, rope_dim)

    # Apply attention scaling on q/k (equivalent to 1/t temperature)
    q_out = q_out * attn_scale
    k_out = k_out * attn_scale
    return q_out, k_out

def test_rope():
    q, k, L, D, device, dtype = _dummy_qk()
    cos, sin = build_rope_cache(seq_len=L, head_dim=D, device=device, dtype=dtype)

    # Full RoPE
    q_rope = apply_rope_full(q, cos[:, :, :L, :], sin[:, :, :L, :])
    k_rope = apply_rope_full(k, cos[:, :, :L, :], sin[:, :, :L, :])

    # OR: Partial RoPE (LLaMA-style)
    rope_dim = D // 2
    q_rope = apply_rope_partial(q, cos[:, :, :L, :], sin[:, :, :L, :], rope_dim)
    k_rope = apply_rope_partial(k, cos[:, :, :L, :], sin[:, :, :L, :], rope_dim)

def test_rope_ntk():
    q, k, L, D, device, dtype = _dummy_qk()

    # Example: trained at 4k, want ~32k
    train_ctx = 4096
    target_ctx = 32768
    ntk_scale = target_ctx / train_ctx  # 8.0

    cos, sin = build_rope_cache_ntk(
        seq_len=target_ctx,
        head_dim=D,
        base=10000.0,
        ntk_scale=ntk_scale,
        device=device,
        dtype=dtype,
    )

def test_rope_yarn():
    q, k, L, D, device, dtype = _dummy_qk()

    # Suppose:
    #   - model trained at orig_ctx_len = 4096
    #   - we want target_ctx_len = 65536
    #   - head_dim = D
    target_ctx_len = 65536

    cos, sin, attn_scale = build_rope_cache_yarn(
        seq_len=target_ctx_len,
        head_dim=D,
        base=10000.0,
        orig_ctx_len=4096,
        target_ctx_len=target_ctx_len,
        device=device,
        dtype=dtype,
    )

    rope_dim = D // 2  # LLaMA-style partial RoPE

    q_yarn, k_yarn = rope_with_yarn(
        q, k,
        cos=cos,
        sin=sin,
        attn_scale=attn_scale,
        rope_dim=rope_dim,
    )

if __name__ == "__main__":
    test_rope()
    test_rope_ntk()
    test_rope_yarn()