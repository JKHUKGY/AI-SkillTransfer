# Claude Documentation Reference Set

Official Anthropic / Claude documentation gathered for the Claude-Skill → Codex-Skill conversion project. All pages were fetched on 2026-05-27. Each file begins with a `<!-- Source: ... -->` comment recording its origin URL.

Note: `docs.claude.com/...` URLs now redirect to `platform.claude.com/...` (Agent Skills / API docs) and `code.claude.com/...` (Claude Code docs). Source comments record the final resolved URL.

## Saved files

| File | Source URL | Description |
| :--- | :--------- | :---------- |
| `agent-skills-overview.md` | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview | Conceptual overview of Agent Skills: SKILL.md structure, `name`/`description` fields and constraints, three-level progressive disclosure, where skills work (API, Claude Code, claude.ai), sharing scopes, runtime constraints, security. |
| `claude-code-skills.md` | https://code.claude.com/docs/en/skills | Claude Code skills reference: full frontmatter field table (`name`, `description`, `when_to_use`, `allowed-tools`, `disable-model-invocation`, `user-invocable`, `model`, `context: fork`, `agent`, `paths`, etc.), where skills live (`~/.claude/skills`, `.claude/skills`, plugins), command-name rules, `$ARGUMENTS` substitution, dynamic context injection, invocation control, merging of custom commands into skills. |
| `subagents.md` | https://code.claude.com/docs/en/sub-agents | Custom subagents: definition in `.claude/agents/` and `~/.claude/agents/` markdown files, full frontmatter (`name`, `description`, `tools`, `disallowedTools`, `model`, `permissionMode`, `skills`, `memory`, `isolation`, etc.), built-in agents (Explore/Plan/general-purpose), Agent/Task tool, delegation, model selection, example subagents. |
| `skill-authoring-best-practices.md` | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | How to write effective skills: naming (gerund form, lowercase-hyphen rules), writing descriptions (third person, what+when), progressive disclosure patterns, one-level-deep references, 500-line limit, workflows/checklists, evaluations, anti-patterns, full authoring checklist. |
| `commands-reference.md` | https://code.claude.com/docs/en/commands | Built-in commands vs bundled skills distinction; list of prompt-based bundled skills (`/code-review`, `/run`, `/verify`, `/batch`, etc.); which built-ins are exposed through the Skill tool. |
| `memory-claude-md.md` | https://code.claude.com/docs/en/memory | CLAUDE.md and auto memory: locations (managed/user `~/.claude/CLAUDE.md`/project/local), load order, `@path` imports, `.claude/rules/` with `paths` frontmatter, AGENTS.md relationship, and how CLAUDE.md differs from skills (always-loaded context vs on-demand). |
| `announcement-agent-skills.md` | https://www.anthropic.com/news/skills (→ https://claude.com/blog/skills) | Official Agent Skills launch announcement (2025-10-16): composable/portable/efficient properties, availability across Claude apps, API (`/v1/skills`), and Claude Code. |
| `engineering-agent-skills-deep-dive.md` | https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills | Engineering blog: technical architecture, three levels of progressive disclosure, code execution integration, discovery/loading via bash, open standard for cross-platform portability. |
| `agent-skills-open-standard.md` | https://agentskills.io | The Agent Skills open standard homepage: confirms a single SKILL.md format shared across tools, and lists supporting clients incl. OpenAI Codex, GitHub Copilot, Cursor, Gemini CLI (with their skills-doc URLs). |
| `agent-skills-specification.md` | https://agentskills.io/specification | THE formal spec Claude Code skills follow: exact frontmatter fields (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`) with constraints, directory layout (`scripts/`, `references/`, `assets/`), progressive disclosure token budgets, file-reference rules, validation. Includes a comparison note on Claude Code's non-standard extensions. |
| `codex-skills-reference.md` | https://developers.openai.com/codex/skills/ | TARGET PLATFORM: OpenAI Codex skills. Same SKILL.md/open-standard format; Codex-specific paths (`$HOME/.agents/skills`, `$REPO_ROOT/.agents/skills`), `$skill-name` invocation, `agents/openai.yaml` metadata, `~/.codex/config.toml`. Mappings to Claude equivalents noted inline. |

## Quick conversion-relevant cross-references

- **Common format**: Both Claude and Codex implement the agentskills.io open standard (`SKILL.md` = YAML frontmatter + markdown body, optional `scripts/`/`references/`/`assets/`). Core conversion is high-fidelity.
- **Standard frontmatter** (portable): `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`.
- **Claude-only frontmatter** (must be stripped/mapped for Codex): `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `model`, `effort`, `context`, `agent`, `hooks`, `paths`, `shell`.
- **Directory mapping**: `~/.claude/skills/<name>/` → `~/.agents/skills/<name>/`; `.claude/skills/<name>/` → `.agents/skills/<name>/` (or `$REPO_ROOT/.agents/skills`).
- **Invocation mapping**: Claude `/skill-name` ↔ Codex `/skills` + `$skill-name`; Claude `disable-model-invocation: true` ↔ Codex `policy.allow_implicit_invocation: false` (in `agents/openai.yaml`).
