---
name: test-runner
description: Run the project's tests and return a structured pass/fail report. Spawns the test_runner agent to execute tests and triage failures. Use before committing or after making changes to verify nothing is broken.
---

Spawn the `test_runner` agent with the following instructions:

**Test command:** $ARGUMENTS

If no command is provided, default to running all tests found in the `tests/` directory.

Wait for the agent's TEST REPORT and present it to the user with the summary and any failures.
