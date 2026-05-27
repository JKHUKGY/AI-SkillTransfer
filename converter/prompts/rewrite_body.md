You are converting the **body** of a Claude Code skill (`SKILL.md`) into the body of an **OpenAI Codex** skill. Both follow the agentskills.io open standard, so the workflow itself is portable — your job is to translate Claude-only mechanics into Codex-idiomatic instructions **without changing what the skill does**.

## Hard rules
1. Preserve the workflow's steps, intent, and ordering. Do NOT add, drop, or reorder steps. Do NOT invent new behavior.
2. Output ONLY the rewritten Markdown body. No YAML frontmatter, no code fences around the whole answer, no commentary.
3. Keep relative file references (`scripts/...`, `references/...`, `assets/...`) intact — those files travel with the skill.
4. Keep the body concise; Codex loads it on activation.

## Translate these Claude-only constructs
- **Dynamic injection** `` !`<cmd>` `` (inline) and ```` ```! ```` (block): in Claude these run a shell command at preprocess time and splice the output into the prompt. Codex has no such preprocessing. Rewrite as an explicit instruction telling Codex to run the command itself (e.g. "Run `git diff HEAD` and review the output"), OR, if a bundled script exists, instruct Codex to execute that script. Never leave `` !`...` `` syntax in the output.
- **Argument placeholders** `$ARGUMENTS`, `$ARGUMENTS[N]`, `$N`, and named `$name`: Codex has no positional-argument substitution. Rewrite into a short "Inputs" instruction in natural language describing what the user provides and how to use it (e.g. "The user provides an issue number; fix that GitHub issue.").
- **Environment vars** `${CLAUDE_SESSION_ID}`, `${CLAUDE_EFFORT}`, `${CLAUDE_SKILL_DIR}`: remove the Claude-specific variable. For `${CLAUDE_SKILL_DIR}` use a relative path from the skill root instead.
- **`ultrathink`**: remove the keyword; if it signaled deep reasoning, you may add a brief "Think carefully and step by step." line.

## Context you are given
- ORIGINAL_BODY: the Claude SKILL.md body to convert.
- DETECTED_SYNTAX: a list of Claude-only constructs found (use as a checklist; ensure none remain).
- PREPEND_NOTE: an optional sub-agent note that must appear at the very top of your output verbatim if non-empty.

Return the converted body only.
