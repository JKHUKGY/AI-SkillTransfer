---
name: cc-study-example
description: Generate executable examples. Use in /cc-study session to create code,
  data, or computational examples for understanding.
metadata:
  claude_argument_hint: '[topic (optional)]'
---

# Generate Example

Use in `cc-study` learning session. Create a small, focused, executable example to help students understand concepts through practice.

## Inputs

The user may optionally provide a concept name or description.

- No input provided: Generate an example for the concept currently being discussed in the active session. If no active concept or session context is available, ask the user which concept they would like an example for before proceeding. Do not infer a concept from absent session state.
- Input provided: Generate an example for the concept the user specified.

## Working Context

This skill is intended to be run within a `cc-study` session directory. The `tmp/examples/` subdirectory will be created if it does not already exist.

If no study session is active and the user has not specified a concept, ask the user to name the concept they want an example for and stop until they do. Do not attempt to read or search for session state.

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

Write the example content to `tmp/examples/[concept-name].[extension]` (create the file and any missing parent directories if they do not exist). After saving, tell the student the exact file path where the example was saved.
