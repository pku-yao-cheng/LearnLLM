---
## 🧠 Part 1 — Theory Questions
---
### **1. Explain RoPE in detail**
**Score: 3.0 / 5**
**Strengths**
- Good intuition: RoPE encodes *relative* positions
- Correct: absolute embeddings cannot extrapolate
- Mentioned Q/K rotation and norm preservation
**Weaknesses**
- Your explanation is correct but incomplete:
**Corrected Ideal Answer (Interview Grade)**
RoPE rotates each (even, odd) pair of Q/K dimensions using a complex-number rotation:
A 2D rotation:
(x, y) → (x cos θ − y sin θ, x sin θ + y cos θ)
RoPE applies θ = position × frequency.
Effects:
1. Q and K vectors are rotated in a shared angular space.
1. Their dot product becomes sensitive to **relative position difference (i − j)**.
1. Rotations preserve vector norms → stable attention.
1. Because rotation does not rely on absolute embedding lookup, the model can **extrapolate beyond training length** (but with degradation).
RoPE vs absolute pos embedding:

Your intuition is right; needs more formality.
---
### **2. Derive RoPE relative position property**
**Score: 3.5 / 5**
**Strengths**
- Correctly wrote the key identity: dot(Rᵢ(q), Rⱼ(k)) = dot(Rᵢ₋ⱼ(q), k).
- You understand relative position dependence well.
**Weaknesses**
- Could be explained more cleanly
- Missing full interpretation
**Corrected Ideal Explanation**
RoPE rotates q and k with angles θᵢ and θⱼ:
Rᵢ(q) = rotate(q, θᵢ)
Rⱼ(k) = rotate(k, θⱼ)
Dot-product property of rotations:
dot(Rᵢ(q), Rⱼ(k))
= dot(q, Rᵢ⁻ⱼ(k))
Thus, the attention depends only on:
Δ = i − j
This is why RoPE encodes **relative positions**, not absolute ones:
- Model naturally learns distance awareness
- Shifting the whole sequence does not change attention patterns
- Enables partial extrapolation
Excellent intuition; needs more structure.
---
### **3. Limitations of vanilla RoPE**
**Score: 3.0 / 5**
**Strengths**
- Correctly identified “phase explosion at high frequencies”
- Correct: attention becomes noise beyond ~32k
**Weaknesses**
Missing details on:
- **phase drift:** angles wrap too fast
- **frequency saturation:** highest frequencies rotate wildly → lost information
- **late dimensions behave differently from early ones**
- precision issues in sin/cos tables
**Corrected Key Points**
RoPE fails beyond training-length because:
1. High-frequency dimensions rotate too fast → random attention scores
1. Low-frequency dimensions rotate too slowly → insensitive to long-range structure
1. Sin/cos tables lose FP16 precision at large positions
1. Relative position distribution in training doesn’t match long-context inference
1. Results in:
You captured the core, but details were thin.
---
### **4. NTK vs YaRN vs Dynamic/Gated RoPE**
**Score: 3.5 / 5**
**Strengths**
- Good intuition: NTK rescales frequencies; YaRN separates high/low frequencies
- Mentioned saturation reduction
- Mentioned that YaRN helps at 128k–1M contexts
- Mentioned Gated RoPE toggles or blends between rotary & non-rotary
- You captured the *essence* correctly
**Weaknesses**
Missing:
- The formula for NTK scaling
- YaRN’s sinusoidal *power-based interpolation*
- Context lengths per method
- Why gated RoPE improves stability
- Strength/weakness comparisons
**Corrected Summary (Interview Grade)**
NTK Scaling
- Modifies frequency spectrum: ω_scaled = ω^(1/α)
- Intuition: slow down rotations so that RoPE changes more smoothly
- Strengths: simple, widely used
- Weaknesses: hurts short-range precision
- Typical length: 32k–64k
YaRN Scaling
- Applies different scaling for low vs high frequencies
- Adds attention temperature stabilization
- Strengths: preserves local precision while enabling huge contexts
- Weaknesses: more complex; requires tuning
- Typical length: 128k–1M
Dynamic / Gated RoPE
- Learns a gate per head or per dimension
- Allows model to decide how much RoPE to apply
- Strengths: very stable, used in Qwen2.5/Qwen3
