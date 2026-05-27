<!-- Source: https://developers.openai.com/codex/custom-prompts | Fetched: 2026-05-27 -->

# Custom Prompts in Codex (DEPRECATED)

> **DEPRECATED.** OpenAI now marks custom prompts as deprecated and recommends
> **skills** (see `codex-skills.md`) for reusable instructions. Existing custom
> prompts continue to work, but new reusable workflows should be authored as
> skills. Key difference: custom prompts require **explicit** invocation and are
> **not shared through a repository** (they live only in the local Codex home),
> whereas skills can be shared via repo and invoked implicitly.

## Overview

Custom prompts let you turn Markdown files into reusable prompts that you invoke
as **slash commands** in both the Codex CLI and the Codex IDE extension.

## Storage location

- Prompt files live under `~/.codex/prompts/` (the Codex home directory).
- Only **top-level** Markdown files in `~/.codex/prompts/` are recognized
  (subdirectories are not scanned).
- Because they live in the local home directory, they are **not** shared through
  your repository.

## Invocation

Invoke from the slash command menu as:

```
/prompts:promptname
```

For example, a file `~/.codex/prompts/draftpr.md` is invoked as `/prompts:draftpr`.

## YAML frontmatter fields

A custom prompt Markdown file may include YAML front matter:

```markdown
---
description: Short text shown in the command popup.
argument-hint: Documents expected parameters, e.g. KEY=<value>
---

Prompt body with placeholders goes here.
```

| Field           | Purpose                                                   |
|-----------------|-----------------------------------------------------------|
| `description`   | Shown in the slash-command popup.                         |
| `argument-hint` | Documents expected parameters (e.g. `KEY=<value>`).       |

## Argument placeholders

Inside the prompt body you can use placeholders that expand from the arguments
typed after the command:

| Placeholder        | Meaning                                                            |
|--------------------|--------------------------------------------------------------------|
| `$1` … `$9`        | Positional args, expanded from space-separated arguments.          |
| `$ARGUMENTS`       | All supplied arguments combined into one string.                   |
| `$FILE`, `$TICKET_ID`, etc. | **Named** placeholders (UPPERCASE); supplied as `KEY=value`. |
| `$$`               | A literal single `$`.                                              |

Quoting rule: quote values that contain spaces, e.g. `FOCUS="loading state"`.

## Example

`~/.codex/prompts/draftpr.md`:

```markdown
---
description: Draft a pull request description from the current diff.
argument-hint: TICKET_ID=<id> FOCUS="<area>"
---

Write a pull request description for ticket $TICKET_ID.
Focus on $FOCUS. Summarize the changes in the current diff and
include a short test plan.
```

Invoked as:

```
/prompts:draftpr TICKET_ID=ABC-123 FOCUS="loading state"
```

## Setup steps

1. Create the `~/.codex/prompts/` directory.
2. Add Markdown files with optional YAML frontmatter.
3. Restart Codex to load the prompts.
4. Invoke via `/prompts:<name>` with arguments.

## Reference links

- Custom prompts: https://developers.openai.com/codex/custom-prompts
- Skills (recommended replacement): https://developers.openai.com/codex/skills
- CLI slash commands: https://developers.openai.com/codex/cli/slash-commands
