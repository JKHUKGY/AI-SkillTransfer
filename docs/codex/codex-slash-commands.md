<!-- Source: https://developers.openai.com/codex/cli/slash-commands | Fetched: 2026-05-27 -->

# Codex CLI Slash Commands

Slash commands are typed in the CLI/TUI prompt with a leading `/`. The CLI ships
with 40+ built-in commands. (Note: these built-ins are distinct from
**custom prompts**, which are invoked as `/prompts:<name>` and are documented
separately in `custom-prompts.md`, and from **skills**, invoked via `/skills`.)

## Built-in slash commands (grouped)

- **Model control**: `/model`, `/fast`
- **Permissions**: `/permissions`, `/approve`
- **Navigation / threads**: `/agent`, `/new`, `/resume`, `/fork`, `/side`
- **Configuration / session**: `/personality`, `/plan`, `/goal`, `/vim`,
  `/keymap`, `/theme`, `/statusline`, `/title`
- **Review & inspection**: `/status`, `/diff`, `/review`, `/debug-config`
- **Tools & integrations**: `/mcp`, `/apps`, `/plugins`, `/hooks`, `/skills`
- **Utility**: `/copy`, `/raw`, `/clear`, `/compact`, `/mention`, `/ps`, `/stop`,
  `/init`, `/feedback`, `/logout`, `/quit`, `/exit`

## Commands relevant to skills/agents/prompts conversion

| Command | Purpose |
|---------|---------|
| `/skills` | List and explicitly invoke skills. |
| `/agent` | Switch between active subagent threads. |
| `/prompts:<name>` | Invoke a (deprecated) custom prompt from `~/.codex/prompts/`. |
| `/init` | Generate/initialize an `AGENTS.md` for the repo. |
| `/mcp` | Inspect/manage MCP servers. |
| `/plugins` | Manage installed plugins (the skill distribution unit). |
| `/review` | Run a local code review (uses `review_model`). |

## Reference links

- CLI slash commands: https://developers.openai.com/codex/cli/slash-commands
- IDE slash commands: https://developers.openai.com/codex/ide/slash-commands
- App commands: https://developers.openai.com/codex/app/commands
- Custom prompts: https://developers.openai.com/codex/custom-prompts
