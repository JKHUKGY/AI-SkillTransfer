---
name: codebase-reporter
description: Generate a structured snapshot report of the current codebase — file stats, recent commits, open TODOs, and dependency summary. Designed for automation pipelines; not intended for direct user invocation.
model: sonnet
effort: medium
disable-model-invocation: false
user-invocable: false
paths:
  - "**/*.py"
  - "**/*.ts"
  - "**/*.md"
shell: bash
---

# Codebase Reporter

Generate a structured codebase snapshot. This skill is called by other skills (e.g. `project-auditor`) — it is not meant to be invoked directly by users.

## Inputs

No arguments. Operates on the current working directory.

## Procedure

### Step 1: Collect raw data

Run the following commands to gather codebase facts:

Recent commits:
!`git log --oneline -10 2>/dev/null || echo "not a git repo"`

File counts by extension:
!`find . -name "*.py" -o -name "*.ts" -o -name "*.md" | grep -v node_modules | grep -v .git | sort | uniq -c | sort -rn | head -20`

Open TODOs:
!`grep -rn "TODO\|FIXME\|HACK\|XXX" --include="*.py" --include="*.ts" . 2>/dev/null | grep -v node_modules | head -20`

### Step 2: Read INDEX.md

Read `INDEX.md` in the current directory if it exists. Extract the project description and directory structure summary.

### Step 3: Assemble the report

Write a `CODEBASE_REPORT.md` to the current directory. It should contain:

```markdown
# Codebase Snapshot
Generated: <timestamp>

## Recent Activity (last 10 commits)
<git log output>

## File Distribution
<file count table>

## Open TODOs (<count>)
<todo list>

## Index Summary
<extracted from INDEX.md, or "No INDEX.md found">
```

### Step 4: Return summary

Output a one-paragraph summary of the report for the calling skill to use. Do not display the full report — just the key numbers (total files, open TODOs count, last commit date).

For detailed analysis of specific files, the calling skill should invoke `/project-auditor` or `/code-review-teacher`.
