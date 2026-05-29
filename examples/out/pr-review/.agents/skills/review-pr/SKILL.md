---
name: review-pr
description: Review a pull request for correctness and risk. Use when the user asks
  to review a PR, audit a diff, or check changes before merge.
metadata:
  claude_argument_hint: '[pr-number]'
  claude_arguments: pr_number
  claude_paths: '**/*.py,**/*.ts'
---

> **Conversion note (sub-agent):** In Claude this workflow ran in a forked custom subagent `deep-reviewer`. A matching Codex subagent is generated at `.codex/agents/` when the source agent file is available; ask Codex to spawn it to run this skill.

# Review a pull request

**Inputs:** the user provides a PR number. Review that PR.

## Gather context first
Run these commands and review their output (substitute the PR number):
- `gh pr diff <pr-number>` — the diff
- `gh pr diff <pr-number> --name-only` — changed files
- `gh pr view <pr-number> --comments` — existing comments

## Steps
1. Read the diff and identify the intent of the change.
2. For each changed file, check the conventions in [references/checklist.md](references/checklist.md).
3. Run the static collector: `scripts/collect.sh <pr-number>` (resolve `scripts/` relative to this skill's directory).
4. Report findings grouped by severity (blocker / nit).

Think carefully and step by step about edge cases before finalizing.
