<!-- Source: https://agentskills.io | Fetched: 2026-05-27 -->

# Agent Skills Open Standard (agentskills.io)

> A standardized way to give AI agents new capabilities and expertise.

## What are Agent Skills?

Agent Skills are a lightweight, open format for extending AI agent capabilities with specialized knowledge and workflows.

At its core, a skill is a folder containing a `SKILL.md` file. This file includes metadata (`name` and `description`, at minimum) and instructions that tell an agent how to perform a specific task. Skills can also bundle scripts, reference materials, templates, and other resources.

```
my-skill/
├── SKILL.md          # Required: metadata + instructions
├── scripts/          # Optional: executable code
├── references/       # Optional: documentation
├── assets/           # Optional: templates, resources
└── ...               # Any additional files or directories
```

## Why Agent Skills?

Skills package procedural knowledge and company-, team-, and user-specific context into portable, version-controlled folders that agents load on demand:
* **Domain expertise**: Capture specialized knowledge as reusable instructions and resources.
* **Repeatable workflows**: Turn multi-step tasks into consistent, auditable procedures.
* **Cross-product reuse**: Build a skill once and use it across any skills-compatible agent.

## How do Agent Skills work? (progressive disclosure, three stages)

1. **Discovery**: At startup, agents load only the name and description of each available skill — just enough to know when it might be relevant.
2. **Activation**: When a task matches a skill's description, the agent reads the full `SKILL.md` instructions into context.
3. **Execution**: The agent follows the instructions, optionally executing bundled code or loading referenced files as needed.

Full instructions load only when a task calls for them, so agents can keep many skills on hand with only a small context footprint.

## Open development

The Agent Skills format was originally developed by Anthropic, released as an open standard, and adopted by a growing number of agent products. GitHub: https://github.com/agentskills/agentskills

## Tools that support the Agent Skills standard (from the Client Showcase)

This is HIGHLY relevant to converting Claude skills to other platforms. Notable entries and their skills docs:

| Tool | Skills documentation URL |
| :--- | :----------------------- |
| **Claude** | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview |
| **Claude Code** | https://code.claude.com/docs/en/skills |
| **OpenAI Codex** | https://developers.openai.com/codex/skills/ (source: https://github.com/openai/codex) |
| GitHub Copilot | https://docs.github.com/en/copilot/concepts/agents/about-agent-skills |
| VS Code | https://code.visualstudio.com/docs/copilot/customization/agent-skills |
| Cursor | https://cursor.com/docs/context/skills |
| Gemini CLI | https://geminicli.com/docs/cli/skills/ |
| OpenCode | https://opencode.ai/docs/skills/ |
| OpenHands | https://docs.openhands.dev/overview/skills |
| Goose | https://block.github.io/goose/docs/guides/context-engineering/using-skills/ |
| Amp | https://ampcode.com/manual#agent-skills |
| Letta | https://docs.letta.com/letta-code/skills/ |
| Roo Code | https://docs.roocode.com/features/skills |
| Kiro | https://kiro.dev/docs/skills/ |
| Factory | https://docs.factory.ai/cli/configuration/skills |
| Junie (JetBrains) | https://junie.jetbrains.com/docs/agent-skills.html |

(Many more clients listed; this confirms a SINGLE SKILL.md format is shared across these tools. Conversion between Claude and Codex skills is largely a matter of mapping platform-specific frontmatter extensions, since the core SKILL.md format is the same open standard.)

## Get started

* Quickstart: https://agentskills.io/skill-creation/quickstart
* Specification: https://agentskills.io/specification
* Client showcase: https://agentskills.io/clients
* llms.txt index: https://agentskills.io/llms.txt
