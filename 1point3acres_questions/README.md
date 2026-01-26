# AI Interview Questions (1point3acres)

> Last synced: 2026-01-26 12:30
> Total questions: 127

## By Category

| Category | Count | Link |
|----------|-------|------|
| Coding | 93 | [View](by_category/coding.md) |
| ML Coding | 10 | [View](by_category/ml_coding.md) |
| ML Concepts | 3 | [View](by_category/ml_concepts.md) |
| ML Design | 10 | [View](by_category/ml_design.md) |
| Behaviors | 11 | [View](by_category/behaviors.md) |

## By Company

| Company | Count | Link |
|---------|-------|------|
| Google | 35 | [View](by_company/google.md) |
| Meta | 26 | [View](by_company/meta.md) |
| Anthropic | 20 | [View](by_company/anthropic.md) |
| xAI | 17 | [View](by_company/xai.md) |
| OpenAI | 11 | [View](by_company/openai.md) |
| Amazon | 12 | [View](by_company/amazon.md) |
| Microsoft | 8 | [View](by_company/microsoft.md) |
| Databricks | 4 | [View](by_company/databricks.md) |
| Perplexity | 3 | [View](by_company/perplexity.md) |
| Snowflake | 2 | [View](by_company/snowflake.md) |
| Other | 5 | [View](by_company/other.md) |

## Recent Additions (Page 5-20)

- [2026-01-21] Anthropic Banking OA - Anthropic (Coding)
- [2026-01-21] Snowflake Coding - Snowflake (Coding)
- [2026-01-17] Anthropic Cat Image - Anthropic (Coding)
- [2026-01-17] Microsoft Azure VO - Microsoft (Coding)
- [2026-01-17] Databricks NG - Databricks (Coding)
- [2026-01-16] Meta MLE VO - Meta (Coding)
- [2026-01-15] xAI Onsite kth Element - xAI (Coding)
- [2026-01-15] Google GHA Assessment - Google (Behaviors)
- [2026-01-14] xAI Exceptional Engineer - xAI (Coding)
- [2026-01-14] Amazon AGI Labs - Amazon (ML Design)

## Key Insights

### Company Patterns

**Google**: Tree/graph problems, BFS/DFS common. BQ follows STAR format with deep follow-ups. R1 = Coding + BQ. Results in ~1 week. L4+ may get OOD questions. NG process: OA → R1 (Coding+BQ) → R2 (2 Coding rounds) → Team Match.

**Meta**: LC Medium-Hard, 2 problems in 45 min phone screen. AI coding round available for RS roles (GPT-5 allowed). Quick turnaround (hours to same day). E4 has AI-enabled coding round with maze/debugging problems. DE role has Python + SQL + Product Sense.

**Anthropic**: CodeSignal OA with new formats (ChatBot service, NumPy debugging). Heavy focus on LLM inference, KV cache, GPU optimization. Culture fit critical - humility valued. New questions rolled out (old Q1-Q5 retired). SD Q1 = Inference API design.

**xAI**: 4-hour take-home with 7 prompt options. AI assistance allowed/expected. Demo video required. Fast process, RTO 5 days required. 15-min phone screen can be very short (5-8 min). Onsite includes multithread sort, KV store, rate limiter.

**OpenAI**: Generic SD prompts now (can't predict questions). Dedicated Linear Algebra & Backprop round for some roles. Coding includes KV store, in-memory database, debug transformer. RAG system design for Applied AI roles.

**Databricks**: IP CIDR rules, query optimization, tic-tac-toe. SD focuses on CRUD schema, REST API, async jobs. NG has 4-round VO (SD + Algorithm + Coding + HM).

**Microsoft**: OOD questions possible at L62+. Azure Storage requires deep storage internals knowledge. LLM teams ask streaming/delimiter questions. Applied Scientist has ML foundation + LLM basics.

**Amazon**: 70 min OA (2 questions). SDE3 Loop: LP-heavy BQ + technical rounds. Aurora/database teams require deep database internals (WAL, MVCC, replication).

### Hot Topics (Jan 2026)

1. **AI-Assisted Interviews**: xAI allows AI coding tools, Meta offers GPT-5 in AI coding rounds
2. **LLM System Design**: Inference pipelines, KV cache, batching strategies, rate limiting
3. **New OA Formats**: Anthropic added performance requirements, all levels visible
4. **Take-Home Projects**: xAI's 4-hour format with demo video
5. **Query Optimization**: Databricks asks column pruning, filter pushdown
6. **Concurrency**: Tesla, xAI, Microsoft ask multithread/parallel questions

### Common Problem Patterns

- **Graph**: BFS/DFS, shortest path (Dijkstra), topological sort, cycle detection
- **Tree**: LCA, tree DP, reroot DP, BST operations
- **Array**: Sliding window, two pointers, prefix sum, monotonic stack
- **String**: Tokenization, pattern matching, parsing
- **System**: Rate limiter, KV store, in-memory database, inference API

## Format Update (v2)

Each entry now includes:
- **Concrete questions** with exact problem descriptions
- **Community discussion** highlights from replies
- **Tips & insights** from original posters
- **Algorithm hints** where applicable

## Usage

Run `/ai-interview` to fetch new questions.
Run `/ai-interview 5` to fetch 5 pages.
Run `/ai-interview --company=anthropic` to filter by company.
Run `/ai-interview --force` to re-fetch all (ignore duplicates).
