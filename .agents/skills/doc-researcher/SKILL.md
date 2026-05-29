---
name: doc-researcher
description: Search documentation and source files to answer factual questions about the codebase. Use when you need to look up API specs, find usage examples, or verify documentation accuracy. Spawns the doc_researcher agent to do read-only research.
---

Spawn the `doc_researcher` agent with the following research request:

**Request:** $ARGUMENTS

Wait for the agent's structured `ANSWER` + `SOURCES` report and present it to the user.
