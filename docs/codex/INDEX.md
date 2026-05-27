<!-- Index of saved OpenAI Codex documentation | Fetched: 2026-05-27 -->

# Codex Documentation Index

Reference set of official OpenAI **Codex** documentation, gathered for building a
"Claude Skill -> Codex equivalent" converter. All files are faithful
reconstructions of the source pages (each file's first line records its source
URL and fetch date).

> Sourcing note: `developers.openai.com/codex/*` is a JS-rendered docs site, so
> several pages were captured via WebFetch's reader (occasionally condensed but
> field-accurate). Raw Markdown from `github.com/openai/codex/docs` and
> `github.com/openai/skills` and the `agents.md` spec were also used. The Codex
> repo `docs/*.md` files are mostly thin stubs that redirect to
> `developers.openai.com/codex/...`, so canonical content lives on the dev site.

## Files

| File | Source URL | Description |
|------|-----------|-------------|
| `codex-skills.md` | https://developers.openai.com/codex/skills | Agent Skills: `SKILL.md` format, `name`/`description` frontmatter, folder layout (scripts/references/assets/agents/openai.yaml), storage scopes, progressive disclosure, `/skills` + `$` invocation, `[[skills.config]]` enable/disable, plugin distribution. **Closest analog to a Claude Skill.** |
| `custom-prompts.md` | https://developers.openai.com/codex/custom-prompts | Custom prompts (**DEPRECATED**, superseded by skills): `~/.codex/prompts/*.md`, `/prompts:<name>` invocation, `description`/`argument-hint` frontmatter, `$1`-`$9`/`$ARGUMENTS`/named `$VAR` placeholders. |
| `agents-md.md` | https://developers.openai.com/codex/guides/agents-md | Codex `AGENTS.md`: global vs project scope, `.override.md` priority, root-down merge, `project_doc_max_bytes` (32 KiB default), fallback filenames, `child_agents_md` flag. |
| `agents-md-spec.md` | https://agents.md | The open AGENTS.md spec: plain Markdown, no required fields/frontmatter, common sections, monorepo nesting/precedence, supported agents, governance (Linux Foundation / AAIF). |
| `codex-subagents.md` | https://developers.openai.com/codex/subagents (+ /concepts/subagents) | Subagents: explicit-only spawning, custom agent TOML in `~/.codex/agents/` or `.codex/agents/` (`name`/`description`/`developer_instructions` + optional `model`, `sandbox_mode`, `mcp_servers`, `skills.config`), `[agents]` `max_threads`/`max_depth`, built-in agents, `/agent`, CSV batch (`spawn_agents_on_csv`). |
| `codex-config-reference.md` | https://developers.openai.com/codex/config-reference | Full `config.toml` key reference: model, providers, approval_policy, sandbox_mode, permissions, `[features]`, `[mcp_servers]`, `[[skills.config]]`, `[agents]`, `[hooks]`, project doc keys, profiles, memories. |
| `codex-config-basic.md` | https://developers.openai.com/codex/config-basic | Config file locations & precedence, essential options (model, approval, sandbox, reasoning, personality, web_search), feature flags, permission profiles, profiles. |
| `codex-cli-overview.md` | https://developers.openai.com/codex/cli (+ repo README) | Codex CLI overview, install, `~/.codex/` home layout, how Codex loads context (built-in -> AGENTS.md -> memories -> skills -> prompt), interactive vs `exec` modes. |
| `codex-customization.md` | https://developers.openai.com/codex/concepts/customization | The 5 customization layers (AGENTS.md, Memories, Skills, MCP, Subagents) and the feedback-loop philosophy. |
| `codex-slash-commands.md` | https://developers.openai.com/codex/cli/slash-commands | Built-in CLI slash commands (40+) and which ones matter for skills/agents/prompts (`/skills`, `/agent`, `/prompts:`, `/init`, `/plugins`, `/mcp`). |
| `codex-cli-readme.md` | https://github.com/openai/codex (README) | Upstream repo README: install methods, quickstart, auth, doc links. |
| `codex-install-build.md` | https://raw.githubusercontent.com/openai/codex/main/docs/install.md | System requirements, build-from-source (Rust), DotSlash, tracing/logging. |

## Quick map: Codex artifacts vs the concepts requested

- **AGENTS.md** -> `agents-md.md`, `agents-md-spec.md`
- **Custom prompts / slash commands** -> `custom-prompts.md`, `codex-slash-commands.md`
- **Configuration (config.toml, profiles, models, approval, sandbox, MCP)** -> `codex-config-reference.md`, `codex-config-basic.md`
- **Skills (the Claude-Skill analog)** -> `codex-skills.md`
- **Sub-agents / delegation / multi-agent** -> `codex-subagents.md`
- **CLI overview / context loading / home dir** -> `codex-cli-overview.md`, `codex-customization.md`
