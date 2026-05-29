---
name: codebase-reporter
description: Generate a structured snapshot report of the current codebase — file
  stats, recent commits, open TODOs, and dependency summary. Designed for automation
  pipelines; not intended for direct user invocation.
metadata:
  claude_user_invocable: 'false'
  claude_paths: '[''**/*.py'', ''**/*.ts'', ''**/*.md'']'
---

# Codebase Reporter

Generate a structured codebase snapshot. This skill is called by other skills (e.g. `project-auditor`) — it is not meant to be invoked directly by users.

## Working Context

This skill operates on the current working directory. Before collecting data, verify the directory is a project (contains at least one source file or a README). If `INDEX.md` does not exist, note that in the report but continue — it is optional.

## Inputs

No arguments. Operates on the current working directory.

## Procedure

### Step 1: Collect raw data

Run each of the following commands using the Bash tool and capture their output:

**Recent commits** — run:
```
git log --oneline -10 2>/dev/null || echo "not a git repo"
```

**File counts by extension** — run:
```
find . -name "*.py" -o -name "*.ts" -o -name "*.md" | grep -v node_modules | grep -v .git | sort | uniq -c | sort -rn | head -20
```

**Open TODOs** — run:
```
grep -rn "TODO\|FIXME\|HACK\|XXX" --include="*.py" --include="*.ts" . 2>/dev/null | grep -v node_modules | head -20
```

### Step 2: Read INDEX.md

Read `INDEX.md` in the current directory if it exists. Extract the project description and directory structure summary. If it does not exist, record "No INDEX.md found" for the report.

### Step 3: Assemble the report

Write the following content to `CODEBASE_REPORT.md` in the current directory (create the file):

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

Output a one-paragraph summary for the calling skill. Include only key numbers: total files, open TODOs count, last commit date. Do not display the full report body.

For detailed analysis of specific files, the calling skill should invoke the `project-auditor` or `code-review-teacher` skill.
