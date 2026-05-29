---
name: cc-study-note
description: Save study notes. Use in /cc-study session to summarize current learning
  content and save to tmp/notes/.
metadata:
  claude_argument_hint: '[topic (optional)]'
---

## Working Context
This skill must be run from within a `cc-study` session directory that contains:
- `tmp/notes/` — directory where study notes are saved

If this structure is not present, tell the user to run this skill from within an active `cc-study` session directory and stop. Do not attempt to search or read files.

---

# Save Notes

Use in a `cc-study` learning session. Summarize current learning content into structured notes and save them to the session's `tmp/notes/` directory.

## Inputs

The user may optionally provide a topic:
- No input provided: summarize the content currently being discussed in the session.
- Topic provided: summarize that specified topic.

## Note Structure

Use this template when composing the notes:

```
# [Concept Name] Study Notes

Date: YYYY-MM-DD
Source: [Source location reference]

---

## Core Concept

[Summarize core concept in understandable terms]

## Key Points

1. [Point 1]
2. [Point 2]
3. [Point 3]

## Examples/Applications

[Record examples if discussed]

## Common Confusions/Pitfalls

[Record easily confused or error-prone points]

## Relationships to Other Concepts

[Record relationships if there are related concepts]

## To Explore Further

- [ ] [Content to explore in more depth]

---
*These notes were AI-assisted. Recommend verifying against source materials*
```

## Saving the File

Before writing, verify that `tmp/notes/` exists. If it does not exist:
  Inform the user: "No active study session found. Please run this skill from within a `cc-study` session directory that contains a `tmp/notes/` directory."
  Stop here — do not continue.

Write the completed notes to `tmp/notes/YYYY-MM-DD-[topic].md` (create the file; replace `YYYY-MM-DD` with today's date and `[topic]` with a concise slug derived from the concept name).

## Output

After writing the file, print the following (substituting actual values):

```
================================================================================
Notes Saved
================================================================================

File location: tmp/notes/YYYY-MM-DD-[topic].md

Note preview:
[Show first few lines of notes]

--------------------------------------------------------------------------------
Tips:
  * Notes are saved in tmp/ directory and remain accessible after restart
  * If you find these notes valuable, recommend:
    1. Check content for accuracy
    2. Move to study/[instance]/ directory
    3. Commit to git repository for permanent storage
================================================================================
```
