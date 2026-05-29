---
name: session-manager
description: Create, resume, or close named work sessions that persist context between Claude conversations.
argument-hint: "<action> <session-name>"
arguments:
  action: "create | resume | close | list"
  session_name: "name of the session to manage"
user-invocable: true
hooks:
  PostToolUse:
    - matcher: Write
      command: echo "[session] state written at ${CLAUDE_SESSION_ID}"
shell: bash
---

# Session Manager

Manage persistent work sessions stored under `${CLAUDE_SKILL_DIR}/sessions/`.

## Inputs

- `$ARGUMENTS[0]` — action: `create`, `resume`, `close`, or `list`
- `$ARGUMENTS[1]` — session name (required for create/resume/close)

## Procedure

### Action: `create`

1. Check that `${CLAUDE_SKILL_DIR}/sessions/$ARGUMENTS[1]/` does not already exist. If it does, tell the user the session already exists and stop.
2. The sessions directory should be created at `${CLAUDE_SKILL_DIR}/sessions/$ARGUMENTS[1]/`.
3. Write a `config.json` to that directory with this content:
   ```json
   {
     "name": "$ARGUMENTS[1]",
     "created": "<ISO timestamp>",
     "claude_session_id": "${CLAUDE_SESSION_ID}",
     "status": "active"
   }
   ```
4. Tell the user: "Session `$ARGUMENTS[1]` created. Resume it next time with `/session-manager resume $ARGUMENTS[1]`."

### Action: `resume`

1. Read `${CLAUDE_SKILL_DIR}/sessions/$ARGUMENTS[1]/config.json`. If it does not exist, tell the user "Session not found" and list available sessions with `/session-manager list`.
2. Read any `notes.md` in the session directory and surface it to the user as prior context.
3. Update `config.json` — the `status` field should be updated to `"active"` and a `resumed_at` timestamp should be added.

### Action: `close`

1. Read `${CLAUDE_SKILL_DIR}/sessions/$ARGUMENTS[1]/config.json`. If missing, tell the user and stop.
2. Update `config.json` — the `status` field should be set to `"closed"` and a `closed_at` timestamp added.
3. Tell the user the session is closed and how many sessions remain active.

### Action: `list`

1. Glob `${CLAUDE_SKILL_DIR}/sessions/*/config.json` and read each.
2. Display a table: session name, status, created date.
3. If no sessions exist, say "No sessions yet. Create one with `/session-manager create <name>`."

## Cross-skill integration

For saving research to a session, use `/doc-researcher` and ask it to append findings to `${CLAUDE_SKILL_DIR}/sessions/$ARGUMENTS[1]/notes.md`.
