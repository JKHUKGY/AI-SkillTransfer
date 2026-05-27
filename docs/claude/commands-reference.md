<!-- Source: https://code.claude.com/docs/en/commands | Fetched: 2026-05-27 -->

# Commands

> Complete reference for commands available in Claude Code, including built-in commands and bundled skills.

Commands control Claude Code from inside a session. Type `/` to see every command, or `/` followed by letters to filter. A command is only recognized at the start of your message. Text that follows the command name is passed to it as arguments.

## Built-in commands vs bundled skills (key distinction for conversion)

The "All commands" table lists everything included in Claude Code. Entries marked **Skill** are **bundled skills**: they use the same mechanism as skills you write yourself — a prompt handed to Claude, which Claude can also invoke automatically when relevant. Everything else is a **built-in command** whose behavior is coded into the CLI. To add your own commands, see skills (`.claude/skills/` or legacy `.claude/commands/`).

Notation: `<arg>` = required argument, `[arg]` = optional argument.

> **Note:** Not every command appears for every user. Availability depends on platform, plan, and environment.

## Bundled skills (prompt-based, marked "Skill" in the docs)

These are implemented as skills, which is directly relevant when converting Claude skills to another platform:

| Command | Purpose |
| :------ | :------ |
| `/batch <instruction>` | Orchestrate large-scale changes across a codebase in parallel. Researches the codebase, decomposes work into 5-30 independent units, and presents a plan. Spawns one background subagent per unit in an isolated git worktree. |
| `/claude-api [migrate\|managed-agents-onboard]` | Load Claude API reference material for your project's language and Managed Agents reference. Activates automatically when code imports `anthropic` or `@anthropic-ai/sdk`. |
| `/code-review [low\|medium\|high\|xhigh\|max] [--comment] [target]` | Review the current diff for correctness bugs without editing files. Pass `--comment` to post inline GitHub PR comments. Formerly `/simplify`. |
| `/debug [description]` | Enable debug logging and troubleshoot issues by reading the session debug log. |
| `/fewer-permission-prompts` | Scan transcripts for common read-only Bash/MCP tool calls, then add a prioritized allowlist to project `.claude/settings.json`. |
| `/loop [interval] [prompt]` | Run a prompt repeatedly while the session stays open. Omit interval to self-pace. Alias: `/proactive`. |
| `/run` | Launch and drive your project's app to see a change working. Requires v2.1.145+. |
| `/run-skill-generator` | Teach `/run` and `/verify` how to build/launch/drive your project's app by writing a per-project skill. Requires v2.1.145+. |
| `/verify` | Build, run, and observe your app to confirm a change works (rather than relying on tests). Requires v2.1.145+. |

## Built-in commands available through the Skill tool

A few built-in commands are also available to Claude through the Skill tool: `/init`, `/review`, and `/security-review`. Other built-in commands such as `/compact` are NOT.

## Selected built-in commands relevant to configuration/agents/skills

| Command | Purpose |
| :------ | :------ |
| `/agents` | Manage agent (subagent) configurations (tabbed interface: Running / Library). |
| `/skills` | List available skills. Press `t` to sort by token count. Press `Space` to hide a skill, then `Enter` to save. |
| `/memory` | Edit `CLAUDE.md` memory files, enable/disable auto-memory, view auto-memory entries. |
| `/init` | Initialize project with a `CLAUDE.md` guide. `CLAUDE_CODE_NEW_INIT=1` for an interactive flow covering skills, hooks, and personal memory files. |
| `/permissions` | Manage allow/ask/deny rules for tool permissions. Alias: `/allowed-tools`. |
| `/plugin` | Manage Claude Code plugins. |
| `/hooks` | View hook configurations for tool events. |
| `/mcp` | Manage MCP server connections and OAuth authentication. |
| `/config` | Open Settings (theme, model, output style, preferences). Alias: `/settings`. |
| `/model [model]` | Set the AI model for the current session. |
| `/effort [level\|auto]` | Set the model effort level (`low`, `medium`, `high`, `xhigh`, `max`). |
| `/plan [description]` | Enter plan mode directly from the prompt. |
| `/review [PR]` | Review a pull request locally. |
| `/security-review` | Analyze pending changes on the current branch for security vulnerabilities. |
| `/clear [name]` | Start a new conversation with empty context. Aliases: `/reset`, `/new`. |
| `/compact [instructions]` | Free up context by summarizing the conversation so far. |
| `/context [all]` | Visualize current context usage as a colored grid. |

(The full command table in the source includes many more session/UI/account commands not directly relevant to skill conversion.)

## MCP prompts

MCP servers can expose prompts that appear as commands using the format `/mcp__<server>__<prompt>`, dynamically discovered from connected servers.

## See also

* Skills (create your own commands): https://code.claude.com/docs/en/skills
* Sub-agents: https://code.claude.com/docs/en/sub-agents
* CLI reference: https://code.claude.com/docs/en/cli-reference
