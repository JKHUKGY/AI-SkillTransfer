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

## Behavioral divergence patterns — fix these beyond syntax

These four patterns cause Claude→Codex behavioral mismatch at runtime even after syntax translation. Scan the body for each one and apply the fix.

### Pattern 1 — Working-directory context dependency
**Trigger**: body uses `find`, `ls`, Glob, reads `INDEX.md`, or references relative paths like `references/`, `notes/`, `assignments/`, `communication/` as if they are guaranteed to exist in the current working directory.

**Why it breaks**: Claude implicitly infers whether it is in the right directory and refuses gracefully when not. Codex executes the instructions literally regardless of where it is invoked.

**Fix**: Insert a `## Working Context` block near the top of the body (after any PREPEND_NOTE, before the main procedure). Name the directory structure the skill expects and add an explicit guard:
```
## Working Context
This skill must be run from within a [project type] directory that contains:
- `INDEX.md` — project index
- `references/` — [describe]
- (other expected paths)

If this structure is not present, tell the user which directory to run the skill from and stop. Do not attempt to search or read files.
```

### Pattern 2 — State-dependent steps without fallback
**Trigger**: any step reads from session or instance files (e.g. `meta.json`, `study/<dir>/`, `tmp/sources/`) or refers to "current study", "active session", "loaded materials".

**Why it breaks**: when expected state is absent, both platforms generate unconstrained output. They diverge because nothing pins them to the same content, even though function is technically "preserved".

**Fix**: immediately before or at the step that reads session state, add an explicit early-exit:
```
If [expected file/directory] does not exist:
  Inform the user: "[State] is not set up. To create one, [brief next step]."
  Stop here — do not continue.
```

### Pattern 3 — Passive file-write language
**Trigger**: body says "X should contain…", "update Y with…", "Y should be updated to reflect…" (descriptive or conditional wording around create/write/update operations).

**Why it breaks**: Claude acts on implicit intent; Codex in some contexts describes the action rather than executing it when wording is passive or conditional.

**Fix**: rewrite every file-write instruction as an explicit imperative:
- ❌ "COURSE_INFO.md should be updated with the new data."
- ✅ "Write the following content to `COURSE_INFO.md` (create it if it does not exist): …"
- ✅ "Create `study/<dir>/meta.json` with exactly this content: …"

### Pattern 4 — Cross-skill slash-command references
**Trigger**: body references other skills as `/skill-name` (e.g. "use `/cc-extract-to-md` to convert").

**Fix**: remove the leading slash, keep the skill name as a noun: "use the `cc-extract-to-md` skill to convert".

## Context you are given
- ORIGINAL_BODY: the Claude SKILL.md body to convert.
- DETECTED_SYNTAX: a list of Claude-only constructs found (use as a checklist; ensure none remain).
- PREPEND_NOTE: an optional sub-agent note that must appear at the very top of your output verbatim if non-empty.

Return the converted body only.
