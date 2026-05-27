<!-- Source: https://developers.openai.com/codex/skills/ | Fetched: 2026-05-27 -->

# OpenAI Codex — Agent Skills (TARGET PLATFORM reference)

> NOTE: This is OpenAI Codex documentation, included here because it is the conversion target. Codex skills follow the same agentskills.io open standard as Claude, which makes Claude→Codex conversion primarily a matter of mapping/stripping platform-specific frontmatter and relocating files.

## Overview

Agent Skills extend Codex with task-specific capabilities by packaging instructions, resources, and optional scripts. They follow the open Agent Skills standard and function as the authoring format for reusable workflows before distribution as plugins.

## SKILL.md Format

A skill requires a directory containing a `SKILL.md` file with mandatory frontmatter:

```yaml
---
name: skill-name
description: Explain exactly when this skill should and should not trigger.
---

Skill instructions for Codex to follow.
```

Optional directory structure:
- `scripts/` — executable code
- `references/` — documentation
- `assets/` — templates, resources
- `agents/openai.yaml` — metadata and configuration (Codex-specific)

## Skill Discovery Locations

Codex scans multiple directories in order of precedence:

| Scope | Path | Use Case |
|-------|------|----------|
| REPO | `$CWD/.agents/skills` | Folder-specific skills |
| REPO | `$CWD/../.agents/skills` | Nested repository skills |
| REPO | `$REPO_ROOT/.agents/skills` | Organization-wide repository skills |
| USER | `$HOME/.agents/skills` | Personal skills across repositories |
| ADMIN | `/etc/codex/skills` | System-wide admin skills |
| SYSTEM | Bundled with Codex | Built-in skills like skill-creator |

Codex follows symlinked skill folders to their targets.

**KEY DIFFERENCE FROM CLAUDE:** Claude Code uses `~/.claude/skills/` (personal) and `.claude/skills/` (project). Codex uses `$HOME/.agents/skills` (personal) and `$CWD/.agents/skills` / `$REPO_ROOT/.agents/skills` (repo). The skill directory + `SKILL.md` format is identical; the parent directory location differs.

## Invocation Modes

1. **Explicit** — Direct invocation via `/skills` command or `$skill-name` mention
2. **Implicit** — Codex selects skills matching the task description

(Compare to Claude: `/skill-name` for explicit; automatic model-invocation for implicit. Codex uses `$skill-name` mention syntax.)

## Context Budgeting

Initial skill listings consume roughly 2% of context window (≈8,000 characters when unknown). Codex prioritizes descriptions, abbreviating or omitting skills from large sets. (Compare to Claude's ~1% default `skillListingBudgetFraction` and 1,536-char description cap.)

## Optional Metadata: agents/openai.yaml (Codex-specific extension)

```yaml
interface:
  display_name: "User-facing name"
  short_description: "User-facing description"
  icon_small: "./assets/small-logo.svg"
  icon_large: "./assets/large-logo.png"
  brand_color: "#3B82F6"
  default_prompt: "Optional surrounding prompt"

policy:
  allow_implicit_invocation: false

dependencies:
  tools:
    - type: "mcp"
      value: "toolName"
      description: "Tool description"
      transport: "streamable_http"
      url: "https://example.com"
```

`allow_implicit_invocation: false` prevents automatic skill selection while preserving explicit `$skill` invocation. (This is the Codex equivalent of Claude's `disable-model-invocation: true`.)

## Configuration

Disable skills in `~/.codex/config.toml`:

```toml
[[skills.config]]
path = "/path/to/skill/SKILL.md"
enabled = false
```

Restart Codex after modifying configuration.

## Best Practices

- Focus each skill on a single task
- Prioritize instructions over scripts unless deterministic behavior or external tooling is required
- Write imperative steps with explicit inputs and outputs
- Test prompts against skill descriptions to validate trigger behavior

## Related Resources

- OpenAI Skills Repository: https://github.com/openai/skills
- Agent Skills Specification: https://agentskills.io/specification
- Codex Plugins Documentation: https://developers.openai.com/codex/plugins/build
