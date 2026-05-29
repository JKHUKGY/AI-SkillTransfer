# Study Sessions

Self-directed study directory. Each subdirectory is an independent study instance focused on specific materials for in-depth learning. Use `/cc-study-cn` command to start interactive learning.

---

## Directory Structure

Each study instance is a subdirectory in `YYYY-MM-DD-description/` format, containing:

- `meta.json` - Metadata: title, summary, material sources
- `tmp/` - All study-related files
  - `sources/` - Copies of original materials (PDF, fetched web content)
  - `explanations/` - AI-generated explanations
  - `examples/` - Code examples
  - `quizzes/` - Quiz records and results

## Usage

```bash
# Start the study system
/cc-study-cn

# Jump directly to a specific study instance
/cc-study-cn study/2026-03-13-graph-dfs-bfs
```

## Workflow

1. Select course materials (file paths or URLs)
2. AI analyzes materials and creates a study instance
3. **All source materials are copied to `tmp/sources/`** - no need to look elsewhere
4. Interactive learning: explanations, examples, quizzes
5. All generated content saved in `tmp/` subdirectories

## Example Structure

```
study/2026-03-13-graph-dfs-bfs/
├── meta.json
└── tmp/
    ├── sources/
    │   ├── GraphAlgorithmsII_DFS_BFS.pdf
    │   └── visualgo-dfsbfs.md
    ├── explanations/
    │   └── dfs-recursion-vs-iteration.md
    ├── examples/
    │   └── dfs-implementation.c
    └── quizzes/
        └── 2026-03-13-quiz.md
```
