# Deep Research: Latest Important Work on Code LLMs (2024-2025)

> Research compiled: January 2025

## Table of Contents
- [1. Pretraining](#1-pretraining)
- [2. Supervised Fine-Tuning (SFT)](#2-supervised-fine-tuning-sft)
- [3. RLHF & Reinforcement Learning](#3-rlhf--reinforcement-learning)
- [4. Evaluation & Benchmarks](#4-evaluation--benchmarks)
- [5. Agentic Coding](#5-agentic-coding)
- [Summary](#summary-key-takeaways)

---

## 1. Pretraining

### Major Code LLM Releases

**DeepSeek Coder Series:**
- **DeepSeek Coder V1**: Trained from scratch on 2T tokens (87% code, 13% natural language), sizes from 1B-33B
- **DeepSeek Coder V2** (2024): MoE architecture achieving GPT-4 Turbo-level performance. Pre-trained from DeepSeek-V2 checkpoint with additional 6T tokens. Supports 338 programming languages (up from 86), 128K context. 16B/236B params with only 2.4B/21B active params respectively
- **DeepSeek V3** (late 2024): 685B parameters, trained for only $5.5M - demonstrated exceptional cost efficiency

**Qwen Coder Series:**
- **Qwen2.5-Coder** (2024): 88.4% on HumanEval (7B model), surpassing GPT-4's 87.1%
- **Qwen3-Coder** (2025): 69.6% on SWE-Bench Verified, top open-source for real-world fixes, supports 358 languages

**Other Notable Models:**
- **StarCoder2** (2024): 3B/7B/15B models trained on 3.3-4.3T tokens across 619 languages
- **OpenCoder**: 1.5B-32B models, praised for reproducibility
- **Codestral**: 22B params, 80+ languages including Swift/Fortran

### Pretraining Data & Techniques

**Synthetic Data Revolution:**
- **Synthetic Continued Pretraining** (ICLR 2025): EntiGraph converts small corpora into large synthetic datasets via knowledge graphs
- **BeyondWeb**: Uses small LLMs to rephrase web data into higher-quality formats (Q&A pairs, instructional passages)
- Key finding: Pure synthetic data doesn't beat CommonCrawl alone, but **mixtures significantly outperform** both

**Code-Specific Techniques:**
- **LintSeq**: Refactors programs into synthetic edit sequences using linters - reflects actual syntax/semantics
- **Mid-Training**: Emerging concept for specialized pre-training stages between general pretraining and post-training (SFT/RLHF)
- Fill-in-middle (FIM) training remains standard for code completion capabilities

### Key Papers
- [DeepSeek-Coder-V2: Breaking the Barrier of Closed-Source Models in Code Intelligence](papers/deepseek-coder-v2.pdf)
- [Qwen2.5-Coder Technical Report](papers/qwen2.5-coder.pdf)
- [Synthetic Continued Pretraining (ICLR 2025)](papers/synthetic-continued-pretraining.pdf)
- [Training Language Models on Synthetic Edit Sequences (LintSeq)](papers/lintseq.pdf)

---

## 2. Supervised Fine-Tuning (SFT)

### Core Concepts

SFT (instruction tuning) bridges the gap between next-word prediction and following human instructions. Key differences from pretraining:
1. **Chat Template**: Structured with speaker delimiters
2. **Masked Loss**: Only calculates loss on assistant response tokens

### Advanced SFT Techniques (2024-2025)

**GEM (ICLR 2025)** - Game-theoretic framework for preserving diversity:
- Enhances diverse response generation
- Llama-3.1-8B: +5 points on chat, +8 points on code generation
- Requires only 0.5x sampling budget to match baseline performance

**Complexity-Aware Fine-Tuning (2025):**
- Uses uncertainty estimation to classify question complexity
- Regular complexity → direct SFT
- Hard questions → includes reasoning from teacher LLM (DeepSeek-V3, Qwen 3 235B, Llama 4 Maverick ensemble)

**FisherSFT (ICML 2025):**
- Data-efficient SFT via information gain maximization
- Selects training examples using Fisher information matrix
- Achieves same performance with fewer examples

**Efficient Methods:**
- QLoRA + SFTTrainer (Hugging Face TRL) for parameter-efficient tuning
- Small LLMs (3B-7B) increasingly viable for enterprise deployment

### Best Practices

- **Knowledge datasets**: Focus on factual accuracy across domains
- **Skills datasets**: Emphasize reasoning, coding, problem-solving
- SFT + DPO sequential combination outperforms either alone (clinical research showed accuracy: base 7% → SFT 28% → DPO 36%)

### Key Papers
- [GEM: Preserving Diversity in SFT (ICLR 2025)](papers/gem-diversity-sft.pdf)
- [Unveiling the Secret Recipe: A Guide For Supervised Fine-Tuning Small LLMs](papers/sft-small-llms.pdf)

---

## 3. RLHF & Reinforcement Learning

### The RLVR Revolution (2025's Biggest Development)

**RLVR (Reinforcement Learning from Verifiable Rewards):**
- Training against objective, non-gameable reward functions
- Allows much longer optimization than traditional RLHF
- Primarily applied to **math and code** domains
- DeepSeek R1 paper (January 2025) showed reasoning emerges from pure RL
- "Most capability progress of 2025 came from RLVR"

### Key RL Methods for Code LLMs

| Method | Description |
|--------|-------------|
| **PPO** | Classic policy optimization, foundational for RLHF |
| **DPO** | Direct Preference Optimization - bypasses explicit reward modeling, simpler loss function |
| **GRPO** | Group Relative Policy Optimization (DeepSeek) - uses intra-group feedback differences |
| **TTRL** | Test-Time RL - trains on unlabeled data using model priors |

### 2025 Advancements

- **RLTHF**: Targeted Human Feedback for more efficient annotation
- **Online Iterative RLHF**: Continuous improvement cycles
- **Contrastive/Meta-learning** for reward models: Better out-of-distribution generalization
- **Safe RL**: Berkeley's GoEx runtime wraps API calls with deterministic undo for safety

### Challenges

- Reward hacking remains a persistent issue
- Computational costs still high
- Scalable feedback collection is difficult
- Next frontier: Using explanation quality (not just final answer) as reward signal

### Key Papers
- [Enhancing Code LLMs with Reinforcement Learning in Code Generation: A Survey](papers/rl-code-generation-survey.pdf)
- [A Technical Survey of Reinforcement Learning Techniques for Large Language Models](papers/rl-techniques-llm-survey.pdf)

---

## 4. Evaluation & Benchmarks

### Evolution of Code Benchmarks

```
HumanEval/MBPP → Competitive Programming → SWE-bench/Real-world
   (2021)           (CodeContests)              (2024+)
"Can it code?"    "Can it solve?"         "Can it engineer?"
```

### Current Benchmark Landscape

| Benchmark | Focus | Key Stats |
|-----------|-------|-----------|
| **HumanEval** | 164 function-level tasks | Claude Sonnet-4: only 2 failures; 113/164 solved by all models |
| **SWE-bench Verified** | 500 real GitHub issues | Claude 4: 72%+, Qwen3-Coder: 69.6%, GPT-5+OpenHands: 65% |
| **LiveCodeBench** | 500+ contest problems with timestamps | Contamination-free, reveals HumanEval overfitting |
| **BigCodeBench** | Complex multi-step coding | 149 tasks unsolved by any model |
| **SWE-Lancer** | 1,400+ freelance tasks ($50-$32K value) | Real-world economic relevance |
| **ResearchCodeBench** | 212 ML paper implementations | Tests cutting-edge code understanding |
| **SWE-EVO** | Evolution/maintenance tasks | GPT-5: only 21% (vs 65% on SWE-bench) |

### Key Findings

**Failure Patterns** (across 114 consistently failed tasks):
1. Wrong problem mapping
2. Flawed/incomplete algorithm design
3. Edge case mishandling
4. Formatting mistakes

**HumanEval Limitations:**
- Tasks too simple for modern models
- Contamination and overfitting concerns
- Not representative of real-world programming

### Key Papers
- [Where Do LLMs Still Struggle? An In-Depth Analysis of Code Generation Benchmarks](papers/code-benchmark-analysis.pdf)

---

## 5. Agentic Coding

### The Agentic Era (2025)

"2025 was the start of the Agentic Era" - Evolution:
- **2023**: Better autocomplete
- **2024**: Multi-file editing
- **2025**: Entire workflow delegation with confidence

**Market Stats:**
- 85% of developers use AI coding tools by end of 2025
- 90%+ of engineering leaders plan to expand AI tool use
- Gartner: 75-90% of engineers using AI assistants by 2028

### Leading Agentic Tools

| Tool | Strength |
|------|----------|
| **Claude Code** (Feb 2025) | Deep reasoning, debugging, architectural changes |
| **Cursor** | Most adopted for individual devs, workflow integration |
| **OpenAI Codex** (May 2025) | Agent-first, runs against real repositories |
| **Jules (Gemini)** | Google's entry to agentic coding |

### OpenHands Architecture (ICLR 2025)

Key innovations in the open-source agent platform:
- **Event-sourced state model** with deterministic replay
- **Multi-agent delegation** via AgentDelegateAction
- **Sandboxed execution** on arbitrary Docker images
- **MCP integration** for tool connectivity
- 72% on SWE-bench Verified with Claude Sonnet 4.5 + extended thinking
- **64k+ GitHub stars**, major SDK redesign (V0→V1)

### MCP (Model Context Protocol)

- Introduced by Anthropic (2024)
- "Fastest adopted standard RedMonk has ever seen"
- Donated to Linux Foundation's Agentic AI Foundation
- Standard for connecting agents to tools and data

### Test-Time Compute Scaling for Agents

**Key Research:**
- 4x efficiency improvement over best-of-N baseline
- Small model + test-time compute can outperform 14x larger model
- Strategies: parallel sampling, sequential revision, verifiers/merging, rollout diversification

### Multi-Agent Systems

- **1,445% surge** in multi-agent inquiries (Q1 2024 → Q2 2025)
- Shift from monolithic to orchestrated specialized agents
- Developer role shifting to "orchestrators of AI agents"

### Current Limitations

- Trust/safety concerns remain (limiting agent permissions)
- MCP security risks not fully addressed
- Autonomous agents "still have a lot to prove"
- SWE-EVO benchmark shows agents struggle with sustained, multi-file reasoning

### Key Papers
- [OpenHands: An Open Platform for AI Software Developers as Generalist Agents (ICLR 2025)](papers/openhands.pdf)
- [The OpenHands Software Agent SDK](papers/openhands-sdk.pdf)
- [Scaling LLM Test-Time Compute Optimally](papers/test-time-compute-scaling.pdf)
- [Scaling Test-time Compute for LLM Agents](papers/test-time-compute-agents.pdf)

---

## Summary: Key Takeaways

| Area | 2024-2025 Highlights |
|------|---------------------|
| **Pretrain** | MoE architectures dominant; synthetic data mixtures; mid-training emerging |
| **SFT** | Diversity preservation (GEM); complexity-aware training; data efficiency (FisherSFT) |
| **RLHF/RL** | RLVR revolution for code/math; GRPO from DeepSeek; DPO as simpler alternative |
| **Eval** | SWE-bench as gold standard; contamination concerns; real-world benchmarks |
| **Agentic** | Claude Code/OpenHands lead; MCP standardization; multi-agent orchestration |

The field is rapidly converging on **agentic systems** that combine strong base models with test-time scaling, real-world benchmarks, and robust safety mechanisms.

---

## External Resources

### Repositories
- [Awesome Code LLM](https://github.com/codefuse-ai/Awesome-Code-LLM) - Curated list of code LLM research
- [Awesome RLHF](https://github.com/opendilab/awesome-RLHF) - RLHF resources
- [Awesome RL for LRMs](https://github.com/TsinghuaC3I/Awesome-RL-for-LRMs) - RL for Large Reasoning Models
- [Awesome Inference Time Scaling](https://github.com/ThreeSR/Awesome-Inference-Time-Scaling) - Test-time compute papers
- [LLM Synthetic Data](https://github.com/pengr/LLM-Synthetic-Data) - Synthetic data for LLMs

### Blogs & Articles
- [The State of LLMs 2025](https://magazine.sebastianraschka.com/p/state-of-llms-2025) - Sebastian Raschka
- [2025 LLM Year in Review](https://karpathy.bearblog.dev/year-in-review-2025/) - Andrej Karpathy
- [RLHF 101 Tutorial](https://blog.ml.cmu.edu/2025/06/01/rlhf-101-a-technical-tutorial-on-reinforcement-learning-from-human-feedback/) - CMU ML Blog

### Benchmarks
- [SWE-Bench Verified Leaderboard](https://llm-stats.com/benchmarks/swe-bench-verified)
- [LLM Benchmarks 2026](https://llm-stats.com/benchmarks)
- [BigCodeBench Leaderboard](https://huggingface.co/blog/leaderboard-bigcodebench)
