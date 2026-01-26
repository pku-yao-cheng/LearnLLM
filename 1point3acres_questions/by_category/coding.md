# Coding Interview Questions

> Last updated: 2026-01-26
> Total questions: 14
> Sources: 1point3acres

---

### Google Early Career R1 - Cheapest Common Ancestor - Google

- **Date**: 2026-01-26
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162604-1-1.html)
- **Position**: Early Career SWE
- **Round**: R1 Tech

#### Questions Asked

**Coding Problem**:
- **Cheapest Common Ancestor in Tree**
  - Given a tree where each node has a price and knows its parent/children
  - Given two different nodes, find the common ancestor with the cheapest price
  - Discussed: brute force approach, TreeNode class setup
  - Follow-up: Can you optimize? (Answer: BiMap based on index, or Union-Find)
  - Asked for: TC analysis, dry run with example, test cases/edge cases

**Behavioral**:
- "Tell me about a challenging and interesting project you did recently"
- Follow-up: "What problems did you encounter?"

#### Tips & Insights

> - Time ran out before implementing optimal solution
> - Interviewer asked for multiple approaches (brute force → optimal)
> - Strong emphasis on test cases and edge cases

**Key Topics**:
- Tree traversal
- LCA (Lowest Common Ancestor)
- Union-Find
- BiMap optimization

---

### Meta RSML OA - 4 Coding Problems - Meta

- **Date**: 2026-01-25
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162571-1-1.html)
- **Position**: Research Scientist ML
- **Round**: Online Assessment (70 min, 4 questions)

#### Questions Asked

**Coding Problems**:

1. **String Case Counter** (Easy)
   - Calculate difference between uppercase and lowercase letter count in string

2. **Scooter Path Optimization** (Medium - Greedy)
   - Start at 0, target at position `target`
   - Scooters along path, each travels 10 units
   - Walk to nearest scooter → ride until empty → repeat
   - Return: total distance traveled by scooter

3. **Matrix Operations** (Medium - Implementation)
   - Apply series of operations: swap rows/cols, reverse rows/cols, rotate clockwise
   - Return final matrix state

4. **Photo Path Reconstruction** (Medium - Graph/Eulerian)
   - Photos as pairs: `[[1,2], [3,2], [4,3]]`
   - Each shows two adjacent stops (order unknown)
   - Reconstruct path: `[1,2,3,4]` (either direction valid)
   - Algorithm: Eulerian path reconstruction

#### Tips & Insights

> - 70 minutes for 4 questions - manage time carefully
> - Questions range Easy to Medium
> - Path reconstruction is essentially Eulerian path problem

**Key Topics**:
- String manipulation
- Greedy algorithms
- Matrix operations
- Graph traversal
- Eulerian path

---

### Anthropic CodeSignal OA - ChatBot Service - Anthropic

- **Date**: 2026-01-25
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162544-1-1.html)
- **Round**: CodeSignal OA

#### Questions Asked

**Coding Problem - ChatBot Service** (NEW question type):
- 4 levels, all instructions visible upfront (unlike previous OAs)
- **First time with performance requirements** (previous OAs only tested correctness)
- Long problem description
- OP scored 3/4 levels perfect

**Key difference from old format**:
- Old: Banking system, employee management - see one level at a time
- New: All 4 levels visible, algorithm efficiency matters

#### Tips & Insights

> - OP has complete 4-question solution available for exchange
> - Prepared test framework with dozens of test cases using Claude
> - Looking to exchange for OpenAI/xAI Research Scientist interview questions
> - Contact: pass.our.coding at gmail

#### Community Discussion

> - This is a **new question format** for Anthropic
> - Multiple users interested in exchanging interview questions
> - Questions about whether this is for ML or SDE role

**Key Topics**:
- System design coding
- Chat service implementation
- Performance optimization
- Multi-level OA

---

### Amazon SDE Intern OA - Amazon

- **Date**: 2026-01-25
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162520-1-1.html)
- **Position**: 2026 Summer Intern
- **Round**: Online Assessment (70 min, 2 questions)

#### Questions Asked

**Coding Problems**:
- 2 coding questions (screenshots in original post)
- 70 minute time limit
- Received 12/16/2025

#### Tips & Insights

> - Limited details - check source for screenshots of actual problems

**Key Topics**:
- Amazon OA format
- Intern interview

---

### Meta VO - LC 1199 + SD + AI Coding - Meta

- **Date**: 2026-01-25
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162453-1-1.html)
- **Position**: Research Scientist ML (New Grad PhD)
- **Round**: Virtual Onsite

#### Questions Asked

**Coding Problem**:
- LC 1199 variant (利口 亿而已 已久久)

**System Design**:
- Design weapon detection system for posts

**AI Coding**:
- Maximum unique string problem

#### Tips & Insights

> - Interview felt good but rejected at HC stage
> - Reason for rejection unclear

#### Community Discussion

> - Confirmed: This is RS ML position
> - Phone screening was skipped - only did 4-question OA before onsite
> - Few new grad PhD面经 posted recently - unclear if actively hiring

**Key Topics**:
- LC 1199
- Content moderation system
- AI coding round

---

### Google R2 挂经 - Graph BFS - Google

- **Date**: 2026-01-24
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162426-1-1.html)
- **Position**: New Grad
- **Round**: R2 (Two rounds)

#### Questions Asked

**Round 1** (Asian/Chinese interviewer):
- Graph problem - build graph + BFS
- Had a typo in BFS, interviewer pointed it out
- Follow-up: Can you optimize the graph building?
  - OP answered: Union-Find
  - Better answer: BiMap based on index

**Round 2** (White male interviewer):
- Coding - solved quickly
- Follow-up: How would you extend to 3D?
- Follow-up: Why BFS instead of DFS? What can BFS optimize?

#### Tips & Insights

> - Rejected 1 week later via phone call from Michigan office
> - No specific feedback given, can reapply after December
> - Even with good R2 performance, no additional interview offered

#### Community Discussion

> - "现在真是太难了" - Market is very difficult
> - Phone call came without scheduling beforehand

**Key Topics**:
- Graph construction
- BFS vs DFS tradeoffs
- Union-Find
- 3D extension

---

### Meta Phone Screen - LC 973 + LC 674 Variant - Meta

- **Date**: 2026-01-24
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162410-1-1.html)
- **Round**: Phone Screen (45 min total)

#### Questions Asked

**Format**: 5 min intro + 35 min coding (2 problems) + 5 min questions

**Problem 1**: LC 973 - K Closest Points to Origin
- Interviewer required heap solution
- Quick select not required

**Problem 2**: LC 3 variant (留思三)

#### Tips & Insights

> - Passed and preparing for onsite
> - 35 minutes for 2 coding problems

**Key Topics**:
- Heap
- K closest points
- Two pointers/sliding window

---

### xAI Take-Home Project - 7 Prompts - xAI

- **Date**: 2026-01-24
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162427-1-1.html)
- **Position**: Software Engineer
- **Round**: Take-Home (4 hours)

#### Questions Asked

**7 Known Prompt Topics**:
1. Twitter Insight Platform - Backend
2. Twitter Insight Platform - MLE
3. Android App
4. Grok Search
5. Frontend
6. Data Analysis
7. RAG (Retrieval-Augmented Generation)

#### Tips & Insights

> - 4-hour time limit is strict
> - "全程vibe coding 不然根本写不完" - AI assistance essentially required
> - Results come ~2 weeks after submission

#### Community Discussion

> - **Success case confirmed**: Passed using "vibe coding" (AI assistance)
> - Completed overnight after receiving prompt
> - Evaluation criteria unclear

**Key Topics**:
- Take-home project
- AI-assisted coding
- Full-stack development
- RAG systems

---

### Google Early Career R1 - LC 2386 K-Sum - Google

- **Date**: 2026-01-21
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162019-1-1.html)
- **Position**: Early Career General Hire
- **Round**: R1 Coding + BQ

#### Questions Asked

**Coding Problem** - LC 2386 variant (Hard):
- Given distinct objects with non-negative weights
- Return k subsets with sum of weights in decreasing order
- OP wrote brute force, couldn't implement max-heap solution

**Behavioral Questions**:
- How did you resolve uncooperative colleagues?
- What did you do without a clear solution? What impact?
- Out of expectations situations at work?
- How did you apply new learnings to work?
- When you didn't reach your goal - why and what did you learn?

#### Tips & Insights

> - This is from LeetCode Weekly Contest 307 - quite difficult
> - BQ interviewer didn't review resume beforehand
> - Interviewer rephrases your answers and takes notes
> - If STAR is incomplete, will ask follow-ups
> - Results came in 3 days

#### Community Discussion

> - "307周赛啊，有点变态了" - This is a hard contest problem
> - Non-negative condition reduces difficulty slightly

**Key Topics**:
- K-Sum problem
- Max heap
- STAR format BQ

---

### Google Early Career VO - Pi Index Matching - Google

- **Date**: 2026-01-23
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162322-1-1.html)
- **Position**: Early Career
- **Round**: Virtual Onsite

#### Questions Asked

**Problem 1**: Meeting Room II (LC 253)

**Problem 2**: Pi Index Matching
- Given Pi as string: `pi = "314159265359"`
- Return list of indexes where `i == pi[i]` (1-based)
- For multi-digit indexes: `i = 456` matches if `pi[454]='4', pi[455]='5', pi[456]='6'`

#### Tips & Insights

> - Unique string matching problem involving Pi digits
> - Need to handle multi-digit index matching

**Key Topics**:
- String matching
- Index manipulation
- Meeting Room II

---

### Meta Phone Screen - List Diff + Monotonic Subarray - Meta

- **Date**: 2026-01-25
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162204-1-1.html)
- **Round**: Phone Screen

#### Questions Asked

**Behavioral** (15 min):
- How do you handle conflict?
- How do you handle cross-org collaboration?

**Problem 1**: List Difference
- Given two lists, find elements in first list but not in second
- Preserve original order

**Problem 2**: LC 674 Variant - Longest Monotonic Subarray with One Break
- Find longest subarray that is monotonically increasing
- **Allow at most one "break"** (one element smaller than previous)
- Example: `[1,3,5,2,4,6]` → break at 2, can join `[1,3,5]` and `[2,4,6]`, length = 6

#### Tips & Insights

> - Passed within hours
> - "感谢国人大哥高抬贵手" - Chinese interviewer was helpful

#### Community Discussion

> - Clarification: Left side doesn't need to be entirely less than right side after break
> - The "break" just means one element is smaller than its predecessor

**Key Topics**:
- Set operations
- Monotonic arrays
- DP with constraint

---

### Meta PE Phone Screen - LC 825 + Top K Words - Meta

- **Date**: 2026-01-21
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162101-1-1.html)
- **Position**: Production Engineer
- **Round**: Phone Screen

#### Questions Asked

**Coding Problems**:
1. LC 825 - Friends Of Appropriate Ages
2. Top N Frequent Words from File
   - Read from file (file not provided, code cannot run)

**Troubleshooting**:
- Website is down - step by step debugging
- Root cause: Disk full
- Deep dive questioning - interviewer keeps digging deeper

#### Tips & Insights

> - PE interviews include troubleshooting scenarios
> - Be prepared to debug production issues systematically

**Key Topics**:
- LC 825
- File processing
- Production troubleshooting
- Disk space issues

---

### xAI Phone Screening + Take-Home - xAI

- **Date**: 2026-01-21
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162077-1-1.html)
- **Round**: Phone Screening (15 min) + Take-Home

#### Questions Asked

**Phone Screening** (15 min):
- Recruiter introduces process
- Self-introduction
- What role do you want? Why?
- Location, RTO 5 days ok?, visa status
- Reverse questions

**Note**: Did NOT ask "challenging project" question (commonly reported elsewhere)

**Take-Home**: 4-hour CodeSignal, 7 prompts to choose from

#### Tips & Insights

> - Screening is quick (15 min) and straightforward
> - "Challenging project" question may not always be asked

**Key Topics**:
- xAI interview process
- Take-home format

---

### xAI Exceptional Engineer Take-Home - xAI

- **Date**: 2026-01-21
- **Source**: [1point3acres](https://www.1point3acres.com/bbs/thread-1162069-1-1.html)
- **Position**: Junior SWE (Exceptional Engineer)
- **Round**: Take-Home (4 hours)

#### Questions Asked

**Format**:
- 4-hour CodeSignal take-home
- 2 weeks to start, once started only 4 hours
- 7 prompts: frontend, backend, ML - choose based on strength
- After submission: 24 hours to upload demo video

**Prompts include**:
- Rate limiter implementation
- RAG system
- Various frontend/backend projects

#### Tips & Insights

> - **AI assistance is essentially required** - impossible to finish otherwise
> - "边撸狗边看短剧做project" - Relaxed atmosphere, let AI do the work
> - Recommended: Claude Code or Gemini Code (need subscription)
> - Total time: ~4h coding + ~4h understanding code & recording demo
> - "四舍五入为马一龙免费打工一天" - Basically a day of free work for Musk
> - Compared to weeks of LeetCode prep for other companies, may actually be less effort

#### Community Discussion

> - Prompts are vague requirements with freedom in implementation
> - Some prompts have unfamiliar SWE concepts
> - Just make sure features work, then understand code for demo
> - Passing leads directly to SF in-person onsite

**Key Topics**:
- Vibe coding
- AI-assisted development
- Demo video preparation
- Rate limiter
- RAG

---
