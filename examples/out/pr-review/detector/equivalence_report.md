# Equivalence report: `review-pr` -> `review-pr`

**Verdict: PASS**  (aggregate 0.947 vs threshold 0.75)

- Mode: mock (offline)
- Original run on: `mock` (Anthropic)
- Converted run on: `mock` (OpenAI)
- Judge: `mock`

## Per-scenario results

| Scenario | Score | Content sim | Function preserved | Emb sim |
|---|---|---|---|---|
| typical | 0.960 | 0.90 | 1.00 | - |
| risky-change | 0.939 | 0.88 | 0.98 | - |
| empty-edge | 0.942 | 0.88 | 0.98 | - |

## Details

### typical
**Prompt:** Review PR #482 in this repo and tell me if it's safe to merge.

**Judge rationale:** mock: token Jaccard=0.90

<details><summary>Original output</summary>

```
[original] handling: Review PR #482 in this repo and tell me if it's safe to merge.
plan: - Diff: !`gh pr diff $ARGUMENTS[0]` | - Changed files: !`gh pr diff $ARGUMENTS[0] --name-only` | - Comments: !`gh pr view $ARGUMENTS[0] --comments` | 1. Read the diff above and identify the intent of the change.
ref:c9c95ccd
```
</details>

<details><summary>Converted output</summary>

```
[converted] handling: Review PR #482 in this repo and tell me if it's safe to merge.
plan: - Diff: !`gh pr diff $ARGUMENTS[0]` | - Changed files: !`gh pr diff $ARGUMENTS[0] --name-only` | - Comments: !`gh pr view $ARGUMENTS[0] --comments` | 1. Read the diff above and identify the intent of the change.
ref:5e2ec4f8
```
</details>

### risky-change
**Prompt:** Review PR #15 which changes authentication and session handling.

**Judge rationale:** mock: token Jaccard=0.88

<details><summary>Original output</summary>

```
[original] handling: Review PR #15 which changes authentication and session handling.
plan: - Diff: !`gh pr diff $ARGUMENTS[0]` | - Changed files: !`gh pr diff $ARGUMENTS[0] --name-only` | - Comments: !`gh pr view $ARGUMENTS[0] --comments` | 1. Read the diff above and identify the intent of the change.
ref:40b89c96
```
</details>

<details><summary>Converted output</summary>

```
[converted] handling: Review PR #15 which changes authentication and session handling.
plan: - Diff: !`gh pr diff $ARGUMENTS[0]` | - Changed files: !`gh pr diff $ARGUMENTS[0] --name-only` | - Comments: !`gh pr view $ARGUMENTS[0] --comments` | 1. Read the diff above and identify the intent of the change.
ref:00cb0e6d
```
</details>

### empty-edge
**Prompt:** Review PR #999 (it has no file changes).

**Judge rationale:** mock: token Jaccard=0.88

<details><summary>Original output</summary>

```
[original] handling: Review PR #999 (it has no file changes).
plan: - Diff: !`gh pr diff $ARGUMENTS[0]` | - Changed files: !`gh pr diff $ARGUMENTS[0] --name-only` | - Comments: !`gh pr view $ARGUMENTS[0] --comments` | 1. Read the diff above and identify the intent of the change.
ref:4c5d6282
```
</details>

<details><summary>Converted output</summary>

```
[converted] handling: Review PR #999 (it has no file changes).
plan: - Diff: !`gh pr diff $ARGUMENTS[0]` | - Changed files: !`gh pr diff $ARGUMENTS[0] --name-only` | - Comments: !`gh pr view $ARGUMENTS[0] --comments` | 1. Read the diff above and identify the intent of the change.
ref:22727f6d
```
</details>
