---
name: audit-worker
description: Read-only project scanner. Scans a directory for health signals (uncommitted changes, TODOs, large files, missing README/LICENSE, recent git activity) and returns a structured findings list. Spawned by the project-auditor skill.
---

Spawn the `audit_worker` agent with the following scanning request:

**Target directory and instructions:** $ARGUMENTS

Wait for the agent's `FINDINGS` report and return it verbatim.
