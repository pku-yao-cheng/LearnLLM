# Related Papers for Code LLM Research

> Comprehensive list organized by topic with priority rankings
> Priority: P1 (Must Read) → P2 (Highly Recommended) → P3 (Good Reference) → P4 (Optional)

---

## 1. Code Pretraining

### Foundation Models

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | DeepSeek-R1 | DeepSeek-AI "DeepSeek-R1: Incentivizing Reasoning Capability" Nature 2025 | GRPO without SFT, reasoning emerges from pure RL |
| **P1** | DeepSeek-Coder-V2 | Zhu et al. "Breaking the Barrier of Closed-Source Models" arXiv 2024 | MoE, 338 languages, 128K context |
| **P1** | Qwen2.5-Coder | Hui et al. "Qwen2.5-Coder Technical Report" arXiv 2024 | 88.4% HumanEval with 7B model |
| **P2** | StarCoder2 | Lozhkov et al. "StarCoder 2 and The Stack v2" arXiv 2024 | 3B/7B/15B on 3.3-4.3T tokens, 619 languages |
| **P2** | Seed-Coder | ByteDance "Let the Code Model Curate Data for Itself" arXiv 2025 | Self-curated pretraining data |
| **P2** | OpenCoder | Huang et al. "The Open Cookbook for Top-Tier Code LLMs" ACL 2025 | Reproducible training recipes |
| **P3** | CodeLlama | Rozière et al. "Code Llama: Open Foundation Models for Code" arXiv 2023 | Foundation for many fine-tuned models |
| **P3** | Arctic-SnowCoder | "Demystifying High-Quality Data in Code Pretraining" arXiv 2024 | Data quality analysis |

### Pretraining Data & Techniques

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | Synthetic Continued Pretraining | Guu et al. ICLR 2025 | EntiGraph for synthetic data |
| **P2** | ObscuraCoder | "Powering Efficient Code LM Pre-Training" ICLR 2025 | Obfuscation grounding |
| **P2** | LintSeq | "Training Language Models on Synthetic Edit Sequences" | Edit sequence pretraining |
| **P3** | The Stack v2 | BigCode "The Stack v2: Large-Scale Dataset" | Foundation dataset |

**Read Order:** DeepSeek-Coder-V2 → DeepSeek-R1 → Qwen2.5-Coder → StarCoder2 → Seed-Coder

---

## 2. Supervised Fine-Tuning (SFT)

### Synthetic Instruction Data

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | WizardCoder | Luo et al. "Empowering Code LLMs with Evol-Instruct" ICLR 2024 | Defines Code Evol-Instruct |
| **P1** | OpenCodeInstruct | Tao et al. arXiv 2025 | Largest code SFT dataset (5M samples) |
| **P1** | Magicoder | Wei et al. "Empowering Code Generation with OSS-Instruct" ICML 2024 | OSS-Instruct from open-source code |
| **P2** | Genetic-Instruct | Trirat et al. arXiv 2024 | Mutation + crossover for instructions |
| **P2** | WaveCoder | Yu et al. ACL 2024 | Diverse instruction refinement |
| **P3** | Code Alpaca | - | Original seed dataset |

### SFT Techniques

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | GEM | Pang et al. "Preserving Diversity in SFT" ICLR 2025 | +5 chat, +8 code points |
| **P2** | FGit | "Fault-Guided Fine-Tuning for Code Generation" arXiv 2025 | Dynamic loss weighting for errors |
| **P2** | Massive SFT Experiments | arXiv 2025 | 1000+ models, data/layer factors |
| **P2** | Complexity-Aware FT | arXiv 2025 | Uncertainty-based complexity |
| **P3** | SFT Small LLMs Guide | arXiv 2024 | 3B-7B recipe |
| **P3** | FisherSFT | ICML 2025 | Information gain maximization |

**Read Order:** WizardCoder → Magicoder → OpenCodeInstruct → GEM → Genetic-Instruct

---

## 3. RLHF & Reinforcement Learning

### Core RL Methods

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | DPO | Rafailov et al. "Direct Preference Optimization" NeurIPS 2023 | Bypasses reward model, simpler loss |
| **P1** | DeepSeek-R1 | DeepSeek-AI Nature 2025 | GRPO defined, reasoning emerges |
| **P1** | RLEF | Gehring et al. "Grounding Code LLMs in Execution Feedback" ICML 2025 | SOTA execution feedback RL |
| **P2** | GRPO | Shao et al. "Group Relative Policy Optimization" 2024 | No critic network needed |
| **P2** | DAPO | "Decoupled Clip and Dynamic Sampling" 2025 | Used in WebDancer |
| **P3** | PPO | Schulman et al. | Foundation for RLHF |

### RL for Code

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | RLTF | "Reinforcement Learning from Unit Test Feedback" | Multi-granularity code feedback |
| **P2** | CodeRL | Le et al. "CodeRL: Mastering Code Generation" NeurIPS 2022 | Early RL for code work |
| **P2** | RLVR Survey | "Reinforcement Learning from Verifiable Rewards" | Covers math + code RL |
| **P2** | RL for Code Survey | Liu et al. arXiv 2024 | Comprehensive RL for code |

### Process Reward Models

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | ThinkPRM | Wang et al. "Process Reward Models That Think" arXiv 2025 | PRMs without step-level annotations |
| **P2** | Process Reward for Agents | Setlur et al. arXiv 2025 | PRMs for agent tasks |
| **P3** | ORM vs PRM | "Outcome vs Process Rewards for Agentic RAG RL" arXiv 2025 | Comparison study |

**Read Order:** DPO → GRPO (DeepSeek-R1) → RLEF → ThinkPRM

---

## 4. Evaluation & Benchmarks

### Code Generation Benchmarks

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | SWE-bench | Jimenez et al. "SWE-bench: Real-world SE Tasks" ICLR 2024 | Gold standard for agents |
| **P1** | HumanEval Pro/MBPP Pro | ACL 2025 | Self-invoking code generation |
| **P2** | BigCodeBench | "The Next Generation of HumanEval" | Complex multi-step coding |
| **P2** | LiveCodeBench | "Contamination-Free Code Benchmark" | Temporal splits |
| **P2** | CodeFlowBench | "Multi-turn, Iterative Benchmark" arXiv 2025 | Best pass@1 only 20.8% |
| **P3** | AutoCodeBench | arXiv 2025 | 3920 problems, 20 languages |
| **P3** | Where LLMs Struggle | arXiv 2025 | Failure pattern analysis |

### Tool Use & Agent Benchmarks

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | TAU-bench | Yao et al. "Tool-Agent-User Interaction" arXiv 2024 | Policy compliance testing |
| **P1** | BFCL v3/v4 | Berkeley "Function Calling Leaderboard" | Multi-turn function calling |
| **P2** | TAU²-bench | Barres et al. arXiv 2025 | Dual-control extension |
| **P2** | InfiAgent-DABench | Hu et al. ICML 2024 | Data analysis agents |

### Multilingual Benchmarks

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | McEval | Chai et al. "Massively Multilingual Code Evaluation" ICLR 2025 | 40 languages |
| **P2** | MultiPL-E | Cassano et al. | 18 languages translated |
| **P3** | Aider-Polyglot | | 6 languages, practical |

**Read Order:** SWE-bench → TAU-bench → McEval → HumanEval Pro → BigCodeBench

---

## 5. Agentic Coding

### Agent Foundations

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | ReAct | Yao et al. "Synergizing Reasoning and Acting" ICLR 2023 | Foundation paradigm |
| **P1** | CodeAct | Wang et al. "Executable Code Actions" ICML 2024 | Code as unified action space |
| **P1** | Reflexion | Shinn et al. "Verbal Reinforcement Learning" NeurIPS 2023 | Self-reflection paradigm |
| **P1** | Toolformer | Schick et al. "Self-Taught Tool Use" ICLR 2023 | Foundation for tool use |
| **P2** | Tree of Thoughts | Yao et al. NeurIPS 2023 | Tree-structured reasoning |
| **P2** | Voyager | Wang et al. "Open-Ended Embodied Agent" NeurIPS 2023 | Lifelong learning agent |
| **P2** | PaLM-E | Driess et al. "Embodied Multimodal LLM" ICML 2023 | Robotics foundation |

### Code Agent Systems

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | OpenHands | Wang et al. "AI Software Developers" ICLR 2025 | 72% SWE-bench, open-source |
| **P1** | SWE-agent | Yang et al. "Agent-Computer Interfaces" arXiv 2024 | ACI design principles |
| **P1** | Agentless | Xia et al. arXiv 2024 | Strong simpler baseline |
| **P2** | DeepCode | "Open Agentic Coding" arXiv 2025 | Spec-to-code paradigm |
| **P2** | AgentCoder | Huang et al. arXiv 2024 | 96.3% HumanEval multi-agent |
| **P3** | MetaGPT | Hong et al. ICLR 2024 | SOPs for multi-agent |

### Tool Learning

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | ToolRL | Qian et al. "Reward is All Tool Learning Needs" NeurIPS 2025 | Reward design for tools |
| **P2** | ToRL | "Tool-Integrated RL" arXiv 2025 | RL for tool integration |
| **P2** | ToolRM | "Outcome Reward Models for Tool-Calling" arXiv 2025 | Tool-specific reward models |

**Read Order:** ReAct → CodeAct → OpenHands → SWE-agent → Agentless → ToolRL

---

## 6. Multi-Turn & Self-Debugging

### Multi-Turn Training

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | MURPHY | "Multi-Turn GRPO for Code Agents" arXiv 2025 | Extends GRPO to multi-turn |
| **P1** | RAGEN | Wang et al. "Self-Evolution in LLM Agents" arXiv 2025 | StarPO framework, "Echo Trap" |
| **P1** | μCode | Jain et al. "Multi-Turn Through Single-Step Rewards" arXiv 2025 | Theoretical analysis |
| **P2** | Multi-turn SWE Training | "Training Long-Context SE Agents" arXiv 2025 | RFT+DAPO: 11%→39% |
| **P2** | WebDancer | Wu et al. "Autonomous Information Seeking" arXiv 2025 | 4-stage web agent training |
| **P2** | ReVeal | "Self-Evolving via Generation-Verification" arXiv 2025 | Multi-turn RL with verification |

### Self-Debugging

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | Teaching Self-Debug | Chen et al. ICLR 2024 | Foundation for self-debugging |
| **P2** | Self-Debugging Tests | Li et al. ACL 2025 | Self-generated test pitfalls |
| **P2** | Self-Refine | Madaan et al. NeurIPS 2023 | Iterative refinement |
| **P2** | LLM-Guided Self-Debug | arXiv 2025 | Diminishing returns analysis |
| **P3** | RepairAgent | Bouzenia et al. ICSE 2025 | 164 correct fixes |
| **P3** | CYCLE | "Learning to Self-Refine Code" 2024 | Self-refinement learning |

**Read Order:** Teaching Self-Debug → μCode → MURPHY → RAGEN → Self-Debugging Tests

---

## 7. Memory & Context

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | Mem0 | Choudhury et al. arXiv 2025 | 90% token savings, production-ready |
| **P2** | Search-R1 | Jin et al. arXiv 2025 | Search-augmented reasoning |
| **P2** | A-MEM | Li et al. arXiv 2025 | Zettelkasten-style memory |
| **P2** | Context Engineering Survey | Liu et al. arXiv 2025 | Comprehensive survey |
| **P3** | MemR³ | "Memory Retrieval via Reflective Reasoning" arXiv 2025 | Router-based memory |

---

## 8. Surveys (For Literature Review)

| Priority | Paper | Citation | Coverage |
|----------|-------|----------|----------|
| **P1** | RL for Code Survey | Liu et al. arXiv 2024 | Comprehensive RL for code |
| **P1** | AI Agentic Programming Survey | arXiv 2025 | 152 papers 2022-2025 |
| **P2** | Code Generation with Agents Survey | arXiv 2025 | LLM-based code agents |
| **P2** | LLM Agent Planning Survey | Huang et al. arXiv 2024 | Planning taxonomy |
| **P2** | Agent4SE Survey | FudanSELab 2024 | 106 SE agent papers |
| **P3** | Synthetic Data Survey | arXiv 2025 | Text and code synthesis |
| **P3** | LLM SE Agents Survey | Jin et al. arXiv 2024 | SE-focused |

---

## Quick Reference: Top 30 Papers by Area

### Must-Read Foundation (Read First)
1. DPO (NeurIPS 2023)
2. ReAct (ICLR 2023)
3. CodeAct (ICML 2024)
4. DeepSeek-R1 (Nature 2025)

### Pretraining
5. DeepSeek-Coder-V2
6. Qwen2.5-Coder
7. StarCoder2
8. Seed-Coder

### SFT & Synthetic Data
9. WizardCoder (ICLR 2024)
10. Magicoder (ICML 2024)
11. OpenCodeInstruct
12. GEM (ICLR 2025)

### RLHF/RL
13. RLEF (ICML 2025)
14. ThinkPRM
15. GRPO (via DeepSeek papers)

### Agents
16. OpenHands (ICLR 2025)
17. SWE-agent
18. Agentless
19. Toolformer
20. ToolRL (NeurIPS 2025)

### Multi-Turn
21. MURPHY
22. RAGEN
23. μCode
24. Teaching Self-Debug

### Benchmarks
25. SWE-bench
26. TAU-bench
27. McEval
28. HumanEval Pro

### Surveys
29. RL for Code Survey
30. AI Agentic Programming Survey

---

## Recommended Reading Paths

### Path A: Post-Training Focus
```
Week 1: DPO → WizardCoder → Magicoder
Week 2: RLEF → GRPO/DeepSeek-R1 → ThinkPRM
Week 3: OpenCodeInstruct → GEM → Genetic-Instruct
```

### Path B: Agent Development Focus
```
Week 1: ReAct → CodeAct → Reflexion
Week 2: OpenHands → SWE-agent → Agentless
Week 3: Toolformer → ToolRL → TAU-bench
```

### Path C: Multi-Turn Training Focus
```
Week 1: Teaching Self-Debug → Self-Refine
Week 2: μCode → MURPHY → RAGEN
Week 3: Multi-turn SWE Training → WebDancer
```

### Path D: Evaluation Focus
```
Week 1: SWE-bench → HumanEval Pro → BigCodeBench
Week 2: TAU-bench → BFCL → McEval
Week 3: Where LLMs Struggle → CodeFlowBench
```

---

## Papers by Venue (2024-2025)

### ICLR 2024-2025
- WizardCoder, SWE-bench, MetaGPT
- GEM, ObscuraCoder, OpenHands, McEval

### ICML 2024-2025
- CodeAct, Magicoder, InfiAgent-DABench
- RLEF, FisherSFT

### NeurIPS 2023-2025
- DPO, Reflexion, Tree of Thoughts, Voyager
- ToolRL

### ACL 2024-2025
- WaveCoder, Self-Debugging Tests
- HumanEval Pro, OpenCoder

### Nature/High-Impact 2025
- DeepSeek-R1

---

## Download Priority

### Tier 1: Download Immediately (15 papers)
1. DeepSeek-R1
2. DPO
3. ReAct
4. CodeAct
5. RLEF
6. WizardCoder
7. Magicoder
8. OpenHands
9. SWE-agent
10. Agentless
11. TAU-bench
12. μCode
13. MURPHY
14. RAGEN
15. ToolRL

### Tier 2: Download Soon (15 papers)
- StarCoder2, Qwen2.5-Coder, Seed-Coder
- OpenCodeInstruct, GEM, Genetic-Instruct
- ThinkPRM, Teaching Self-Debug
- Toolformer, Voyager, ToRL
- McEval, HumanEval Pro, SWE-bench
- RL for Code Survey

### Tier 3: Download As Needed
- Surveys, extensions, lower-priority papers
