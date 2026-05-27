# Conversion report: `review-pr`

- Mode: offline (no LLM body rewrite)
- Body rewritten by LLM: no
- Output layout:

```
pr-review/
  .agents/
    skills/
      review-pr/
        SKILL.md
        agents/
          openai.yaml
        references/
          checklist.md
        scripts/
          collect.sh
  .codex/
    agents/
      deep_reviewer.toml
```

## Mapped fields

| From (Claude) | To (Codex) | Note |
|---|---|---|
| `name` | SKILL.md name | normalized to `review-pr` |
| `description` | SKILL.md description | kept |
| `when_to_use` | SKILL.md description | merged into description |
| `argument-hint` | SKILL.md metadata.claude_argument_hint | no Codex equivalent |
| `disable-model-invocation` | agents/openai.yaml policy.allow_implicit_invocation=false | explicit-only invocation |
| `allowed-tools (mcp)` | agents/openai.yaml dependencies.tools | best-effort MCP mapping |

## Stripped / not directly portable

- `allowed-tools` — value was: 'Bash(gh:*) Read Grep mcp__github__get_pr'
- `shell` — only relevant to Claude !`cmd` preprocessing; handled in body rewrite.
- `context: fork` — Codex skills do not auto-fork a subagent.
- `agent` — referenced agent `deep-reviewer`

## Detected Claude-only prompt syntax

- **dynamic_injection_inline**: 3 occurrence(s): `!`gh pr diff $ARGUMENTS[0]``, `!`gh pr diff $ARGUMENTS[0] --name-only``, `!`gh pr view $ARGUMENTS[0] --comments``
- **arguments_indexed**: 5 occurrence(s): `$ARGUMENTS[0]`, `$ARGUMENTS[0]`, `$ARGUMENTS[0]`, `$ARGUMENTS[0]`, `$ARGUMENTS[0]`
- **arguments_named_or_env**: 1 occurrence(s): `${CLAUDE_SKILL_DIR}`
- **ultrathink**: 1 occurrence(s): `ultrathink`

## Sub-agents

- **deep_reviewer** (.claude/agents/deep-reviewer.md) — written to .codex/agents/deep_reviewer.toml

## Warnings (review these manually)

- `arguments` (named positional args) has no Codex equivalent; the body rewrite turns argument placeholders into explicit natural-language inputs.
- `paths` (glob auto-activation) has no Codex equivalent; recorded in metadata.
- `allowed-tools` is not a Codex skill field; tool/permission policy lives in config.toml (sandbox/approval) and MCP deps in agents/openai.yaml. Original value preserved in the report; configure the Codex equivalent manually.
- This skill forks into custom agent `deep-reviewer`. If `.claude/agents/deep-reviewer.md` exists it is converted to `.codex/agents/`; otherwise define that Codex subagent manually.
- Offline mode: body left verbatim. Claude-only syntax was detected (see report) and NOT rewritten — run without --offline to translate it.
- agent `deep-reviewer` model `opus` mapped to `gpt-5.4` (adjust to your available Codex models).
- agent `deep-reviewer` tool/permission settings (tools/disallowedTools/permissionMode=readonly) don't map 1:1; review sandbox_mode and Codex config.toml approval/sandbox policy.
