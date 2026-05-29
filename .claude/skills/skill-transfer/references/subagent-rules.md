# Sub-agent handling rules

Claude and Codex sub-agents are **not isomorphic**:

| | Claude subagent | Codex subagent |
|---|---|---|
| File | `.claude/agents/<name>.md` (Markdown + frontmatter) | `.codex/agents/<name>.toml` (TOML) |
| Body/prompt | Markdown body | `developer_instructions` |
| Model | `model: opus/sonnet/haiku/inherit` | `model = "gpt-…"` |
| Effort | `effort` | `model_reasoning_effort` |
| Tools/perm | `tools`/`disallowedTools`/`permissionMode` | `sandbox_mode` (+ config.toml) — NOT 1:1 |
| Invocation | Task/Agent tool; skill `context: fork` auto-runs in subagent | only spawned on **explicit user request** |
| Built-ins | `Explore`, `Plan`, `general-purpose` | `default`, `worker`, `explorer` |

## Decision table (the scaffolder applies this; verify the result)
| Input | Action |
|---|---|
| Skill has no `context: fork` | Plain conversion, no sub-agent artifact. |
| `context: fork` + `Explore` | Plain Codex skill + a top-of-body note: "Codex doesn't auto-fork; to isolate/parallelize, ask Codex to spawn an `explorer` subagent to run this skill." |
| `context: fork` + `general-purpose` | Same note, suggest `worker`/`default`. |
| `context: fork` + custom `agent: X` (with `.claude/agents/X.md`) | Convert that file to `.codex/agents/X.toml` (body→`developer_instructions`, model/effort mapped, permissions warned), add a body note. |
| Other `.claude/agents/*.md` (with `--convert-agents`) | Batch-convert to TOML + warn on permission semantics. |

## Model name mapping
All Claude tiers (`opus`, `sonnet`, `haiku`) map to `gpt-5.5` — the only confirmed-working
model for Codex with ChatGPT accounts (verified 2026-05). `inherit` → omit the `model` line
entirely (Codex uses its runtime default, currently also `gpt-5.5`).

**Important**: Model availability is account-dependent. ChatGPT accounts support `gpt-5.5`.
API-key users with o-series access can set `model = "o4-mini"` etc. in the generated TOML.
Always verify the model name works before shipping — an invalid name causes the subagent to
fail with a model validation error at runtime (Codex falls back to inline execution instead).

Effort `low/medium/high/xhigh/max → model_reasoning_effort low/medium/high`.

## Principle
Never drop a sub-agent construct silently. Convert it or flag it in the report and to the user.
