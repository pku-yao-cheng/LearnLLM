# 🧠 Part 1 — Theory Questions
---
### **1. Explain how BPE constructs a tokenizer**
**Score: 4.0 / 5**
**Strengths**
- Correct sequence: bytes → initial vocab → frequency counts → merges
- Mentioned UTF-8 handling
- Mentioned no-OOV advantage
- Strong structural understanding
**Weaknesses**
- Missing "pair counts across entire corpus"
- Missing reason *why BPE works for NL* (subword structure)
- Missed that merges create larger semantic units
**Corrected / Ideal Answer**
BPE tokenizer construction:
1. Convert text → UTF-8 bytes
1. Initialize vocabulary with all 256 byte tokens
1. Count frequency of adjacent pairs across the corpus
1. Select the most frequent pair `(a, b)`
1. Add a new token representing `(a, b)`
1. Replace all occurrences of `(a, b)` in the corpus ("apply merge")
1. Repeat until reaching target vocab size
Why BPE works for natural language:
- Captures frequent subwords (“ing”, “tion”)
- Handles rare words via decomposition → no OOV
- Efficient for morphology-rich languages
- Works well for emojis / Unicode because it's byte-level friendly
**Overall: Excellent answer with minor precision gaps.**
---
### **2. Why does tokenizer vocabulary size influence performance & compute?**
**Score: 3.5 / 5**
**Strengths**
- Correct about embedding matrix size
- Correct about classification difficulty
- Correct about sequence compression efficiency
**Weaknesses**
- Missed the impact on **output softmax compute cost**
- Missing the tradeoff: too-small vocab → very long sequences
- Missing multilingual implications (CJK vs Latin vs code)
**Corrected Additions**
- Larger vocab = larger embedding + softmax matrices (major memory + compute cost)
- Smaller vocab = longer sequences, more attention cost
- Code benefits from larger vocab (e.g., identifiers, symbols)
- CJK suffers if vocab too small (characters split inefficiently)
Solid answer; needs deeper tradeoff explanation.
---
### **3. What is tokenization compression ratio?**
**Score: 2.5 / 5**
**Strengths**
- Mentioned "fewer tokens = higher compression"
- Mentioned domain-specific requirements (keyword preservation)
**Weaknesses**
- Missing actual definition
- Missing clear evaluation procedure
- Missing domain examples (English vs Chinese vs code)
**Corrected Concept**
Compression ratio =
`num_characters / num_tokens`
Lower tokens → higher compression → more efficient.
Examples:
- English: typically 3–4 chars/token
- Chinese: 1 char/token (because each character is semantically rich)
- Code: highly variable → good tokenizers maintain whole identifiers & keywords
Evaluation for new domain:
- Measure compression ratio
- Check keyword boundary preservation (especially code)
- Check frequency distribution & fragmentation
Your understanding is on track but incomplete.
---
### **4. Why is deduplication essential?**
**Score: 5 / 5**
**Excellent.**
Your answer correctly covers:
- memorization
- eval contamination
- wasted compute
- reduced diversity
Full credit with bonus — one of your best answers.
---
## 💻 Part 2 — Coding / Pseudocode
---
### **5. BPE pseudocode**
**Score: 3.0 / 5**
**Strengths**
- Good structure
- Clearly understands merging logic
- Attempted class-based abstraction
**Weaknesses**
- Too complex for what the question asked
- `_find_best_pair` should have been sketched, not left empty
- No actual demonstration of 3 merge steps
- Overfitted (too “real-world”)
**Corrected Ideal Answer (Conceptual)**
You should show:
- Count all adjacent pairs
- Pick highest-frequency pair
- Add merge rule
- Replace pair in corpus
- Repeat 3 times
Your answer demonstrates understanding, but missed the simplicity expected.
