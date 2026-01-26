---
## 1. What is LoRA?
**LoRA (Low-Rank Adaptation)** fine-tunes large models by learning a **low-rank update** to frozen weights:
[
W' = W + \Delta W,\quad \Delta W = BA,\ \text{rank}(\Delta W)=r
]
Instead of updating all parameters, LoRA only trains two small matrices (A, B).
---
## 2. Why does LoRA work?
- Most task adaptation lies in a **low-intrinsic-rank subspace**
- Large pretrained models already contain rich features
- LoRA **reweights and redirects existing representations**, rather than learning from scratch
**Key intuition**:
> LoRA changes where the model looks, not how it thinks.
---
## 3. What problems does LoRA solve well?
LoRA is highly effective for **behavioral distribution shifts**, including:
- Instruction following
- Domain adaptation (legal, medical, finance)
- Style / persona control
- Tool / function calling
- Multi-tenant or multi-task customization
These tasks mainly require **logit biasing and feature reweighting**, not new reasoning algorithms.
---
## 4. Where does LoRA struggle?
LoRA is fundamentally limited by its **low-rank and frozen-backbone nature**.
It struggles with:
- Long-chain reasoning (e.g. GSM8K, BBH-Hard)
- Learning new algorithms or symbolic procedures
- Deep changes to hidden-state dynamics
- Final-stage alignment (RLHF / DPO)
**Key limitation**:
> LoRA cannot restructure the model’s internal computation graph.
---
## 5. What is QLoRA?
**QLoRA (Quantized LoRA)** extends LoRA by:
- Quantizing the base model to **4-bit (NF4)**
- Freezing quantized weights
- Training LoRA adapters in FP16/BF16
This enables **fine-tuning 30B–65B models on a single GPU**.
---
## 6. Key techniques behind QLoRA
QLoRA succeeds due to three engineering innovations:
1. **NF4 (NormalFloat4)**
1. **Double Quantization**
1. **Paged Optimizers (Paged AdamW)**
---
## 7. How does QLoRA compare to Full Fine-Tuning?

**Key takeaway**:
> QLoRA trades a small loss in peak capability for massive gains in feasibility and iteration speed.
---
## 8. Why does QLoRA “feel very effective” in practice?
Because it strongly improves **user-perceived quality**:
- Better instruction compliance
- Fewer refusals and hallucinations
- Cleaner formatting and outputs
- More consistent domain language
These improvements matter more in production than raw reasoning benchmarks.
---
## 9. LoRA vs Adapter vs Prefix-Tuning

**Rule of thumb**:
> Any PEFT method that modifies the attention path or increases tokens does not scale well.
---
## 10. What is AdaLoRA?
**AdaLoRA** dynamically reallocates rank across layers during training.
- Theoretically improves parameter efficiency
- Practically adds instability and complexity
- Poor fit for QLoRA pipelines
**Industry consensus**:
> Clever idea, limited real-world adoption.
---
## 11. When should you use LoRA / QLoRA?
Use **LoRA / QLoRA** if:
- The base model already “knows how to do the task”
- You want fast, cheap, reversible customization
- You need multi-task or multi-client adapters
- You care about iteration speed and deployment simplicity
Avoid it if:
- You need new reasoning capabilities
- You are doing final alignment (DPO / RLHF)
- You need to change model architecture or tokenizer
---
## 12. One-sentence exam summary (golden line)
> LoRA and QLoRA are parameter-efficient methods that excel at behavioral and distributional adaptation, but they cannot fundamentally improve a model’s reasoning capacity due to their low-rank, frozen-backbone nature.
---
If you want, next I can:
- Turn this into **flashcards**
- Compress it into a **30-second interview answer**
- Add **diagram-level intuition**
- Or compare **LoRA vs Full FT decision trees**
Just say the word.
