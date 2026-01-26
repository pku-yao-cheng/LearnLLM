## 🧠 Part 1 — Theory Questions
---
### **1. Full computation flow of MHSA**
**Score: 3.5 / 5**
**Strengths**
- You understand the high-level steps (Q/K/V projections → scores → softmax → concat).
- Correct intuition: “multiple heads represent different perspectives.”
**Weaknesses**
- Explanation lacks structure and clarity.
- Missing explicit equations or dimensionality explanations.
- You accidentally said “Q, K, A” (typo).
- Didn’t explain *why multiple heads help* in a rigorous way.
- Missing “per-head” separation vs final projection.
**Corrected Ideal Answer (interview grade)**
MHSA computation flow:
1. Project input X into queries, keys, values:
1. For each head, compute attention scores:
1. Apply causal mask (if decoder):
1. Softmax over last dimension:
1. Weighted sum of values:
1. Concatenate all heads:
1. Final output projection:
Why multiple heads help:
- Allow the model to learn **different types of relationships** simultaneously
- Prevent one giant attention head from collapsing
- Encourage specialization (syntax head, entity head, long-range dependency head)
**Your understanding is good but needs more structure + clarity.**
---
### **2. Self-Attention vs Cross-Attention vs Causal Attention**
**Score: 2.5 / 5**
**Strengths**
- Correct about causal attention = attend only to previous tokens
- Correct about self-attention appearing in encoder
**Weaknesses**
- Self-attention is not always bidirectional (depends on mask).
- Cross-attention is not “attend to target token”—it should be “decoder queries attend to encoder keys/values.”
- Missing seq2seq breakdown.
- Missing explanation why causal mask is essential.
**Corrected Ideal Answer**
Self-attention
- What: tokens attend to tokens in the **same sequence**
- Bidirectional in encoder, masked in decoder
- Used in both encoder-only and decoder-only models
Cross-attention
- What: decoder queries attend to encoder keys/values
- Used only in seq2seq models (T5, BART)
Causal attention
- What: token at position t can only attend to ≤ t
- Required for autoregressive generation
- Prevents information leakage from the future
Why decoder-only LLMs need causal masks:
- Without it, the model “cheats” by seeing future tokens → training becomes useless.
**Your answer was directionally correct but imprecise.**
---
### **3. Why attention is O(n²)**
**Score: 4 / 5**
**Strengths**
- Correctly identified QKᵀ as the n² matrix
- Correct about storing n² as well
- Correct about KV cache’s effect
- Correct about prefill cost
**Weaknesses**
- Could explicitly mention that each new query must compute dot product with *all* cached keys.
- Missing explanation that KV cache reduces cost from O(n²) → O(n) per token.
**Corrected Ideal Answer (short)**
- QKᵀ is (n × d) × (d × n) = n² complexity
- We must store n × n attention scores → memory n²
- KV cache removes the need to recompute old K/V → decode becomes O(n)
- But prefill still computes full QKᵀ for all pairs → O(n²)
**You did very well here.**
---
### **4. Pre-LN vs Post-LN**
**Score: 1 / 5 (not answered)**
I’ll evaluate once you provide an answer, but here is the ideal version now so you can learn:
**Pre-LN**
LN → Attention → Residual
LN → FFN → Residual
More stable gradients, avoids deep optimization issues
Modern default (GPT-3, LLaMA, etc.)
**Post-LN**
Attention → Residual → LN
FFN → Residual → LN
Original Transformer (Vaswani et al.)
Suffers from vanishing gradients in deep networks
Why Pre-LN is the standard:
- Allows deep stacking (70+ layers)
- More stable training
- Better gradient flow because residual path is unnormalized
---
## 💻 Part 2 — Coding
---
### **5. Scaled dot-product attention pseudocode**
**Score: 5 / 5**
**Strengths**
- Correct logic
- Correct scaling
- Correct reshape handling
- Correct masking
- Very high-quality implementation
**Minor issues**
