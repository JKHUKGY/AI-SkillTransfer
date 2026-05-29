---
name: cc-study-example
description: Generate executable examples. Use in /cc-study session to create code, data, or computational examples for understanding.
argument-hint: "[topic (optional)]"
disable-model-invocation: true
---

# Generate Example

Use in `/cc-study` learning session. Create a small, focused, executable example to help students understand concepts through practice.

## Arguments

$ARGUMENTS

- No arguments: Generate example for currently discussed concept
- With arguments: Generate example for specified concept

## Applicable Scenarios

Examples are suitable for these types of concepts:

| Discipline | Example Type |
|-----------|--------------|
| Computer Science | Code snippets, algorithm demonstrations |
| Mathematics | Calculation steps, formula applications |
| Physics | Numerical calculations, simulations |
| Economics | Model calculations, data analysis |
| Statistics | Data processing, visualization |
| Business | Case calculations, financial analysis |

## Example Principles

1. **Small and focused**: One example demonstrates one concept
2. **Executable**: Students can actually run/calculate
3. **Clear input/output**: Clearly show the process
4. **Progressive**: Start with the simplest case

## Output Format

```
================================================================================
💡 Example: [Concept Name]
================================================================================

Goal: Understand [core concept] through this example

--------------------------------------------------------------------------------

[Example content: code/calculation steps/data]

--------------------------------------------------------------------------------

Result / Output:
[Output]

--------------------------------------------------------------------------------

📝 Key Points:
  • [Point 1]
  • [Point 2]

💡 Try This:
  • [Suggest variations for students to try]
```

## Save Location

Example files are saved to: `tmp/examples/[concept-name].[extension]`

Notify student of file location after saving.
