<!-- Source: https://developers.openai.com/codex/skills | Fetched: 2026-05-27 -->
<!-- Supplementary sources: https://github.com/openai/skills , https://agentskills.io/specification , https://developers.openai.com/codex/concepts/customization -->

# Agent Skills in Codex

## What are Agent Skills?

Skills extend Codex with task-specific capabilities by packaging instructions,
resources, and optional scripts. They follow the **open agent skills standard**
(see https://agentskills.io/specification and the catalog at
https://github.com/openai/skills) and enable Codex to "follow a workflow reliably."

Per the docs: skills are "the authoring format for reusable workflows," while
**plugins** are the **distribution unit**.

> NOTE: Skills are the **recommended replacement for the now-deprecated
> "custom prompts"** feature (see `custom-prompts.md`). Unlike custom prompts,
> skills can be shared through a repository and can be invoked **implicitly**
> (Codex selects them by matching the task) as well as explicitly.

## Skill directory layout

A skill is a **folder** containing at minimum a `SKILL.md` file:

```
my-skill/
├── SKILL.md            # REQUIRED: instructions + YAML frontmatter metadata
├── scripts/            # optional: executable code Codex can run
├── references/         # optional: documentation files loaded on demand
├── assets/             # optional: templates and resources
└── agents/
    └── openai.yaml     # optional: UI customization + tool/MCP dependency config
```

## SKILL.md format

`SKILL.md` is a Markdown file with **YAML frontmatter** followed by the
instruction body. The two required frontmatter fields are `name` and
`description`:

```markdown
---
name: skill-name
description: When this skill should and should not trigger.
---

# Skill instructions (Markdown body)

Detailed step-by-step instructions for the workflow go here.
Reference helper scripts in scripts/, docs in references/, and
templates in assets/ as needed.
```

- `name` — the canonical identifier Codex uses to select/spawn the skill.
- `description` — explains when the skill should (and should not) trigger;
  used for matching during implicit invocation.

(The open standard also allows additional optional metadata; the UI/dependency
metadata lives separately in `agents/openai.yaml`.)

## Storage locations (scope / precedence)

Codex scans multiple directories, in priority order:

| Scope        | Path                          | Purpose                       |
|--------------|-------------------------------|-------------------------------|
| Repository   | `.agents/skills` (in working dir or repo root) | team-specific skills |
| User         | `$HOME/.agents/skills`        | personal skills               |
| Admin        | `/etc/codex/skills`           | machine/org admin skills      |
| System       | bundled with Codex            | built-in skills               |

If two skills share the same `name`, Codex does **not** merge them; both can
appear in the skill selectors.

## Invocation

Codex activates skills two ways:

1. **Explicit invocation** — directly included in prompts using the `/skills`
   slash command or a `$skill-name` mention.
2. **Implicit invocation** — Codex selects a skill whose `description` matches
   the current task.

## Progressive disclosure (context efficiency)

To manage context, Codex uses **progressive disclosure**: it initially loads
only skill **names and descriptions** (capped at ~**8,000 characters** total)
rather than full instructions. The full `SKILL.md` body (and any `references/`)
is loaded only once a skill is selected.

## Enabling / disabling skills via config.toml

Skills can be disabled without deletion in `~/.codex/config.toml`:

```toml
[[skills.config]]
path = "/path/to/skill"        # path to the skill folder (or SKILL.md)
enabled = false
```

## Optional UI / dependency metadata: agents/openai.yaml

`agents/openai.yaml` holds optional metadata such as display/UI settings and
tool (MCP) dependencies. When the `skill_mcp_dependency_install` feature is
enabled (default true), Codex can auto-install MCP servers a skill depends on.

## Distribution

For reusable distribution, bundle skills as **plugins** rather than sharing raw
folders. A plugin can include multiple skills alongside MCP configurations and
presentation assets. See `/codex/plugins` and `/codex/plugins/build`.

## Reference links

- Skills doc: https://developers.openai.com/codex/skills
- Open standard / spec: https://agentskills.io/specification
- Skills catalog: https://github.com/openai/skills
- Plugins: https://developers.openai.com/codex/plugins
- Customization overview: https://developers.openai.com/codex/concepts/customization
