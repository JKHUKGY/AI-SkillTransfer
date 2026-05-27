<!-- Source: https://developers.openai.com/codex/config-basic | Fetched: 2026-05-27 -->

# Codex Config Basics

## Config file locations (layers)

- **User-level**: `~/.codex/config.toml`
- **Project-level**: `.codex/config.toml` (in your repo; requires trust)
- **System** (Unix): `/etc/codex/config.toml`

From the IDE extension: gear icon -> **Codex Settings > Open config.toml**.

## Configuration precedence (highest to lowest)

1. CLI flags and `--config` overrides
2. Project config files (`.codex/config.toml`, closest to working dir wins)
3. Profile files selected with `--profile profile-name`
4. User config (`~/.codex/config.toml`)
5. System config (`/etc/codex/config.toml`)
6. Built-in defaults

## Essential options

### Model

```toml
model = "gpt-5.5"
```

### Approval policy

```toml
approval_policy = "on-request"   # also: "untrusted", "never"
```

### Sandbox mode

```toml
sandbox_mode = "workspace-write" # also: "read-only", "danger-full-access"
```

### Reasoning effort

```toml
model_reasoning_effort = "high"
```

### Personality (communication style)

```toml
personality = "friendly"   # or "pragmatic" or "none"
```

### Web search

```toml
web_search = "cached"   # default; or "live" / "disabled"
```

### Log directory

```toml
log_dir = "/absolute/path/to/codex-logs"
```

Or via CLI: `codex -c log_dir=./.codex-log`

## Feature flags

```toml
[features]
shell_snapshot = true
memories = false
web_search = true
```

Notable features: `hooks`, `fast_mode`, `memories`, `multi_agent`,
`personality`, `shell_snapshot`, `undo`.

Enable via CLI with `--enable feature_name`, or disable by setting `false`.

## Permission profiles

Built-in profiles: `:read-only`, `:workspace`, `:danger-full-access`. Custom
profiles use `[permissions.<name>]` tables with a matching `default_permissions`
value.

## Profiles

Select an active profile with `profile = "name"` in config, or `--profile name`
on the CLI. Profile files live at `$CODEX_HOME/<profile-name>.config.toml`.

## Reference links

- Config basics: https://developers.openai.com/codex/config-basic
- Advanced config: https://developers.openai.com/codex/config-advanced
- Sandbox and approvals: https://developers.openai.com/codex/agent-approvals-security
- Permissions: https://developers.openai.com/codex/permissions
- Hooks: https://developers.openai.com/codex/hooks
