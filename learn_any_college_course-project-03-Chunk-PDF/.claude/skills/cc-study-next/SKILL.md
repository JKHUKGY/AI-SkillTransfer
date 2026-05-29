---
name: cc-study-next
description: Move to next concept. Use in /cc-study session to finish current topic and continue learning the next related concept.
disable-model-invocation: true
---

# Next Concept

Use in `/cc-study` learning session. Finish discussing current concept and guide student to the next related concept.

## Actions

1. Briefly summarize the current concept (1-2 sentences)
2. Based on study outline, recommend next related concept
3. Provide options for student to choose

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

- **Priority**: Next concept logically related to current one
- **Consider sequence**: Follow the order in original materials
- **Provide choice**: Don't force, let student decide
