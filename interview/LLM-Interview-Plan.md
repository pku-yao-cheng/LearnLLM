# 🧠 LLM 面试知识地图（P0 + P1 必考版）
---
## 🟥 Module A：LLM Training Pipeline（训练流程）
### A1. Pretraining（P0）
- Causal LM objective
- Cross-entropy / NLL / KL
- Tokens, batch size, sequence length
- Scaling laws（Kaplan vs Chinchilla）
- Data mixture design
- Data dedup & contamination detection
- Distributed training（DP/TP/PP）
- Training stability（loss spike / divergence）
### A2. Fine-tuning（P0）
- Instruction tuning
- Prompt/response formatting
- Overfitting
- Catastrophic forgetting
- SFT data quality
### A3. RLHF（P1）
- Reward Model（pairwise ranking）
- PPO（KL penalty / clipped objective）
- DPO（直接优化）
- Reward hacking
- Drift detection
- Safety concerns
---
## 🟦 Module B：Transformer Architecture（核心架构）
### B1. Attention（P0）
- Scaled dot-product attention
- Q/K/V roles
- Multi-head attention
- Causal mask
- Complexity: O(N²)
- Attention collapse
### B2. Positional Encoding（P0 + P1）
- RoPE
- RoPE extrapolation failure
- NTK scaling
- YaRN scaling
- Frequency distribution across dimensions
### B3. Norm & Residual（P0）
- LayerNorm vs RMSNorm
- Pre-LN vs Post-LN
- Gradient flow stability
### B4. FFN / MLP（P1）
- 4× hidden dimension
- SwiGLU / GeGLU
- FFN FLOP dominance
### B5. Efficient Attention（P1）
- MQA
- GQA
- KV sharing patterns
---
## 🟩 Module C：Long Context（行业最常问）
### C1. RoPE Failure（P0）
- High-frequency drift
- Extrapolation artifacts
### C2. NTK / YaRN（P1）
- Position interpolation
- Frequency scaling
### C3. Attention Sink（P1）
- Sink tokens
- Stabilizing long context attention
### C4. Window Attention（P1）
- Local attention
- Dilated attention
### C5. Hybrid LC Strategy（P1）
- Combined architectures
- LC SFT
---
## 🟧 Module D：Code LLM（你的优势 + 面试高频）
### D1. Code Data Construction
- AST-based dedup
- Style normalization
- Docstring extraction
### D2. Pass@k Evaluation（P0）
- MC sampling
- Success rate estimation
### D3. Execution-Guided Decoding（EGD）（P1）
- Run-time signal in decoding
- Syntax verification
### D4. Self-debug Agent（P1）
- Error tracing
- Model-based patching
---
## 🟨 Module E：Serving & Inference（工程岗最爱考）
### E1. KV Cache（P0）
- KV update mechanism
- Memory footprint
- Auto-regressive decoding path
### E2. PagedAttention（P1）
- Block allocation
- Memory fragmentation handling
### E3. Continuous Batching（P1）
- Dynamic batch formation
- Token-level scheduling
- Throughput vs latency tradeoff
### E4. Quantization for Serving（P0 + P1）
- INT8, INT4
- GPTQ vs QLoRA vs AWQ
