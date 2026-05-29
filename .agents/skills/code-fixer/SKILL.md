---
name: code-fixer
description: Fix a specific bug in the codebase. Spawns the code_fixer agent to locate the issue, apply a minimal fix, and verify it passes. Use when you have a clear bug description and want it patched automatically.
---

Spawn the `code_fixer` agent with the following bug report:

**Bug:** $ARGUMENTS

The agent will locate the code, apply a minimal fix, run verification, and return a STATUS report. Present the full report to the user.
