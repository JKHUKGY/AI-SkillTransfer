---
name: cc-find-notes
description: Search personal study notes in the notes/ directory. Find notes by date,
  topic, or keywords. Use when users want to find previously recorded notes.
metadata:
  claude_argument_hint: '[date or topic] or leave empty for AI to ask'
---

# Search Notes

Search personal study notes in the `notes/` directory. Quickly locate your previous notes by date, topic, or keywords.

**Uses the `cc-find` core search capability, but limited to the `notes/` directory.**

## Working Context

This skill must be run from within a project directory that contains:
- `notes/` — study notes, typically organized by date (e.g., `2026-03-05-topic.md`)

If this structure is not present, tell the user which directory to run the skill from and stop. Do not attempt to search or read files.

## Inputs

The user may provide one of the following:
- A topic or keyword (e.g., "binary tree") — search notes containing that term
- A date or date range (e.g., "2026-03", "March", "last week") — search notes from that period
- No argument — ask the user what they want to find before proceeding

## Usage Examples

```
cc-find-notes binary tree           # Search by topic
cc-find-notes 2026-03               # Search by date (March notes)
cc-find-notes                        # No arguments, ask the user what to find
```

## Search Scope

- All study notes under `notes/` directory
- Typically organized by date (e.g., `2026-03-05-topic.md`)

## Execution Method

Use the `cc-find` core search logic, but with these constraints:
1. Limit search scope to the `notes/` directory
2. Support date search ("March", "last week", "2026-03", etc.)
3. Sort results by modification time in descending order (newest first)
4. Show note summaries (first few lines of content) for quick identification
