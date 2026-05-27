<!-- Source: https://developers.openai.com/codex/concepts/customization | Fetched: 2026-05-27 -->

# Customization in Codex (Concepts)

Codex offers several complementary, layered customization mechanisms:

1. **AGENTS.md** — project/global guidance files for persistent instructions.
2. **Memories** — context learned from prior work.
3. **Skills** — reusable workflows and domain expertise (the recommended way to
   package repeatable instructions; replaces deprecated custom prompts).
4. **MCP** — external tools and system connections.
5. **Subagents** — specialized agents for delegated/parallel tasks.

## AGENTS.md structure (recap)

Two levels:

- **Global**: `~/.codex/AGENTS.md` (personal developer defaults).
- **Repository**: `AGENTS.md` in repo root or nested directories (team rules).

When to update AGENTS.md:

- After repeated agent mistakes on the same task.
- When the agent reads too many unnecessary files.
- When you give identical PR feedback multiple times.
- Via GitHub PR comments tagging `@codex`.

## Skills organization (recap)

```
my-skill/
├── SKILL.md     (required: instructions + metadata)
├── scripts/     (optional: executable code)
├── references/  (optional: documentation)
└── assets/      (optional: templates, resources)
```

Skills live at:

- **Global**: `$HOME/.agents/skills` (personal use).
- **Repository**: `.agents/skills` (team-specific).

## The feedback-loop philosophy

Customization works best as a feedback loop: correct mistakes in `AGENTS.md`,
ask the agent to update it, and future sessions inherit those improvements.
Skills are best for repeatable workflows, optionally paired with MCP for
external system access.

## Reference links

- Customization: https://developers.openai.com/codex/concepts/customization
- AGENTS.md: https://developers.openai.com/codex/guides/agents-md
- Skills: https://developers.openai.com/codex/skills
- Subagents: https://developers.openai.com/codex/subagents
- Memories: https://developers.openai.com/codex/memories
- MCP: https://developers.openai.com/codex/mcp
