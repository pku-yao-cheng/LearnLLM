# Code LLM Industry Landscape

> Products, releases, and tools from major players

---

## AI Coding Assistants

| Product | Company | Key Features | Status |
|---------|---------|--------------|--------|
| GitHub Copilot | Microsoft/OpenAI | IDE integration, chat, workspace | Production |
| Cursor | Cursor Inc. | AI-native IDE, $29B valuation | Production |
| Windsurf | Cognition (acquired) | Agentic IDE | Production |
| Claude Code | Anthropic | CLI-first, agentic, MCP support | Production |
| Codex Agent | OpenAI | Autonomous SE agent, o3/o4-mini | Production |

---

## Foundation Models for Code

### OpenAI
| Date | Release | Highlights |
|------|---------|------------|
| Aug 2021 | Codex | GPT-3 fine-tuned, powered Copilot |
| Mar 2023 | GPT-4 | Replaced Codex for Copilot X |
| May 2025 | Codex Agent | Autonomous agent with o3/o4-mini |
| Jun 2025 | GPT-5.1-Codex | Extended thinking |

### Anthropic
| Date | Release | Highlights |
|------|---------|------------|
| Feb 2024 | Claude Code | Developer assistant |
| Apr 2025 | Best Practices | Agentic coding guidance |
| Sep 2025 | Agent SDK | Build custom agents |
| Dec 2025 | Hooks | Power user customization |

### DeepSeek
| Date | Release | Highlights |
|------|---------|------------|
| 2023 | Coder V1 | 2T tokens, 1B-33B params |
| Jun 2024 | Coder V2 | MoE, 338 languages, 128K context |
| Dec 2024 | V3 | 685B params, $5.5M training cost |
| Jan 2025 | R1 | GRPO, reasoning from pure RL |
| Dec 2025 | V3.2 | IMO gold medal |

### Alibaba (Qwen)
| Date | Release | Highlights |
|------|---------|------------|
| Nov 2024 | Qwen2.5-Coder | 88.4% HumanEval (7B) |
| May 2025 | Qwen3 | Unified thinking modes |
| Jul 2025 | Qwen3-Coder | 480B MoE, 69.6% SWE-bench |

### Meta
| Date | Release | Highlights |
|------|---------|------------|
| Aug 2023 | Code Llama | 7B-34B, foundation for fine-tunes |
| 2024 | Llama 3.x | General models with code capability |

### BigCode (Open Source)
| Date | Release | Highlights |
|------|---------|------------|
| 2023 | StarCoder | 15B, community model |
| Feb 2024 | StarCoder2 | 3B/7B/15B, 619 languages |

---

## Agent Platforms

| Platform | Type | SWE-bench | License |
|----------|------|-----------|---------|
| OpenHands | Open source | 72% Verified | MIT |
| SWE-agent | Open source | ~40% | MIT |
| Agentless | Open source | ~30% | Apache 2.0 |
| Devin | Commercial | ~50% | Proprietary |

---

## Benchmarks & Leaderboards

| Benchmark | Focus | Standard |
|-----------|-------|----------|
| HumanEval | Function completion | Pass@1 |
| MBPP | Basic Python | Pass@1 |
| SWE-bench | GitHub issues | Resolved % |
| TAU-bench | Tool-agent-user | Policy compliance |
| McEval | Multilingual (40 langs) | Pass@1 |

---

## MCP Ecosystem

Model Context Protocol (MCP) has become standard for tool integration:
- 8M+ downloads (as of late 2025)
- Official servers: Notion, Slack, GitHub, etc.
- Claude Code native support

---

## Key Trends (2025-2026)

1. **IDE consolidation**: Major acquisitions (Windsurf by Cognition)
2. **Agent-first**: Shift from copilot to autonomous agents
3. **RLVR**: Reinforcement Learning with Verifiable Rewards
4. **MCP standard**: Universal tool integration protocol
5. **Open weights**: DeepSeek, Qwen leading open model performance
