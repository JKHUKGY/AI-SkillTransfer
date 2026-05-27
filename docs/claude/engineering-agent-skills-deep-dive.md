<!-- Source: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills | Fetched: 2026-05-27 -->

# Equipping agents for the real world with Agent Skills (engineering deep-dive)

## Core Concept

Agent Skills are directories containing organized instructions, scripts, and resources that extend Claude's capabilities — "a new way to build specialized agents using files and folders," transforming general-purpose agents into domain-specialized tools.

## SKILL.md Format and Structure

The foundational component is a `SKILL.md` file that must begin with YAML frontmatter containing required metadata:
- `name`: Skill identifier
- `description`: Purpose and use cases

"At startup, the agent pre-loads the `name` and `description` of every installed skill into its system prompt."

## Progressive Disclosure Architecture (three levels of loading)

**Level 1 - Metadata:** Name and description loaded at startup, enabling Claude to recognize when each skill applies without consuming full context.

**Level 2 - Core Instructions:** The complete `SKILL.md` body loads when Claude determines the skill is relevant to the current task.

**Level 3+ - Referenced Files:** Additional files bundled within the skill directory (e.g., `reference.md`, `forms.md`) load on-demand. "These additional linked files are the third level (and beyond) of detail, which Claude can choose to navigate and discover only as needed."

This prevents unbounded context consumption: "the amount of context that can be bundled into a skill is effectively unbounded" for agents with filesystem and code execution capabilities.

## Directory Structure Example

The PDF skill demonstrates the pattern:
```
pdf/
  SKILL.md (core instructions + references to additional files)
  reference.md (general PDF handling guidance)
  forms.md (form-filling specific instructions)
```

## Code Execution Integration

Skills can bundle executable code that Claude runs as tools: "Claude can run this script without loading either the script or the PDF into context. And because code is deterministic, this workflow is consistent and repeatable." This provides both efficiency (avoiding token generation for deterministic operations) and reliability.

## Discovery and Loading Mechanism

1. Initial state includes core system prompt, skill metadata, and user message
2. Claude invokes a Bash tool to read `SKILL.md` contents when triggered
3. Claude selectively reads bundled files as needed
4. Task execution proceeds with loaded instructions

## Cross-Platform Portability

"We've published Agent Skills as an open standard for cross-platform portability" (December 18, 2025). Skills are supported across Claude.ai, Claude Code, the Claude Agent SDK, and the Claude Developer Platform.

## Development Guidelines

- Start with evaluation to identify capability gaps
- Structure for scale by splitting unwieldy SKILL.md files
- Monitor real-world usage patterns
- Iterate with Claude to discover actual context requirements

## Security Considerations

"Install skills only from trusted sources. When installing a skill from a less-trusted source, thoroughly audit it before use" — with attention to code dependencies, bundled resources, and instructions connecting to external network sources.

## Resources and Links

- Agent Skills documentation: https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview
- Skills cookbook: https://github.com/anthropics/claude-cookbooks/tree/main/skills
- Open standard specification: https://agentskills.io/
- Model Context Protocol reference: https://modelcontextprotocol.io/
