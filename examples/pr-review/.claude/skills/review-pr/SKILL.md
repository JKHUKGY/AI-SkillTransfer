---
name: review-pr
description: Review a pull request for correctness and risk.
when_to_use: Use when the user asks to review a PR, audit a diff, or check changes before merge.
argument-hint: "[pr-number]"
arguments: pr_number
disable-model-invocation: true
user-invocable: true
allowed-tools: Bash(gh:*) Read Grep mcp__github__get_pr
model: opus
effort: high
context: fork
agent: deep-reviewer
paths: "**/*.py,**/*.ts"
shell: bash
---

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
