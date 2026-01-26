---
## 🧠 Part 1 — Theory Questions
### 1. Describe the full end-to-end training pipeline of a modern LLM
**Score: 4 / 5**
**Strengths:**
- Covered all main stages
- Good intuition on data diversity
- Correct understanding of SFT and RLHF roles
**Weaknesses:**
- Missing contamination detection
- Dedup should include exact, near-duplicate, fuzzy
- RLHF steps should include RM → PPO/DPO
- Could be more structured
**Corrected Ideal Answer:**
A modern LLM pipeline includes:
1. Data collection: web, code, math, multilingual text
1. Data cleaning: dedup (exact, fuzzy), filtering, PII removal
1. Contamination detection: ensure eval sets are excluded
1. Tokenization: train tokenizer & convert text → tokens
1. Pretraining: CLM to learn general world knowledge
1. SFT: supervised instruction tuning for task following
1. RLHF: train Reward Model → optimize with PPO or DPO
1. Deployment: quantization, KV cache, serving, monitoring
---
### 2. Why is CLM suitable for decoder-only transformers?
**Score: 3 / 5**
**Strengths:**
- Mentioned causal attention
- Mentioned next-token prediction
**Weaknesses:**
- Loss formula incorrect
- Missing explicit CLM objective
**Corrected Ideal Answer:**
Decoder-only transformers use causal attention, so token *t* can only attend to tokens ≤ *t*.
CLM matches this architecture:
**Loss:**
$$
\mathcal{L} = -\sum_{t=1}^{T} \log P(x_t | x_{<t})
$$
It is exactly the same objective used at inference time for autoregressive decoding.
---
### 3. Relationship between CE, NLL, and KL divergence
**Score: 1 / 5**
**Strengths:**
- Self-awareness of uncertainty
**Weaknesses:**
- Incorrect formula
- Missing where each appears in training
**Correct Explanation:**
- **CE:**
- **NLL:**
- **KL Divergence:**
---
### 4. Why track training progress in tokens instead of epochs?
**Score: 3.5 / 5**
**Strengths:**
- Correct reasoning about dataset-size independence
- Correct comparability argument
**Weaknesses:**
- Missing compute relation
- Missing streaming datasets explanation
**Corrected Ideal Answer:**
1. LLM data pipelines are streaming; epochs are meaningless for huge datasets.
1. Token count directly correlates with FLOPs → real compute cost.
1. Enables comparison across different datasets and mixtures.
---
## 💻 Part 2 — Coding
### 5. Minimal CLM training loop
**Score: 3 / 5**
**Strengths:**
- Correct structure
- Correct shifting of input/label
**Weaknesses:**
- Missing zero_grad
- Missing gradient clipping
- Missing flattening for CE
**Corrected Version:**
```python
for batch in dataloader:
    x = batch[:, :-1]
    y = batch[:, 1:]

    logits = model(x)
    loss = F.cross_entropy(logits.view(-1, vocab), y.view(-1))

    optimizer.zero_grad()
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    optimizer.step()

```
---
### 6. compute_total_tokens
**Score: 5 / 5**
**Perfect.**
**Explanation:**
Token count = compute cost, and is independent of dataset size.
Used when comparing training runs, budgets, and scaling laws.
---
## 🧩 Part 3 — Reasoning
### 7. Data mixture for 100B tokens
**Score: 4 / 5**
**Strengths:**
- Ratios reasonable
- Clear intuition
**Weaknesses:**
- Missing dialogue/instruction data
- Missing reasoning varieties
- Missing code diversity considerations
**Corrected Ideal Mixture:**
- 60% web
- 25% code
- 10% math/reasoning
- 5% dialogue/instructions
---
