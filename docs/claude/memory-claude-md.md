<!-- Source: https://code.claude.com/docs/en/memory | Fetched: 2026-05-27 -->

# How Claude remembers your project (CLAUDE.md and auto memory)

> Give Claude persistent instructions with CLAUDE.md files, and let Claude accumulate learnings automatically with auto memory.

Each Claude Code session begins with a fresh context window. Two mechanisms carry knowledge across sessions:
* **CLAUDE.md files**: instructions you write to give Claude persistent context
* **Auto memory**: notes Claude writes itself based on your corrections and preferences

## CLAUDE.md vs auto memory

Both are loaded at the start of every conversation. Claude treats them as context, not enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook instead.

|                      | CLAUDE.md files                                   | Auto memory                                                      |
| :------------------- | :------------------------------------------------ | :--------------------------------------------------------------- |
| **Who writes it**    | You                                               | Claude                                                           |
| **What it contains** | Instructions and rules                            | Learnings and patterns                                           |
| **Scope**            | Project, user, or org                             | Per repository, shared across worktrees                          |
| **Loaded into**      | Every session                                     | Every session (first 200 lines or 25KB)                          |
| **Use for**          | Coding standards, workflows, project architecture | Build commands, debugging insights, preferences Claude discovers |

## CLAUDE.md files

CLAUDE.md files are markdown files that give Claude persistent instructions for a project, your personal workflow, or your entire organization. Claude reads them at the start of every session.

Keep CLAUDE.md to facts Claude should hold in every session: build commands, conventions, project layout, "always do X" rules. If an entry is a multi-step procedure or only matters for one part of the codebase, move it to a **skill** or a **path-scoped rule** instead.

### Choose where to put CLAUDE.md files

Listed in load order, from broadest scope to most specific:

| Scope                    | Location | Purpose | Shared with |
| ------------------------ | -------- | ------- | ----------- |
| **Managed policy**       | macOS: `/Library/Application Support/ClaudeCode/CLAUDE.md`; Linux/WSL: `/etc/claude-code/CLAUDE.md`; Windows: `C:\Program Files\ClaudeCode\CLAUDE.md` | Organization-wide instructions managed by IT/DevOps | All users in organization |
| **User instructions**    | `~/.claude/CLAUDE.md` | Personal preferences for all projects | Just you (all projects) |
| **Project instructions** | `./CLAUDE.md` or `./.claude/CLAUDE.md` | Team-shared instructions for the project | Team members via source control |
| **Local instructions**   | `./CLAUDE.local.md` | Personal project-specific preferences; add to `.gitignore` | Just you (current project) |

CLAUDE.md and CLAUDE.local.md files in the directory hierarchy above the working directory are loaded in full at launch. Files in subdirectories load on demand when Claude reads files in those directories.

### Set up a project CLAUDE.md

Stored in either `./CLAUDE.md` or `./.claude/CLAUDE.md`. Run `/init` to generate a starting CLAUDE.md automatically. `CLAUDE_CODE_NEW_INIT=1` enables an interactive multi-phase flow that also sets up skills and hooks.

### Write effective instructions

* **Size**: target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence.
* **Structure**: use markdown headers and bullets.
* **Specificity**: write instructions concrete enough to verify ("Use 2-space indentation" not "Format code properly").
* **Consistency**: remove outdated or conflicting instructions.

### Import additional files

CLAUDE.md files can import additional files using `@path/to/import` syntax. Imported files are expanded and loaded into context at launch. Both relative and absolute paths are allowed (relative paths resolve relative to the file containing the import). Recursive imports allowed, max depth four hops.

```text
See @README for project overview and @package.json for available npm commands for this project.

# Additional Instructions
- git workflow @docs/git-instructions.md
```

For private per-project preferences not checked into version control, use `CLAUDE.local.md` (add to `.gitignore`).

### AGENTS.md

Claude Code reads `CLAUDE.md`, not `AGENTS.md`. If your repo uses `AGENTS.md` for other coding agents, create a `CLAUDE.md` that imports it:

```markdown
@AGENTS.md

## Claude Code

Use plan mode for changes under `src/billing/`.
```

A symlink also works: `ln -s AGENTS.md CLAUDE.md`. Running `/init` in a repo with `AGENTS.md` reads it (and `.cursorrules`, `.windsurfrules`) and incorporates relevant parts.

### How CLAUDE.md files load

Claude Code reads CLAUDE.md files by walking up the directory tree from the current working directory, checking each directory for `CLAUDE.md` and `CLAUDE.local.md`. All discovered files are concatenated (root down to working directory). Within each directory, `CLAUDE.local.md` is appended after `CLAUDE.md`. Subdirectory files load when Claude reads files there.

HTML comments (`<!-- ... -->`) in CLAUDE.md are stripped before injection (except inside code blocks).

`--add-dir` directories don't load CLAUDE.md by default; set `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` to load them.

### Organize rules with `.claude/rules/`

For larger projects, organize instructions into multiple files in `.claude/rules/`. All `.md` files discovered recursively.

```text
your-project/
├── .claude/
│   ├── CLAUDE.md           # Main project instructions
│   └── rules/
│       ├── code-style.md
│       ├── testing.md
│       └── security.md
```

Rules without `paths` frontmatter load at launch with the same priority as `.claude/CLAUDE.md`.

#### Path-specific rules

Rules can be scoped to specific files using YAML frontmatter with the `paths` field:

```markdown
---
paths:
  - "src/api/**/*.ts"
---

# API Development Rules

- All API endpoints must include input validation
- Use the standard error response format
- Include OpenAPI documentation comments
```

Glob patterns: `**/*.ts`, `src/**/*`, `*.md`, `src/components/*.tsx`. Brace expansion: `"src/**/*.{ts,tsx}"`.

#### User-level rules

Personal rules in `~/.claude/rules/` apply to every project on your machine. Loaded before project rules (project rules have higher priority).

> **Note:** Rules load into context every session or when matching files are opened. For task-specific instructions that don't need to be in context all the time, use **skills** instead, which only load when invoked or when Claude determines they're relevant.

### Manage CLAUDE.md for large teams

The `claudeMd` key lets you put managed CLAUDE.md content directly inside `managed-settings.json`. The `claudeMdExcludes` setting (glob patterns vs absolute paths) lets you skip specific CLAUDE.md files in monorepos. Managed policy CLAUDE.md cannot be excluded.

## Auto memory

Auto memory lets Claude accumulate knowledge across sessions without you writing anything. Requires Claude Code v2.1.59+. On by default; toggle via `/memory`, `autoMemoryEnabled` setting, or `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`.

### Storage location

Each project gets `~/.claude/projects/<project>/memory/` (derived from the git repository). Override with `autoMemoryDirectory` in user settings.

```text
~/.claude/projects/<project>/memory/
├── MEMORY.md          # Concise index, loaded into every session
├── debugging.md
├── api-conventions.md
└── ...
```

The first 200 lines of `MEMORY.md` (or first 25KB) are loaded at the start of every conversation. Topic files load on demand. (Note: subagents can also maintain their own auto memory via the `memory` frontmatter field — see subagents doc.)

## View and edit with `/memory`

The `/memory` command lists all CLAUDE.md, CLAUDE.local.md, and rules files loaded, lets you toggle auto memory, and links to the auto memory folder.

## Troubleshooting

* CLAUDE.md content is delivered as a user message after the system prompt, not part of the system prompt. No guarantee of strict compliance. Make instructions specific; remove conflicts.
* For instructions that must run at a specific point, use a hook.
* For system-prompt-level instructions, use `--append-system-prompt`.
* Project-root CLAUDE.md survives compaction (re-read from disk). Nested CLAUDE.md files are not re-injected automatically.

## Related resources

* Debug your configuration: https://code.claude.com/docs/en/debug-your-config
* Skills: https://code.claude.com/docs/en/skills
* Settings: https://code.claude.com/docs/en/settings
* Subagent memory: https://code.claude.com/docs/en/sub-agents#enable-persistent-memory
* Hooks: https://code.claude.com/docs/en/hooks
