# AI-SkillTransfer

Convert a **Claude Code skill** into an **OpenAI Codex skill**, and **independently verify** the conversion preserves behavior.

> **In Claude Code:** `/what-is-this` · `/how-it-works` · `/quickstart`

Built with an engineering process: requirements research → solution research → comparison → implementation → docs. The research that grounds the design lives in [`docs/`](docs/) (downloaded official docs) and [`research/`](research/) (analysis). The reasoning is in [`METHODOLOGY.md`](METHODOLOGY.md).

## 简介

Claude Code 和 OpenAI Codex 都遵循 [agentskills.io](https://agentskills.io/specification) 开放标准，skill 就是一个带 `SKILL.md` 的目录。两者标准字段完全兼容，但 Claude 引入了一批 Codex 不支持的私有扩展（`$ARGUMENTS`、bang-injection、`${CLAUDE_*}` 环境变量、`ultrathink`、子 Agent 等）。

**AI-SkillTransfer 的工作**：把这些私有扩展精确映射或翻译掉，让 skill 在 Codex 里能跑起来，功能不变，并用独立检测器验证。

核心流程：`Scaffold（确定性映射）→ Body Rewrite（LLM 语义翻译）→ Behavioral Fix（4 类发散模式）→ Auto-install → 行为等价检测`

## Why this is tractable

Claude and Codex skills both implement the same [`agentskills.io`](https://agentskills.io/specification) open standard — a directory with `SKILL.md` (YAML `name`+`description` + Markdown body) plus optional `scripts/ references/ assets/`. So conversion is **high-fidelity mapping**, not a rewrite. The work is: relocate files, map/strip Claude-only frontmatter, translate Claude-only prompt syntax, and handle the (non-isomorphic) sub-agent model. See [`research/concepts-comparison.md`](research/concepts-comparison.md).

## Repository layout

```
skills/skill-transfer/   # THE CONVERSION SKILL (SKILL.md) — the primary deliverable
docs/            # Official Claude + Codex docs, downloaded as the project's factual base
research/        # requirements.md, concepts-comparison.md, conversion-strategy.md
converter/       # Engine behind the skill: deterministic scaffolding + optional LLM rewrite (also a standalone CLI)
detector/        # INDEPENDENT behavioral equivalence checker (zero converter imports)
examples/        # A sample Claude skill + its finished converted output + sample prompts
tests/           # Offline tests for the deterministic parts of both tools
METHODOLOGY.md   # The "why": design decisions and trade-offs
```

## The conversion skill

The conversion capability is packaged as an open-standard Agent Skill at [`skills/skill-transfer/`](skills/skill-transfer/) — a `SKILL.md` playbook plus bundled `scripts/` and `references/`. Because it follows the agentskills.io standard, it runs in **both** Claude Code and Codex (and can convert itself).

Install it (personal scope) and invoke it:

```bash
# Claude Code:  cp -r skills/skill-transfer ~/.claude/skills/   then /skill-transfer
# Codex:        cp -r skills/skill-transfer ~/.agents/skills/   then /skills or $skill-transfer
```

When run, the skill (1) calls its scaffolder for the deterministic parts, then (2) the host agent rewrites the body per [`references/mapping-rules.md`](skills/skill-transfer/references/mapping-rules.md) — that is the LLM-assisted rewrite, performed by whichever model is running the skill, so no API key is required. The `converter/` CLI below is the same engine for automation/CI.

## Install

```bash
pip install -r requirements.txt
```

`pyyaml` is enough for the deterministic / offline paths. `openai` + `anthropic` are only needed for the LLM-backed features (live conversion rewrite and behavioral detection).

## Converter — Claude skill → Codex skill

```bash
# LLM-assisted rewrite (idiomatic Codex output). Needs OPENAI_API_KEY.
python -m converter convert examples/pr-review/.claude/skills/review-pr out/ --convert-agents

# Deterministic scaffolding only — no model calls (great for inspection / CI).
python -m converter convert examples/pr-review/.claude/skills/review-pr out/ --offline --convert-agents
```

Output is a drop-into-repo Codex bundle:

```
out/
  .agents/skills/<name>/SKILL.md         # converted skill (+ copied scripts/references/assets)
  .agents/skills/<name>/agents/openai.yaml  # policy (implicit-invocation), MCP deps
  .codex/agents/<x>.toml                 # converted sub-agents, if any
  CONVERSION_REPORT.md / conversion_report.json   # what was mapped / stripped / flagged
```

What it handles: `name` normalization; `when_to_use` merged into `description`; `disable-model-invocation` → `openai.yaml policy.allow_implicit_invocation`; non-portable fields (`argument-hint`, `arguments`, `paths`, `user-invocable`) recorded in `metadata` with warnings; `allowed-tools` MCP entries → `dependencies.tools`; Claude-only body syntax (`` !`cmd` ``, `$ARGUMENTS/$N/$name`, `${CLAUDE_*}`, `ultrathink`) rewritten by the LLM pass; and sub-agents (`context: fork` + `.claude/agents/*.md`) converted or flagged. Nothing is dropped silently.

Flags: `--offline` (skip LLM), `--model gpt-5.4`, `--convert-agents` (also convert nearby `.claude/agents/*.md`).

## Detector — verify the conversion (independent)

The detector is a **separate tool you run yourself**. It does not import the converter. It runs both skills on the same prompts and judges whether outputs are equivalent.

```bash
# Behavioral check. Needs ANTHROPIC_API_KEY (original) + OPENAI_API_KEY (converted + judge).
python -m detector check \
    examples/pr-review/.claude/skills/review-pr \
    out/.agents/skills/review-pr \
    --prompts examples/sample_prompts.yaml \
    --threshold 0.75 --embeddings --report-dir out/detector

# Fully offline plumbing self-check (deterministic runners + judge):
python -m detector check \
    examples/pr-review/.claude/skills/review-pr \
    out/.agents/skills/review-pr --mock --n-auto 3
```

It prints `PASS`/`FAIL` (and exits non-zero on FAIL) plus per-scenario scores, and writes a Markdown+JSON report. Scoring blends `function_preserved` (weighted higher) and `content_similarity`, with optional embedding cross-check. Provide your own prompts via `--prompts`, or let it auto-generate them from the skill description.

> `--mock` is for offline plumbing checks only: it uses crude token overlap, so a legitimately reworded conversion will score **low** under mock. That mismatch is the whole reason the real detector judges **behavior with an LLM** rather than comparing text — only live models (with both API keys) produce a meaningful verdict.

## Tests (offline, no keys)

```bash
python tests/test_converter.py
python tests/test_detector.py
# or, if you have pytest:  pytest tests/
```

## Limitations

The detector approximates "running a skill" by injecting its instructions into the system prompt — it does not replicate the full Claude Code / Codex runtime (tool execution, filesystem, sub-agent orchestration). It answers "is the content similar and the main function preserved", not "byte-identical". Behavioral checks are non-deterministic; the judge runs at temperature 0 and reports keep raw outputs for manual review. See [`METHODOLOGY.md`](METHODOLOGY.md) §6.
