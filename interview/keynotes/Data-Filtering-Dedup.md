# 📄 **LLM Data Filtering & Deduplication — One-Page Cheat Sheet (With arXiv Links)**
---
## 🎯 **Why Filtering & Dedup Matter**
- Improve **signal-to-noise ratio** → more useful tokens per FLOP.
- Reduce **memorization** and **copyright risk**.
- Prevent **train–eval leakage**.
- Increase **dataset diversity & multilingual correctness**.
- Enable **faster & more stable convergence**.
---
# 1️⃣ **Filtering Pipeline (CulturaX Template)**
📄 *Based on CulturaX (2023)* → [https://arxiv.org/abs/2309.09400](https://arxiv.org/abs/2309.09400?utm_source=chatgpt.com)
### **1. Language Identification (LID)**
- Doc/paragraph-level detection; remove mixed-language noise.
- Tune thresholds per language (critical for low-resource languages).
### **2. Domain / URL Filtering**
- Block spam domains, mirrors, aggregator sites, empty pages.
### **3. Heuristic Filtering**
- Remove: boilerplate, headers/footers, nav bars, templates, HTML noise.
- Filter by: token density, duplication ratio, char distribution, malformed text.
### **4. Metric / Model-based Filtering**
- LM perplexity filtering.
- Safety/toxicity/readability classifiers.
### **5. Document Refinement**
- Normalize structure, length, whitespaces, encoding.
---
# 2️⃣ **Deduplication (Exact + Near-Dup Removal)**
### **Exact Dedup**
- Hash-based removal of byte-identical docs.
### **Near-Duplicate Dedup**
- **MinHash + LSH** (industry standard).
- **LSHBloom (2024)** → [https://arxiv.org/abs/2411.04257](https://arxiv.org/abs/2411.04257?utm_source=chatgpt.com)
### **Global vs Local Dedup**
📄 *SlimPajama-DC (2023)* → [https://arxiv.org/abs/2309.10818](https://arxiv.org/abs/2309.10818?utm_source=chatgpt.com)
- Global dedup across all sources > local-only dedup.
- But must preserve diversity — over-dedup is harmful.
### **What Dedup Fixes**
- Crawler duplication across snapshots.
- Syndicated content across domains.
- Template repetition & boilerplate.
- Train–eval leakage.
---
# 3️⃣ **Key Findings From Foundational Papers**
### **1. Deduplicating Training Data Makes LMs Better (Lee et al., 2021)**
🔗 [https://arxiv.org/abs/2107.06499](https://arxiv.org/abs/2107.06499?utm_source=chatgpt.com)
- Sentences appear **60k+** times in raw corpora.
- 1% of LM outputs = verbatim copies.
- ~4% validation overlap inflates downstream accuracy.
- Dedup reduces memorization + improves perplexity + speeds training.
---
### **2. SlimPajama-DC (2023)**
🔗 [https://arxiv.org/abs/2309.10818](https://arxiv.org/abs/2309.10818?utm_source=chatgpt.com)
- RedPajama 1.2T → **627B** tokens after filtering/dedup.
- Best results come from **global dedup + diversity preservation**.
---
### **3. CulturaX (2023)**
🔗 [https://arxiv.org/abs/2309.09400](https://arxiv.org/abs/2309.09400?utm_source=chatgpt.com)
- Full multilingual pipeline (167 languages).
- Establishes industry template for filtering + dedup workflow.
---
### **4. LSHBloom (2024)**
🔗 [https://arxiv.org/abs/2411.04257](https://arxiv.org/abs/2411.04257?utm_source=chatgpt.com)
- Memory-efficient near-dup detection.
- Makes global dedup feasible at multi-billion scale.
---
### **5. Datasets, Documents, and Repetitions (2025)**
🔗 [https://arxiv.org/abs/2503.07879](https://arxiv.org/abs/2503.07879?utm_source=chatgpt.com)
- High-quality small datasets trained for **multiple epochs** can outperform larger noisy datasets.
- Some repetition is **beneficial** (textbooks, reasoning chains).
- Dedup should remove harmful redundancy—not all redundancy.
---
# 4️⃣ **Practical Principles**
- Don’t over-filter; maintain **diversity**.
- Don’t over-dedup; preserve **useful repetition**.
- Avoid **evaluation leakage** at all costs.
- Use scalable dedup (MinHash / LSHBloom).
- Tune filtering per **language** in multilingual corpora.
- Combine **rules + metrics + model-based scoring**.
---
# 5️⃣ **Interview Soundbite**
**“Filtering removes low-quality or irrelevant text; deduplication removes harmful redundancy. Together they improve generalization, reduce memorization, prevent eval leakage, and maximize useful signal per token. A strong pipeline uses LID, heuristic filtering, LM-based scoring, and scalable near-duplicate detection like MinHash or LSHBloom.”**


Version 1:
- Data Curation
- Tokenization Design

- Pretraining


### Appendix
dataset ([DeepSeek LLM](https://arxiv.org/pdf/2401.02954))
