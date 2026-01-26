# LearnLLM Project Guidelines

This repository contains LLM interview preparation materials, algorithm implementations, and research notes.

## Project Structure

```
LearnLLM/
├── algorithms/       # PyTorch implementations of core LLM components
├── interview/        # Interview prep content (synced from Notion)
│   ├── answers/      # Daily evaluation answers
│   └── keynotes/     # Topic-specific keynotes
├── projects/         # Coding challenge solutions
├── research/         # Research papers and notes
└── resume/           # Resume materials
```

## Content Guidelines

### Interview Materials
- Content is sourced from Notion - use `/notion-sync` to pull updates
- Do not modify content semantics when formatting
- Maintain technical accuracy over simplicity
- Each keynote should be self-contained and interview-ready

### Code Examples
- Use PyTorch for all deep learning code
- Include type hints in function signatures
- Keep implementations minimal and focused on the core concept
- Add docstrings explaining the algorithm, not the code structure

### Markdown Formatting
- Use consistent heading hierarchy (H1 for title, H2 for sections)
- Code blocks must specify language for syntax highlighting
- Tables for comparisons (e.g., GELU vs SwiGLU)
- Use `> quote` for key takeaways or interview summaries

## Notion Sync Workflow

### Pull from Notion
```
/notion-sync <notion-url> ./interview
```

### Push to Notion (limited formatting)
```
/notion-push <file-or-dir> <notion-url>
```

Note: Pushing to Notion has limitations - headings become bold, dividers become unicode lines.

## Research Papers

- Papers are stored in `research/code-llm-2025/papers/`
- Use `/code-llm-trends` skill to track latest developments
- When referencing papers, include arxiv ID or publication venue

## Algorithms Directory

Reference implementations in `algorithms/`:
- `BBPE.py` - Byte-level BPE tokenizer
- `DPO.py` - Direct Preference Optimization
- `FlashAttentionDemo.py` - Flash Attention mechanism
- `GRPO.py` - Group Relative Policy Optimization
- `KVCache.py` - KV Cache for inference
- `MHA.py` - Multi-Head Attention
- `Rope.py` - Rotary Position Embedding

When adding new implementations, follow the existing pattern and naming convention.

## Git Workflow

- Always commit changes after completing a task
- Push to remote after committing to keep local and remote in sync
- Use descriptive commit messages that explain the "why"
