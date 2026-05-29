---
name: session-manager
description: Create, resume, or close named work sessions that persist context between
  Codex conversations.
metadata:
  claude_argument_hint: <action> <session-name>
  claude_arguments: '{''action'': ''create | resume | close | list'', ''session_name'':
    ''name of the session to manage''}'
---

# Session Manager

Manage persistent work sessions stored under `sessions/` in the current working directory.

## Inputs

The user provides two inputs:
- **action** — one of: `create`, `resume`, `close`, `list`
- **session name** — the name of the session (required for create/resume/close; omit for list)

Example: "create a session called my-project" or "resume the session named research-notes"

## Procedure

### Action: `create`

1. Check whether `sessions/<session-name>/` already exists. If it does, tell the user the session already exists and stop.
2. Create the directory `sessions/<session-name>/`.
3. Write the following content to `sessions/<session-name>/config.json` (create the file):
   ```json
   {
     "name": "<session-name>",
     "created": "<ISO timestamp>",
     "status": "active"
   }
   ```
4. Tell the user: "Session `<session-name>` created. Resume it next time with: session-manager resume <session-name>"

### Action: `resume`

1. Read `sessions/<session-name>/config.json`.

   If the file does not exist, tell the user: "Session `<session-name>` not found. Use `session-manager list` to see available sessions." Then stop.

2. Read `sessions/<session-name>/notes.md` if it exists and surface its content to the user as prior context.
3. Write the following updates to `sessions/<session-name>/config.json` (update the file in place):
   - Set `"status"` to `"active"`
   - Add `"resumed_at"` with the current ISO timestamp

### Action: `close`

1. Read `sessions/<session-name>/config.json`.

   If the file does not exist, tell the user the session was not found and stop.

2. Write the following updates to `sessions/<session-name>/config.json` (update the file in place):
   - Set `"status"` to `"closed"`
   - Add `"closed_at"` with the current ISO timestamp
3. Count remaining active sessions and tell the user: "Session closed. X sessions remain active."

### Action: `list`

1. Find all files matching `sessions/*/config.json` and read each.
2. Display a table: session name, status, created date.
3. If no sessions exist, say: "No sessions yet. Create one with: session-manager create <name>"

## Cross-skill integration

To save research findings to a session, invoke the `doc-researcher` skill and ask it to append findings to `sessions/<session-name>/notes.md`.
