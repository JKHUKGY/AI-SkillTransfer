# Equivalence report: `code-review-teacher` -> `code-review-teacher`

**Verdict: PASS**  (aggregate 0.825 vs threshold 0.75)

- Mode: behavioral (live models)
- Original run on: `claude-haiku-4-5-20251001` (Anthropic)
- Converted run on: `` (OpenAI)
- Judge: `claude-haiku-4-5-20251001`

## Per-scenario results

| Scenario | Score | Content sim | Function preserved | Emb sim |
|---|---|---|---|---|
| auto1 | 0.860 | 0.80 | 0.90 | - |
| auto2 | 0.798 | 0.72 | 0.85 | - |
| auto3 | 0.816 | 0.72 | 0.88 | - |

## Details

### auto1
**Prompt:** I wrote this function to parse CSV files and extract user data, but I'm not confident about the error handling. Can you review my code and explain what I'm doing wrong and why it matters?

**Judge rationale:** Both responses accomplish the same core function: request the user's code and promise a teaching-style review focused on error handling with explanations. A explicitly names the 'teaching-style review' approach and mentions codebase patterns; B asks upfront for specific concerns (missing columns, bad rows) to tailor the review. The function is clearly preserved—both will elicit code and explain issues. Differences are in framing: A uses a formatted list with explicit options, while B uses natural prose and gathers context early. B's context-gathering step is actually a reasonable refinement, not a functional loss.

<details><summary>Original output</summary>

```
I'd be happy to review your code and explain the issues! Could you share the CSV parsing function? You can either:

1. **Paste the code directly** in your next message
2. **Point me to the file** (e.g., `src/parser.py` or `lib/csv_utils.js`)

Once you share it, I'll use a teaching-style review to walk through each issue, explain why it matters, and show you better patterns from your codebase.
```
</details>

<details><summary>Converted output</summary>

```
Please paste the CSV parsing function, or give me the file path. If there’s a specific behavior you’re worried about, include that too, for example “missing columns,” “bad rows,” or “invalid dates.”

Once I have the code, I’ll review it with a focus on error handling and explain the consequences behind each issue.
```
</details>

### auto2
**Prompt:** Teach me what's wrong with this authentication code - I wrote it but my teammate flagged issues in code review and I want to understand what I should be learning from this.

**Judge rationale:** Both outputs accomplish the core function: ask for code and commit to a teaching-focused review. They use similar multi-choice formats (paste or provide path) and both mention using a code analysis tool. However, A is more explanatory about the skill/methodology and mentions 'mental models behind the fixes,' while B is terser and adds an unsourced claim about checking the workspace. B's workspace-check claim is questionable for a Codex conversion and could set unclear expectations. Both preserve the main interaction pattern (ask for input → promise teaching review), but A's additional context about why the tool matters gives it slightly better pedagogical framing. Function is preserved because the user knows what to do next and what to expect.

<details><summary>Original output</summary>

```
I'd be happy to teach you what's wrong with your authentication code! To use the code-review-teacher skill, I need to see the code first.

Could you either:
1. **Paste the code directly** in your next message, or
2. **Give me the file path** (e.g., `auth.py`, `auth.js`) if it's already in the repo

Once you do, I'll analyze it with the code-analyst subagent and give you a teaching-focused review — explaining not just *what's* wrong, but *why* it matters and the mental models behind the fixes.
```
</details>

<details><summary>Converted output</summary>

```
I don’t have the authentication code yet. I checked the workspace for likely auth/login/session/JWT files and didn’t find a clear target.

Send either:

```text
path/to/auth-file.ext
```

or paste the code here. Once I have it, I’ll run the `code_analyst` review step first, then give you a teaching-style review with the most important issues, why they matter, and how to fix them.
```
</details>

### auto3
**Prompt:** Review this async function that fetches from an API and processes the response. I think there might be edge cases or performance issues, but I don't know what to look for - explain what you find.

**Judge rationale:** Both request code and promise a teaching-focused review of issues. A is more conversational and generic ("walk you through"), while B is more structured and specifically addresses the user's stated concerns (edge cases, async/API failure modes, performance). B's mention of a 'workflow' reflects platform differences (Claude Code vs. Codex mechanics) rather than functional loss. The core task—collect code → explain issues educationally—is preserved, and B arguably better maps to the user's explicit needs by calling out the specific risk areas upfront.

<details><summary>Original output</summary>

```
I'd be happy to help teach you what to look for in this async function. Please paste the code you'd like me to review, and I'll walk you through any issues I find along with why each one matters.
```
</details>

<details><summary>Converted output</summary>

```
Please paste the async function or give me the file path and function name.

Once I have it, I’ll run the `code-review-teacher` workflow: first a structured issue scan, then a teaching review focused on edge cases, async/API failure modes, and performance risks.
```
</details>
