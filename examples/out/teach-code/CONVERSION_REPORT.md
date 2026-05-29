# Conversion report: `code-tutor`

- Mode: offline (no LLM body rewrite)
- Body rewritten by LLM: no
- Output layout:

```
teach-code/
  .agents/
    skills/
      code-tutor/
        SKILL.md
        references/
          lesson-template.md
  .codex/
    agents/
      code_explorer.toml
```

## Mapped fields

| From (Claude) | To (Codex) | Note |
|---|---|---|
| `name` | SKILL.md name | normalized to `code-tutor` |
| `description` | SKILL.md description | kept |
| `argument-hint` | SKILL.md metadata.claude_argument_hint | no Codex equivalent |

## Stripped / not directly portable

- `allowed-tools` — value was: 'Read Grep Glob'

## Detected Claude-only prompt syntax

- **arguments_all**: 3 occurrence(s): `$ARGUMENTS`, `$ARGUMENTS`, `$ARGUMENTS`

## Sub-agents

- **code_explorer** (.claude/agents/code-explorer.md) — written to .codex/agents/code_explorer.toml

## Warnings (review these manually)

- `allowed-tools` is not a Codex skill field; tool/permission policy lives in config.toml (sandbox/approval) and MCP deps in agents/openai.yaml. Original value preserved in the report; configure the Codex equivalent manually.
- Offline mode: body left verbatim. Claude-only syntax was detected (see report) and NOT rewritten — run without --offline to translate it.
- agent `code-explorer` model `inherit` mapped to `None` (adjust to your available Codex models).
- agent `code-explorer` tool/permission settings (tools/disallowedTools/permissionMode=readonly) don't map 1:1; review sandbox_mode and Codex config.toml approval/sandbox policy.
