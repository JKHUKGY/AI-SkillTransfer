---
name: cc-find-assignments
description: Search assignments and projects in the assignments/ directory. Find specific
  assignments, project requirements, submission files, etc. Use when users need to
  find assignment-related content.
metadata:
  claude_argument_hint: '[assignment number or project name] or leave empty for AI
    to ask'
---

# Search Assignments and Projects

Search all assignments, project requirements, and submission files in the `assignments/` directory.

**Uses the `cc-find` core search capability, but limited to the `assignments/` directory.**

## Working Context

This skill must be run from within a course or project directory that contains:
- `assignments/` — assignment instruction documents, submitted code, project requirements, grades, and feedback

If this structure is not present, tell the user which directory to run the skill from and stop. Do not attempt to search or read files.

## Inputs

The user may provide search terms as part of their request. Examples of valid inputs:
- An assignment number ("assignment 3", "assignment3", "hw3")
- A project name or keyword ("project requirements")
- No input at all — in that case, ask the user what they want to find before proceeding

## Usage Examples

```
cc-find-assignments assignment 3      # Find assignment 3
cc-find-assignments project requirements  # Find project-related files
cc-find-assignments                    # No arguments — ask the user what to find
```

## Search Scope

- Assignment instruction documents
- Project requirements and specifications
- Submitted code and files
- Assignment grades and feedback

## Execution Method

Use the `cc-find` core search logic, with the following constraints:

1. Limit search scope to the `assignments/` directory only
2. Support assignment number search ("assignment 3", "assignment3", "hw3", etc.)
3. Support project name search
4. Show assignment due dates and status if that information is available in the found files
