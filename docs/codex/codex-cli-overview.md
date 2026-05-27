<!-- Source: https://developers.openai.com/codex/cli , https://developers.openai.com/codex , https://github.com/openai/codex (README) | Fetched: 2026-05-27 -->

# Codex CLI Overview

## What it is

**Codex CLI** is OpenAI's coding agent that runs locally on your computer
(implemented in Rust). It can read, modify, and execute code within selected
directories from the terminal. There are also a desktop app (`codex app`), an
IDE extension (VS Code / Cursor / Windsurf), and a cloud-based agent
(**Codex Web**, at chatgpt.com/codex).

## Installation

```shell
# macOS / Linux
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

```
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"
```

```shell
# npm
npm install -g @openai/codex

# Homebrew
brew install --cask codex
```

Run `codex` to start. Authenticate via ChatGPT account (Plus/Pro/Business/Edu/
Enterprise) or an API key.

## Key capabilities

- Interactive terminal UI (TUI) mode
- Model selection and reasoning-effort adjustment
- Image input (screenshots/designs) and image generation
- Local code review (`/review`)
- **Subagent parallelization** (see `codex-subagents.md`)
- Web search integration
- Cloud task launching
- Scripting via the `exec` command (non-interactive mode)
- Model Context Protocol (MCP) support
- Configurable approval modes and sandboxing

## The `~/.codex/` home directory

Codex stores its configuration and customization assets in the Codex home
directory (default `~/.codex/`, overridable via the `CODEX_HOME` env var). Files
and folders relevant to instructions/prompts/agents:

| Path | Purpose |
|------|---------|
| `~/.codex/config.toml` | main configuration (see `codex-config-reference.md`) |
| `~/.codex/<profile>.config.toml` | per-profile config layers |
| `~/.codex/AGENTS.md`, `~/.codex/AGENTS.override.md` | global instructions (see `agents-md.md`) |
| `~/.codex/agents/*.toml` | personal custom subagent definitions |
| `~/.codex/prompts/*.md` | custom prompts (DEPRECATED; see `custom-prompts.md`) |
| `$HOME/.agents/skills/<skill>/` | user-scope skills (see `codex-skills.md`) |
| `~/.codex/log/` | logs (`codex-tui.log`, `session-*.jsonl`) |

Project-scoped equivalents live under `.codex/` and `.agents/skills/` in the repo.

## How Codex loads context / instructions

On each session/turn Codex assembles context from (in roughly this order):

1. Built-in/system instructions (or `model_instructions_file` if set).
2. **AGENTS.md** chain — global (`~/.codex/`) then project (repo root down to
   cwd), with `.override.md` taking priority and closer files winning; bounded
   by `project_doc_max_bytes` (default 32 KiB). See `agents-md.md`.
3. **Memories** (if enabled) — context learned from prior work.
4. **Skills** — names + descriptions loaded eagerly (progressive disclosure,
   ~8,000-char cap); full skill body loaded only when selected.
5. The user prompt (which may explicitly invoke `/skills`, `$skill`, a custom
   `/prompts:name`, or request subagent delegation).

## Interactive vs non-interactive (exec) modes

- **Interactive**: run `codex` for the TUI.
- **Non-interactive / scripting**: `codex exec "<prompt>"` (a.k.a. `codex --exec`)
  runs headless; pair with `--ask-for-approval never` and a sandbox mode.

## Reference links

- CLI overview: https://developers.openai.com/codex/cli
- CLI features: https://developers.openai.com/codex/cli/features
- CLI command-line options: https://developers.openai.com/codex/cli/reference
- CLI slash commands: https://developers.openai.com/codex/cli/slash-commands
- Codex docs home: https://developers.openai.com/codex
- GitHub repo: https://github.com/openai/codex
