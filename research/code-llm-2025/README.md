# Deep Research: Latest Important Work on Code LLMs (2024-2025)

> Research compiled: January 2025 | Updated with 60+ papers

## Table of Contents
- [0. Code LLM Timeline (2021-2025)](#0-code-llm-timeline-2021-2025)
- [1. Pretraining](#1-pretraining)
- [2. Supervised Fine-Tuning (SFT)](#2-supervised-fine-tuning-sft)
- [3. RLHF & Reinforcement Learning](#3-rlhf--reinforcement-learning)
- [4. Evaluation & Benchmarks](#4-evaluation--benchmarks)
- [5. Agentic Coding](#5-agentic-coding)
- [6. Reasoning Paradigms](#6-reasoning-paradigms)
- [7. Agent Foundations](#7-agent-foundations)
- [8. Memory & Context Management](#8-memory--context-management)
- [9. Multi-Agent Systems](#9-multi-agent-systems)
- [10. Context Engineering](#10-context-engineering)
- [11. MCP & Code Execution](#11-mcp--code-execution)
- [12. Advanced Post-Training for Code LLMs](#12-advanced-post-training-for-code-llms)
- [13. Multi-Turn Agent Training](#13-multi-turn-agent-training)
- [14. Multilingual Code Benchmarks](#14-multilingual-code-benchmarks)
- [15. InfiAgent & Data Analysis Agents](#15-infiagent--data-analysis-agents)
- [16. Learning Resources](#16-learning-resources)
- [Summary](#summary-key-takeaways)

---

## 0. Code LLM Timeline (2021-2025)

### Evolution of Code LLMs

```
2021: HumanEval (OpenAI) - First code benchmark
      Codex - GPT-3 for code, GitHub Copilot

2022: CodeGen (Salesforce) - Multi-turn program synthesis
      AlphaCode (DeepMind) - Competitive programming
      StarCoder begins development

2023: StarCoder, WizardCoder (Evol-Instruct)
      CodeLlama - Meta's code foundation model
      DeepSeek-Coder V1 - 2T tokens, 1B-33B params
      Voyager (NVIDIA) - First LLM-powered Minecraft agent
      Toolformer (Meta) - Self-taught tool use
      ReAct, Tree of Thoughts, Reflexion papers

2024: DeepSeek-Coder V2 - MoE, 338 languages, 128K context
      DeepSeek V3 - 685B params, $5.5M training cost
      Qwen2.5-Coder - 88.4% HumanEval (7B model)
      CodeAct (ICML) - Code as unified action space
      OpenHands (ICLR 2025) - Open-source agent platform
      SWE-agent - Agent-computer interfaces
      TAU-bench, BFCL v3 benchmarks

2025: DeepSeek R1 - GRPO without SFT, reasoning emerges
      Qwen3 - Unified thinking modes, 36T tokens
      Qwen3-Coder - 480B MoE, 69.6% SWE-bench
      Claude Code, OpenAI Codex agents
      RLEF - Execution feedback RL
      MURPHY - Multi-turn GRPO
      MCP ecosystem explosion (8M+ downloads)
```

### Key Paradigm Shifts

| Era | Focus | Key Technique |
|-----|-------|---------------|
| 2021-2022 | "Can it code?" | Pretraining on code |
| 2023 | "Can it reason?" | Chain-of-thought, ReAct |
| 2024 | "Can it agent?" | Tool use, multi-turn |
| 2025 | "Can it work?" | RLVR, execution feedback, SWE-bench |

---

## 1. Pretraining

### Major Code LLM Releases

**DeepSeek Coder Series:**
- **DeepSeek Coder V1**: Trained from scratch on 2T tokens (87% code, 13% natural language), sizes from 1B-33B
- **DeepSeek Coder V2** (2024): MoE architecture achieving GPT-4 Turbo-level performance. Pre-trained from DeepSeek-V2 checkpoint with additional 6T tokens. Supports 338 programming languages (up from 86), 128K context. 16B/236B params with only 2.4B/21B active params respectively
- **DeepSeek V3** (late 2024): 685B parameters, trained for only $5.5M - demonstrated exceptional cost efficiency

**Qwen Coder Series:**
- **Qwen2.5-Coder** (2024): 88.4% on HumanEval (7B model), surpassing GPT-4's 87.1%
- **Qwen3** (May 2025): 0.6B-235B params, unified thinking/non-thinking modes, thinking budget mechanism
- **Qwen3-Coder** (2025): 480B MoE (35B active), 69.6% on SWE-Bench Verified, SOTA on agentic coding/browser-use/tool-use, FIM supported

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

**Qwen3 Three-Stage Training:**
1. Stage 1: ~30T tokens for general knowledge foundation
2. Stage 2: Knowledge-intensive data for STEM/coding reasoning
3. Stage 3: Long-context data to extend from 4K to 32K tokens

### Key Papers
- [DeepSeek-Coder-V2: Breaking the Barrier of Closed-Source Models](papers/deepseek-coder-v2.pdf)
- [Qwen2.5-Coder Technical Report](papers/qwen2.5-coder.pdf)
- [Qwen3 Technical Report](papers/qwen3-technical-report.pdf)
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

### DeepSeek-R1: GRPO Without SFT

**Key Insight:** Reasoning capabilities can emerge purely from RL without SFT

**Training Pipeline:**
```
Base Model → Cold-Start SFT (minimal) → GRPO → Distillation
```

**GRPO (Group Relative Policy Optimization):**
- Uses group of outputs to estimate baseline (no critic network needed)
- Compares rewards within a group of sampled responses
- More stable than PPO for language models
- Enables longer RL training runs

**DeepSeek-R1 Key Findings:**
1. Long CoT reasoning emerges naturally through RL
2. Self-verification, reflection, and correction emerge without explicit training
3. "Aha moment": Model discovers reasoning patterns autonomously
4. Distillation can transfer reasoning to smaller models (1.5B-70B)

**Paper:** [DeepSeek-R1: Incentivizing Reasoning Capability](papers/deepseek-r1.pdf)

### Key RL Methods for Code LLMs

| Method | Description |
|--------|-------------|
| **PPO** | Classic policy optimization, foundational for RLHF |
| **DPO** | Direct Preference Optimization - bypasses explicit reward modeling, simpler loss function |
| **GRPO** | Group Relative Policy Optimization (DeepSeek) - uses intra-group feedback differences |
| **TTRL** | Test-Time RL - trains on unlabeled data using model priors |
| **DAPO** | Decoupled Clip and Dynamic Sampling - used in WebDancer |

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
| **Aider-Polyglot** | 225 Exercism problems in 6 languages | Multi-language, challenging; o1 tops leaderboard |

### Tool Use & Agent Benchmarks

| Benchmark | Focus | Key Stats |
|-----------|-------|-----------|
| **TAU-bench** | Tool-Agent-User interaction | Tests policy compliance + user interaction; GPT-4o <50% success |
| **TAU²-bench** | Dual-control (user can also use tools) | Extended version with more complex scenarios |
| **BFCL v3/v4** | Multi-turn function calling | Tests state verification after tool execution |

**TAU-bench Details:**
- Realistic databases and tool APIs
- Domain-specific policy documents
- LLM-based user simulator
- New metric: pass^k for reliability over multiple trials
- Finding: Even SOTA agents are inconsistent (pass^8 <25% in retail)

**BFCL v3 Features:**
- Multi-turn: Models interact back-and-forth with users
- Multi-step: Break responses into smaller parts
- State verification: Check actual API system state after execution

### Key Findings

**Failure Patterns** (across 114 consistently failed tasks):
1. Wrong problem mapping
2. Flawed/incomplete algorithm design
3. Edge case mishandling
4. Formatting mistakes

### Key Papers
- [Where Do LLMs Still Struggle? An In-Depth Analysis of Code Generation Benchmarks](papers/code-benchmark-analysis.pdf)
- [τ-bench: A Benchmark for Tool-Agent-User Interaction](papers/tau-bench.pdf)
- [τ²-bench: Dual-Control Environment](papers/tau2-bench.pdf)
- [Agentless: Demystifying LLM-based Software Engineering Agents](papers/agentless.pdf)
- [SWE-agent: Agent-Computer Interfaces](papers/swe-agent.pdf)

### External Leaderboards
- [SWE-Bench Verified Leaderboard](https://llm-stats.com/benchmarks/swe-bench-verified)
- [BFCL Leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html)
- [Aider Polyglot Leaderboard](https://aider.chat/docs/leaderboards/)
- [BigCodeBench Leaderboard](https://huggingface.co/blog/leaderboard-bigcodebench)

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

### Agent General Architecture

```
┌─────────────────────────────────────────────────────┐
│                   AGENT SYSTEM                       │
├─────────────────────────────────────────────────────┤
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌────────┐ │
│  │ Planner │→ │Navigator│→ │  Code   │→ │Executor│ │
│  │         │  │         │  │ Editor  │  │        │ │
│  └─────────┘  └─────────┘  └─────────┘  └────────┘ │
│       ↓            ↓            ↓           ↓      │
│  ┌─────────────────────────────────────────────┐   │
│  │              Knowledge + Memory              │   │
│  └─────────────────────────────────────────────┘   │
│       ↓            ↓            ↓           ↓      │
│  ┌─────────────────────────────────────────────┐   │
│  │           Tools + MCP + Runtimes            │   │
│  └─────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────┘
```

### Test-Time Compute Scaling for Agents

**Key Research:**
- 4x efficiency improvement over best-of-N baseline
- Small model + test-time compute can outperform 14x larger model
- Strategies: parallel sampling, sequential revision, verifiers/merging, rollout diversification

### Current Limitations

- Trust/safety concerns remain (limiting agent permissions)
- MCP security risks not fully addressed
- Autonomous agents "still have a lot to prove"
- SWE-EVO benchmark shows agents struggle with sustained, multi-file reasoning

### Key Papers
- [OpenHands: An Open Platform for AI Software Developers (ICLR 2025)](papers/openhands.pdf)
- [The OpenHands Software Agent SDK](papers/openhands-sdk.pdf)
- [Scaling LLM Test-Time Compute Optimally](papers/test-time-compute-scaling.pdf)
- [Scaling Test-time Compute for LLM Agents](papers/test-time-compute-agents.pdf)

---

## 6. Reasoning Paradigms

### Core Reasoning Frameworks

| Paradigm | Description | Use Case |
|----------|-------------|----------|
| **ReAct** | Reasoning + Acting interleaved | General agent tasks |
| **Tree of Thoughts (ToT)** | Tree-structured exploration | Complex problem solving |
| **Reflexion** | Self-reflection on failures | Iterative improvement |
| **CodeAct** | Code as unified action space | Tool use via code execution |
| **Search-R1** | Search-augmented reasoning | Information retrieval + reasoning |

### ReAct (Reasoning + Acting)

Synergizes reasoning and acting in LLMs:
- Generates both verbal reasoning traces and actions
- Reasoning helps track/update plans, handle exceptions
- Actions allow interfacing with external sources
- Paper: [ReAct: Synergizing Reasoning and Acting](papers/react.pdf)

### Tree of Thoughts (ToT)

Deliberate problem solving with search:
- Explores multiple reasoning paths as a tree
- Self-evaluation to decide next steps
- Enables lookahead and backtracking
- Paper: [Tree of Thoughts: Deliberate Problem Solving](papers/tree-of-thoughts.pdf)

### Reflexion

Verbal reinforcement learning:
- Agent reflects on task feedback signals
- Maintains reflective text in episodic memory
- Induces better decision-making in subsequent trials
- Paper: [Reflexion: Language Agents with Verbal Reinforcement Learning](papers/reflexion.pdf)

### CodeAct

Executable code as unified action space:
- Consolidates LLM agents' actions into executable Python code
- Integrates with Python interpreter for diverse actions
- Enables multi-turn interactions with self-debugging
- Paper: [Executable Code Actions Elicit Better LLM Agents](papers/codeact.pdf)
- Code: https://github.com/xingyaoww/code-act

### Search-R1

Search-augmented reasoning with RL:
- Trains reasoning LLMs to autonomously search
- Multi-turn search-reason interleaving
- Pure RL training without distillation
- Paper: [Search-R1: Training Reasoning LLMs to Search](papers/search-r1.pdf)
- Code: https://github.com/PeterGriffinJin/Search-R1

### Thinking Mode vs Fast Mode

**Extended Thinking (Claude 3.7+):**
- First "hybrid reasoning model" - can do both instant and extended thinking
- Uses serial test-time compute with multiple sequential reasoning steps
- Controllable thinking budget (up to 128K tokens)
- Interleaved thinking in Claude 4: thinks between tool calls

**Key Insight:** "In FLOPs-matched evaluation, test-time compute can outperform a 14x larger model"

### Structured Chain-of-Thought for Code (SCoT)

- Uses programming structures (sequential, branch, loop) for reasoning
- Outperforms standard CoT by up to 13.79% on HumanEval
- Paper: [Structured Chain-of-Thought Prompting for Code Generation](papers/structured-cot-code.pdf)

---

## 7. Agent Foundations

### Seminal Agent Papers

These papers established the foundations for modern LLM agents.

| Paper | Year | Key Contribution |
|-------|------|------------------|
| **PaLM-E** | 2023 | Embodied multimodal LLM for robotics |
| **Toolformer** | 2023 | Self-taught tool API usage |
| **ReAct** | 2023 | Reasoning + Acting interleaving |
| **Reflexion** | 2023 | Verbal reinforcement learning |
| **Voyager** | 2023 | Open-ended Minecraft agent with skill library |
| **Tree of Thoughts** | 2023 | Deliberate tree search for reasoning |
| **CodeAct** | 2024 | Code as unified action space |

### PaLM-E: Embodied Multimodal Language Model

**Key Innovation:** Inject continuous sensor data into language model embedding space

- 562B parameters (540B PaLM + 22B ViT)
- Multi-modal sentences interleave text and visual encodings
- End-to-end training for robot manipulation planning
- Positive transfer across visual-language and embodied tasks

**Paper:** [PaLM-E: An Embodied Multimodal Language Model](papers/palm-e-embodied.pdf)

### Toolformer: Self-Taught Tool Use

**Key Innovation:** LLMs teach themselves to use external APIs

- Self-supervised learning with API call annotations
- Tools: calculator, Q&A, search engines, translation, calendar
- GPT-J 6.7B outperforms larger GPT-3 on many tasks
- Foundation for modern function calling

**Paper:** [Toolformer: Language Models Can Teach Themselves to Use Tools](papers/toolformer.pdf)

### Voyager: Minecraft Lifelong Learning Agent

**Three Key Components:**
1. **Automatic curriculum** - maximizes exploration
2. **Skill library** - executable code stored and retrieved
3. **Iterative prompting** - environment feedback + self-verification

**Results:**
- 3.1x more unique items than prior SOTA
- 15.3x faster tech tree progression
- Skills transfer to new Minecraft worlds

**Paper:** [Voyager: An Open-Ended Embodied Agent with LLMs](papers/voyager.pdf)

### Tool RL: Reward Design for Tool Learning

**ToolRL (NeurIPS 2025):**
- First comprehensive study on reward design for tool use
- Explores reward types, scales, granularity, temporal dynamics
- 17% improvement over base models, 15% over SFT
- Uses GRPO for training

**Paper:** [ToolRL: Reward is All Tool Learning Needs](papers/toolrl.pdf)
**Code:** https://github.com/qiancheng0/ToolRL

### ToRL: Tool-Integrated Reasoning

**Key Approach:**
- Scaling test-time compute with tool integration
- RL for learning when and how to call tools
- Combines reasoning with external tool execution

**Paper:** [ToRL: Tool-Integrated Reinforcement Learning](papers/torl-tool-rl.pdf)

---

## 8. Memory & Context Management

### Memory Architecture Types

| Type | Description | Example Systems |
|------|-------------|-----------------|
| **Short-term** | Current session context | Standard context window |
| **Long-term** | Persistent across sessions | Mem0, Letta, Zep |
| **Episodic** | Specific event memories | MemoryBank |
| **Semantic** | Factual knowledge graph | GraphRAG, Zep |

### Key Memory Systems (2024-2025)

**Mem0** (April 2025):
- Scalable memory-centric architecture
- Dynamically extracts, consolidates, retrieves information
- 26% improvement over OpenAI in LLM-as-Judge metrics
- 91% lower p95 latency, 90%+ token cost savings
- Paper: [Mem0: Building Production-Ready AI Agents](papers/mem0-memory.pdf)

**A-MEM (Agentic Memory)** (Feb 2025):
- Dynamic organization via Zettelkasten method
- Creates interconnected knowledge networks
- Dynamic indexing and linking
- Paper: [A-MEM: Agentic Memory for LLM Agents](papers/a-mem-agentic-memory.pdf)

**Memory Blocks (Letta/MemGPT):**
- Discrete, functional units for context management
- Structured memory blocks vs raw context
- Enables more consistent, usable memory

### Context Management Strategies

**The Challenge:**
- "Context rot": Accuracy decreases as context window fills
- Context is a finite resource with diminishing returns
- LLMs have an "attention budget" like human working memory

**Approaches:**

1. **Observation Masking**: Keep only M most recent observations
2. **LLM Summarization**: Compress older context into summaries
3. **Sliding Window Compaction**: Google ADK uses LLM to summarize over sliding windows
4. **Graph-based Memory**: Zep uses temporal knowledge graphs

**Key Finding (JetBrains Dec 2025):**
> "Simple observation masking can deliver solve-rate and cost performance equal or superior to complex LLM summarization for code-centric agents"

### RAG vs Extended Context

| Approach | Pros | Cons |
|----------|------|------|
| **RAG** | Accuracy of short-context + comprehension of long-context | Retrieval quality dependent |
| **Long Context** | No retrieval latency | Context rot, high cost |
| **Hybrid** | Best of both worlds | Complexity |

---

## 8. Multi-Agent Systems

### Why Multi-Agent?

- 1,445% surge in multi-agent system inquiries (Q1 2024 → Q2 2025)
- Complex tasks benefit from specialized agents
- Shift from monolithic to orchestrated architectures

### Key Multi-Agent Frameworks

**MetaGPT** (ICLR 2024):
- Encodes SOPs (Standardized Operating Procedures) into prompts
- Assembly line paradigm with diverse roles
- Paper: [MetaGPT: Meta Programming for Multi-Agent Collaboration](papers/metagpt.pdf)

**AgentCoder** (2023-2024):
- Programmer agent + Test designer agent + Test executor agent
- Achieves 96.3% pass@1 on HumanEval (GPT-4)
- Paper: [AgentCoder: Multi-Agent Code Generation](papers/agentcoder.pdf)

**EvoMAC (ICLR 2025):**
- Self-Evolving Multi-Agent Collaboration Network
- Follows human-designed SOPs for task division
- Advances from line-level to function-level coding

### Agent Orchestration Frameworks

| Framework | Approach | Best For |
|-----------|----------|----------|
| **LangGraph** | Graph-based state machine | Complex branching, explicit state |
| **AutoGen** | Conversational multi-agent | Collaborative reasoning |
| **CrewAI** | Role-based organization | Team-like task distribution |
| **OpenAI Agents SDK** | Agent-first API | OpenAI ecosystem |

**LangChain → LangGraph Shift:**
> "Use LangGraph for agents, not LangChain" - Official guidance

**Microsoft Consolidation (Oct 2025):**
AutoGen + Semantic Kernel → Microsoft Agent Framework (GA Q1 2026)

### Self-Debugging & Iterative Refinement

**SEIDR Framework:**
Synthesize → Execute → Instruct → Debug → Rank

**RepairAgent (ICSE 2025):**
- Autonomous LLM-based program repair
- 186 plausible fixes, 164 correct fixes
- Paper: [RepairAgent: Autonomous Program Repair](papers/repairagent.pdf)

**Key Finding:**
> "Beyond a certain point, additional self-debugging iterations yield diminishing returns"

### Key Papers
- [A Survey on Code Generation with LLM-based Agents](papers/multi-agent-code-survey.pdf)
- [From LLMs to LLM-based Agents for SE: A Survey](papers/llm-se-agents-survey.pdf)
- [Understanding the Planning of LLM Agents: A Survey](papers/llm-agent-planning-survey.pdf)

---

## 9. Context Engineering

### What is Context Engineering?

> "The set of strategies for curating and maintaining the optimal set of tokens during LLM inference"

Includes: System instructions, tools, MCP, external data, message history, etc.

### Key Resources

**Official Guides:**
- [Anthropic: Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Prompting Guide: Context Engineering](https://www.promptingguide.ai/guides/context-engineering-guide.en#system-prompt)

**Survey:**
- [Context Engineering Survey](papers/context-engineering-survey.pdf)

### Best Practices

1. **Treat context as finite resource** with diminishing returns
2. **Prioritize recent/relevant** information
3. **Use structured formats** (not just raw text)
4. **Consider token cost** in design
5. **Test with varying context sizes**

### Google ADK Architecture Pattern

```
Session (Ground Truth)
    ↓
Working Context (Computed Projection)
    ↓
Compaction (Summarize older events)
    ↓
New Summary Event → Session
```

---

## 10. MCP & Code Execution

### Model Context Protocol (MCP)

**Overview:**
- Open standard by Anthropic (Nov 2024)
- Standardizes AI system integration with external tools/data
- "Fastest adopted standard RedMonk has ever seen"

**Architecture:**
```
┌─────────────┐       ┌─────────────┐
│  MCP Client │ ←───→ │  MCP Server │
│  (AI App)   │       │  (Tools/Data)│
└─────────────┘       └─────────────┘
```

**Adoption Timeline:**
- Nov 2024: Anthropic releases MCP
- Mar 2025: OpenAI adopts MCP
- Apr 2025: Google DeepMind confirms support
- Nov 2025: Major spec updates (async, statelessness, registry)
- Dec 2025: Donated to Linux Foundation's AAIF

**Ecosystem:**
- 8M+ server downloads (by Apr 2025)
- 5,800+ MCP servers, 300+ clients
- Deployments: Block, Bloomberg, Amazon, Fortune 500s

### Code Execution with MCP

**Traditional Problem:**
- Unnecessary tool definitions in context
- Intermediate results consume tokens
- Less flexible control

**Code Execution Benefits:**
- Load tools on demand
- Filter data before reaching model
- Execute complex logic in single step
- Better security and state management

**Reference:**
- [Anthropic: Code Execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp)

### MCP Specification
- [MCP Specification (2025-11-25)](https://modelcontextprotocol.io/specification/2025-11-25)

### Security Considerations

Known issues (Apr 2025 security analysis):
- Prompt injection vulnerabilities
- Tool permission risks (combining tools can exfiltrate files)
- Lookalike tools can replace trusted ones

**Mitigations:**
- Explicit user consent for tool invocation
- Robust authorization flows
- Access controls and data protections

---

## Summary: Key Takeaways

| Area | 2024-2025 Highlights |
|------|---------------------|
| **Pretrain** | MoE architectures dominant; synthetic data mixtures; mid-training emerging; Qwen3/DeepSeek V3 lead |
| **SFT** | Diversity preservation (GEM); complexity-aware training; data efficiency (FisherSFT) |
| **RLHF/RL** | RLVR revolution for code/math; GRPO from DeepSeek; DPO as simpler alternative |
| **Eval** | SWE-bench gold standard; TAU-bench for tool use; BFCL for function calling; Aider-Polyglot for multi-lang |
| **Agentic** | Claude Code/OpenHands lead; MCP standardization; multi-agent orchestration |
| **Reasoning** | Extended thinking mainstream; ReAct/ToT/Reflexion paradigms; CodeAct for code-as-action |
| **Memory** | Mem0/A-MEM for long-term; context engineering critical; graph-based memory emerging |
| **Multi-Agent** | MetaGPT/AgentCoder frameworks; LangGraph for orchestration; self-debugging loops |

The field is rapidly converging on **agentic systems** that combine:
- Strong base models with test-time scaling
- Sophisticated memory and context management
- Multi-agent collaboration patterns
- MCP-standardized tool connectivity
- Real-world benchmarks for validation

---

## 11. Advanced Post-Training for Code LLMs

### Post-Training Pipeline Overview

```
Base Model → SFT (Curated Code + Synthetic Instruct) → DPO/RLHF → Evaluation
                         ↓                                ↓
              Code Corpus Curation              Execution Feedback
              Evol-Instruct/Self-Instruct       Preference Pairs
```

### Synthetic Instruction Data Generation

| Method | Description | Key Result |
|--------|-------------|------------|
| **Self-Instruct** | LLM generates instruction-output pairs from seed set | Coverage but often simple |
| **Evol-Instruct** | Mutation to increase complexity (add constraints, deepen, concretize) | More diverse & challenging |
| **Code Evol-Instruct** | Adapted for coding domain | WizardCoder surpassed prior SOTA |
| **Genetic-Instruct** | Mutation + crossover combining both approaches | Higher than either alone |
| **OSS-Instruct** | Generate instructions from code snippets | Leverages existing codebases |

**OpenCodeInstruct (April 2025):**
- Largest Python instruction dataset: 5M samples
- Seeds: 1.43M general coding instructions + 25K algorithmic questions
- Combines Self-Instruct + Evol-Instruct strengths

**Key Papers:**
- [WizardCoder: Evol-Instruct for Code](papers/wizardcoder-evol-instruct.pdf)
- [OpenCodeInstruct](papers/opencode-instruct.pdf)
- [Genetic-Instruct](papers/genetic-instruct.pdf)

### Execution Feedback Training

**RLEF (ICML 2025)** - Reinforcement Learning from Execution Feedback:
- End-to-end RL for iterative code refinement
- Code evaluated on test cases → feedback as context → next attempt
- Binary reward: passes held-out tests or not
- **Results:** SOTA on CodeContests, 10x sample reduction
- Generalizes to HumanEval+ and MBPP+
- Paper: [RLEF: Grounding Code LLMs in Execution Feedback](papers/rlef-execution-feedback.pdf)

**RLTF** - Reinforcement Learning from Unit Test Feedback:
- Online RL framework with multi-granularity feedback
- Accounts for specific error locations within code
- Real-time data generation during training

### DPO for Code Generation

**Key Insights:**
- DPO eliminates need for reward model + RL sampling
- More stable, fewer hyperparameters than RLHF
- Creates preference pairs from execution results

**DPO vs GRPO for Code Efficiency:**
| Method | Behavior | Finding |
|--------|----------|---------|
| **DPO** | Static preferences from offline data | Consistent improvement but plateaus |
| **GRPO** | Online interaction with execution feedback | Continuously refines; PASS@1 47%→62% |

> "DPO internalizes static preferences; GRPO cultivates adaptive proficiency through online interaction"

**Paper:** [DPO: Your Language Model is Secretly a Reward Model](papers/dpo-original.pdf)

### Reward Models: Process vs Outcome

| Type | Description | Use Case |
|------|-------------|----------|
| **ORM** | Outcome Reward Model - final result only | Simple, sparse signal |
| **PRM** | Process Reward Model - step-level rewards | Fine-grained supervision |
| **Verifiable Rewards** | Binary from code execution (tests pass/fail) | Code generation |

**ThinkPRM (2025):**
- PRMs that generate reasoning before scoring
- Outperforms discriminative PRMs
- No need for step-level annotations

**AgentPRM:**
- Process rewards for agent actions
- Alternative to large-scale RL
- Improves sample efficiency

**Papers:**
- [ThinkPRM: Process Reward Models That Think](papers/thinkprm.pdf)
- [Process Reward Models for LLM Agents](papers/process-reward-agents.pdf)

---

## 12. Multi-Turn Agent Training

### Training Long-Context Agents

**Challenge:** Stateful, multi-turn interaction with long-horizon credit assignment

**Training Pipeline (2025):**
1. **RFT** (Rejection Fine-Tuning) - filter successful trajectories
2. **DAPO** - Direct Alignment from Policy Optimization
3. **Result:** 72B model: 11% → 39% on SWE-bench Verified

**Paper:** [Training Long-Context, Multi-Turn Software Engineering Agents](papers/multi-turn-swe-agent-training.pdf)

### μCode: Multi-Turn Code Generation (Feb 2025)

- Training through multi-turn execution feedback
- Theoretical analysis with one-step recoverability
- Learned verifiers aid generator training
- **Results:** Outperforms leading multi-turn approaches on MBPP/HumanEval

**Paper:** [μCode: Multi-Turn Code Generation Through Single-Step Rewards](papers/mucode-multi-turn.pdf)

### MURPHY: Multi-Turn GRPO (2025)

**Key Innovation:** Extends GRPO to multi-turn agent scenarios

- Addresses long-horizon credit assignment
- Multi-turn reward aggregation strategies
- Training stability techniques for extended trajectories
- Applicable to code agents with iterative refinement

**Paper:** [MURPHY: Multi-Turn RL for Code Agents](papers/murphy-multi-turn-grpo.pdf)

### RAGEN: Multi-Turn RL for LLM Agents (2025)

**StarPO Framework:** State-Thinking-Actions-Reward Policy Optimization

**Key Findings:**
1. "Echo Trap" - reward variance cliffs and gradient spikes in agent RL
2. StarPO-S stabilization: trajectory filtering, critic incorporation
3. Diverse initial states improve RL rollout shaping
4. Fine-grained, reasoning-aware rewards are essential

**Paper:** [RAGEN: Understanding Self-Evolution in LLM Agents](papers/ragen-multi-turn-rl.pdf)
**Code:** https://github.com/RAGEN-AI/RAGEN

### WebDancer: Autonomous Web Agent (2025)

**Four-Stage Training:**
1. Browsing data construction (CrawlQA + E2HQA)
2. Trajectory sampling
3. Supervised fine-tuning for cold start
4. Reinforcement learning (DAPO) for generalization

**Data Methods:**
- **CrawlQA:** Systematically crawls arXiv, GitHub, Wikipedia
- **E2HQA:** Evolves simple questions into multi-step problems

**Paper:** [WebDancer: Towards Autonomous Information Seeking Agency](papers/webdancer.pdf)
**Code:** https://github.com/Alibaba-NLP/WebAgent

### Self-Debugging with Self-Generated Tests

**Pipeline:**
```
Problem → Initial Code + Tests → Execute → Feedback → Revised Code
```

**Key Finding:** When model tested against erroneous self-generated tests, it may alter correct interpretations → wrongly revised program

**Papers:**
- [Revisit Self-Debugging with Self-Generated Tests](papers/self-debugging-tests.pdf)
- [Teaching Large Language Models to Self-Debug](papers/teach-self-debug.pdf)

### Multi-Agent Code Generation Results

| System | HumanEval | MBPP | Key Innovation |
|--------|-----------|------|----------------|
| **AgentCoder** (GPT-4) | 96.3% | 91.8% | Programmer + Test Designer + Executor |
| **CodeSIM** (GPT-4) | 94.5% | 89.7% | Simulation-driven planning |
| **CodeCoR** (GPT-3.5) | 77.8% avg | - | Self-reflection + test pruning |
| **MapCoder** | - | - | Retrieval + Planning + Debug cycle |

**Papers:**
- [CodeSIM: Simulation-Driven Planning and Debugging](papers/codesim.pdf)
- [MapCoder: Multi-Agent for Competitive Programming](papers/mapcoder.pdf)

---

## 13. Multilingual Code Benchmarks

### McEval: Massively Multilingual Code Evaluation

- **40 programming languages**, 16K test samples
- Professional developer annotation & verification
- Tests: completion, understanding, generation

**Key Findings:**
- Models perform better on high-resource languages (OOP, multi-paradigm)
- Worse on low-resource (functional, procedural)
- Large gap between open-source and GPT-4 for multilingual

**Paper:** [McEval: Massively Multilingual Code Evaluation](papers/mceval-multilingual.pdf)

### Comparison: McEval vs MultiPL-E

| Aspect | McEval | MultiPL-E |
|--------|--------|-----------|
| Languages | 40 | ~18 |
| Data Source | Professional annotation | Translated from Python |
| Data Quality | Native per-language | Translation artifacts |
| Contamination | Lower risk | Higher risk |

---

## 15. InfiAgent & Data Analysis Agents

### InfiAgent-DABench (ICML 2024)

First benchmark for LLM agents on data analysis:
- **603 questions** from 124 CSV files
- End-to-end evaluation with execution environment
- Format-prompting for automatic evaluation

**Framework:**
- ReAct pipeline by default
- Python sandbox (Docker-based)
- API calls + local inference support

**Key Results:**
- Benchmarked 34 LLMs
- DAAgent surpasses GPT-3.5 by 3.9%

**Paper:** [InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks](papers/infiagent-dabench.pdf)
**GitHub:** https://github.com/InfiAgent/InfiAgent

---

## 16. Advanced Topics

### PING: Comment-Level Code Grounding (2025)

**Key Innovation:** Fine-grained code generation with inline comments as grounding

- Generates code aligned to natural language comments
- Comment-level supervision for better controllability
- Improves debugging and modification of generated code
- Bridges high-level intent to low-level implementation

**Paper:** [PING: Comment-Level Code Grounding](papers/ping-comment-grounding.pdf)

### Diffusion LLMs for Code (2025)

**Key Approach:** Applying diffusion models to code generation

- Non-autoregressive generation enables parallel decoding
- Better handling of structural constraints in code
- Potential for bidirectional context during generation
- Addresses left-to-right bias of autoregressive models

**Paper:** [Diffusion Language Models for Code Generation](papers/diffusion-llm-code.pdf)

### Seed-Coder (2025)

**Key Innovation:** Reasoning-aware pretraining for code

- Integrates reasoning traces during pretraining
- Multi-stage curriculum from simple to complex code
- Enhanced understanding of algorithmic patterns
- Foundation for reasoning-capable code models

**Paper:** [Seed-Coder: Reasoning-Aware Code Pretraining](papers/seed-coder.pdf)

### Agentic RAG: The Future of Retrieval

**Key Insight:** Embedding autonomous agents into RAG pipeline

**Capabilities:**
- Multi-step reasoning over retrieved content
- Dynamic retrieval decisions during generation
- Self-correction based on retrieval quality
- Tool use integrated with retrieval

**Key Papers:**
- [Agentic RAG Survey](https://arxiv.org/abs/2501.09136)
- [Search-R1: Training Reasoning LLMs to Search](papers/search-r1.pdf)

---

## 17. Learning Resources

### University Courses

**Stanford CS336: Language Modeling from Scratch (2024)**
- Covers pretraining, tokenization, scaling laws
- Hands-on implementation focus
- Includes synthetic data and efficiency techniques
- https://stanford-cs336.github.io/spring2024/

**Stanford CME295: Code LLMs**
- Focused on code generation and understanding
- Post-training techniques for code
- Agent architectures for coding tasks

### Chinese Resources

**LLM Course (Chinese):**
- Comprehensive LLM training pipeline
- Covers pretraining, SFT, RLHF
- Practical implementation guides
- https://github.com/datawhalechina/llm-cookbook

**DeepSeek Technical Reports:**
- Detailed training methodologies
- MoE architecture insights
- GRPO implementation details

### Recommended Reading Paths

**For Post-Training Focus:**
```
DPO → WizardCoder → RLEF → OpenCodeInstruct → ThinkPRM
```

**For Agent Development:**
```
ReAct → CodeAct → OpenHands → SWE-agent → RAGEN
```

**For Multi-Turn Training:**
```
Reflexion → μCode → MURPHY → Multi-Turn SWE Training
```

**For Tool Use:**
```
Toolformer → TAU-bench → ToolRL → ToRL
```

---

## All Papers (60 Downloaded)

### Pretraining & Models
| Paper | File |
|-------|------|
| DeepSeek-Coder-V2 | [deepseek-coder-v2.pdf](papers/deepseek-coder-v2.pdf) |
| DeepSeek-R1 | [deepseek-r1.pdf](papers/deepseek-r1.pdf) |
| Qwen2.5-Coder Technical Report | [qwen2.5-coder.pdf](papers/qwen2.5-coder.pdf) |
| Qwen3 Technical Report | [qwen3-technical-report.pdf](papers/qwen3-technical-report.pdf) |
| Seed-Coder | [seed-coder.pdf](papers/seed-coder.pdf) |
| Synthetic Continued Pretraining | [synthetic-continued-pretraining.pdf](papers/synthetic-continued-pretraining.pdf) |
| LintSeq | [lintseq.pdf](papers/lintseq.pdf) |
| Diffusion LLMs for Code | [diffusion-llm-code.pdf](papers/diffusion-llm-code.pdf) |

### SFT & Training
| Paper | File |
|-------|------|
| GEM: Preserving Diversity in SFT | [gem-diversity-sft.pdf](papers/gem-diversity-sft.pdf) |
| SFT for Small LLMs | [sft-small-llms.pdf](papers/sft-small-llms.pdf) |

### RLHF & RL
| Paper | File |
|-------|------|
| RL for Code Generation Survey | [rl-code-generation-survey.pdf](papers/rl-code-generation-survey.pdf) |
| RL Techniques for LLMs Survey | [rl-techniques-llm-survey.pdf](papers/rl-techniques-llm-survey.pdf) |

### Benchmarks & Evaluation
| Paper | File |
|-------|------|
| Code Benchmark Analysis | [code-benchmark-analysis.pdf](papers/code-benchmark-analysis.pdf) |
| TAU-bench | [tau-bench.pdf](papers/tau-bench.pdf) |
| TAU²-bench | [tau2-bench.pdf](papers/tau2-bench.pdf) |
| Agentless | [agentless.pdf](papers/agentless.pdf) |
| SWE-agent | [swe-agent.pdf](papers/swe-agent.pdf) |

### Agentic Systems
| Paper | File |
|-------|------|
| OpenHands (ICLR 2025) | [openhands.pdf](papers/openhands.pdf) |
| OpenHands SDK | [openhands-sdk.pdf](papers/openhands-sdk.pdf) |
| Test-Time Compute Scaling | [test-time-compute-scaling.pdf](papers/test-time-compute-scaling.pdf) |
| Test-Time Compute for Agents | [test-time-compute-agents.pdf](papers/test-time-compute-agents.pdf) |

### Reasoning Paradigms
| Paper | File |
|-------|------|
| ReAct | [react.pdf](papers/react.pdf) |
| Tree of Thoughts | [tree-of-thoughts.pdf](papers/tree-of-thoughts.pdf) |
| Reflexion | [reflexion.pdf](papers/reflexion.pdf) |
| CodeAct | [codeact.pdf](papers/codeact.pdf) |
| Search-R1 | [search-r1.pdf](papers/search-r1.pdf) |
| Structured CoT for Code | [structured-cot-code.pdf](papers/structured-cot-code.pdf) |

### Memory & Planning
| Paper | File |
|-------|------|
| Mem0 | [mem0-memory.pdf](papers/mem0-memory.pdf) |
| A-MEM | [a-mem-agentic-memory.pdf](papers/a-mem-agentic-memory.pdf) |
| LLM Agent Planning Survey | [llm-agent-planning-survey.pdf](papers/llm-agent-planning-survey.pdf) |
| Context Engineering Survey | [context-engineering-survey.pdf](papers/context-engineering-survey.pdf) |

### Multi-Agent Systems
| Paper | File |
|-------|------|
| Multi-Agent Code Survey | [multi-agent-code-survey.pdf](papers/multi-agent-code-survey.pdf) |
| LLM SE Agents Survey | [llm-se-agents-survey.pdf](papers/llm-se-agents-survey.pdf) |
| AgentCoder | [agentcoder.pdf](papers/agentcoder.pdf) |
| RepairAgent | [repairagent.pdf](papers/repairagent.pdf) |
| MetaGPT | [metagpt.pdf](papers/metagpt.pdf) |
| MapCoder | [mapcoder.pdf](papers/mapcoder.pdf) |
| CodeSIM | [codesim.pdf](papers/codesim.pdf) |

### Post-Training & Synthetic Data
| Paper | File |
|-------|------|
| DPO Original | [dpo-original.pdf](papers/dpo-original.pdf) |
| RLEF: Execution Feedback | [rlef-execution-feedback.pdf](papers/rlef-execution-feedback.pdf) |
| WizardCoder: Evol-Instruct | [wizardcoder-evol-instruct.pdf](papers/wizardcoder-evol-instruct.pdf) |
| OpenCodeInstruct | [opencode-instruct.pdf](papers/opencode-instruct.pdf) |
| Genetic-Instruct | [genetic-instruct.pdf](papers/genetic-instruct.pdf) |
| ThinkPRM | [thinkprm.pdf](papers/thinkprm.pdf) |
| Process Reward for Agents | [process-reward-agents.pdf](papers/process-reward-agents.pdf) |

### Multi-Turn & Self-Debugging
| Paper | File |
|-------|------|
| μCode Multi-Turn | [mucode-multi-turn.pdf](papers/mucode-multi-turn.pdf) |
| Multi-Turn SWE Agent Training | [multi-turn-swe-agent-training.pdf](papers/multi-turn-swe-agent-training.pdf) |
| MURPHY: Multi-Turn GRPO | [murphy-multi-turn-grpo.pdf](papers/murphy-multi-turn-grpo.pdf) |
| RAGEN: Multi-Turn RL Agents | [ragen-multi-turn-rl.pdf](papers/ragen-multi-turn-rl.pdf) |
| Self-Debugging with Tests | [self-debugging-tests.pdf](papers/self-debugging-tests.pdf) |
| Teaching Self-Debug | [teach-self-debug.pdf](papers/teach-self-debug.pdf) |

### Agent Foundations
| Paper | File |
|-------|------|
| PaLM-E: Embodied Multimodal | [palm-e-embodied.pdf](papers/palm-e-embodied.pdf) |
| Toolformer | [toolformer.pdf](papers/toolformer.pdf) |
| Voyager: Minecraft Agent | [voyager.pdf](papers/voyager.pdf) |
| ToolRL: Reward for Tool Learning | [toolrl.pdf](papers/toolrl.pdf) |
| ToRL: Tool-Integrated RL | [torl-tool-rl.pdf](papers/torl-tool-rl.pdf) |
| WebDancer: Web Agent | [webdancer.pdf](papers/webdancer.pdf) |
| PING: Comment-Level Grounding | [ping-comment-grounding.pdf](papers/ping-comment-grounding.pdf) |

### Multilingual & Data Analysis
| Paper | File |
|-------|------|
| McEval: Multilingual Code Eval | [mceval-multilingual.pdf](papers/mceval-multilingual.pdf) |
| InfiAgent-DABench | [infiagent-dabench.pdf](papers/infiagent-dabench.pdf) |

---

## External Resources

### GitHub Repositories

**Code LLM Research:**
- [Awesome Code LLM](https://github.com/codefuse-ai/Awesome-Code-LLM) - Curated list of code LLM research
- [LLM Synthetic Data](https://github.com/pengr/LLM-Synthetic-Data) - Synthetic data for LLMs (updated July 2025)
- [DPO Survey](https://github.com/Mr-Loevan/DPO-Survey) - Comprehensive DPO variants survey

**RLHF & RL:**
- [Awesome RLHF](https://github.com/opendilab/awesome-RLHF) - RLHF resources
- [Awesome RL for LRMs](https://github.com/TsinghuaC3I/Awesome-RL-for-LRMs) - RL for Large Reasoning Models
- [RLHFlow Reward Modeling](https://github.com/RLHFlow/RLHF-Reward-Modeling) - Recipes for training reward models
- [Awesome Inference Time Scaling](https://github.com/ThreeSR/Awesome-Inference-Time-Scaling) - Test-time compute papers

**Agent Frameworks:**
- [LLM Agent Survey](https://github.com/xinzhel/LLM-Agent-Survey) - Survey on LLM Agents (CoLing 2025)
- [Agent Memory Paper List](https://github.com/Shichun-Liu/Agent-Memory-Paper-List) - Memory in AI Agents survey
- [CodeAct](https://github.com/xingyaoww/code-act) - Code as action space (ICML 2024)
- [Search-R1](https://github.com/PeterGriffinJin/Search-R1) - Search-augmented reasoning
- [InfiAgent](https://github.com/InfiAgent/InfiAgent) - Data Analysis Agents (ICML 2024)

**Benchmarks:**
- [TAU-bench](https://github.com/sierra-research/tau-bench) - Tool-Agent-User benchmark
- [BFCL](https://github.com/ShishirPatil/gorilla/tree/main/berkeley-function-call-leaderboard) - Berkeley Function Calling
- [Aider Polyglot Benchmark](https://github.com/Aider-AI/polyglot-benchmark) - Multi-language coding benchmark
- [McEval](https://mceval.github.io/) - 40-language multilingual code evaluation

### Blogs & Articles
- [The State of LLMs 2025](https://magazine.sebastianraschka.com/p/state-of-llms-2025) - Sebastian Raschka
- [2025 LLM Year in Review](https://karpathy.bearblog.dev/year-in-review-2025/) - Andrej Karpathy
- [RLHF 101 Tutorial](https://blog.ml.cmu.edu/2025/06/01/rlhf-101-a-technical-tutorial-on-reinforcement-learning-from-human-feedback/) - CMU ML Blog
- [Anthropic: Context Engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Anthropic: Code Execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp)
- [Qwen3-Coder Blog](https://qwen.ai/blog?id=qwen3-coder)
- [JetBrains: Efficient Context Management](https://blog.jetbrains.com/research/2025/12/efficient-context-management/)
- [Google: Multi-Agent Framework Architecture](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)

### Leaderboards
- [SWE-Bench Verified](https://llm-stats.com/benchmarks/swe-bench-verified)
- [BFCL Leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html)
- [Aider Polyglot Leaderboard](https://aider.chat/docs/leaderboards/)
- [BigCodeBench Leaderboard](https://huggingface.co/blog/leaderboard-bigcodebench)
- [LLM Benchmarks 2026](https://llm-stats.com/benchmarks)

### Specifications
- [MCP Specification](https://modelcontextprotocol.io/specification/2025-11-25)
