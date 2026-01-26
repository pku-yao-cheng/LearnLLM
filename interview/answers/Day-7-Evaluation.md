---
## 🧠 Part 1 — Theory Questions
---
### **1. Why KV cache dominates memory usage during inference**
**Score: 4.5 / 5**
**Strengths**
- Correctly identified KV cache as storing past keys and values per layer
- Correct tensor shape intuition: `(B, n_head, seq_len, d_head)`
- Correct memory formula:
- Correctly emphasized linear growth with sequence length
**Minor gaps**
- Could explicitly mention that **activations are transient**, but KV cache is persistent
- Could highlight that KV cache dominates *especially during decode*, not prefill
**Interview-grade refinement**
- KV cache persists across decoding steps, unlike activations
- Memory grows linearly with context length and layers
- For long context (64k–128k), KV cache quickly becomes the dominant memory consumer, limiting batch size and throughput
This is a very strong answer.
---
### **2. MHA vs MQA vs GQA**
**Score: 3.0 / 5**
**Strengths**
- Correct high-level motivation: reduce KV cache memory
- Correct descriptions of:
- Correct conclusion: GQA balances quality and efficiency
**Missing details (important for interviews)**
- Explicit comparison dimensions:
- Why **GQA > MQA** in practice
**Interview-grade comparison**
- **MHA**
- **MQA**
- **GQA**
Your intuition is right; you need to be more explicit and structured.
---
### **3. Why reducing K/V heads doesn’t hurt much**
**Score: 3.5 / 5**
**Strengths**
- Excellent intuition: attention is effectively low-rank
- Correct: redundancy among attention heads
- Correct idea that semantic subspaces overlap
**What’s missing**
- Explicit distinction between **queries vs keys/values**
- Empirical evidence reference
**Interview-grade refinement**
- Queries benefit from diversity (different questions)
- Keys/values encode shared content → can be reused
- Empirically shown in LLaMA, GPT-style models that reducing KV heads has minimal loss
- Attention matrices are often low-rank → KV redundancy
This is a good conceptual answer.
---
### **4. GQA + FlashAttention synergy**
**Score: 3.5 / 5**
**Strengths**
- Correct: GQA reduces number of heads
- Correct: FlashAttention reduces HBM↔SRAM traffic
- Correct: combination enables longer context
**Missing precision**
- GQA reduces **KV cache size + memory traffic**, not just compute
- FlashAttention benefits scale with fewer KV heads
- Explicit mention of 128k+ feasibility
**Interview-grade refinement**
- GQA reduces KV cache → less memory bandwidth pressure
- FlashAttention avoids n² materialization → IO-efficient
- Together, they make long-context inference feasible on single GPUs
- This combo is critical for 128k+ models
Solid answer, could be sharper.
---
## 💻 Part 2 — Coding / Pseudocode
---
### **5. GQA attention pseudocode**
**Score: 4.0 / 5**
**Strengths**
- Correct architectural design
- Correct Q vs KV projection shapes
- Correct grouping logic (`repeat_interleave`)
- Correct scaling and masking logic
**Issues to fix**
- Typos: `continuous()` → `contiguous()`
- `self.num_query_per_kv` should be integer (`//`)
- Mask fill should use `inf`, not `+inf`
- Output projection uses `W_Q` instead of `W_O`
Despite minor bugs, the **core logic is correct** and interview-acceptable.
---
### **6. KV cache memory estimation**
**Score: 5 / 5**
**Strengths**
- Formula is correct
- Function is clean and minimal
- Correct explanation of MHA → GQA → MQA transition
This is exactly what interviewers expect.
---
## 🧩 Part 3 — System Design / Debug Reasoning
---
### **7. 128k inference OOM despite enough memory**
**Score: 3.0 / 5**
**Strengths**
- Correctly identified fragmentation
- Correctly identified dtype mismatch
- Correctly mentioned KV cache padding
- Good mention of allocator behavior
