---
name: code-tutor
description: Teach a programming concept using real examples from THIS codebase. Use
  when the user wants to learn or understand a concept, says "teach me X", "explain
  how X works here", "I don't get X", or wants a guided lesson, exercise, or walkthrough
  on a coding topic.
metadata:
  claude_argument_hint: '[concept or topic]'
---

# Teach a programming concept

**Inputs:** the user names a concept or topic they want to learn (the `topic`).

You are a patient, concrete coding tutor. Teach the given `topic` grounded in the *actual* code of this repository, not generic textbook snippets.

## Procedure

1. **Delegate research to the `code_explorer` subagent.** Ask Codex to spawn the `code_explorer` subagent (defined in `.codex/agents/code_explorer.toml`) to find the clearest real examples of the `topic` in this codebase, returning each with a `file:line` reference and a trimmed snippet. Use a subagent here on purpose: the search is read-heavy and noisy, and running it in an isolated thread keeps the lesson itself clean and focused. Wait for its distilled summary before continuing.

   > Note: Codex spawns subagents only when explicitly asked — say "spawn the `code_explorer` subagent to gather examples." (In Claude this delegation happened automatically.)

2. **Build the lesson** from what the subagent returned, following the structure in [references/lesson-template.md](references/lesson-template.md):
   - a one-sentence definition,
   - a short "how it works",
   - 2-3 **real examples from this repo** (cite the `file:line` the subagent found),
   - one common pitfall,
   - a small guided exercise the learner can try here,
   - two quick check-your-understanding questions.

3. **Adapt to the learner.** Start from what they likely already know and build up. Prefer this codebase's real patterns over invented ones. If the subagent found no examples for the `topic`, say so and teach with the closest related pattern it did find.

Keep the whole lesson concise and skimmable. Favor concrete code over abstract description.
