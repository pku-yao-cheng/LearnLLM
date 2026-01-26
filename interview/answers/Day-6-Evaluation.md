---
## 🧠 Part 1 — Theory Questions
---
### **1. Why standard attention is memory-bound (O(n²))**
**Score: 4.0 / 5**
**Strengths**
- Correctly described the attention pipeline: QKᵀ → softmax → P·V
- Correctly identified O(n²) space from the attention matrix
- Correct intuition about HBM ↔ SRAM traffic being the bottleneck
**What’s missing / needs tightening**
- Explicit shapes and buffers:
- Why bandwidth (not FLOPs) dominates on GPUs
- Mention that attention_probs is also n²
**Interview-grade refinement**
- Standard attention materializes:
- These matrices are repeatedly read/written to **HBM**, overwhelming bandwidth
- As n grows, memory traffic dominates → attention becomes **memory-bound**, blocking long-context scaling
Very solid answer overall.
---
### **2. What FlashAttention solves and how**
**Score: 4.5 / 5**
**Strengths**
- Correctly identified the memory bottleneck
- Correct use of tiling / block-wise computation
- Correct explanation of kernel fusion
- Correctly stated FlashAttention is **exact**, not approximate
**Minor gaps**
- Didn’t explicitly mention **streaming softmax with running max (m) and sum (l)**
- Could be more explicit about “never materializing n×n matrix”
**Interview-grade refinement**
- FlashAttention computes attention in blocks
- Maintains per-row running `(m, l)` to compute softmax incrementally
- Never stores the full attention matrix
- Trades recomputation for massive IO savings
- Exact output, numerically stable
This is a strong answer.
---
### **3. FlashAttention v1 vs v2 vs v3**
**Score: 2.5 / 5**
**Strengths**
- Correct high-level motivation
- Correct that v3 targets H100 and newer GPUs
**Major gaps**
- v1 description is partially incorrect (it already fixes memory bottleneck)
- Missing:
**Correct comparison (what interviewers expect)**
**FlashAttention v1**
- IO-aware block attention
- Removes n×n materialization
- Limited parallelism and head-dim constraints
**FlashAttention v2**
- Better warp-level parallelism
- Improved occupancy and throughput
- Faster for most real workloads
- Widely used in PyTorch 2.x, Triton
**FlashAttention v3**
- Optimized for H100 (Hopper)
- Supports head_dim > 256
- Supports MQA / GQA efficiently
- Uses persistent kernels
- Highest throughput for long-context inference
This topic is **high-value for interviews** — worth revisiting.
---
### **4. Prefill vs Decode**
**Score: 4.0 / 5**
**Strengths**
- Correct distinction between prefill and decode
- Correct complexity:
- Correct role of KV cache
- Correct intuition about throughput vs batch size
**What’s missing**
- Explicit mention that prefill computes attention for *all tokens at once*
- Decode cost is O(n) **per token**
- Decode often becomes the bottleneck for long generations
**Interview-grade refinement**
- Prefill dominates **first-token latency**
- Decode dominates **total latency** for long outputs
- KV cache transforms generation into incremental decoding
Very good answer.
---
## 💻 Part 2 — Coding / Pseudocode
---
### **5. FlashAttention-style block attention pseudocode**
**Score: 4.0 / 5**
**Strengths**
- Correct block decomposition (Q blocks × K/V blocks)
- Correct IO pattern (load blocks into SRAM)
- Correctly avoided full n×n matrix
- Good high-level structure
**What’s missing**
- Explicit use of running `m_i`, `l_i` (softmax normalization)
- Clarification that O_i is accumulated across K/V blocks
**Interview note**
You do **not** need CUDA — this level of pseudocode is acceptable, but be ready to explain `m` and `l` verbally.
---
### **6. KV cache update during decoding**
**Score: 4.0 / 5**
**Strengths**
- Correct cache initialization
- Correct append logic
