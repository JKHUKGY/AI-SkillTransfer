<!-- Source: https://developers.openai.com/codex/subagents | Fetched: 2026-05-27 -->

# Subagents in Codex

## Overview

Codex enables subagent workflows that spawn specialized agents in parallel to handle complex tasks. The system orchestrates agent spawning, result collection, and thread management automatically.

## Key Capabilities

**Core Features:**
- Spawn multiple specialized agents simultaneously
- Custom agent definitions with distinct configurations
- Parallel execution for complex, multi-step workflows
- Consolidated response aggregation

## Availability & Constraints

"Current Codex releases enable subagent workflows by default." Activity appears in the Codex app and CLI. Token consumption increases proportionally since each subagent performs independent model and tool work.

## Workflow Pattern

Codex handles orchestration including agent spawning, instruction routing, result waiting, and thread closure. "Codex only spawns a new agent when you explicitly ask it to do so."

**Example prompt:**
```
I would like to review the following points on the current PR (this branch vs main).
Spawn one agent per point, wait for all of them, and summarize the result for each point.
1. Security issue
2. Code quality
3. Bugs
4. Race
5. Test flakiness
6. Maintainability of the code
```

## Managing Subagents

- Use `/agent` in CLI to switch between active threads
- Direct Codex to steer, stop, or close running subagents
- Approval requests surface from inactive threads with source labels
- Press `o` to open that thread before approving/rejecting

## Sandbox & Approval Inheritance

"Subagents inherit your current sandbox policy." Runtime overrides apply to child agents, including permission changes and approval choices. Custom agent files can override sandbox configuration individually.

## Built-in Agents

- `default`: General-purpose fallback
- `worker`: Execution-focused implementation
- `explorer`: Read-heavy codebase analysis

## Custom Agent Definition

Place TOML files in `~/.codex/agents/` (personal) or `.codex/agents/` (project-scoped).

**Required fields:**
```toml
name = "agent_name"
description = "When Codex should use this agent"
developer_instructions = "Core behavior guidance"
```

**Optional fields:**
- `nickname_candidates` (string array)
- `model`
- `model_reasoning_effort`
- `sandbox_mode`
- `mcp_servers`
- `skills.config`

## Global Subagent Settings

Configure under `[agents]` in main config:

| Field | Type | Purpose |
|-------|------|---------|
| `agents.max_threads` | number | Concurrent thread cap (default: 6) |
| `agents.max_depth` | number | Nesting depth limit (default: 1) |
| `agents.job_max_runtime_seconds` | number | CSV job worker timeout |

**Important:** "Keep the default unless you specifically need recursive delegation. Raising this value can turn broad delegation instructions into repeated fan-out, which increases token usage, latency, and local resource consumption."

## Display Nicknames

```toml
nickname_candidates = ["Atlas", "Delta", "Echo"]
```

"Nicknames are presentation-only. Codex still identifies and spawns the agent by its `name`."

## Example 1: PR Review Configuration

**`.codex/config.toml`:**
```toml
[agents]
max_threads = 6
max_depth = 1
```

**`.codex/agents/pr-explorer.toml`:**
```toml
name = "pr_explorer"
description = "Read-only codebase explorer for gathering evidence before changes"
model = "gpt-5.3-codex-spark"
model_reasoning_effort = "medium"
sandbox_mode = "read-only"
developer_instructions = """
Stay in exploration mode.
Trace the real execution path, cite files and symbols, and avoid proposing fixes
unless the parent agent asks for them.
"""
```

**`.codex/agents/reviewer.toml`:**
```toml
name = "reviewer"
description = "PR reviewer focused on correctness, security, and missing tests"
model = "gpt-5.4"
model_reasoning_effort = "high"
sandbox_mode = "read-only"
developer_instructions = """
Review code like an owner.
Prioritize correctness, security, behavior regressions, and missing test coverage.
Lead with concrete findings, include reproduction steps when possible.
"""
```

**`.codex/agents/docs-researcher.toml`:**
```toml
name = "docs_researcher"
description = "Documentation specialist using docs MCP server"
model = "gpt-5.4-mini"
model_reasoning_effort = "medium"
sandbox_mode = "read-only"
developer_instructions = """
Use the docs MCP server to confirm APIs, options, and version-specific behavior.
Return concise answers with links or exact references when available.
"""

[mcp_servers.openaiDeveloperDocs]
url = "https://developers.openai.com/mcp"
```

## Example 2: Frontend Integration Debugging

**`.codex/agents/code-mapper.toml`:**
```toml
name = "code_mapper"
description = "Read-only explorer for locating relevant frontend/backend code"
model = "gpt-5.4-mini"
model_reasoning_effort = "medium"
sandbox_mode = "read-only"
developer_instructions = """
Map the code that owns the failing UI flow.
Identify entry points, state transitions, and likely files.
"""
```

**`.codex/agents/browser-debugger.toml`:**
```toml
name = "browser_debugger"
description = "UI debugger using browser tooling"
model = "gpt-5.4"
model_reasoning_effort = "high"
sandbox_mode = "workspace-write"
developer_instructions = """
Reproduce the issue in the browser, capture exact steps, and report behavior.
Use browser tooling for screenshots, console output, and network evidence.
"""

[mcp_servers.chrome_devtools]
url = "http://localhost:3000/mcp"
startup_timeout_sec = 20
```

**`.codex/agents/ui-fixer.toml`:**
```toml
name = "ui_fixer"
description = "Implementation-focused agent for targeted fixes"
model = "gpt-5.3-codex-spark"
model_reasoning_effort = "medium"
developer_instructions = """
Own the fix once the issue is reproduced.
Make the smallest defensible change, keep unrelated files untouched.
"""
```

## CSV Batch Processing (Experimental)

Use `spawn_agents_on_csv` for repeated similar tasks mapped to rows:

```
spawn_agents_on_csv with:
- csv_path: source file path
- id_column: stable item identifiers
- instruction: template with {column_name} placeholders
- output_schema: JSON object shape definition
- output_csv_path: results destination
- max_concurrency: parallel worker limit
- max_runtime_seconds: per-worker timeout
```

Each worker calls `report_agent_job_result` exactly once. "The exported CSV includes the original row data plus metadata such as `job_id`, `item_id`, `status`, `last_error`, and `result_json`."

Exported results include job status, error messages, and structured JSON output.

## Conceptual overview (from /codex/concepts/subagents)

- **What they are:** specialized agents Codex spawns to handle specific tasks
  in parallel; a "subagent workflow" is when "Codex runs parallel agents and
  combines their results."
- **Problem solved:** context pollution / context rot — "useful information gets
  buried under noisy intermediate output" (logs, test results, stack traces).
- **Delegation is explicit:** Codex does NOT auto-spawn subagents. Trigger with
  instructions like "spawn two agents", "delegate this work in parallel", or
  "use one agent per point."
- **Threads:** each agent runs on its own CLI thread; inspect/switch with `/agent`.
- **Cost:** subagent workflows consume more tokens than single-agent runs (each
  does its own model + tool work).
- **Best for:** read-heavy tasks (exploration, tests, triage, summarization),
  parallel analysis of large documents, returning distilled summaries.
- **Caution:** parallel write-heavy workflows can create edit conflicts and
  coordination overhead.
- **Model selection examples:** `gpt-5.5` (demanding multi-step), `gpt-5.4-mini`
  (faster/lighter), `gpt-5.3-codex-spark` (near-instant text-only iteration).

## Related Documentation Links

- [Subagent Concepts](/codex/concepts/subagents)
- [Subagents Configuration](/codex/subagents)
- [Models](/codex/models)
- [Config Basics](/codex/config-basic)
- [Agent Approvals & Security](/codex/agent-approvals-security)
- [MCP Integration](/codex/mcp)
