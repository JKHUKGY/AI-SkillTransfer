<!-- Source: https://developers.openai.com/codex/guides/agents-md | Fetched: 2026-05-27 -->
<!-- Supplementary: https://raw.githubusercontent.com/openai/codex/main/docs/agents_md.md -->

# Custom Instructions with AGENTS.md (Codex)

## Overview

`AGENTS.md` files provide persistent guidance that Codex reads before starting
work. By combining global defaults with project-specific overrides, you
establish consistent expectations across repositories. It is plain Markdown with
**no required fields and no frontmatter**.

## Discovery hierarchy (scope & precedence)

Codex follows a three-level precedence chain:

1. **Global scope** (`~/.codex/`): Codex checks for `AGENTS.override.md` first,
   then `AGENTS.md`. Only the first non-empty file loads.
2. **Project scope** (Git root to current directory): Codex walks from the
   repository root toward your working directory, checking each level for
   `AGENTS.override.md`, then `AGENTS.md`, then configured fallback filenames.
3. **Merge order**: Files concatenate from root downward. Closer files override
   earlier guidance because they appear later in the combined prompt.

- Empty files are skipped.
- Discovery stops once combined size reaches `project_doc_max_bytes`
  (default **32 KiB**).
- Codex stops searching at your current directory, so place overrides as close
  to specialized work as possible.

At each directory level the lookup order is:
`AGENTS.override.md` → `AGENTS.md` → fallback names (in listed order).

## Global guidance

```bash
mkdir -p ~/.codex
```

`~/.codex/AGENTS.md`:

```markdown
# ~/.codex/AGENTS.md

## Working agreements

- Always run `npm test` after modifying JavaScript files.
- Prefer `pnpm` when installing dependencies.
- Ask for confirmation before adding new production dependencies.
```

Use `~/.codex/AGENTS.override.md` for temporary global overrides without
modifying the base file.

## Project (repository) instructions

`AGENTS.md` at the repository root:

```markdown
# AGENTS.md

## Repository expectations

- Run `npm run lint` before opening a pull request.
- Document public utilities in `docs/` when you change behavior.
```

Nested override, e.g. `services/payments/AGENTS.override.md`:

```markdown
# services/payments/AGENTS.override.md

## Payments service rules

- Use `make test-payments` instead of `npm test`.
- Never rotate API keys without notifying the security channel.
```

## Customizing fallback filenames

```toml
# ~/.codex/config.toml
project_doc_fallback_filenames = ["TEAM_GUIDE.md", ".agents.md"]
project_doc_max_bytes = 65536
```

Lookup order at each level becomes:
`AGENTS.override.md` → `AGENTS.md` → fallback names in listed order.

## CODEX_HOME for alternate profiles

```bash
CODEX_HOME=$(pwd)/.codex codex exec "List active instruction sources"
```

## Replacing built-in instructions

`config.toml` key `model_instructions_file = "<path>"` replaces the built-in
instructions instead of using `AGENTS.md`.

## Hierarchical agents message (feature flag)

From the Codex repo docs: when the `child_agents_md` feature flag is enabled
(via `[features]` in `config.toml`), Codex appends additional guidance about
AGENTS.md scope and precedence to the user-instructions message and emits that
message even when no `AGENTS.md` is present.

## Verification

- `codex --ask-for-approval never "Summarize current instructions."` from repo root
- `codex --cd subdir --ask-for-approval never "Show which instruction files are active."`
- Logs: `~/.codex/log/codex-tui.log` or `session-*.jsonl`

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Nothing loads | Verify repository location with `codex status`; ensure files aren't empty |
| Wrong guidance | Check for `AGENTS.override.md` higher in tree; rename/remove as needed |
| Fallback names ignored | Verify `project_doc_fallback_filenames`; restart Codex |
| Instructions truncated | Increase `project_doc_max_bytes` or split across nested dirs |
| Profile confusion | Run `echo $CODEX_HOME` to verify location |

## Reference links

- Codex AGENTS.md guide: https://developers.openai.com/codex/guides/agents-md
- AGENTS.md open spec: https://agents.md (see `agents-md-spec.md`)
- Project instructions discovery: https://developers.openai.com/codex/config-advanced#project-instructions-discovery
- Config reference: https://developers.openai.com/codex/config-reference
