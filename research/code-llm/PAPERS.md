# Complete Paper Citations for Code LLM Research

> All papers with year, venue, arXiv ID, and BibTeX citations
> Organized by priority (P1 = Must Read, P2 = Highly Recommended, P3 = Good Reference)

---

## Tier 1: Foundation Papers (P1 - Must Read)

### 1. DPO - Direct Preference Optimization
| Field | Value |
|-------|-------|
| **Title** | Direct Preference Optimization: Your Language Model is Secretly a Reward Model |
| **Authors** | Rafael Rafailov, Archit Sharma, Eric Mitchell, Christopher D Manning, Stefano Ermon, Chelsea Finn |
| **Year** | 2023 |
| **Venue** | NeurIPS 2023 |
| **arXiv** | [2305.18290](https://arxiv.org/abs/2305.18290) |
| **Citations** | 4000+ |
| **Why P1** | Foundation for preference alignment, eliminates reward model |

```bibtex
@inproceedings{rafailov2023direct,
  title={Direct Preference Optimization: Your Language Model is Secretly a Reward Model},
  author={Rafailov, Rafael and Sharma, Archit and Mitchell, Eric and Manning, Christopher D and Ermon, Stefano and Finn, Chelsea},
  booktitle={NeurIPS},
  year={2023}
}
```

---

### 2. ReAct - Reasoning and Acting
| Field | Value |
|-------|-------|
| **Title** | ReAct: Synergizing Reasoning and Acting in Language Models |
| **Authors** | Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, Yuan Cao |
| **Year** | 2023 |
| **Venue** | ICLR 2023 |
| **arXiv** | [2210.03629](https://arxiv.org/abs/2210.03629) |
| **Citations** | 3500+ |
| **Why P1** | Foundation for agent reasoning+acting paradigm |

```bibtex
@inproceedings{yao2023react,
  title={{ReAct}: Synergizing Reasoning and Acting in Language Models},
  author={Yao, Shunyu and Zhao, Jeffrey and Yu, Dian and Du, Nan and Shafran, Izhak and Narasimhan, Karthik and Cao, Yuan},
  booktitle={ICLR},
  year={2023}
}
```

---

### 3. CodeAct - Code as Actions
| Field | Value |
|-------|-------|
| **Title** | Executable Code Actions Elicit Better LLM Agents |
| **Authors** | Xingyao Wang, Yangyi Chen, Lifan Yuan, Yizhe Zhang, Yunzhu Li, Hao Peng, Heng Ji |
| **Year** | 2024 |
| **Venue** | ICML 2024 |
| **arXiv** | [2402.01030](https://arxiv.org/abs/2402.01030) |
| **Why P1** | Code as unified action space, used by OpenHands |

```bibtex
@inproceedings{wang2024executable,
  title={Executable Code Actions Elicit Better LLM Agents},
  author={Wang, Xingyao and Chen, Yangyi and Yuan, Lifan and Zhang, Yizhe and Li, Yunzhu and Peng, Hao and Ji, Heng},
  booktitle={ICML},
  year={2024}
}
```

---

### 4. DeepSeek-R1 - GRPO & Reasoning
| Field | Value |
|-------|-------|
| **Title** | DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning |
| **Authors** | DeepSeek-AI |
| **Year** | 2025 |
| **Venue** | Nature 2025 |
| **arXiv** | [2501.12948](https://arxiv.org/abs/2501.12948) |
| **Why P1** | GRPO without SFT, reasoning emerges from pure RL |

```bibtex
@article{deepseek2025r1,
  title={DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning},
  author={DeepSeek-AI},
  journal={Nature},
  year={2025}
}
```

---

### 5. Reflexion - Self-Reflection
| Field | Value |
|-------|-------|
| **Title** | Reflexion: Language Agents with Verbal Reinforcement Learning |
| **Authors** | Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik Narasimhan, Shunyu Yao |
| **Year** | 2023 |
| **Venue** | NeurIPS 2023 |
| **arXiv** | [2303.11366](https://arxiv.org/abs/2303.11366) |
| **Why P1** | Self-reflection paradigm, verbal RL |

```bibtex
@inproceedings{shinn2023reflexion,
  title={Reflexion: Language Agents with Verbal Reinforcement Learning},
  author={Shinn, Noah and Cassano, Federico and Berman, Edward and Gopinath, Ashwin and Narasimhan, Karthik and Yao, Shunyu},
  booktitle={NeurIPS},
  year={2023}
}
```

---

### 6. Tree of Thoughts
| Field | Value |
|-------|-------|
| **Title** | Tree of Thoughts: Deliberate Problem Solving with Large Language Models |
| **Authors** | Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Thomas L. Griffiths, Yuan Cao, Karthik Narasimhan |
| **Year** | 2023 |
| **Venue** | NeurIPS 2023 (Oral) |
| **arXiv** | [2305.10601](https://arxiv.org/abs/2305.10601) |
| **Citations** | 3000+ |
| **Why P1** | Tree-structured reasoning, enables backtracking |

```bibtex
@inproceedings{yao2023tree,
  title={Tree of Thoughts: Deliberate Problem Solving with Large Language Models},
  author={Yao, Shunyu and Yu, Dian and Zhao, Jeffrey and Shafran, Izhak and Griffiths, Thomas L and Cao, Yuan and Narasimhan, Karthik},
  booktitle={NeurIPS},
  year={2023}
}
```

---

## Tier 2: Code Models (P1)

### 7. DeepSeek-Coder-V2
| Field | Value |
|-------|-------|
| **Title** | DeepSeek-Coder-V2: Breaking the Barrier of Closed-Source Models in Code Intelligence |
| **Authors** | Qihao Zhu, Daya Guo, Zhihong Shao, et al. (39+ authors) |
| **Year** | 2024 |
| **Venue** | arXiv |
| **arXiv** | [2406.11931](https://arxiv.org/abs/2406.11931) |
| **Why P1** | MoE architecture, 338 languages, 128K context |

```bibtex
@article{zhu2024deepseek,
  title={DeepSeek-Coder-V2: Breaking the Barrier of Closed-Source Models in Code Intelligence},
  author={Zhu, Qihao and Guo, Daya and Shao, Zhihong and others},
  journal={arXiv preprint arXiv:2406.11931},
  year={2024}
}
```

---

### 8. Qwen2.5-Coder
| Field | Value |
|-------|-------|
| **Title** | Qwen2.5-Coder Technical Report |
| **Authors** | Binyuan Hui, Jian Yang, et al. (24 authors) |
| **Year** | 2024 |
| **Venue** | arXiv |
| **arXiv** | [2409.12186](https://arxiv.org/abs/2409.12186) |
| **Why P1** | 88.4% HumanEval with 7B model |

```bibtex
@article{hui2024qwen25coder,
  title={Qwen2.5-Coder Technical Report},
  author={Hui, Binyuan and Yang, Jian and others},
  journal={arXiv preprint arXiv:2409.12186},
  year={2024}
}
```

---

### 9. StarCoder2
| Field | Value |
|-------|-------|
| **Title** | StarCoder 2 and The Stack v2: The Next Generation |
| **Authors** | Anton Lozhkov, Raymond Li, Loubna Ben Allal, et al. (66 authors) |
| **Year** | 2024 |
| **Venue** | arXiv |
| **arXiv** | [2402.19173](https://arxiv.org/abs/2402.19173) |
| **Citations** | 521 |
| **Why P2** | 3B/7B/15B on 3.3-4.3T tokens, 619 languages |

```bibtex
@article{lozhkov2024starcoder2,
  title={StarCoder 2 and The Stack v2: The Next Generation},
  author={Lozhkov, Anton and Li, Raymond and Allal, Loubna Ben and others},
  journal={arXiv preprint arXiv:2402.19173},
  year={2024}
}
```

---

## Tier 3: Post-Training & SFT (P1-P2)

### 10. WizardCoder (Evol-Instruct)
| Field | Value |
|-------|-------|
| **Title** | WizardCoder: Empowering Code Large Language Models with Evol-Instruct |
| **Authors** | Ziyang Luo, Can Xu, Pu Zhao, et al. |
| **Year** | 2024 |
| **Venue** | ICLR 2024 |
| **arXiv** | [2306.08568](https://arxiv.org/abs/2306.08568) |
| **Why P1** | Defines Code Evol-Instruct paradigm |

```bibtex
@inproceedings{luo2024wizardcoder,
  title={WizardCoder: Empowering Code Large Language Models with Evol-Instruct},
  author={Luo, Ziyang and Xu, Can and Zhao, Pu and others},
  booktitle={ICLR},
  year={2024}
}
```

---

### 11. Magicoder (OSS-Instruct)
| Field | Value |
|-------|-------|
| **Title** | Magicoder: Empowering Code Generation with OSS-Instruct |
| **Authors** | Yuxiang Wei, Zhe Wang, Jiawei Liu, Yifeng Ding, Lingming Zhang |
| **Year** | 2024 |
| **Venue** | ICML 2024 |
| **arXiv** | [2312.02120](https://arxiv.org/abs/2312.02120) |
| **Why P1** | OSS-Instruct from open-source code |

```bibtex
@inproceedings{wei2024magicoder,
  title={Magicoder: Empowering Code Generation with {OSS}-Instruct},
  author={Wei, Yuxiang and Wang, Zhe and Liu, Jiawei and Ding, Yifeng and Zhang, Lingming},
  booktitle={ICML},
  year={2024}
}
```

---

### 12. RLEF - Execution Feedback
| Field | Value |
|-------|-------|
| **Title** | RLEF: Grounding Code LLMs in Execution Feedback with Reinforcement Learning |
| **Authors** | Jonas Gehring, Kunhao Zheng, Jade Copet, et al. |
| **Year** | 2025 |
| **Venue** | ICML 2025 |
| **arXiv** | [2410.02089](https://arxiv.org/abs/2410.02089) |
| **Why P1** | SOTA execution feedback RL, 10x sample reduction |

```bibtex
@inproceedings{gehring2025rlef,
  title={RLEF: Grounding Code LLMs in Execution Feedback with Reinforcement Learning},
  author={Gehring, Jonas and Zheng, Kunhao and Copet, Jade and others},
  booktitle={ICML},
  year={2025}
}
```

---

### 13. OpenCodeInstruct
| Field | Value |
|-------|-------|
| **Title** | OpenCodeInstruct: A Large-scale Instruction Tuning Dataset for Code LLMs |
| **Authors** | Tao et al. |
| **Year** | 2025 |
| **Venue** | arXiv |
| **arXiv** | [2504.04030](https://arxiv.org/abs/2504.04030) |
| **Why P2** | Largest code SFT dataset (5M samples) |

```bibtex
@article{tao2025opencodeinstruct,
  title={OpenCodeInstruct: A Large-scale Instruction Tuning Dataset for Code LLMs},
  author={Tao and others},
  journal={arXiv preprint arXiv:2504.04030},
  year={2025}
}
```

---

## Tier 4: Agent Systems (P1-P2)

### 14. OpenHands
| Field | Value |
|-------|-------|
| **Title** | OpenHands: An Open Platform for AI Software Developers as Generalist Agents |
| **Authors** | Xingyao Wang, Boxuan Li, Yufan Song, et al. (25+ authors) |
| **Year** | 2025 |
| **Venue** | ICLR 2025 |
| **arXiv** | [2407.16741](https://arxiv.org/abs/2407.16741) |
| **Why P1** | 72% SWE-bench, leading open-source agent |

```bibtex
@inproceedings{wang2025openhands,
  title={OpenHands: An Open Platform for AI Software Developers as Generalist Agents},
  author={Wang, Xingyao and Li, Boxuan and Song, Yufan and others},
  booktitle={ICLR},
  year={2025}
}
```

---

### 15. SWE-agent
| Field | Value |
|-------|-------|
| **Title** | SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering |
| **Authors** | John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, Ofir Press |
| **Year** | 2024 |
| **Venue** | NeurIPS 2024 |
| **arXiv** | [2405.15793](https://arxiv.org/abs/2405.15793) |
| **Citations** | 623 |
| **Why P1** | Agent-computer interface design |

```bibtex
@inproceedings{yang2024sweagent,
  title={{SWE}-agent: Agent-Computer Interfaces Enable Automated Software Engineering},
  author={Yang, John and Jimenez, Carlos E and Wettig, Alexander and Lieret, Kilian and Yao, Shunyu and Narasimhan, Karthik and Press, Ofir},
  booktitle={NeurIPS},
  year={2024}
}
```

---

### 16. Agentless
| Field | Value |
|-------|-------|
| **Title** | Agentless: Demystifying LLM-based Software Engineering Agents |
| **Authors** | Chunqiu Steven Xia, Yinlin Deng, Soren Dunn, Lingming Zhang |
| **Year** | 2024 |
| **Venue** | arXiv |
| **arXiv** | [2407.01489](https://arxiv.org/abs/2407.01489) |
| **Why P1** | Strong simpler baseline, adopted by OpenAI |

```bibtex
@article{xia2024agentless,
  title={Agentless: Demystifying LLM-based Software Engineering Agents},
  author={Xia, Chunqiu Steven and Deng, Yinlin and Dunn, Soren and Zhang, Lingming},
  journal={arXiv preprint arXiv:2407.01489},
  year={2024}
}
```

---

## Tier 5: Benchmarks (P1-P2)

### 17. SWE-bench
| Field | Value |
|-------|-------|
| **Title** | SWE-bench: Can Language Models Resolve Real-World GitHub Issues? |
| **Authors** | Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, Karthik Narasimhan |
| **Year** | 2024 |
| **Venue** | ICLR 2024 (Oral) |
| **arXiv** | [2310.06770](https://arxiv.org/abs/2310.06770) |
| **Why P1** | Gold standard for agent evaluation |

```bibtex
@inproceedings{jimenez2024swebench,
  title={{SWE}-bench: Can Language Models Resolve Real-world Github Issues?},
  author={Jimenez, Carlos E and Yang, John and Wettig, Alexander and Yao, Shunyu and Pei, Kexin and Press, Ofir and Narasimhan, Karthik},
  booktitle={ICLR},
  year={2024}
}
```

---

### 18. TAU-bench
| Field | Value |
|-------|-------|
| **Title** | τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains |
| **Authors** | Shunyu Yao, Noah Shinn, Pedram Razavi, Karthik Narasimhan |
| **Year** | 2024 |
| **Venue** | arXiv |
| **arXiv** | [2406.12045](https://arxiv.org/abs/2406.12045) |
| **Why P1** | Tool-use benchmark, tests policy compliance |

```bibtex
@article{yao2024tau,
  title={$\tau$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains},
  author={Yao, Shunyu and Shinn, Noah and Razavi, Pedram and Narasimhan, Karthik},
  journal={arXiv preprint arXiv:2406.12045},
  year={2024}
}
```

---

## Tier 6: Tool Learning (P1-P2)

### 19. Toolformer
| Field | Value |
|-------|-------|
| **Title** | Toolformer: Language Models Can Teach Themselves to Use Tools |
| **Authors** | Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, et al. |
| **Year** | 2023 |
| **Venue** | ICLR 2023 |
| **arXiv** | [2302.04761](https://arxiv.org/abs/2302.04761) |
| **Why P1** | Foundation for self-taught tool use |

```bibtex
@inproceedings{schick2023toolformer,
  title={Toolformer: Language Models Can Teach Themselves to Use Tools},
  author={Schick, Timo and Dwivedi-Yu, Jane and Dessì, Roberto and others},
  booktitle={ICLR},
  year={2023}
}
```

---

### 20. ToolRL
| Field | Value |
|-------|-------|
| **Title** | ToolRL: Reward is All Tool Learning Needs |
| **Authors** | Cheng Qian et al. |
| **Year** | 2025 |
| **Venue** | NeurIPS 2025 |
| **arXiv** | [2504.13958](https://arxiv.org/abs/2504.13958) |
| **Why P1** | Reward design for tool learning, 17% improvement |

```bibtex
@inproceedings{qian2025toolrl,
  title={ToolRL: Reward is All Tool Learning Needs},
  author={Qian, Cheng and others},
  booktitle={NeurIPS},
  year={2025}
}
```

---

### 21. Voyager
| Field | Value |
|-------|-------|
| **Title** | Voyager: An Open-Ended Embodied Agent with Large Language Models |
| **Authors** | Guanzhi Wang, Yuqi Xie, Yunfan Jiang, et al. |
| **Year** | 2023 |
| **Venue** | NeurIPS 2023 |
| **arXiv** | [2305.16291](https://arxiv.org/abs/2305.16291) |
| **Why P2** | Lifelong learning agent with skill library |

```bibtex
@article{wang2023voyager,
  title={Voyager: An Open-Ended Embodied Agent with Large Language Models},
  author={Wang, Guanzhi and Xie, Yuqi and Jiang, Yunfan and others},
  journal={arXiv preprint arXiv:2305.16291},
  year={2023}
}
```

---

## Tier 7: Multi-Turn Training (P1-P2)

### 22. MURPHY
| Field | Value |
|-------|-------|
| **Title** | MURPHY: Multi-Turn GRPO for Code Agents |
| **Year** | 2025 |
| **arXiv** | [2511.07833](https://arxiv.org/abs/2511.07833) |
| **Why P1** | Extends GRPO to multi-turn scenarios |

---

### 23. RAGEN
| Field | Value |
|-------|-------|
| **Title** | RAGEN: Understanding Self-Evolution in LLM Agents via Multi-Turn Reinforcement Learning |
| **Authors** | Zihan Wang, Kangrui Wang, Qineng Wang, et al. |
| **Year** | 2025 |
| **Venue** | arXiv |
| **arXiv** | [2504.20073](https://arxiv.org/abs/2504.20073) |
| **Why P1** | StarPO framework, "Echo Trap" discovery |

```bibtex
@article{wang2025ragen,
  title={RAGEN: Understanding Self-Evolution in LLM Agents via Multi-Turn Reinforcement Learning},
  author={Wang, Zihan and Wang, Kangrui and Wang, Qineng and others},
  journal={arXiv preprint arXiv:2504.20073},
  year={2025}
}
```

---

### 24. μCode
| Field | Value |
|-------|-------|
| **Title** | Multi-Turn Code Generation Through Single-Step Rewards |
| **Authors** | Jain et al. |
| **Year** | 2025 |
| **arXiv** | arXiv 2025 |
| **Why P2** | Theoretical analysis of multi-turn training |

---

### 25. Teaching Self-Debug
| Field | Value |
|-------|-------|
| **Title** | Teaching Large Language Models to Self-Debug |
| **Authors** | Chen et al. |
| **Year** | 2024 |
| **Venue** | ICLR 2024 |
| **Why P2** | Foundation for self-debugging |

---

## Quick Reference: Top 25 by Year

### 2023 (Foundations)
| Paper | Venue | arXiv |
|-------|-------|-------|
| DPO | NeurIPS 2023 | 2305.18290 |
| ReAct | ICLR 2023 | 2210.03629 |
| Reflexion | NeurIPS 2023 | 2303.11366 |
| Tree of Thoughts | NeurIPS 2023 | 2305.10601 |
| Toolformer | ICLR 2023 | 2302.04761 |
| Voyager | NeurIPS 2023 | 2305.16291 |

### 2024 (Code LLMs & Agents)
| Paper | Venue | arXiv |
|-------|-------|-------|
| WizardCoder | ICLR 2024 | 2306.08568 |
| Magicoder | ICML 2024 | 2312.02120 |
| CodeAct | ICML 2024 | 2402.01030 |
| SWE-bench | ICLR 2024 | 2310.06770 |
| SWE-agent | NeurIPS 2024 | 2405.15793 |
| DeepSeek-Coder-V2 | arXiv | 2406.11931 |
| Qwen2.5-Coder | arXiv | 2409.12186 |
| StarCoder2 | arXiv | 2402.19173 |
| Agentless | arXiv | 2407.01489 |
| TAU-bench | arXiv | 2406.12045 |

### 2025 (Advanced RL & Multi-Turn)
| Paper | Venue | arXiv |
|-------|-------|-------|
| DeepSeek-R1 | Nature 2025 | 2501.12948 |
| RLEF | ICML 2025 | 2410.02089 |
| OpenHands | ICLR 2025 | 2407.16741 |
| ToolRL | NeurIPS 2025 | 2504.13958 |
| MURPHY | arXiv | 2511.07833 |
| RAGEN | arXiv | 2504.20073 |
| OpenCodeInstruct | arXiv | 2504.04030 |

---

## Reading Order by Focus Area

### Post-Training Pipeline
```
1. DPO (NeurIPS 2023) - Preference learning foundation
2. WizardCoder (ICLR 2024) - Evol-Instruct
3. Magicoder (ICML 2024) - OSS-Instruct
4. DeepSeek-R1 (2025) - GRPO
5. RLEF (ICML 2025) - Execution feedback
```

### Agent Development
```
1. ReAct (ICLR 2023) - Reasoning + Acting
2. Toolformer (ICLR 2023) - Tool use
3. CodeAct (ICML 2024) - Code as action
4. OpenHands (ICLR 2025) - Full platform
5. ToolRL (NeurIPS 2025) - Tool reward design
```

### Multi-Turn & Self-Debugging
```
1. Reflexion (NeurIPS 2023) - Verbal RL
2. Teaching Self-Debug (ICLR 2024)
3. μCode (2025) - Theory
4. MURPHY (2025) - Multi-turn GRPO
5. RAGEN (2025) - StarPO framework
```

### Evaluation
```
1. SWE-bench (ICLR 2024) - GitHub issues
2. TAU-bench (2024) - Tool-agent-user
3. HumanEval Pro (ACL 2025) - Self-invoking
4. McEval (ICLR 2025) - 40 languages
```
