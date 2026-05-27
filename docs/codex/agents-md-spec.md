<!-- Source: https://agents.md | Fetched: 2026-05-27 -->

# AGENTS.md — The Open Format for AI Coding Agents (agents.md)

## Overview

`AGENTS.md` is a "README for agents" — a standardized Markdown file that
provides context and instructions for AI coding agents working on a software
project. Per the site, it is used by **over 60k open-source projects** and is
compatible with **30+ coding agents/tools**.

It is stewarded by the **Agentic AI Foundation** under the **Linux Foundation**
(https://aaif.io).

## AGENTS.md vs README.md

- **README.md**: written for humans — project description, quick start,
  contribution guidelines.
- **AGENTS.md**: written for AI agents — build steps, testing procedures, code
  conventions, and detailed technical context.

Quote: "README.md files are for humans… AGENTS.md complements this by containing
the extra, sometimes detailed context coding agents need."

## Common content sections

There are **no required fields**. Common sections include:

- Project overview
- Build and test commands
- Code style guidelines
- Testing instructions
- Security considerations
- Commit message format
- PR / pull request guidelines
- Dev environment tips
- Deployment steps

## Example AGENTS.md

```markdown
# Sample AGENTS.md

## Dev environment tips
- Use `pnpm dlx turbo run where <project_name>` to jump to a package.
- Run `pnpm install --filter <project_name>` to add the package to your workspace.

## Testing instructions
- Find the CI plan in the .github/workflows folder.
- Run `pnpm turbo run test --filter <project_name>` to run every check.
- From the package root you can just call `pnpm test`.
- Fix any test or type errors until the whole suite is green.
- Add or update tests for the code you change, even if nobody asked.

## PR instructions
- Title format: [<project_name>] <Title>
- Always run `pnpm lint` and `pnpm test` before committing.
```

## Format specifications

- Standard **Markdown** syntax.
- **No required fields or frontmatter.**
- Flexible heading structure — agents parse the text provided.
- Living documentation, meant to be updated as needed.

## Structure & precedence

- **Location**: root of the repository.
- **Monorepo support**: nested `AGENTS.md` files can be placed in subpackages.
  "The closest AGENTS.md to the edited file wins; explicit user chat prompts
  override everything."

## Supported agents (partial)

OpenAI Codex, Google Jules & Gemini CLI, Anthropic Claude Code, GitHub Copilot,
JetBrains Junie, Cursor, VS Code, Zed, Aider, goose, Factory.ai, and many others
(30+).

## FAQ highlights

- **No required fields** — use any headings appropriate for your project.
- **Automatic execution** — agents will attempt to run testing commands listed
  and fix failures.
- Configuration examples are provided for tools like Aider and Gemini CLI.

## Reference links

- Spec site: https://agents.md
- Governance (Agentic AI Foundation): https://aaif.io
