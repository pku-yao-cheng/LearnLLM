# ⭐ **Transformer / LLM Training Stability — Ultimate English Cheat Sheet**
### *(Covers ALL important points discussed in the entire conversation — nothing missing)*
---
# 1. Why Transformer Training Is Naturally Unstable
Transformers are prone to numerical instability because they combine:
- **Deep residual stacks** (48–100+ layers)
- **Softmax(QKᵀ/√d)** where logits can easily blow up
- **LayerNorm Jacobians** applied at every layer
- **Very wide FFN layers (4d–8d)**
- **Mixed-precision training** (FP16/BF16)
- **Long-context positional encodings (RoPE) creating high-frequency rotations**
- **Large learning rates + AdamW dynamics**
**Training stability = controlling activations, gradients, and numerical range at every layer.**
---
# 2. LayerNorm & RMSNorm — The Core Stability Mechanisms
## 2.1 Post-LN vs Pre-LN
This is *the single most important structural change* in modern Transformers.
### ❌ **Post-LN (original Transformer)**
```plain text
x → F(x) → x + F(x) → LN → y

```
- The gradient must pass through the **LayerNorm Jacobian** at every layer.
- LN Jacobian is a **projection-like d×d matrix**, not identity:
- Over many layers → **gradient distortion**, vanishing, or explosion.
- Requires: very small LR, long warmup, careful init.
### ✔️ **Pre-LN (modern LLMs: GPT-3, LLaMA, Qwen, PaLM)**
```plain text
x → LN → F(·) → x + F(·)

```
- Residual path provides a **clean identity gradient path**:
- Even if LN distorts gradients, **I ensures stable propagation**.
- Enables 48–100+ layers without blowing up.
---
## 2.2 RMSNorm vs LayerNorm
RMSNorm normalizes only by the RMS, without subtracting the mean:
[
y = \gamma \frac{x}{\text{RMS}(x)}
]
Benefits:
- Simpler Jacobian → less gradient distortion
- Lower numerical noise in mixed precision
- Works extremely well for large/LONG-context LLMs
- Adopted in LLaMA2/3, Qwen2/3, many modern architectures
---
# 3. Attention Stability
## 3.1 QK Logits Can Explode
Because:
[
\text{scores} = \frac{QK^\top}{\sqrt{d_k}}
]
If Q/K variance drifts → logits can reach 30, 50, 100 →
- Softmax saturates
- All attention goes to one token
- Gradient becomes near-zero or NaN
## 3.2 Stabilization Techniques
- Proper scaling in initialization (W_Q, W_K ∼ 1/√d)
- LN/RMSNorm before projections
- **FlashAttention** (blockwise max subtraction)
- Compute softmax in FP32 even in mixed precision
- Avoid weight decay on Q/K
---
# 4. Residual Path Stability
## 4.1 Residuals tend to blow up activations
[
x_{l+1} = x_l + F_l(x_l)
]
If (F_l) magnitude grows slightly > 1 → deep stacks accumulate → explosion.
## 4.2 Stabilization
- Pre-LN reduces (F_l) variance
- Output scaling (e.g., LLaMA uses 1/√(2·#layers))
- Microsoft DeepNorm: special scaling allowing **Post-LN** to scale to 1000 layers.
---
# 5. FFN (Feed-Forward Network) Stability
## 5.1 FFN is huge — 4× to 8× expansion
This makes the variance in FFN extremely sensitive to:
- activation function
- initialization
- residual combination
- normalization order
## 5.2 Activation function impacts BOTH activation and gradient stability
### ❌ ReLU → Not suitable for LLMs
- Hard-zero for 50% of inputs → gradient sparsity
- Positive half unbounded → activation variance increases
- Very unstable when stacking many residual layers
### ✔️ GELU → Default for classic Transformers
- Smooth, no hard discontinuity
- Retains some negative values → stable mean/variance
- Works well in Pre-LN settings
### ⭐ **SwiGLU → Now considered the best choice**
[
\text{SwiGLU}(x) = (W_u x) ⊙ \text{Swish}(W_v x)
]
Benefits:
- Smooth gating / adaptive channel control
- Better gradient flow
- Stronger expressiveness without destabilizing the scale
- Used in PaLM, Qwen, LLaMA2/3, GPT-J, Megatron
### 5.3 FFN Output Scaling
To prevent residual explosion:
[
W_2 \leftarrow W_2 / \sqrt{n_\text{layers}}
]
---
# 6. Weight Initialization
