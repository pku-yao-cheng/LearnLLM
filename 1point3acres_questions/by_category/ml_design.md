# ML Design Interview Questions

> Last updated: 2026-01-25
> Total questions: 10
> Sources: 1point3acres

---

### OpenAI店面SD还有提示词吗 - OpenAI

- **Date**: 2026-01-26
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162611-1-1.html)
- **Round**: Phone Screen (System Design)

**Content Summary**:
> Skills assessed:
> - Scalability, availability, latency optimizations across the stack
> - Networking, security, performance best practices
> - Industry-standard web/cloud architecture and distributed systems
> - Tradeoff analysis: consistency, scalability, fault tolerance

**Key Topics**:
- Distributed systems design
- Scalability vs consistency tradeoffs
- Cloud architecture

---

### Anthropic 面经一页速刷版 - Anthropic

- **Date**: 2026-01-24
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162478-1-1.html)
- **Position**: General EM
- **Round**: Full Loop

**Content Summary**:
> **System Design (High Frequency)**:
> - LLM Inference Pipeline, Throughput vs Latency
> - GPU utilization, KV Cache, Batching/Micro-batching
> - Streaming vs Non-streaming, Multi-model coexistence
> - Prefill/Decode phases, dynamic batching, cost awareness ($/token)
>
> **Inference Performance**:
> - KV Cache: what it is, what problem it solves
> - Why Decode phase is the bottleneck
> - GPU memory vs compute, tail latency
>
> **Safety/Reliability** (Anthropic emphasis):
> - Guardrails, Fallback/Degrade strategies
> - "What if model is wrong" > "How smart is model"
>
> **Culture**: Humility, no "hero engineer", risk awareness

**Key Topics**:
- LLM Inference systems
- KV Cache
- GPU optimization
- ML Safety/Reliability

---

### openai电面 - OpenAI

- **Date**: 2026-01-22
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162221-1-1.html)
- **Round**: Phone Screen

**Content Summary**:
> - Payment system design
> - KV store design

**Key Topics**:
- Payment system design
- Key-Value store design

---

### 人类学 VO Coding and Design Session - Anthropic

- **Date**: 2026-01-21
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162037-1-1.html)
- **Round**: VO

**Content Summary**:
> - Coding and design exercise in Python (Google Colab recommended)
> - LLM-related but doesn't test LLM knowledge specifically
> - Can use StackOverflow/Google during interview
> - Should be comfortable with Python standard library

**Key Topics**:
- Python coding
- LLM-related design
- Live coding

---

### 人类学SD Q1 - Anthropic

- **Date**: 2026-01-15
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1161165-1-1.html)
- **Round**: SD Phone Screen

**Content Summary**:
> - Design scalable, secure, reliable systems for complex problems
> - Recommended: Read about best practices for scalable infrastructure
> - Note: Prompt may have changed (Q1 vs Q4 confusion)

**Key Topics**:
- Scalable infrastructure
- System reliability

---

### OpenAI 店面 SD 新题 - OpenAI

- **Date**: 2026-01-14
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1161149-1-1.html)
- **Round**: Phone Screen

**Content Summary**:
> - Coding: Machine message tree
> - SD: Crossword puzzle solver
>   - 50x50 board, 100 word slots, 1M dictionary
>   - Find any valid combination
>   - Correct answer: Distributed DFS
>   - Common answer: Simulation with task distribution

**Key Topics**:
- Distributed computing
- Constraint satisfaction
- DFS at scale

---

### Amazon AGI SF Labs Onsite - Amazon

- **Date**: 2026-01-14
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1161151-1-1.html)
- **Position**: AGI Labs (ex-Adept AI)
- **Round**: Onsite

**Content Summary**:
> - **ML Design**: Computer use agent - pretraining to post-training to RL to inference
> - **ML Coding**: Reproduce paper from notebook (given printed paper)
> - **Behavioral**: "Don't give a f about leadership principles"
> - **Coding**: Backtracking algorithm
> - Result: Good feedback but rejected for lack of RL/pretraining experience

**Key Topics**:
- Computer use agents
- Full ML pipeline design
- Paper reproduction

---

### Google L6 面试分享 - Google

- **Date**: 2026-01-13
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1161030-1-1.html)
- **Position**: L6 Staff Engineer
- **Round**: Onsite (5 rounds)

**Content Summary**:
> **SD Round 1**: Distributed Rate Limiter
> - Hot key problem, sliding window vs token bucket
> - Multi-region consistency, failure modes (fail-open vs fail-close)
>
> **SD Round 2**: Global Real-time Notification System (Push/Email/SMS)
> - 10^8+ users, multi-channel fallback, delay SLA, dedup
> - Channel abstraction, async fan-out, retry + DLQ
>
> **Leadership**: Pushed technical decisions, handling disagreements, incidents
>
> **Past Project Deep Dive**: 30+ min on one complex system, why design choices, what was wrong, what would you change

**Key Topics**:
- Rate limiter design
- Notification systems
- Staff-level expectations

---

### Google EM System Design - Google

- **Date**: 2026-01-13
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1160534-1-1.html)
- **Position**: L6/7 Engineering Manager
- **Round**: System Design

**Content Summary**:
> **Problem**: Design Google Maps Street View storage
> - Images uploaded from taxis with cameras
> - Downstream: image understanding, user display, map generation
>
> **Key points**:
> - Start with requirements (users, QPS, latency, stability)
> - High-level design first, then deep dive
> - Expect many "why" questions and tradeoffs
> - Auth design, security, network issues, upload response design

**Key Topics**:
- Image storage at scale
- Upload pipeline
- Multi-purpose storage system

---

### Microsoft Azure Storage L64 挂经 - Microsoft

- **Date**: 2026-01-12
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1160785-1-1.html)
- **Position**: L64 (Azure Storage)
- **Round**: Virtual Onsite

**Content Summary**:
> **Coding**: LC 121 variant, LC 199 variant, multi-thread/large data considerations
>
> **Storage Internals**:
> - Azure Storage architecture, metadata vs data, replication
> - Write path, read path, durability vs performance
> - Lock granularity (coarse vs fine), lock-free possibilities
>
> **System Design**: Storage engine perspective
> - Consistency, node failure handling, data recovery
> - Infrastructure-level design, not user-facing systems
>
> Result: Failed - storage internals depth not sufficient

**Key Topics**:
- Azure Storage architecture
- Replication models
- Lock optimization
- Storage engine design

---
