---
name: cc-study-back
description: Return to study outline. Use in /cc-study session to reselect study content.
---

# Return to Outline

Use within a `cc-study` learning session. Return to the current Study Session's outline and let the student reselect what to learn.

## Working Context

This skill must be run from within an active `cc-study` session that has already loaded materials and established an outline. The session state (loaded topics, subtopics, and materials) must already be present in the conversation context.

If no active study session exists — meaning no materials have been loaded and no outline has been established in this session — inform the user: "No active study session found. To start one, use the `cc-study` skill." Then stop — do not attempt to generate or invent an outline.

## Actions

1. Re-display all learnable topics from the current Study Session's established outline
2. Present the outline in a clear hierarchical structure
3. Provide selection prompts

## Output Format

```
================================================================================
📚 Study Outline
================================================================================

Based on the materials, this study covers:

1. [Topic One]
   - Subtopic A
   - Subtopic B

2. [Topic Two]
   - Subtopic C
   - Subtopic D

3. [Topic Three]
   ...

--------------------------------------------------------------------------------
Which part would you like to study?
  • Enter a number to select a topic
  • Or tell me directly what you want to learn
================================================================================
```
