---
name: cc-study-next
description: Move to next concept. Use in /cc-study session to finish current topic
  and continue learning the next related concept.
---

# Next Concept

Use within a `cc-study` learning session. Finish discussing the current concept and guide the student to the next related concept.

## Working Context

This skill must be run from within an active `cc-study` learning session directory that contains:
- A study outline (e.g. `study/<topic>/meta.json` or equivalent index file)
- A record of the current concept being studied

If no active study session or current concept is found, tell the user: "No active study session detected. Start a session with the `cc-study` skill first, then return here." Stop here — do not attempt to generate a summary or recommendations.

## Actions

1. Read the study outline and identify the current concept.
2. Briefly summarize the current concept (1–2 sentences).
3. Based on the study outline, identify and recommend the next related concept.
4. Present options for the student to choose.

Think carefully and step by step about which concept is the most logical next step given the sequence in the original materials.

## Output Format

```
================================================================================
✅ Current Concept Summary
================================================================================

[Current Concept Name]:
[1-2 sentence summary of key points]

================================================================================
📚 What's Next?
================================================================================

Based on your learning progress, I recommend:

1. [Recommended next concept] ← Recommended (related to current content)
   [One sentence explaining why recommended]

2. [Another optional concept]
   [One sentence description]

3. Return to outline to choose other topics

--------------------------------------------------------------------------------
Enter a number to select, or tell me what you want to learn:
```

## Recommendation Logic

- **Priority**: Next concept logically related to the current one
- **Consider sequence**: Follow the order in the original materials
- **Provide choice**: Do not force — let the student decide
