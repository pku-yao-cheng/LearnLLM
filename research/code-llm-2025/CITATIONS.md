# Prioritized Paper Citations for Code LLM Research

> Curated and prioritized based on impact, relevance to post-training & agentic coding

---

## Priority Legend
- **P1 (Must Read)**: Foundational papers that define the field - read these first
- **P2 (Highly Recommended)**: Important for your specific work areas
- **P3 (Good Reference)**: Useful for deeper understanding
- **P4 (Optional)**: Skim or reference as needed

---

## 1. Foundational Reasoning & Agents (P1)

These papers define how modern code agents think and act.

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | ReAct | Yao et al. "ReAct: Synergizing Reasoning and Acting in Language Models" ICLR 2023 | Foundation for agent reasoning+acting paradigm |
| **P1** | Tree of Thoughts | Yao et al. "Tree of Thoughts: Deliberate Problem Solving with Large Language Models" NeurIPS 2023 | Tree-structured reasoning, enables backtracking |
| **P1** | Reflexion | Shinn et al. "Reflexion: Language Agents with Verbal Reinforcement Learning" NeurIPS 2023 | Self-reflection paradigm, verbal RL |
| **P1** | CodeAct | Wang et al. "Executable Code Actions Elicit Better LLM Agents" ICML 2024 | Code as unified action space - OpenHands uses this |
| **P1** | DPO | Rafailov et al. "Direct Preference Optimization: Your Language Model is Secretly a Reward Model" NeurIPS 2023 | Foundation for your preference alignment work |

**Read order:** DPO → ReAct → CodeAct → Reflexion → Tree of Thoughts

---

## 2. Post-Training & RL for Code (P1-P2)

Directly relevant to your SFT + DPO/RLHF pipeline work.

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | RLEF | Gehring et al. "RLEF: Grounding Code LLMs in Execution Feedback with Reinforcement Learning" ICML 2025 | End-to-end RL with execution feedback, SOTA results |
| **P1** | WizardCoder | Luo et al. "WizardCoder: Empowering Code Large Language Models with Evol-Instruct" ICLR 2024 | Evol-Instruct for code - defines synthetic data generation |
| **P2** | OpenCodeInstruct | Tao et al. "OpenCodeInstruct: A Large-scale Instruction Tuning Dataset for Code LLMs" arXiv 2025 | Largest code instruction dataset (5M samples) |
| **P2** | Genetic-Instruct | Trirat et al. "Genetic Instruct: Scaling up Synthetic Generation of Coding Instructions" arXiv 2024 | Combines Self-Instruct + Evol-Instruct |
| **P2** | ThinkPRM | Wang et al. "Process Reward Models That Think" arXiv 2025 | PRMs without step-level annotations |
| **P3** | Process Reward for Agents | Setlur et al. "Process Reward Models for LLM Agents: Practical Framework" arXiv 2025 | PRMs for agent tasks |

**Read order:** WizardCoder → RLEF → OpenCodeInstruct → ThinkPRM

---

## 3. Code Models (P1-P2)

Understanding SOTA code model architectures and training.

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | DeepSeek-R1 | DeepSeek-AI "DeepSeek-R1: Incentivizing Reasoning Capability" Nature 2025 | GRPO without SFT, reasoning emerges from pure RL |
| **P1** | DeepSeek-Coder-V2 | Zhu et al. "DeepSeek-Coder-V2: Breaking the Barrier of Closed-Source Models in Code Intelligence" arXiv 2024 | MoE architecture, 338 languages, 128K context |
| **P1** | Qwen3 | Qwen Team "Qwen3 Technical Report" arXiv 2025 | Unified thinking/fast mode, 36T tokens training |
| **P2** | Qwen2.5-Coder | Hui et al. "Qwen2.5-Coder Technical Report" arXiv 2024 | 88.4% HumanEval with 7B model |
| **P2** | Seed-Coder | ByteDance "Seed-Coder: Reasoning-Aware Code Pretraining" arXiv 2025 | Reasoning-integrated pretraining |
| **P3** | Synthetic Continued Pretraining | Guu et al. "Synthetic Continued Pretraining" ICLR 2025 | EntiGraph for synthetic data |

**Read order:** DeepSeek-R1 → DeepSeek-Coder-V2 → Qwen3 → Qwen2.5-Coder

---

## 3.5 Agent Foundations (P1-P2)

Seminal papers that established modern LLM agent paradigms.

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | Toolformer | Schick et al. "Toolformer: Language Models Can Teach Themselves to Use Tools" ICLR 2023 | Foundation for self-taught tool use |
| **P1** | Voyager | Wang et al. "Voyager: An Open-Ended Embodied Agent with LLMs" NeurIPS 2023 | Lifelong learning agent with skill library |
| **P2** | PaLM-E | Driess et al. "PaLM-E: An Embodied Multimodal Language Model" ICML 2023 | Embodied multimodal for robotics |
| **P2** | ToolRL | Qian et al. "ToolRL: Reward is All Tool Learning Needs" NeurIPS 2025 | Reward design for tool use with GRPO |
| **P2** | ToRL | "ToRL: Tool-Integrated Reinforcement Learning" arXiv 2025 | RL for learning tool integration |
| **P3** | WebDancer | Wu et al. "WebDancer: Autonomous Information Seeking Agency" arXiv 2025 | 4-stage web agent training with DAPO |

**Read order:** Toolformer → Voyager → ToolRL → ToRL

---

## 4. Code Agent Systems (P1-P2)

For your planning + tool-use agent work.

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | OpenHands | Wang et al. "OpenHands: An Open Platform for AI Software Developers as Generalist Agents" ICLR 2025 | Leading open-source agent platform, 72% SWE-bench |
| **P1** | SWE-agent | Yang et al. "SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering" arXiv 2024 | Agent-computer interface design |
| **P1** | Agentless | Xia et al. "Agentless: Demystifying LLM-based Software Engineering Agents" arXiv 2024 | Simpler alternative to agents, strong baseline |
| **P2** | AgentCoder | Huang et al. "AgentCoder: Multi-Agent Code Generation with Iterative Testing and Optimisation" arXiv 2024 | 96.3% HumanEval with multi-agent |
| **P2** | μCode | Jain et al. "Multi-Turn Code Generation Through Single-Step Rewards" arXiv 2025 | Multi-turn with theoretical analysis |
| **P2** | Multi-turn SWE Training | Anonymous "Training Long-Context, Multi-Turn Software Engineering Agents" arXiv 2025 | RFT+DAPO: 11%→39% SWE-bench |
| **P3** | MetaGPT | Hong et al. "MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework" ICLR 2024 | SOPs for multi-agent |
| **P3** | MapCoder | Islam et al. "MapCoder: Multi-Agent Code Generation for Competitive Programming" ACL 2024 | Retrieval+Planning+Debug cycle |

**Read order:** OpenHands → SWE-agent → Agentless → AgentCoder → μCode

---

## 5. Self-Debugging & Verification (P2)

For your verification and retry work.

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P2** | Teaching Self-Debug | Chen et al. "Teaching Large Language Models to Self-Debug" ICLR 2024 | Foundation for self-debugging |
| **P2** | Self-Debugging Tests | Li et al. "Revisit Self-Debugging with Self-Generated Tests" ACL 2025 | Analysis of self-generated test pitfalls |
| **P3** | RepairAgent | Bouzenia et al. "RepairAgent: An Autonomous, LLM-Based Agent for Program Repair" ICSE 2025 | 164 correct fixes autonomously |

**Read order:** Teaching Self-Debug → Self-Debugging Tests

---

## 5.5 Multi-Turn Agent Training (P1-P2)

Critical for training agents with extended interactions.

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | MURPHY | "MURPHY: Multi-Turn GRPO for Code Agents" arXiv 2025 | Extends GRPO to multi-turn scenarios |
| **P1** | RAGEN | Wang et al. "RAGEN: Understanding Self-Evolution in LLM Agents" arXiv 2025 | StarPO framework, "Echo Trap" discovery |
| **P2** | Multi-turn SWE Training | "Training Long-Context, Multi-Turn Software Engineering Agents" arXiv 2025 | RFT+DAPO: 11%→39% SWE-bench |
| **P2** | μCode | Jain et al. "Multi-Turn Code Generation Through Single-Step Rewards" arXiv 2025 | Theoretical analysis of multi-turn training |

**Read order:** μCode → MURPHY → RAGEN

---

## 6. Benchmarks & Evaluation (P1-P2)

Essential for your HumanEval, MBPP, and multilingual evaluation work.

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P1** | TAU-bench | Yao et al. "τ-bench: A Benchmark for Tool-Agent-User Interaction" arXiv 2024 | Tool-use benchmark, tests policy compliance |
| **P1** | McEval | Chai et al. "McEval: Massively Multilingual Code Evaluation" ICLR 2025 | 40 languages - for your multilingual work |
| **P1** | InfiAgent-DABench | Hu et al. "InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks" ICML 2024 | Your contributed benchmark! |
| **P2** | Code Benchmark Analysis | Zhang et al. "Where Do LLMs Still Struggle? An In-Depth Analysis" arXiv 2025 | Failure pattern analysis |
| **P3** | TAU²-bench | Barres et al. "τ²-bench: Dual-Control Environment" arXiv 2025 | Extended TAU-bench |

**Read order:** TAU-bench → McEval → InfiAgent-DABench → Code Benchmark Analysis

---

## 7. Memory & Context (P2-P3)

For session/context management in agents.

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P2** | Mem0 | Choudhury et al. "Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory" arXiv 2025 | 90% token cost savings, production-ready |
| **P2** | Search-R1 | Jin et al. "Search-R1: Training Reasoning LLMs to Search" arXiv 2025 | Search-augmented reasoning with RL |
| **P3** | A-MEM | Li et al. "A-MEM: Agentic Memory for LLM Agents" arXiv 2025 | Zettelkasten-style memory |
| **P3** | Context Engineering Survey | Liu et al. "Context Engineering Survey" arXiv 2025 | Comprehensive context management |

**Read order:** Mem0 → Search-R1

---

## 8. Surveys (P2-P3)

For comprehensive understanding and literature review.

| Priority | Paper | Citation | Why Important |
|----------|-------|----------|---------------|
| **P2** | RL for Code Survey | Liu et al. "Enhancing Code LLMs with Reinforcement Learning in Code Generation: A Survey" arXiv 2024 | Comprehensive RL for code survey |
| **P2** | Multi-Agent Code Survey | Wang et al. "A Survey on Code Generation with LLM-based Agents" arXiv 2025 | Multi-agent code generation |
| **P2** | LLM Agent Planning Survey | Huang et al. "Understanding the planning of LLM agents: A survey" arXiv 2024 | Planning taxonomy |
| **P3** | LLM SE Agents Survey | Jin et al. "From LLMs to LLM-based Agents for Software Engineering: A Survey" arXiv 2024 | SE-focused agent survey |
| **P3** | RL Techniques Survey | Anonymous "A Technical Survey of Reinforcement Learning Techniques for LLMs" arXiv 2025 | RL methods overview |

---

## 9. Lower Priority / Reference Only (P3-P4)

| Priority | Paper | Notes |
|----------|-------|-------|
| **P3** | GEM (ICLR 2025) | Diversity in SFT - useful if doing SFT research |
| **P3** | SFT Small LLMs | Small model fine-tuning recipes |
| **P3** | LintSeq | Synthetic edit sequences - niche |
| **P3** | Structured CoT for Code | CoT variant for code |
| **P4** | Test-Time Compute papers | Reference for inference scaling |
| **P4** | OpenHands SDK | Implementation details |
| **P4** | CodeSIM | Similar to AgentCoder |

---

## Recommended Reading Order

### Week 1: Foundations
1. DPO (understand preference learning)
2. ReAct (reasoning+acting)
3. CodeAct (code as action)
4. WizardCoder (Evol-Instruct)

### Week 2: Post-Training Deep Dive
5. RLEF (execution feedback RL)
6. ThinkPRM (process rewards)
7. OpenCodeInstruct (synthetic data at scale)

### Week 3: Agent Systems
8. OpenHands (leading agent platform)
9. SWE-agent (agent-computer interfaces)
10. Agentless (simpler baseline)
11. AgentCoder (multi-agent)

### Week 4: Evaluation & Verification
12. TAU-bench (tool-use eval)
13. McEval (multilingual)
14. Teaching Self-Debug (verification)
15. μCode (multi-turn training)

### Week 5: Surveys & Memory
16. RL for Code Survey
17. LLM Agent Planning Survey
18. Mem0 (memory systems)

---

## Quick Reference: Top 20 Must-Read Papers

| Rank | Paper | Area | File |
|------|-------|------|------|
| 1 | DeepSeek-R1 | RL/Reasoning | [deepseek-r1.pdf](papers/deepseek-r1.pdf) |
| 2 | DPO | Post-training | [dpo-original.pdf](papers/dpo-original.pdf) |
| 3 | ReAct | Reasoning | [react.pdf](papers/react.pdf) |
| 4 | CodeAct | Agents | [codeact.pdf](papers/codeact.pdf) |
| 5 | RLEF | Post-training | [rlef-execution-feedback.pdf](papers/rlef-execution-feedback.pdf) |
| 6 | WizardCoder | Synthetic Data | [wizardcoder-evol-instruct.pdf](papers/wizardcoder-evol-instruct.pdf) |
| 7 | OpenHands | Agents | [openhands.pdf](papers/openhands.pdf) |
| 8 | DeepSeek-Coder-V2 | Models | [deepseek-coder-v2.pdf](papers/deepseek-coder-v2.pdf) |
| 9 | Toolformer | Tool Use | [toolformer.pdf](papers/toolformer.pdf) |
| 10 | SWE-agent | Agents | [swe-agent.pdf](papers/swe-agent.pdf) |
| 11 | Agentless | Agents | [agentless.pdf](papers/agentless.pdf) |
| 12 | TAU-bench | Evaluation | [tau-bench.pdf](papers/tau-bench.pdf) |
| 13 | MURPHY | Multi-Turn RL | [murphy-multi-turn-grpo.pdf](papers/murphy-multi-turn-grpo.pdf) |
| 14 | RAGEN | Agent RL | [ragen-multi-turn-rl.pdf](papers/ragen-multi-turn-rl.pdf) |
| 15 | Qwen3 | Models | [qwen3-technical-report.pdf](papers/qwen3-technical-report.pdf) |
| 16 | ToolRL | Tool Learning | [toolrl.pdf](papers/toolrl.pdf) |
| 17 | Voyager | Embodied Agents | [voyager.pdf](papers/voyager.pdf) |
| 18 | McEval | Evaluation | [mceval-multilingual.pdf](papers/mceval-multilingual.pdf) |
| 19 | Reflexion | Reasoning | [reflexion.pdf](papers/reflexion.pdf) |
| 20 | μCode | Multi-Turn | [mucode-multi-turn.pdf](papers/mucode-multi-turn.pdf) |

---

## Papers You Can Skip/Skim

These are lower priority given your experience level:

| Paper | Reason |
|-------|--------|
| Tree of Thoughts | You likely know this; skim if needed |
| MetaGPT | Interesting but not core to your work |
| CodeSIM | Redundant with AgentCoder |
| A-MEM | Memory is secondary to your focus |
| LintSeq | Very niche synthetic data approach |
| TAU²-bench | Extension of TAU-bench, read TAU-bench first |
| Test-Time Compute (both) | Reference only unless doing inference scaling |
| GEM, SFT Small LLMs | SFT details you likely know |

---

## Citation Format for Your Resume/Papers

```bibtex
@inproceedings{gehring2025rlef,
  title={RLEF: Grounding Code LLMs in Execution Feedback with Reinforcement Learning},
  author={Gehring, Jonas and Zheng, Kunhao and Copet, Jade and others},
  booktitle={ICML},
  year={2025}
}

@inproceedings{wang2024codeact,
  title={Executable Code Actions Elicit Better LLM Agents},
  author={Wang, Xingyao and Chen, Yangyi and Yuan, Lifan and others},
  booktitle={ICML},
  year={2024}
}

@inproceedings{rafailov2023dpo,
  title={Direct Preference Optimization: Your Language Model is Secretly a Reward Model},
  author={Rafailov, Rafael and Sharma, Archit and Mitchell, Eric and others},
  booktitle={NeurIPS},
  year={2023}
}

@article{deepseek2025r1,
  title={DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning},
  author={DeepSeek-AI},
  journal={Nature},
  year={2025}
}

@article{wang2023voyager,
  title={Voyager: An Open-Ended Embodied Agent with Large Language Models},
  author={Wang, Guanzhi and Xie, Yuqi and Jiang, Yunfan and others},
  journal={arXiv:2305.16291},
  year={2023}
}

@inproceedings{schick2023toolformer,
  title={Toolformer: Language Models Can Teach Themselves to Use Tools},
  author={Schick, Timo and Dwivedi-Yu, Jane and Dessì, Roberto and others},
  booktitle={ICLR},
  year={2023}
}

@inproceedings{qian2025toolrl,
  title={ToolRL: Reward is All Tool Learning Needs},
  author={Qian, Cheng and others},
  booktitle={NeurIPS},
  year={2025}
}

@article{wang2025ragen,
  title={RAGEN: Understanding Self-Evolution in LLM Agents via Multi-Turn Reinforcement Learning},
  author={Wang, Zihan and Wang, Kangrui and Wang, Qineng and others},
  journal={arXiv:2504.20073},
  year={2025}
}
```
