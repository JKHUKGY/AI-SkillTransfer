<!-- Source: https://developers.openai.com/codex/config-reference | Fetched: 2026-05-27 -->

# Codex Configuration Reference (`config.toml`)

User-level configuration lives in `~/.codex/config.toml`; project-scoped
overrides live in `.codex/config.toml`. Project-scoped config requires explicit
project trust via `projects.<path>.trust_level = "trusted"`. Some keys are
machine-local only (e.g. `openai_base_url`, `model_provider`, `notify`, and
telemetry routing keys) and cannot be overridden in project-scoped config.

The Codex home directory is `~/.codex/` by default; override with the
`CODEX_HOME` environment variable. Profile files live at
`$CODEX_HOME/<profile-name>.config.toml`.

## Core model configuration

| Key | Type | Details |
|-----|------|---------|
| `model` | string | Model identifier (e.g., `gpt-5.5`) |
| `model_provider` | string | Provider ID from `model_providers`; defaults to `openai` |
| `model_context_window` | number | Available context tokens for active model |
| `model_auto_compact_token_limit` | number | Token threshold triggering automatic history compaction |
| `model_instructions_file` | string (path) | File replacing built-in instructions instead of `AGENTS.md` |
| `model_reasoning_effort` | enum | `minimal`, `low`, `medium`, `high`, `xhigh` (Responses API only) |
| `model_reasoning_summary` | enum | `auto`, `concise`, `detailed`, `none` |
| `model_supports_reasoning_summaries` | boolean | Force sending/omitting reasoning metadata |
| `model_verbosity` | enum | GPT-5 Responses API override: `low`, `medium`, `high` |
| `plan_mode_reasoning_effort` | enum | Plan-mode-specific override |

## Model provider configuration

```toml
[model_providers.<id>]
name = "string"                           # Display name
base_url = "string"                       # API endpoint
env_key = "string"                        # Environment variable for API key
env_key_instructions = "string"           # Setup guidance text
experimental_bearer_token = "string"      # Direct bearer token (discouraged)
requires_openai_auth = boolean            # Use OpenAI authentication
supports_websockets = boolean             # Responses API WebSocket support
wire_api = "responses"                    # Protocol; default when omitted
request_max_retries = number              # HTTP retry count (default: 4)
stream_idle_timeout_ms = number           # SSE idle timeout (default: 300000)
stream_max_retries = number               # SSE retry count (default: 5)

[model_providers.<id>.auth]
command = "string"
args = ["array", "of", "strings"]
cwd = "string"
timeout_ms = number                       # default: 5000
refresh_interval_ms = number              # default: 300000

[model_providers.<id>.http_headers]
"header-name" = "value"

[model_providers.<id>.env_http_headers]
"header-name" = "ENV_VAR"

[model_providers.<id>.query_params]
"param" = "value"

[model_providers.amazon-bedrock.aws]
region = "string"
profile = "string"
```

Built-in provider IDs (reserved): `openai`, `ollama`, `lmstudio`, `amazon-bedrock`.

## Approval & sandbox configuration

### Approval policy

```toml
approval_policy = "untrusted"             # All tools require approval
approval_policy = "on-request"            # Interactive approval prompts
approval_policy = "never"                 # No approval prompts (non-interactive)

[approval_policy.granular]
sandbox_approval = boolean
rules = boolean
mcp_elicitations = boolean
request_permissions = boolean
skill_approval = boolean                  # Skill-script approval prompts

approvals_reviewer = "user"               # default; or "auto_review"
```

### Sandbox mode

```toml
sandbox_mode = "read-only"                # Filesystem/network read-only
sandbox_mode = "workspace-write"          # Write access to workspace roots
sandbox_mode = "danger-full-access"       # Unrestricted access

[sandbox_workspace_write]
writable_roots = ["/path1", "/path2"]
exclude_slash_tmp = boolean
exclude_tmpdir_env_var = boolean
network_access = boolean
```

## Permissions profiles

```toml
[permissions.<name>.filesystem]
"/absolute/path" = "read"                 # read | write | deny
"**/*.env" = "deny"
":minimal" = true
":workspace_roots" = true
glob_scan_max_depth = 5

[permissions.<name>.filesystem.":workspace_roots"]
"." = "read"
"subdir" = "write"

[permissions.<name>.workspace_roots]
"/path" = true

[permissions.<name>.network]
enabled = boolean
mode = "limited"                          # limited | full
proxy_url = "http://127.0.0.1:3128"
socks_url = "http://127.0.0.1:8081"
enable_socks5 = boolean
enable_socks5_udp = boolean
allow_local_binding = boolean
allow_upstream_proxy = boolean
dangerously_allow_all_unix_sockets = boolean
dangerously_allow_non_loopback_proxy = boolean

[permissions.<name>.network.domains]
"example.com" = "allow"
"*.example.com" = "allow"                 # subdomains only
"**.example.com" = "allow"                # apex + subdomains
"*" = "allow"
"blocked.com" = "deny"                    # deny wins on conflicts

[permissions.<name>.network.unix_sockets]
"/var/run/docker.sock" = "allow"
```

Built-in permission profiles: `:read-only`, `:workspace`, `:danger-full-access`.
Set default with `default_permissions = "profile-name"`.

## Features configuration

```toml
[features]
shell_tool = boolean                      # default: true
unified_exec = boolean                    # PTY-backed exec (default true, except Windows)
multi_agent = boolean                     # Agent collaboration (default: true)
fast_mode = boolean                       # default: true
personality = boolean                     # default: true
web_search = boolean                      # deprecated; use top-level web_search
web_search_cached = boolean               # deprecated
web_search_request = boolean              # deprecated
shell_snapshot = boolean                  # default: true
undo = boolean                            # default: false
memories = boolean                        # default: false
hooks = boolean
codex_hooks = boolean                     # deprecated alias for hooks
codex_git_commit = boolean
apps = boolean                            # experimental
skill_mcp_dependency_install = boolean    # auto-install MCP for skills (default: true)
prevent_idle_sleep = boolean              # experimental
enable_request_compression = boolean      # zstd (default: true)
# child_agents_md = boolean               # hierarchical AGENTS.md guidance (see agents-md.md)

[features.network_proxy]
enabled = boolean                         # default: false
proxy_url = "http://127.0.0.1:3128"
socks_url = "http://127.0.0.1:8081"
enable_socks5 = boolean                   # default: true
enable_socks5_udp = boolean               # default: true
allow_local_binding = boolean             # default: false
allow_upstream_proxy = boolean            # default: true
dangerously_allow_all_unix_sockets = boolean
dangerously_allow_non_loopback_proxy = boolean

[features.network_proxy.domains]
"api.example.com" = "allow"
"blocked.com" = "deny"

[features.network_proxy.unix_sockets]
"/var/run/docker.sock" = "allow"
```

## MCP server configuration

```toml
[mcp_servers.<id>]
# Stdio server
command = "string"
args = ["arg1", "arg2"]
cwd = "string"
env = { VAR = "value" }
env_vars = ["VAR1", "VAR2"]               # whitelist env vars

# HTTP server
url = "string"
http_headers = { "X-Key" = "value" }
env_http_headers = { "X-Auth" = "AUTH_ENV" }
bearer_token_env_var = "string"

# General
enabled = boolean                         # default: true
required = boolean                        # fail startup if unavailable
startup_timeout_sec = number              # override 10s default
startup_timeout_ms = number
tool_timeout_sec = number                 # override 60s default

# Tool management
enabled_tools = ["tool1", "tool2"]
disabled_tools = ["tool3", "tool4"]
default_tools_approval_mode = "auto"      # auto | prompt | approve

[mcp_servers.<id>.tools.<tool>]
approval_mode = "prompt"
enabled = boolean

# OAuth
scopes = ["scope1", "scope2"]
oauth_resource = "string"
experimental_environment = "local"        # local | remote

# OAuth callback (top-level)
mcp_oauth_callback_port = 8080
mcp_oauth_callback_url = "string"
mcp_oauth_credentials_store = "auto"      # auto | file | keyring
```

## Web search

```toml
web_search = "disabled"                   # disabled | cached (default) | live

[tools.web_search]
context_size = "low"                      # low | medium | high
allowed_domains = ["example.com"]
location = { country = "US", region = "CA", city = "SF", timezone = "PST" }
```

## Shell environment policy

```toml
[shell_environment_policy]
inherit = "all"                           # all | core | none
include_only = ["VAR1*", "VAR2*"]
exclude = ["*_SECRET", "*_KEY"]
ignore_default_excludes = boolean
experimental_use_profile = boolean
set = { VAR = "value" }
```

## Skills configuration

```toml
[[skills.config]]
path = "/path/to/skill"                   # skill folder path
enabled = boolean                         # enable/disable without deleting
```

## Agents (subagents) configuration

```toml
[agents]
max_threads = 6                           # max concurrent threads (default: 6)
max_depth = 1                             # max nesting depth (default: 1)
job_max_runtime_seconds = 1800            # default per-worker (CSV job) timeout

[agents.<name>]
description = "string"                     # guidance for agent selection
config_file = "path/to/config.toml"        # role-specific config layer
nickname_candidates = ["nick1", "nick2"]   # display nicknames (presentation only)
```

(See `codex-subagents.md` for the full custom-agent TOML file format placed in
`~/.codex/agents/` or `.codex/agents/`.)

## Hooks configuration

```toml
[hooks]
PreToolUse = [ { hooks = [{ command = "echo tool" }] } ]
PostToolUse = [ { hooks = [{ command = "echo done" }] } ]
PermissionRequest = [ { hooks = [{ command = "notify" }] } ]
PreCompact = []
PostCompact = []
SessionStart = []
SubagentStart = []
SubagentStop = []
UserPromptSubmit = []
Stop = []

[[hooks.PreToolUse]]
hooks = [ { command = "sh", commandWindows = "cmd.exe /c" } ]
```

## Project configuration

```toml
project_doc_fallback_filenames = ["AGENTS.md", "CODEX.md"]
project_doc_max_bytes = 65536             # max bytes read from AGENTS.md (default 32 KiB)
project_root_markers = [".git", ".hg"]

[projects.<path>]
trust_level = "trusted"                   # trusted | untrusted
```

## Profiles & authentication

```toml
profile = "profile-name"                  # select active profile
forced_login_method = "chatgpt"           # chatgpt | api
forced_chatgpt_workspace_id = "uuid"
cli_auth_credentials_store = "auto"       # auto | file | keyring
```

Profile files: `$CODEX_HOME/<profile-name>.config.toml`.

## History & session persistence

```toml
[history]
persistence = "save-all"                  # save-all | none
max_bytes = 1073741824

sqlite_home = "/path/to/state"
```

## Memories configuration

```toml
[memories]
use_memories = boolean                    # inject memories (default: true)
generate_memories = boolean               # store new memories (default: true)
disable_on_external_context = boolean     # default: false
consolidation_model = "gpt-5.5"
extract_model = "gpt-5.5"
min_rollout_idle_hours = 6                # 1-48
max_rollout_age_days = 30                 # 0-90
max_rollouts_per_startup = 16             # <=128
max_raw_memories_for_consolidation = 256  # <=4096
max_unused_days = 30                      # 0-365
min_rate_limit_remaining_percent = 25     # 0-100
```

## Review / models / misc instructions

```toml
review_model = "gpt-5.5"                   # override for /review
personality = "friendly"                   # none | friendly | pragmatic (default)
commit_attribution = "Codex <noreply@openai.com>"
developer_instructions = "string"          # extra session instructions
instructions = "string"                    # reserved for future use
```

## Other notable top-level keys

```toml
openai_base_url = "https://api.openai.com/v1"   # machine-local only
chatgpt_base_url = "string"
oss_provider = "ollama"                    # ollama | lmstudio (--oss default)
service_tier = "flex"                      # flex | fast | catalog tier ID
tool_output_token_limit = 4000
file_opener = "vscode"                     # vscode | cursor | windsurf | none
model_catalog_json = "/path/to/catalog.json"
log_dir = "/path/to/logs"                  # default: $CODEX_HOME/log
check_for_update_on_startup = boolean      # default: true
allow_login_shell = boolean                # default: true
notify = ["notify-send"]                   # notification command (machine-local)
```

(The page also documents TUI keymap/theme/status-line, OTEL telemetry, Windows
sandbox, apps/connectors, and tool-suggest sections — omitted here as not
relevant to skill conversion.)

## Reference links

- Config reference: https://developers.openai.com/codex/config-reference
- Config basics: https://developers.openai.com/codex/config-basic
- Advanced config: https://developers.openai.com/codex/config-advanced
- Sample config: https://developers.openai.com/codex/config-sample
