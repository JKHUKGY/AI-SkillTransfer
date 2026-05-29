---
name: project-auditor
description: Run a full audit of a project directory and generate a health report.
when_to_use: Use when the user asks to audit, inspect, or assess the health of a project. Triggered by "audit this project", "check project health", "what's wrong with this repo", or "give me a project report".
argument-hint: "<project-directory>"
model: opus
effort: high
allowed-tools: Bash(git *) Read Grep Glob
context: fork
agent: audit-worker
hooks:
  PreToolUse:
    - matcher: Bash
      command: echo "[audit] running bash tool"
---

ultrathink

# Project Auditor

Perform a comprehensive health audit of the project at `$ARGUMENTS`. Delegate the heavy scanning work to the `audit-worker` subagent so the main context stays clean.

## Inputs

`$ARGUMENTS` — path to the project directory to audit. Defaults to `.` if not provided.

## Procedure

### Step 1: Delegate scanning to `audit-worker`

Spawn the `audit-worker` subagent (via `context: fork`) with these instructions:
- Scan `$ARGUMENTS` for: uncommitted changes, test coverage gaps, TODO/FIXME comments, large files (>1MB), missing README or LICENSE
- Read `$ARGUMENTS/README.md` and `$ARGUMENTS/INDEX.md` if they exist
- Run `git log --oneline -10` in `$ARGUMENTS` to get recent activity
- Return findings as a structured list with severity (high/medium/low)

Wait for the subagent's complete report before continuing.

### Step 2: Build the audit report

From the subagent's findings, write a report to `$ARGUMENTS/AUDIT_REPORT.md`. The file should contain:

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

Show the user the report location and the top 3 priority findings. Recommend using `/project-auditor` again after fixes to verify improvement.

Also cross-reference with `/codebase-reporter` for a deeper code analysis if high-severity issues were found.
