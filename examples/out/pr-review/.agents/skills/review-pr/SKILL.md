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

# Review pull request $ARGUMENTS[0]

Gather context first.

## PR context
- Diff: !`gh pr diff $ARGUMENTS[0]`
- Changed files: !`gh pr diff $ARGUMENTS[0] --name-only`
- Comments: !`gh pr view $ARGUMENTS[0] --comments`

## Steps
1. Read the diff above and identify the intent of the change.
2. For each changed file, check the conventions in [references/checklist.md](references/checklist.md).
3. Run the static collector: `scripts/collect.sh $ARGUMENTS[0]`.
4. Report findings grouped by severity (blocker / nit). Use ${CLAUDE_SKILL_DIR} only for resolving bundled paths.

ultrathink about edge cases before finalizing.
