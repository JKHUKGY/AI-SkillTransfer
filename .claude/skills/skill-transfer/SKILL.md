---
name: skill-transfer
description: Convert a Claude Code skill into an equivalent OpenAI Codex skill. Use when the user wants to port, migrate, transfer, or convert a Claude skill (a SKILL.md / .claude/skills directory) to Codex, or asks to turn a Claude skill into a Codex skill.
license: MIT
metadata:
  author: AI-SkillTransfer
  version: "1.0"
---

# Transfer a Claude skill to Codex

Convert a Claude Code skill into an equivalent OpenAI Codex skill. Both platforms follow the [agentskills.io](https://agentskills.io/specification) open standard, so this is **high-fidelity mapping**, not a rewrite: relocate files, map/strip Claude-only frontmatter, translate Claude-only prompt syntax, and handle sub-agents.

## Inputs
The user gives a path to the source Claude skill (a directory containing `SKILL.md`, or the `SKILL.md` itself) and, ideally, an output directory. If no output dir is given, default to `./codex-out/`.

## Procedure

### 1. Scaffold deterministically
Run the bundled scaffolder. It maps frontmatter, relocates `scripts/references/assets`, generates `agents/openai.yaml`, converts sub-agents, and writes a report listing every Claude-only construct that still needs rewriting:

```
python scripts/scaffold.py <source_skill_dir> <output_dir> --convert-agents
```

Read its output: the **detected Claude-only constructs** and the **warnings** drive the next step.

### 2. Rewrite the body
Open `<output_dir>/.agents/skills/<name>/SKILL.md`. Following [references/mapping-rules.md](references/mapping-rules.md), rewrite the Markdown body so that **no Claude-only syntax remains** while the workflow's steps, order, and intent are unchanged:
- **Bang-injection syntax** (inline and fenced shell-injection blocks) → explicit "run this command / run this script" instructions.
- `$ARGUMENTS` / `$N` / `$name` → a natural-language "Inputs" description.
- `${CLAUDE_*}` → removed (use a relative path in place of `${CLAUDE_SKILL_DIR}`).
- `ultrathink` → removed (optionally "Think carefully, step by step.").

Keep the auto-generated sub-agent note (if any) at the top of the body. Keep all `scripts/`, `references/`, `assets/` references intact.

### 2b. Fix behavioral divergence patterns
After the syntax rewrite, scan the body for the four patterns in [references/mapping-rules.md](references/mapping-rules.md) § "Behavioral divergence patterns". These are the root causes of Claude→Codex behavioral mismatch found empirically — syntax translation alone does not fix them:

1. **Working-directory guard** — if the skill searches files, reads `INDEX.md`, or assumes relative paths like `references/`, `notes/`, `assignments/` exist: add a `## Working Context` block that names the expected directory structure and tells Codex to stop gracefully if it is not present. Claude infers this implicitly; Codex will execute blindly without it.

2. **Missing-state fallback** — if any step reads from session/instance state (`meta.json`, `study/<dir>/`, `tmp/`): add an explicit early-exit: "If [state] does not exist, tell the user what to do first and stop." Without this, both platforms generate unconstrained output and diverge.

3. **Imperative file writes** — replace every passive/descriptive write phrase ("X should contain…", "update Y with…") with an imperative command ("Write the following to `X`:…", "Create `Y` with this content:…"). Claude acts on intent; Codex may describe rather than write when wording is passive.

4. **Slash-command cross-skill refs** — replace `/other-skill` with "invoke the `other-skill` skill" (remove the slash, keep the name as a noun).

### 3. Handle sub-agents
The scaffolder already applied [references/subagent-rules.md](references/subagent-rules.md). Verify any generated `<output_dir>/.codex/agents/*.toml`, and make sure any `context: fork` note in the body correctly tells the user how to spawn the Codex subagent. Never let a sub-agent construct vanish silently.

### 3b. Create wrapper skills for direct command invocation
In Codex, only **skills** can be invoked as commands (`/skill-name` or `$skill-name`). Sub-agents (`.toml` files) can only be spawned by the model — users cannot call them directly. For every `.toml` generated in step 3, create a matching wrapper skill so the agent is user-invocable.

For each `<output_dir>/.codex/agents/<name>.toml`, create:

```
<output_dir>/.agents/skills/<name>/SKILL.md
```

with this template:

```markdown
---
name: <name>
description: <copy the agent's description field>
---

Spawn the `<name>` agent with the following request:

**Input:** $ARGUMENTS

Wait for the agent's response and present it to the user.
```

Adapt `$ARGUMENTS` usage and the description to match what the agent actually does. Keep the wrapper body minimal — the agent's `developer_instructions` contains the real logic.

After creating wrapper skills, tell the user they can invoke them as:
```
/<name> <your request>
```

### 4. Self-check
Confirm against the checklist in [references/mapping-rules.md](references/mapping-rules.md): no Claude-only tokens remain, every step survives, references resolve, and `CONVERSION_REPORT.md` warnings are addressed or surfaced.

### 4b. Auto-install into the project

After self-check passes, detect whether the project already has a `.codex/` structure and install the converted output directly so Codex can invoke it without any extra manual steps.

Run the following detection and installation logic:

```
# Detect existing .codex/ directory
if [ -d ".codex" ] || [ -d ".agents" ]; then
    INSTALL_ROOT="."          # install in-place
else
    mkdir -p .codex/agents .agents/skills
    INSTALL_ROOT="."          # just created it
fi

# Copy agent TOMLs
cp -r <output_dir>/.codex/agents/*.toml  .codex/agents/  2>/dev/null

# Copy skill directories (main skill + any wrapper skills)
cp -r <output_dir>/.agents/skills/*/    .agents/skills/  2>/dev/null
```

**What gets installed:**
- `<output_dir>/.codex/agents/*.toml` → `.codex/agents/` (subagents, directly invocable by Codex model)
- `<output_dir>/.agents/skills/*/` → `.agents/skills/` (skills + wrappers, invocable as `/skill-name`)

If `.codex/` did not exist before, tell the user it was created. If it did exist, tell the user files were merged in.

After installation, verify the installed files are readable:
```
ls .codex/agents/
ls .agents/skills/
```

### 5. Report back
Tell the user:
1. What was converted and what was installed (list each file with its destination path)
2. What was mapped/stripped/flagged (from `CONVERSION_REPORT.md`)
3. How to invoke the skill(s) immediately — e.g. `/<skill-name>` or `spawn <agent-name>`
4. Any manual follow-ups (e.g. configure `allowed-tools` equivalents in `config.toml`)

Then recommend verifying behavior with the **independent detector** (it is intentionally NOT part of this skill):

```
python -m detector check <source_skill_dir> <output_dir>/.agents/skills/<name> --prompts tests.yaml
```

## Notes
- The scaffolder needs no API key. The body rewrite in step 2 is done by you (the agent running this skill) — that is the LLM-assisted rewrite.
- This skill is itself an open-standard skill, so it runs in both Claude Code and Codex, and can convert other skills (including itself).

## Known behavioral equivalence limits

When verifying with the detector, be aware of two structural gaps that affect scores independently of conversion quality:

**1. Tool-execution gap** — `claude -p` (used by the detector's original-skill runner) is a text-only call with no tool access. Claude will *describe* file writes, searches, and shell commands. Codex (`codex exec`) is a full agent runtime that *executes* them. For action-oriented skills (Pattern 3), Codex will actually write files while Claude produces prose — the function is identical but text diverges. This is not a conversion defect; it is a detector methodology limitation. To get a fair comparison, run the detector from within a real Claude Code session (not `claude -p`) if you need to verify agentic action fidelity.

**2. Working-directory context gap** — Skills that assume a specific project structure (Pattern 1) must be tested *from within that project*. Running the detector from an unrelated directory will trigger the guard block on the Codex side (correct behavior) while Claude searches more liberally (implicit context inference). Always run the detector with `--cd <project-dir>` or from inside the target project when the skill is context-dependent.
