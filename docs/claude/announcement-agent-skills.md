<!-- Source: https://www.anthropic.com/news/skills (redirects to https://claude.com/blog/skills) | Fetched: 2026-05-27 -->

# Introducing Agent Skills

**Announcement Date:** October 16, 2025

## Overview

Claude now supports **Skills** — folders containing instructions, scripts, and resources that enhance Claude's performance on specialized tasks. Skills enable Claude to work more effectively with Excel, presentations, PDFs, and organizational-specific workflows.

Key characteristic: "Claude will only access a skill when it's relevant to the task at hand."

## How Skills Work

Skills operate through selective loading — Claude scans available options and activates only necessary resources when appropriate. The framework emphasizes three core properties:

- **Composable**: Multiple skills coordinate automatically
- **Portable**: Single format works across all Claude platforms
- **Efficient**: Minimal resource consumption through on-demand loading

## Availability Across Platforms

### Claude Apps
Available to Pro, Max, Team, and Enterprise users. Anthropic provides pre-built skills for document creation, customizable examples, and custom skill creation. The "skill-creator" skill guides users interactively through workflow analysis and resource bundling — no manual file editing required. Enable via Settings; Team/Enterprise admins must activate organization-wide first.

### Developer Platform (API)
The `/v1/skills` endpoint provides programmatic version control. Skills require the Code Execution Tool beta. Anthropic-created skills handle professional documents (Excel with formulas, PowerPoint, Word, fillable PDFs). Custom skills extend capabilities for specific use cases. Management available through Claude Console.

### Claude Code
Skills extend team expertise through marketplace plugins from `anthropics/skills`. Manual installation via `~/.claude/skills`. The Claude Agent SDK supports identical Agent Skills functionality.

## Related Resources

- User Guide: https://support.claude.com/en/articles/12580051-teach-claude-your-way-of-working-using-skills
- API Documentation: https://docs.claude.com/en/api/skills-guide
- Engineering Deep-Dive: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Skills Cookbook: https://platform.claude.com/cookbook/skills-notebooks-01-skills-introduction
- Example Skills Repository: https://github.com/anthropics/skills
