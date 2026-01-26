---
## 🧠 Part 1 — Theory Questions
---
### **1. Role of FFN in transformers**
**Score: 3.0 / 5**
**Strengths**
- You correctly identified FFN as the “intelligence” component.
- You understand FFN applies a non-linear transformation per token.
- You correctly noted that FFN contains most of the model’s parameters.
- Correct intuition about SwiGLU being a gated FFN.
**Weaknesses**
- Missing explanation *why* FFN is applied independently per token.
- Missing clear contrast between **Linear → GELU → Linear** vs **SwiGLU**.
- Missing explanation of **width expansion ratio** (e.g., 4×, 8×).
- Missing how FFN depth/width impacts expressiveness and training stability.
**Ideal Interview Answer**
FFN operates independently per token because self-attention mixes information *across tokens*, while FFN provides a **non-linear transformation within each token’s embedding**, increasing expressiveness.
Classical FFN:
Linear(d_model → d_ff) → GELU → Linear(d_ff → d_model)
SwiGLU FFN:
(up(x) ⊙ SiLU(gate(x))) W_down
Provides **learned gating**, smoother gradients, and better performance.
Why FFN has most parameters:
- d_ff is usually 4×–8× d_model
- Two large projections → dominates parameter count
Effect of FFN width/depth:
- Wider FFN = more capacity for abstraction
- Deeper FFN layers improve hierarchical feature learning
- But too large → training instability unless normalized well
Your intuition is correct but needs more structure and detail.
---
### **2. LayerNorm vs RMSNorm**
**Score: 3.5 / 5**
**Strengths**
- Correct: LN uses mean+variance, RMSNorm uses only RMS.
- Correct: RMSNorm is more efficient.
- Good intuition on stability.
**Weaknesses**
- Missing the *exact statistic* normalized by RMSNorm.
- Did not mention **centering is harmful** in deep transformers.
- Missing why RMSNorm helps with long-sequence stability.
- Missing that LN shifts mean → interferes with residual streams.
**Ideal Answer (summary)**
LayerNorm:
Normalize each token vector by `(x - mean) / std`. Uses **mean and variance**.
Adds trainable gamma, beta.
RMSNorm:
Normalize by `x / rms(x)` only.
Removes mean subtraction → residual pathways stay consistent.
Why RMSNorm is preferred:
- More numerically stable in very deep networks
- Avoids mean-shift interactions
- Works better with pre-LN architectures
- Cheaper and more stable with FP16/BF16
- Used in LLaMA, Qwen, DeepSeek, Mistral
You have the right idea; you need to emphasize *why* RMSNorm improves stability.
---
### **3. Pre-LN vs Post-LN and gradient flow**
**Score: 2.0 / 5**
**Strengths**
- Good intuition: Pre-LN stabilizes training.
- You know it improves gradient flow.
**Weaknesses**
- Missing explanation of vanishing gradients in Post-LN.
- Missing the essential property: residual path is “clean” in Pre-LN.
- Missing when Post-LN is still used.
**Ideal Answer**
Post-LN (original Transformer):
```plain text
Attention → +residual → LayerNorm
FFN → +residual → LayerNorm

```
Gradients must pass *through LN*, causing vanishing/exploding gradients in deep (40+ layer) models.
Pre-LN (modern LLMs):
```plain text
x → LN → Attention → +residual
x → LN → FFN → +residual

```
The residual path avoids normalization → gradients flow smoothly.
Pre-LN is more stable, especially for >48–70 layers.
Modern models (GPT-3, LLaMA, Qwen, Mistral) all use Pre-LN.
Post-LN still appears in:
- small models
- encoder-decoder architectures
- tasks where stability is easier to maintain
Your answer was too short; let’s improve depth in future days.
---
### **4. Major causes of instability in transformer training**
**Score: 3.0 / 5**
You listed several causes, but some are incorrect (“not shuffling data” is not a core stability issue).
**Correct causes you gave**
- FP16 overflow
- wrong LR
- wrong warmup
- attention explosion
- RoPE scaling issues
**Missing important ones**
- gradient norm spikes
- LayerNorm variance collapse
- incorrect mask → NaNs
- unscaled QK dot products
- weight initialization issues
- optimizer instability (Adam betas)
- RoPE frequency exceeding FP16 precision
**Ideal real-world fixes**
- Gradient clipping
