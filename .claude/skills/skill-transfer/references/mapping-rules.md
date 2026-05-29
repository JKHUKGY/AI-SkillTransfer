# Mapping rules: Claude skill → Codex skill

The scaffolder handles frontmatter and files deterministically. Your job (the agent) is the **body rewrite**: translate Claude-only prompt syntax into Codex-idiomatic instructions **without changing what the skill does**.

## Golden rule
Preserve the workflow's steps, intent, and ordering. Do not add, drop, or reorder steps. Translate mechanics, not meaning.

## Frontmatter (already done by the scaffolder — for reference)
- `name`, `description` → kept (`when_to_use` merged into `description`).
- `disable-model-invocation: true` → `agents/openai.yaml` → `policy.allow_implicit_invocation: false`.
- `argument-hint`, `arguments`, `paths`, `user-invocable` → recorded in `metadata` (no Codex equivalent) + warned.
- `allowed-tools` → not a Codex skill field; tool/permission policy lives in `config.toml`; MCP entries (`mcp__server__tool`) → `openai.yaml` `dependencies.tools`. Configure manually.
- `model`, `effort`, `hooks`, `shell` → stripped (handled via sub-agent / config / body rewrite).

## Body rewrite — translate these Claude-only constructs
| Claude construct | What it did | Rewrite to |
|---|---|---|
| `` !`<cmd>` `` (inline) / ```` ```! ```` (block) | Ran a shell command at preprocess time and spliced output into the prompt | An explicit instruction telling Codex to run the command itself (e.g. "Run `git diff HEAD` and review the output"), or to execute a bundled `scripts/` helper. **No `` !`...` `` may remain.** |
| `$ARGUMENTS`, `$ARGUMENTS[N]`, `$N` | Positional argument substitution | A short natural-language "Inputs" line (e.g. "The user provides a PR number; review that PR.") |
| `$name` | Named argument (with `arguments` frontmatter) | Same — describe the input in prose |
| `${CLAUDE_SESSION_ID}`, `${CLAUDE_EFFORT}` | Claude runtime vars | Remove |
| `${CLAUDE_SKILL_DIR}` | Skill root path | Use a relative path from the skill root instead |
| `ultrathink` | Request deeper reasoning | Remove the keyword; optionally add "Think carefully, step by step." |

## Keep intact
- Relative references to `scripts/…`, `references/…`, `assets/…` — those files travel with the skill.
- The section structure and the substantive instructions.

## Behavioral divergence patterns — scan for these and fix

These three patterns consistently cause Claude→Codex behavioral divergence at runtime. After the syntax rewrite, check for each one.

### Pattern 1 — Working-directory context dependency
**Trigger**: body uses `find`, `ls`, `Glob`, reads `INDEX.md`, or references relative paths like `references/`, `notes/`, `assignments/`, `communication/` as if they are guaranteed to exist.

**Why it breaks**: Claude implicitly infers from context whether it is in the right directory and refuses gracefully when not. Codex follows instructions literally and executes regardless.

**Fix**: Add a `## Working Context` block near the top of the converted body:
```
## Working Context
This skill must run from within a [describe project type] directory that contains:
- `INDEX.md` — project index  
- `references/` — [what it holds]
- (other expected paths)

**If this structure is not present**: tell the user which directory to run the skill from and stop. Do not attempt to search or read files.
```

### Pattern 2 — State-dependent skills with no fallback
**Trigger**: body reads from session/instance files (e.g. `study/<instance>/meta.json`, `tmp/sources/`), or refers to "current study", "active session", "loaded materials", "existing [X]".

**Why it breaks**: Both platforms generate unconstrained output when state is absent, but they diverge because nothing pins them to the same content. Function is preserved but output is incomparable.

**Fix**: At the step that reads session state, add an explicit early-exit fallback:
```
If [expected state / directory / file] does not exist:
  Tell the user: "[State] is not set up. To create one, [brief instruction]."
  Stop here — do not proceed.
```

### Pattern 3 — Passive file-write language
**Trigger**: body says "the file should contain…", "update X with…", "X.md should be updated to reflect…" (descriptive/conditional wording around create/write operations).

**Why it breaks**: Claude acts on implicit intent; Codex in some execution contexts describes rather than writes when the instruction is passive.

**Fix**: Rewrite every file-write instruction as an explicit imperative command:
- ❌ "The COURSE_INFO.md should be updated with the new schedule."
- ✅ "Write the following content to `COURSE_INFO.md` (create it if it doesn't exist): …"
- ✅ "Create `study/<dir>/meta.json` with this exact content: …"

### Pattern 4 — Cross-skill slash-command references
**Trigger**: body references other skills via `/other-skill` syntax (e.g. "use `/cc-extract-to-md` to…").

**Why it breaks**: `/skill-name` is Claude Code invocation syntax. Codex users invoke skills differently.

**Fix**: Rewrite as: "invoke the `other-skill` skill" or "run the `other-skill` capability" — remove the leading slash, keep the skill name as a noun.

## Self-check before finishing
1. No `` !`…` `` or ```` ```! ```` blocks remain.
2. No `$ARGUMENTS` / `$N` / `$name` / `${CLAUDE_*}` tokens remain.
3. Every original step is still present and in order.
4. Bundled file references still resolve.
5. Working-directory-dependent skills have a `## Working Context` guard block.
6. State-dependent steps have explicit fallback instructions when state is absent.
7. All file-write instructions are imperative ("Write X to Y:"), not descriptive.
8. Slash-command cross-skill references (`/skill-name`) replaced with noun form.
9. The `CONVERSION_REPORT.md` warnings have been addressed or surfaced to the user.
