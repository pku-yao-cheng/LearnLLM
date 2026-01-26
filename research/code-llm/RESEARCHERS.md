# Tech Leaders in Code LLMs & AI Research (2023-2025)

A comprehensive guide to key researchers, thought leaders, and their contributions to Code LLMs and AI.

---

## Table of Contents

1. [Andrej Karpathy](#andrej-karpathy)
2. [Shunyu Yao](#shunyu-yao)
3. [Ilya Sutskever](#ilya-sutskever)
4. [Dario Amodei](#dario-amodei)
5. [John Schulman](#john-schulman)
6. [Yann LeCun](#yann-lecun)
7. [Noam Shazeer](#noam-shazeer)
8. [Jason Wei](#jason-wei)
9. [Denny Zhou](#denny-zhou)
10. [Chris Olah](#chris-olah)
11. [Tri Dao](#tri-dao)
12. [Graham Neubig](#graham-neubig)
13. [Percy Liang](#percy-liang)
14. [Chelsea Finn](#chelsea-finn)
15. [Lilian Weng](#lilian-weng)
16. [Sebastian Raschka](#sebastian-raschka)
17. [Arjun Guha](#arjun-guha)
18. [Jia Li](#jia-li)

---

## Andrej Karpathy

**Affiliation**: Former OpenAI, Tesla AI Director | Currently Independent/Educator

**Website**: [karpathy.ai](https://karpathy.ai/) | [karpathy.bearblog.dev](https://karpathy.bearblog.dev/)

### Key Projects (2024-2025)

| Project | Description | Impact |
|---------|-------------|--------|
| **llm.c** | Train GPT-2 in pure C/CUDA, no PyTorch | Foundation for efficient LLM training |
| **nanoGPT** | Minimal GPT training codebase | Teaching tool, speedrun baseline |
| **nanochat** | Full-stack ChatGPT clone from scratch | LLM101n capstone project |

### Key Insights

- **2025 LLM Year in Review**: "2025 marked a decisive leap from probabilistic imitation to logical reasoning"
- **RLVR (RL with Verifiable Rewards)**: Core driving force behind 2025 capability progress
- **llm.c speedrun**: Reduced from 45 min to 3 min on 8xH100 (Jan 2025)

### Recent Talks
- YC AI Startup School 2025
- GPU Mode 2024
- No Priors Podcast 2024
- "Deep Dive into LLMs like ChatGPT" (YouTube)

### Notable Quotes
> "Running RLVR turned out to offer high capability/$, which gobbled up the compute originally intended for pretraining."

---

## Shunyu Yao

**Affiliation**: Princeton PhD → OpenAI (Aug 2024) → Left OpenAI (2025)

**Website**: [ysymyth.github.io](https://ysymyth.github.io/)

**Google Scholar**: 21,570+ citations at age 27

### Key Papers

| Paper | Venue | Contribution |
|-------|-------|--------------|
| **ReAct** | ICLR 2023 (Oral, top 5%) | Synergizing reasoning and acting in LLMs |
| **Tree of Thoughts** | NeurIPS 2023 (Oral) | Deliberate problem solving with exploration |
| **Reflexion** | NeurIPS 2023 | Verbal reinforcement learning for agents |
| **SWE-bench** | ICLR 2024 (Oral) | Real-world GitHub issue resolution benchmark |
| **SWE-agent** | NeurIPS 2024 | Agent-computer interfaces for SE |
| **CoALA** | TMLR 2024 | Cognitive architectures for language agents |
| **τ-bench** | ICLR 2025 | Tool-Agent-User interaction benchmark |

### PhD Thesis
**"Language Agents: From Next-Token Prediction to Digital Automation"**

### Recognition
- MIT Technology Review "35 Innovators Under 35" China (2024) - youngest on list
- At OpenAI, built Deep Research: "An agent that navigates and reasons over the Internet"

---

## Ilya Sutskever

**Affiliation**: OpenAI Co-founder → Safe Superintelligence Inc. (SSI) CEO

### SSI Timeline

| Date | Event |
|------|-------|
| May 2024 | Left OpenAI after board dispute |
| June 2024 | Founded SSI with Daniel Levy, Daniel Gross |
| Sept 2024 | Raised $1B (Sequoia, a16z, SV Angel, DST) |
| March 2025 | $30B valuation (6x jump) |
| April 2025 | Raised $2B at $32B valuation (Google/Alphabet, NVIDIA) |
| July 2025 | Daniel Gross left; Sutskever became CEO |

### Key Views

> "We're moving from the age of scaling to the age of research."

- **On Compute**: SSI doesn't need same-scale hardware investment; most lab budgets go to inference, not research
- **On Alignment**: Alignment is largely a generalization problem
- **On AGI**: Will start as a "superintelligent learner," not an all-knowing oracle
- **On LLMs**: Both Sutskever and LeCun left major labs with same thesis: "LLMs cannot understand the world"

### Philosophy
Single goal: Build safe superintelligent AI. No side products. No API platform. No distractions.

---

## Dario Amodei

**Affiliation**: Anthropic CEO & Co-founder

### Claude Model Timeline

| Date | Model | Achievement |
|------|-------|-------------|
| March 2024 | Claude 3 (Haiku, Sonnet, Opus) | Three-tier release |
| Oct 2024 | Claude 3.5 Sonnet + Haiku | Computer use capability |
| May 2025 | Claude 4 (Sonnet 4, Opus 4) | Major coding/math improvements |
| Aug 2025 | Claude Opus 4.1 | 74.5% on SWE-bench Verified |

### Key Contributions

- **Constitutional AI**: Training AI with a "digital constitution" of principles
- **Responsible Scaling Plan**: Mitigating risks as AI becomes more powerful
- **"Machines of Loving Grace" (2024)**: Essay on AI's potential benefits

### Business Metrics
- Revenue: $0 → $100M (2023) → $1B (2024) - 10x annual growth
- Market share: 32% enterprise LLM usage (July 2025), overtaking OpenAI's 25%
- Coding market share: 42%

### AGI Prediction
2026 or 2027 for powerful AI matching/exceeding human abilities across domains.

---

## John Schulman

**Affiliation**: OpenAI Co-founder → Anthropic (Aug 2024) → Thinking Machines Lab (Feb 2025)

### Career Path
- PhD UC Berkeley (advisor: Pieter Abbeel)
- OpenAI Co-founder, led ChatGPT creation
- Joined Anthropic Alignment Science team
- Co-founded Thinking Machines Lab with Mira Murati (former OpenAI CTO)

### Key Contributions

| Paper | Impact |
|-------|--------|
| **TRPO** | Trust Region Policy Optimization |
| **PPO** | Proximal Policy Optimization - foundation of RLHF |
| **RLHF Framework** | Core architecture behind ChatGPT |

### Views on RLHF

> "If models are used for higher stakes use cases, we would have to think about RLHF in a much different way... current methods might not be completely sufficient."

> "Models do have drives and goals in some meaningful way... the model is just trying to produce something that people are going to like."

### Google Scholar
161,231 citations

---

## Yann LeCun

**Affiliation**: Meta AI Chief Scientist (12 years) → AMI Labs founder (Nov 2025)

### Major 2025 Departure

- Left Meta to create **Advanced Machine Intelligence Labs**
- Seeking €500M (~$586M) at €3B valuation
- Thesis: LLMs are a "dead end" on path to human-level intelligence

### Key Arguments

> "LLMs perform well at the language level, but they don't understand the world. They lack common sense and causal relationships and are just a stack of a large number of statistical correlations."

> "It's astonishing how [LLMs] work... but it's very limited. They hallucinate, they don't really understand the real world."

### JEPA Architecture

| Model | Year | Description |
|-------|------|-------------|
| **I-JEPA** | 2023 | Image Joint Embedding Predictive Architecture |
| **V-JEPA 2** | 2025 | Trained on 1M+ hours of video; enables robot planning |

### World Models Vision
> "The role of a world model is to predict what the outcome of a series of actions is going to be."

---

## Noam Shazeer

**Affiliation**: Google (Transformer) → Character.AI founder → Google DeepMind (Aug 2024)

### Key Milestones

| Year | Event |
|------|-------|
| 2017 | Co-authored "Attention Is All You Need" (173,000+ citations) |
| 2021 | Left Google, founded Character.AI with Daniel de Freitas |
| Aug 2024 | Returned to Google as Gemini co-lead ($2.7B deal) |

### Current Role
Technical Lead on Gemini, alongside Jeff Dean and Oriol Vinyals

### Hot Chips 2025 Talk

> "If hardware stopped improving from today, could we still achieve AGI? Yes. AI itself will accelerate software and system design evolution."

> "The most important thing for large-scale language models is computing power. More FLOPS means larger models, longer context, and better reasoning."

### Views on Future

> "The applications of 2025 and 2026 will potentially be unimaginable in 2024."

---

## Jason Wei

**Affiliation**: Google Brain → OpenAI (2023-2025) → Meta Superintelligence Labs

**Google Scholar**: 103,604+ citations

### Key Contributions

| Paper | Venue | Impact |
|-------|-------|--------|
| **Chain-of-Thought Prompting** | NeurIPS 2022 | Foundation of LLM reasoning |
| **Finetuned Language Models Are Zero-Shot Learners** | ICLR 2022 | Instruction tuning (FLAN) |
| **Emergent Abilities of LLMs** | TMLR 2022 | Scaling emergent capabilities |

### Benchmarks Created
- **MGSM**: Used in OpenAI evals, Claude, Gemini
- **BBH**: Used in Claude, Gemini, Llama

### At OpenAI
Co-created **o1** and **Deep Research**

---

## Denny Zhou

**Affiliation**: Google DeepMind | Reasoning Team Founder

**Google Scholar**: 100,728+ citations

### Mission
> "Solve AGI by building large language models to reason to achieve perfect generalization."

### Key Papers

| Paper | Venue | Contribution |
|-------|-------|--------------|
| **Self-Consistency** | ICLR 2023 | Sample diverse reasoning paths, select most consistent |
| **Chain of Thought Empowers Transformers** | ICLR 2024 | Theoretical foundation for CoT |
| **CoT Reasoning Without Prompting** | NeurIPS 2024 | Intrinsic reasoning > prompting |
| **ReFT** | 2024 | Reasoning with Reinforced Finetuning |

### Self-Consistency Results
- GSM8K: +17.9%
- SVAMP: +11.0%
- AQuA: +12.2%
- StrategyQA: +6.4%

### Gemini Deep Think
Contributed to Deep Think's parallel thinking: "simultaneously explore and combine multiple possible solutions"

### Leadership
General Chair, 1st Conference on Language Modeling (COLM) 2024

---

## Chris Olah

**Affiliation**: Anthropic Co-founder | Interpretability Team Lead

**Website**: [colah.github.io](https://colah.github.io/) | [transformer-circuits.pub](https://transformer-circuits.pub/)

### Pioneering Work

- Coined the term **"mechanistic interpretability"** (2020)
- Co-founded **Distill** journal (outstanding scientific communication)
- Led interpretability research at OpenAI before co-founding Anthropic

### 2024 Breakthrough: Sparse Autoencoders (SAEs)

- Identified 34 million features in Claude Sonnet
- Features range from "sarcasm" to "DNA sequences" to "conspiracy theories"
- **Golden Gate Bridge Neuron**: When amplified, Claude obsessively discusses the bridge

### Current Research (2025)

- Crosscoders to diff models
- Dictionary learning optimization
- Model diffing through dictionary fine-tuning
- Consistent features across layers/models
- SAEs applied to biology (protein language models, DNA foundation models)

### Dario Amodei on Urgency

> "The field of AI is further ahead than interpretability efforts, so they must move fast if they want interpretability to mature in time to matter."

---

## Tri Dao

**Affiliation**: Stanford → Together AI | Princeton Assistant Professor

**Website**: [tridao.me](https://tridao.me/)

### FlashAttention Evolution

| Version | Venue | Speedup |
|---------|-------|---------|
| FlashAttention | NeurIPS 2022 | 3× on GPT-2 (1K context) |
| FlashAttention-2 | ICLR 2024 | 1.7-3.0× over FA1 |
| FlashAttention-3 | NeurIPS 2024 | Optimized for H100 (Hopper) |

### Impact
- Enabled context length growth: 2-4K (GPT-3) → 128K (GPT-4) → 1M (Llama 3)
- Adopted by Microsoft, Nvidia, Mistral, IBM, AI21, Tencent
- Used to train models up to 560B parameters

### Mamba Architecture

| Paper | Venue | Result |
|-------|-------|--------|
| **Mamba** | COLM 2024 (Outstanding Paper) | 4-5× inference throughput vs Transformer |
| **Mamba-2 / Transformers are SSMs** | ICML 2024 | Unified theory of attention and SSMs |

### 2025 Work
- **M1**: Scalable test-time compute with Mamba reasoning models
- **Ladder-residual**: Parallel inference with communication overlapping (ICML 2025)

### Awards
- MLSys 2025 Outstanding Paper Honorable Mention
- COLM 2024 Outstanding Paper

---

## Graham Neubig

**Affiliation**: CMU Language Technologies Institute | All Hands AI Chief Scientist

**Website**: [phontron.com](http://www.phontron.com/)

### OpenHands (OpenDevin) Platform

- Published July 2024
- Agents interact like human developers: writing code, command line, web browsing
- **Agents author 20% of All Hands AI pull requests**

### Key Papers (2024-2025)

| Paper | Venue | Contribution |
|-------|-------|--------------|
| **OpenDevin/OpenHands** | 2024 | Platform for AI software development |
| **TheAgentCompany** | NeurIPS 2025 D&B | Benchmarking agents on real-world tasks |
| **Checklists > Reward Models** | NeurIPS 2025 | Better LLM alignment method |
| **Scaling Inference Compute** | Feb 2025 | Long CoT enables backtracking/error correction |

### Talks
- "Agents for Software Development" (Berkeley/Stanford, Oct 2024)
- MLOps World / GenAI Summit 2024

---

## Percy Liang

**Affiliation**: Stanford CS | CRFM Director

**Website**: [cs.stanford.edu/~pliang](https://cs.stanford.edu/~pliang/)

### HELM Framework
**Holistic Evaluation of Language Models**
- Open source Python framework
- Holistic, reproducible, transparent evaluation
- Supports LLMs and multimodal models

### Key Papers (2024-2025)

| Paper | Venue | Contribution |
|-------|-------|--------------|
| **Length-Controlled AlpacaEval** | COLM 2024 | Debias automatic evaluators |
| **HELM Instruct** | Feb 2024 | Multidimensional instruction following eval |
| **AIR-Bench 2024** | ICLR 2025 | Safety benchmark from regulations |
| **BioDiscoveryAgent** | ICLR 2025 | AI for genetic perturbation experiments |

### Recent PhD Graduates (2025)
- Yann Dubois → OpenAI
- Rishi Bommasani → Stanford HAI
- Nelson Liu → OpenAI

---

## Chelsea Finn

**Affiliation**: Stanford CS/EE | Pi Co-founder

**Website**: [ai.stanford.edu/~cbfinn](https://ai.stanford.edu/~cbfinn/)

**Lab**: IRIS (Intelligence through Robotic Interaction at Scale)

### Key Contributions
- End-to-end deep learning for vision-based robotic manipulation
- Meta-learning algorithms for few-shot learning
- Scaling robot learning to broad datasets

### Recent Papers (2024-2025)

| Paper | Venue | Area |
|-------|-------|------|
| **OpenVLA** | CoRL 2024 | Open-source Vision-Language-Action model |
| **Mobile ALOHA** | CoRL 2024 | Bimanual mobile manipulation |
| **CoT-VLA** | IEEE 2025 | Visual chain-of-thought for robots |
| **SRT-H** | Science Robotics 2025 | Autonomous surgery framework |
| **Self-Guided Action Diffusion** | Aug 2025 | Diffusion models for robot actions |
| **Scaling Laws for Reward Model Overoptimization** | NeurIPS 2024 | Direct alignment algorithms |

---

## Lilian Weng

**Affiliation**: OpenAI

**Blog**: [lilianweng.github.io](https://lilianweng.github.io/) (Lil'Log)

### Key Blog Posts

| Post | Date | Length | Topic |
|------|------|--------|-------|
| **LLM Powered Autonomous Agents** | June 2023 | 31 min | Agent architecture (planning, memory, tools) |
| **Why We Think** | May 2025 | 40 min | Test-time compute and reasoning |

### Agent Framework (2023)
Core components:
1. **Planning**: Subgoal decomposition, reflection/refinement
2. **Long-term Memory**: External vector stores
3. **Tool Use**: External APIs for extra information

### "Why We Think" Key Insights (2025)

> "Optimizing LLM test-time compute could be more effective than scaling up model parameters."

> "Smaller models combined with advanced inference algorithms can offer Pareto-optimal trade-offs in cost and performance."

---

## Sebastian Raschka

**Affiliation**: Lightning AI | Independent Researcher/Educator

**Blog**: [sebastianraschka.com/blog](https://sebastianraschka.com/blog/) | [magazine.sebastianraschka.com](https://magazine.sebastianraschka.com/)

### "Build a Large Language Model (From Scratch)"
- Book published by Manning (2024)
- GitHub: [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)
- Full GPT-style LLM implementation in PyTorch

### Key Blog Posts (2024-2025)

| Post | Date | Topic |
|------|------|-------|
| **Noteworthy LLM Research Papers of 2024** | Jan 2025 | 12 influential papers |
| **BPE Tokenizer From Scratch** | Jan 2025 | Implementation tutorial |
| **Coding LLMs from the Ground Up** | May 2025 | Complete course |
| **New Pre-training and Post-training Paradigms** | Aug 2024 | Modern LLM training |
| **LLM Research Papers: 2025 List** | July 2025 | 200+ papers organized by topic |

### Philosophy

> "Building an LLM from scratch is probably the best and most efficient way to learn how LLMs really work."

---

## Arjun Guha

**Affiliation**: Northeastern University | Khoury College of Computer Sciences

**Website**: [khoury.northeastern.edu/home/arjunguha](https://www.khoury.northeastern.edu/home/arjunguha/main/home/)

### MultiPL-E Benchmark
- First multi-language parallel benchmark for code generation
- Extends HumanEval to 18+ programming languages
- Addresses Python-only evaluation bias

### Recent Papers (2024-2025)

| Paper | Venue | Contribution |
|-------|-------|--------------|
| **MultiPL-T** | OOPSLA 2024 | Knowledge transfer for low-resource languages |
| **SelfCodeAlign** | NeurIPS 2024 | Self-alignment for code generation |
| **Can It Edit?** | COLM 2024 | Evaluating code editing instructions |
| **NNsight and NDIF** | ICLR 2025 | Democratizing foundation model internals |

### MultiPL-T Results
Fine-tuned versions of StarCoderBase and Code Llama for Julia, Lua, OCaml, R, Racket that outperform other same-scale models.

---

## Jia Li

**Affiliation**: Peking University PhD → Tsinghua University (TISE Lab)

**Website**: [lj2lijia.github.io](https://lj2lijia.github.io/)

### Research Focus
AI techniques (Code LLMs, Coding Agents) for automating software engineering in industrial large-scale projects.

### aiXcoder Models

| Model | Achievement |
|-------|-------------|
| **aiXcoder-7B** | First LLM with code-structural priors in pre-training |
| **aiXcoder-7B-v2** | RL-enhanced long-context capability |

- Outperforms Code Llama-7B, DeepSeek-Coder-6.7B on 8 benchmarks
- 2,271 GitHub stars
- Hugging Face Global Trending Top-30 (May 2024)

### Recent Papers (2024-2025)

| Paper | Venue |
|-------|-------|
| **Structured Chain-of-Thought Prompting** | TOSEM 2025 |
| **EvoCodeBench** | NeurIPS 2024 |
| **Long-Context Code Understanding** | ACL 2025 |
| **Class-level Code Translation** | ISSTA 2025 |
| **CodeRAG** | arXiv 2025 |

---

## Summary: Reading Priorities

### Tier 1: Foundational (Must-Read)

| Leader | Key Paper/Resource |
|--------|-------------------|
| Karpathy | 2025 LLM Year in Review, nanochat |
| Shunyu Yao | ReAct, Tree of Thoughts, SWE-bench |
| Jason Wei | Chain-of-Thought Prompting |
| Denny Zhou | Self-Consistency |
| Tri Dao | FlashAttention series, Mamba |

### Tier 2: Code LLMs Specific

| Leader | Focus |
|--------|-------|
| Graham Neubig | OpenHands, software dev agents |
| Arjun Guha | MultiPL-E, multilingual benchmarks |
| Jia Li | aiXcoder, structured code understanding |

### Tier 3: Alignment & Safety

| Leader | Focus |
|--------|-------|
| Dario Amodei | Constitutional AI, Claude |
| John Schulman | RLHF, PPO |
| Chris Olah | Mechanistic interpretability |
| Ilya Sutskever | Safe superintelligence |

### Tier 4: Architecture & Efficiency

| Leader | Focus |
|--------|-------|
| Noam Shazeer | Transformer, Gemini |
| Yann LeCun | World models, JEPA |
| Chelsea Finn | Robot learning, meta-learning |

### Tier 5: Evaluation & Education

| Leader | Focus |
|--------|-------|
| Percy Liang | HELM, AlpacaEval |
| Sebastian Raschka | LLMs from scratch |
| Lilian Weng | Agent surveys, test-time compute |

---

## Quick Reference: Active Resources

| Resource | URL |
|----------|-----|
| Karpathy's Blog | https://karpathy.bearblog.dev |
| Shunyu Yao's Site | https://ysymyth.github.io |
| Transformer Circuits | https://transformer-circuits.pub |
| Lil'Log | https://lilianweng.github.io |
| Sebastian's Substack | https://magazine.sebastianraschka.com |
| FlashAttention Repo | https://github.com/Dao-AILab/flash-attention |
| OpenHands | https://github.com/All-Hands-AI/OpenHands |
| HELM | https://github.com/stanford-crfm/helm |
| LLMs-from-scratch | https://github.com/rasbt/LLMs-from-scratch |
| MultiPL-E | https://nuprl.github.io/MultiPL-E |

---

*Last Updated: January 2026*
