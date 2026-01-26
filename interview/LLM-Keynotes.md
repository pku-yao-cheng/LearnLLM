# LLM Keynotes

This directory contains in-depth keynotes on critical LLM topics for interview preparation.

---

## Keynote Topics

### [Data Filtering & Deduplication](keynotes/Data-Filtering-Dedup.md)
- Why filtering and dedup matter for training
- CulturaX filtering pipeline
- MinHash + LSH deduplication
- Contamination detection

### [LLM Tokenizer](keynotes/LLM-Tokenizer.md)
- What tokenizers do (core intuition)
- BPE / BBPE / Unigram / WordPiece comparison
- Tokenizer design decisions
- Impact on model performance

### [LLM Training Stability](keynotes/LLM-Training-Stability.md)
- Why Transformer training is naturally unstable
- Loss spikes and divergence causes
- Pre-LN vs Post-LN
- Gradient clipping and learning rate strategies
- Mixed precision training considerations

### [FFN in LLM](keynotes/FFN-in-LLM.md)
- 4x hidden dimension rationale
- SwiGLU / GeGLU activations
- FFN FLOP dominance
- Role in knowledge storage

### [LoRA & QLoRA](keynotes/LoRA-QLoRA.md)
- Low-Rank Adaptation fundamentals
- QLoRA quantization-aware training
- When to use LoRA vs full fine-tuning
- Practical implementation tips

---

## Quick Reference

| Topic | Key Concept | Priority |
|-------|-------------|----------|
| Data Filtering | MinHash + LSH | P0 |
| Tokenizer | BPE/BBPE | P0 |
| Training Stability | Pre-LN, gradient clipping | P0 |
| FFN/MLP | SwiGLU, 4x expansion | P1 |
| LoRA/QLoRA | Low-rank adaptation | P1 |
