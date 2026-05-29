---
name: cc-find-references
description: Search course textbooks, lectures, and reference materials in the references/
  directory. Use when users need to find textbooks or course resources.
metadata:
  claude_argument_hint: '[search description] or leave empty for AI to ask'
---

## Working Context

This skill must be run from within a course project directory that contains:
- `references/` — course resource materials, organized into subdirectories

If this structure is not present, tell the user which directory to run the skill from and stop. Do not attempt to search or read files.

---

# Search Reference Materials

Search textbooks, lectures, reading materials, slides, and other course resources in the `references/` directory.

Uses the `cc-find` core search capability, but limited to the `references/` directory.

## Inputs

The user may optionally provide a search query (e.g. "week 3 lecture", "thermodynamics slides"). If a query is provided, use it to scope the search within `references/`. If no query is provided, ask the user what they want to find before proceeding.

## Usage Examples

```
cc-find-references week 3 lecture       # Find related files
cc-find-references                       # No arguments, AI asks what you want to find
```

## Search Scope

- `references/textbooks/` - Textbooks
- `references/lectures/` - Lectures and course notes
- `references/readings/` - Reading materials
- `references/slides/` - Slides
- `references/supplementary/` - Supplementary materials

## Execution Method

Apply the `cc-find` core search logic, scoped to the `references/` directory:

1. If the user provided a search query, use it to search within `references/`.
2. If the user provided no query, ask what they want to find, then search within `references/`.
3. For any PDF files found, prompt the user to use the `cc-extract-to-md` skill to extract their text content.
4. Display results showing filename, file type, and the reason each file matched the search.
