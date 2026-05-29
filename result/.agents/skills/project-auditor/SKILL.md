---
name: project-auditor
description: Run a full audit of a project directory and generate a health report.
  Use when the user asks to audit, inspect, or assess the health of a project. Triggered
  by "audit this project", "check project health", "what's wrong with this repo",
  or "give me a project report".
metadata:
  claude_argument_hint: <project-directory>
---

> **Codex — subagent note:** This skill delegates scanning to the `audit_worker` agent
> (`.codex/agents/audit_worker.toml`). Spawn it explicitly in Step 1 with the project
> path and scanning instructions. Wait for its `FINDINGS` report before continuing.

# Project Auditor

Perform a comprehensive health audit of a project directory. Delegate the heavy scanning work to the `audit_worker` subagent so the main context stays clean.

## Working Context

This skill runs against whichever directory the user specifies. If no path is given, use the current working directory (`.`). Before scanning, verify the target directory exists — if it does not, tell the user and stop.

## Inputs

The user provides a path to the project directory to audit. If no path is given, default to the current working directory.

## Procedure

### Step 1: Delegate scanning to `audit_worker`

Spawn the `audit_worker` agent with these instructions:
- Scan the target directory for: uncommitted changes, test coverage gaps, TODO/FIXME comments, large files (>1MB), missing README or LICENSE
- Read `README.md` and `INDEX.md` in the target directory if they exist
- Run `git log --oneline -10` in the target directory to get recent activity
- Return findings as a structured list with severity (high/medium/low)

Wait for the subagent's complete report before continuing.

### Step 2: Build the audit report

From the subagent's findings, write the following content to `AUDIT_REPORT.md` inside the target directory (create the file):

```markdown
# Project Audit Report
Generated: <timestamp>

## Summary
<overall health: green/yellow/red>

## Findings
<structured list from subagent>

## Recommended Actions
<prioritized list>
```

### Step 3: Surface results

Show the user the report location and the top 3 priority findings. Recommend running `project-auditor` again after fixes to verify improvement.

Also recommend invoking the `codebase-reporter` skill for a deeper code analysis if high-severity issues were found.
