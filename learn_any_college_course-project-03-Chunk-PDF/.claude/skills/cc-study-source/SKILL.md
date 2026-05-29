---
name: cc-study-source
description: Show source location. Use in /cc-study session to locate current concept's position in source materials.
disable-model-invocation: true
---

# Locate Source

Use in `/cc-study` learning session. Help student find the position of currently discussed concept in original materials.

## Actions

1. Analyze core concept discussed in current conversation
2. Locate related content in source materials in `tmp/sources/`
3. Provide location reference (be humble, may vary)

## Output Format

```
📍 Source Location (approximate, may vary)

Regarding [current concept], you can find related content at:

Source materials:
  • tmp/sources/[filename]
    - Approximately pages X-Y / Chapter N / Section name
    - Keywords: [related keywords]

  • tmp/sources/[another file]
    - [location description]

--------------------------------------------------------------------------------
💡 Suggestions:
  • The source is most authoritative - my explanations are just to help understand
  • You can read the source first and ask me if you have questions
  • Tell me what parts are still unclear after reading
```

## Important Notes

- **Location is estimated**: Clearly tell student this is an estimate and may vary
- **Encourage reading source**: Emphasize the authority of source materials
- **Stay humble**: AI is just to assist understanding, not replace the source
