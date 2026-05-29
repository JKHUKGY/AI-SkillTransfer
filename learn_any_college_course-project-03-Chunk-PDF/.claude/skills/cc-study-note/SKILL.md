---
name: cc-study-note
description: Save study notes. Use in /cc-study session to summarize current learning content and save to tmp/notes/.
argument-hint: "[topic (optional)]"
disable-model-invocation: true
---

# Save Notes

Use in `/cc-study` learning session. Summarize current learning content into structured notes and save to Study Session's `tmp/notes/` directory.

## Arguments

$ARGUMENTS

- No arguments: Summarize currently discussed content
- With arguments: Summarize specified topic content

## Note Structure

```markdown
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

## Save Location

File saved to: `tmp/notes/YYYY-MM-DD-[topic].md`

## Output Prompt

```
================================================================================
📝 Notes Saved
================================================================================

File location: tmp/notes/YYYY-MM-DD-[topic].md

Note preview:
[Show first few lines of notes]

--------------------------------------------------------------------------------
💡 Tips:
  • Notes are saved in tmp/ directory and remain accessible after restart
  • If you find these notes valuable, recommend:
    1. Check content for accuracy
    2. Move to study/[instance]/ directory
    3. Commit to git repository for permanent storage
================================================================================
```
