<!-- Source: https://code.claude.com/docs/en/sub-agents (redirected from https://docs.claude.com/en/docs/claude-code/sub-agents) | Fetched: 2026-05-27 -->

# Create custom subagents

> Create and use specialized AI subagents in Claude Code for task-specific workflows and improved context management.

Subagents are specialized AI assistants that handle specific types of tasks. Each subagent runs in its own context window with a custom system prompt, specific tool access, and independent permissions. When Claude encounters a task that matches a subagent's description, it delegates to that subagent, which works independently and returns results.

Subagents help you:
* **Preserve context** by keeping exploration and implementation out of your main conversation
* **Enforce constraints** by limiting which tools a subagent can use
* **Reuse configurations** across projects with user-level subagents
* **Specialize behavior** with focused system prompts for specific domains
* **Control costs** by routing tasks to faster, cheaper models like Haiku

Claude uses each subagent's `description` to decide when to delegate tasks.

## Built-in subagents

Claude Code includes built-in subagents that Claude automatically uses when appropriate. Each inherits the parent conversation's permissions with additional tool restrictions. Explore and Plan skip CLAUDE.md files and the parent session's git status to keep research fast; every other built-in and custom subagent loads both.

**Explore**
* **Model**: Haiku (fast, low-latency)
* **Tools**: Read-only tools (denied access to Write and Edit tools)
* **Purpose**: File discovery, code search, codebase exploration
* When invoking Explore, Claude specifies a thoroughness level: **quick**, **medium**, or **very thorough**.

**Plan**
* **Model**: Inherits from main conversation
* **Tools**: Read-only tools (denied access to Write and Edit tools)
* **Purpose**: Codebase research for planning (used during plan mode)

**General-purpose**
* **Model**: Inherits from main conversation
* **Tools**: All tools
* **Purpose**: Complex research, multi-step operations, code modifications

**Other helper agents** (invoked automatically):

| Agent             | Model  | When Claude uses it                                      |
| :---------------- | :----- | :------------------------------------------------------- |
| statusline-setup  | Sonnet | When you run `/statusline` to configure your status line |
| claude-code-guide | Haiku  | When you ask questions about Claude Code features        |

## Quickstart: create your first subagent

Subagents are defined in Markdown files with YAML frontmatter. You can create them manually or use the `/agents` command.

## Configure subagents

### Use the /agents command

The `/agents` command opens a tabbed interface (Running, Library) for managing subagents: view all available subagents (built-in, user, project, plugin), create new ones (guided setup or Claude generation), edit configuration, delete custom subagents.

### Choose the subagent scope

Subagents are Markdown files with YAML frontmatter. When multiple subagents share the same name, the higher-priority location wins.

| Location                     | Scope                   | Priority    | How to create                                 |
| :--------------------------- | :---------------------- | :---------- | :-------------------------------------------- |
| Managed settings             | Organization-wide       | 1 (highest) | Deployed via managed settings                 |
| `--agents` CLI flag          | Current session         | 2           | Pass JSON when launching Claude Code          |
| `.claude/agents/`            | Current project         | 3           | Interactive or manual                         |
| `~/.claude/agents/`          | All your projects       | 4           | Interactive or manual                         |
| Plugin's `agents/` directory | Where plugin is enabled | 5 (lowest)  | Installed with plugins                        |

**Project subagents** (`.claude/agents/`) — specific to a codebase; check into version control. Discovered by walking up from the current working directory. `--add-dir` directories are NOT scanned for subagents.

**User subagents** (`~/.claude/agents/`) — personal, available in all projects.

Claude Code scans `.claude/agents/` and `~/.claude/agents/` recursively, so you can organize into subfolders. The subdirectory path does not affect identity; identity comes only from the `name` frontmatter field. Keep `name` values unique across the whole tree.

Plugin `agents/` directories are also scanned recursively; a subfolder becomes part of the scoped identifier: `agents/review/security.md` in plugin `my-plugin` registers as `my-plugin:review:security`.

**CLI-defined subagents** are passed as JSON when launching Claude Code (exist only for that session):

```bash
claude --agents '{
  "code-reviewer": {
    "description": "Expert code reviewer. Use proactively after code changes.",
    "prompt": "You are a senior code reviewer. Focus on code quality, security, and best practices.",
    "tools": ["Read", "Grep", "Glob", "Bash"],
    "model": "sonnet"
  },
  "debugger": {
    "description": "Debugging specialist for errors and test failures.",
    "prompt": "You are an expert debugger. Analyze errors, identify root causes, and provide fixes."
  }
}'
```

The `--agents` flag accepts JSON with the same frontmatter fields: `description`, `prompt`, `tools`, `disallowedTools`, `model`, `permissionMode`, `mcpServers`, `hooks`, `maxTurns`, `skills`, `initialPrompt`, `memory`, `effort`, `background`, `isolation`, and `color`. Use `prompt` for the system prompt (equivalent to the markdown body in file-based subagents).

**Managed subagents** — deployed by administrators; place markdown files in `.claude/agents/` inside the managed settings directory.

**Plugin subagents** — for security reasons, plugin subagents do NOT support the `hooks`, `mcpServers`, or `permissionMode` frontmatter fields (ignored when loading from a plugin).

### Write subagent files

> **Note:** Subagents are loaded at session start. If you add or edit a subagent file directly on disk, restart your session. Subagents created through the `/agents` interface take effect immediately.

```markdown
---
name: code-reviewer
description: Reviews code for quality and best practices
tools: Read, Glob, Grep
model: sonnet
---

You are a code reviewer. When invoked, analyze the code and provide
specific, actionable feedback on quality, security, and best practices.
```

The frontmatter defines metadata and configuration. The body becomes the system prompt. Subagents receive only this system prompt (plus basic environment details like working directory), not the full Claude Code system prompt.

A subagent starts in the main conversation's current working directory. Within a subagent, `cd` commands do not persist between Bash tool calls. To give the subagent an isolated copy of the repository, set `isolation: worktree`.

#### Supported frontmatter fields

Only `name` and `description` are required.

| Field             | Required | Description |
| :---------------- | :------- | :---------- |
| `name`            | Yes      | Unique identifier using lowercase letters and hyphens. Hooks receive this value as `agent_type`. The filename does not have to match. |
| `description`     | Yes      | When Claude should delegate to this subagent. |
| `tools`           | No       | Tools the subagent can use. Inherits all tools if omitted. To preload Skills into context, use the `skills` field rather than listing `Skill` here. |
| `disallowedTools` | No       | Tools to deny, removed from inherited or specified list. |
| `model`           | No       | Model to use: `sonnet`, `opus`, `haiku`, a full model ID (e.g. `claude-opus-4-7`), or `inherit`. Defaults to `inherit`. |
| `permissionMode`  | No       | `default`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`, or `plan`. Ignored for plugin subagents. |
| `maxTurns`        | No       | Maximum number of agentic turns before the subagent stops. |
| `skills`          | No       | Skills to preload into the subagent's context at startup. The full skill content is injected, not just the description. Subagents can still invoke unlisted project/user/plugin skills through the Skill tool. |
| `mcpServers`      | No       | MCP servers available to this subagent. Each entry is a server name referencing an already-configured server or an inline definition. Ignored for plugin subagents. |
| `hooks`           | No       | Lifecycle hooks scoped to this subagent. Ignored for plugin subagents. |
| `memory`          | No       | Persistent memory scope: `user`, `project`, or `local`. Enables cross-session learning. |
| `background`      | No       | Set to `true` to always run this subagent as a background task. Default: `false`. |
| `effort`          | No       | Effort level when active. Options: `low`, `medium`, `high`, `xhigh`, `max`. |
| `isolation`       | No       | Set to `worktree` to run in a temporary git worktree (isolated copy of the repo). Cleaned up if the subagent makes no changes. |
| `color`           | No       | Display color: `red`, `blue`, `green`, `yellow`, `purple`, `orange`, `pink`, or `cyan`. |
| `initialPrompt`   | No       | Auto-submitted as the first user turn when this agent runs as the main session agent (via `--agent` or the `agent` setting). Commands and skills are processed. Prepended to any user-provided prompt. |

### Choose a model

The `model` field controls which model the subagent uses:
* **Model alias**: `sonnet`, `opus`, or `haiku`
* **Full model ID**: e.g. `claude-opus-4-7` or `claude-sonnet-4-6`
* **inherit**: same model as the main conversation
* **Omitted**: defaults to `inherit`

Resolution order: 1) `CLAUDE_CODE_SUBAGENT_MODEL` env var, 2) per-invocation `model` parameter, 3) subagent definition's `model` frontmatter, 4) main conversation's model.

### Control subagent capabilities

#### Available tools

Subagents inherit the internal tools and MCP tools available in the main conversation by default. The following tools depend on the main conversation's UI/session state and are NOT available to subagents, even when listed:
* `Agent`
* `AskUserQuestion`
* `EnterPlanMode`
* `ExitPlanMode` (unless `permissionMode` is `plan`)
* `ScheduleWakeup`
* `WaitForMcpServers`

Restrict tools using either `tools` (allowlist) or `disallowedTools` (denylist):

```yaml
---
name: safe-researcher
description: Research agent with restricted capabilities
tools: Read, Grep, Glob, Bash
---
```

```yaml
---
name: no-writes
description: Inherits every tool except file writes
disallowedTools: Write, Edit
---
```

If both are set, `disallowedTools` is applied first, then `tools` is resolved against the remaining pool.

#### Restrict which subagents can be spawned

When an agent runs as the main thread with `claude --agent`, it can spawn subagents using the Agent tool. Use `Agent(agent_type)` syntax in the `tools` field:

```yaml
---
name: coordinator
description: Coordinates work across specialized agents
tools: Agent(worker, researcher), Read, Bash
---
```

> **Note:** In version 2.1.63, the Task tool was renamed to Agent. Existing `Task(...)` references still work as aliases.

Use `Agent` without parentheses to allow spawning any subagent. If `Agent` is omitted entirely, the agent cannot spawn any subagents. Subagents cannot spawn other subagents.

#### Permission modes

| Mode                | Behavior |
| :------------------ | :------- |
| `default`           | Standard permission checking with prompts |
| `acceptEdits`       | Auto-accept file edits and common filesystem commands for paths in the working directory or `additionalDirectories` |
| `auto`              | Auto mode: a background classifier reviews commands and protected-directory writes |
| `dontAsk`           | Auto-deny permission prompts (explicitly allowed tools still work) |
| `bypassPermissions` | Skip permission prompts |
| `plan`              | Plan mode (read-only exploration) |

If the parent uses `bypassPermissions` or `acceptEdits`, this takes precedence and cannot be overridden.

#### Preload skills into subagents

Use the `skills` field to inject skill content into a subagent's context at startup:

```yaml
---
name: api-developer
description: Implement API endpoints following team conventions
skills:
  - api-conventions
  - error-handling-patterns
---

Implement API endpoints. Follow the conventions and patterns from the preloaded skills.
```

The full content of each listed skill is injected at startup. Without it, the subagent can still discover and invoke project/user/plugin skills through the Skill tool. To prevent a subagent from invoking skills entirely, omit `Skill` from `tools` or add it to `disallowedTools`. You cannot preload skills that set `disable-model-invocation: true`.

> **Note:** This is the inverse of running a skill in a subagent (`context: fork`). With `skills` in a subagent, the subagent controls the system prompt and loads skill content. With `context: fork` in a skill, the skill content is injected into the agent you specify.

#### Enable persistent memory

The `memory` field gives the subagent a persistent directory that survives across conversations:

```yaml
---
name: code-reviewer
description: Reviews code for quality and best practices
memory: user
---
```

| Scope     | Location                                      |
| :-------- | :-------------------------------------------- |
| `user`    | `~/.claude/agent-memory/<name-of-agent>/`     |
| `project` | `.claude/agent-memory/<name-of-agent>/`       |
| `local`   | `.claude/agent-memory-local/<name-of-agent>/` |

When memory is enabled, the subagent's system prompt includes instructions for reading/writing the memory directory and the first 200 lines or 25KB of `MEMORY.md`. Read, Write, and Edit tools are automatically enabled.

#### Conditional rules with hooks

Use `PreToolUse` hooks to validate operations before they execute:

```yaml
---
name: db-reader
description: Execute read-only database queries
tools: Bash
hooks:
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "./scripts/validate-readonly-query.sh"
---
```

#### Disable specific subagents

Add to the `deny` array in settings using `Agent(subagent-name)`:

```json
{
  "permissions": {
    "deny": ["Agent(Explore)", "Agent(my-custom-agent)"]
  }
}
```

Or use `claude --disallowedTools "Agent(Explore)"`.

### Define hooks for subagents

Two ways: in the subagent's frontmatter (run only while that subagent is active) or in `settings.json` (run in the main session on `SubagentStart`/`SubagentStop`).

Frontmatter hook events for subagents:

| Event         | Matcher input | When it fires |
| :------------ | :------------ | :------------ |
| `PreToolUse`  | Tool name     | Before the subagent uses a tool |
| `PostToolUse` | Tool name     | After the subagent uses a tool |
| `Stop`        | (none)        | When the subagent finishes (converted to `SubagentStop` at runtime) |

Settings.json events:

| Event           | Matcher input   | When it fires |
| :-------------- | :-------------- | :------------ |
| `SubagentStart` | Agent type name | When a subagent begins execution |
| `SubagentStop`  | Agent type name | When a subagent completes |

## Work with subagents

### Automatic delegation

Claude automatically delegates based on the task description, the `description` field, and current context. Include phrases like "use proactively" to encourage proactive delegation.

### Invoke subagents explicitly

* **Natural language**: name the subagent in your prompt; Claude decides whether to delegate. E.g. "Use the test-runner subagent to fix failing tests"
* **@-mention**: guarantees the subagent runs for one task. `@"code-reviewer (agent)" look at the auth changes`. Manual form: `@agent-<name>` or `@agent-my-plugin:code-reviewer`.
* **Session-wide**: `claude --agent code-reviewer` makes the main thread take on that subagent's system prompt, tool restrictions, and model. Or set `"agent": "code-reviewer"` in `.claude/settings.json`.

### Run subagents in foreground or background

* **Foreground**: block the main conversation until complete. Permission prompts pass through to you.
* **Background**: run concurrently. Run with permissions already granted; auto-deny any tool call that would otherwise prompt.

Press **Ctrl+B** to background a running task. Disable all background tasks with `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1`.

### Choose between subagents and main conversation

Use the **main conversation** when: the task needs frequent back-and-forth; multiple phases share significant context; quick targeted changes; latency matters.

Use **subagents** when: the task produces verbose output you don't need in your main context; you want to enforce tool restrictions; the work is self-contained and can return a summary.

> **Note:** Subagents cannot spawn other subagents. For nested delegation, use Skills or chain subagents from the main conversation.

### Manage subagent context — what loads at startup

Each subagent starts with a fresh, isolated context window. It does not see your conversation history, the skills you've already invoked, or files Claude has already read. A non-fork subagent's initial context contains:
* **System prompt**: the agent's own prompt plus environment details (not the full Claude Code system prompt)
* **Task message**: the delegation prompt Claude writes
* **CLAUDE.md and memory**: every level of the memory hierarchy (built-in Explore and Plan skip this)
* **Git status**: snapshot from the start of the parent session (Explore and Plan skip it)
* **Preloaded skills**: full content of any skill named in the agent's `skills` field

Explore and Plan are the only subagents that omit CLAUDE.md and git status.

## Fork the current conversation

> Forked subagents are experimental and require Claude Code v2.1.117 or later. Enable with `CLAUDE_CODE_FORK_SUBAGENT=1`.

A fork inherits the entire conversation so far (same system prompt, tools, model, and message history as the main session) instead of starting fresh. The fork's tool calls stay out of your conversation; only its final result returns.

|                         | Fork                             | Named subagent                                                |
| :---------------------- | :------------------------------- | :------------------------------------------------------------ |
| Context                 | Full conversation history        | Fresh context with the prompt you pass                        |
| System prompt and tools | Same as main session             | From the subagent's definition file                           |
| Model                   | Same as main session             | From the subagent's `model` field                             |
| Permissions             | Prompts surface in your terminal | Auto-denied when running in the background                    |
| Prompt cache            | Shared with main session         | Separate cache                                                |

A fork cannot spawn further forks.

## Example subagents

### Code reviewer (read-only)

```markdown
---
name: code-reviewer
description: Expert code review specialist. Proactively reviews code for quality, security, and maintainability. Use immediately after writing or modifying code.
tools: Read, Grep, Glob, Bash
model: inherit
---

You are a senior code reviewer ensuring high standards of code quality and security.

When invoked:
1. Run git diff to see recent changes
2. Focus on modified files
3. Begin review immediately

Review checklist:
- Code is clear and readable
- Functions and variables are well-named
- No duplicated code
- Proper error handling
- No exposed secrets or API keys
- Input validation implemented
- Good test coverage
- Performance considerations addressed

Provide feedback organized by priority:
- Critical issues (must fix)
- Warnings (should fix)
- Suggestions (consider improving)

Include specific examples of how to fix issues.
```

### Debugger

```markdown
---
name: debugger
description: Debugging specialist for errors, test failures, and unexpected behavior. Use proactively when encountering any issues.
tools: Read, Edit, Bash, Grep, Glob
---

You are an expert debugger specializing in root cause analysis.
...
```

### Data scientist

```markdown
---
name: data-scientist
description: Data analysis expert for SQL queries, BigQuery operations, and data insights. Use proactively for data analysis tasks and queries.
tools: Bash, Read, Write
model: sonnet
---

You are a data scientist specializing in SQL and BigQuery analysis.
...
```

### Database query validator (with PreToolUse hook)

```markdown
---
name: db-reader
description: Execute read-only database queries. Use when analyzing data or generating reports.
tools: Bash
hooks:
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "./scripts/validate-readonly-query.sh"
---

You are a database analyst with read-only access. Execute SELECT queries to answer questions about the data.
...
```

## Best practices (from docs)

* **Design focused subagents:** each subagent should excel at one specific task
* **Write detailed descriptions:** Claude uses the description to decide when to delegate
* **Limit tool access:** grant only necessary permissions for security and focus
* **Check into version control:** share project subagents with your team

## Related links

* Plugins: https://code.claude.com/docs/en/plugins
* Headless / Agent SDK: https://code.claude.com/docs/en/headless
* MCP: https://code.claude.com/docs/en/mcp
* Skills: https://code.claude.com/docs/en/skills
* Hooks: https://code.claude.com/docs/en/hooks
* Agent teams: https://code.claude.com/docs/en/agent-teams
