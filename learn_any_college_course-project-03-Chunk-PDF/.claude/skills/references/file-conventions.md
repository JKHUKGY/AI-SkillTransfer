# File Conventions Reference

This document defines naming conventions and file header requirements for all course files.

## File Naming

### Date-based Files
Format: `YYYY-MM-DD-short-description[-suffix].md`

Examples:
- `2024-03-15-chapter5-notes.md`
- `2024-03-15-hw-extension-email-draft.md`
- `2024-03-18-midterm-review-office-hour.md`

### Date-based Directories
Format: `YYYY-MM-DD-short-description/`

Examples:
- `2024-03-01-hw1-data-analysis/`
- `2024-03-15-midterm/`
- `2024-02-10-regression-practice/`

## Communication File Suffixes

| Suffix | Type | Description |
|--------|------|-------------|
| `-email-draft` | Email | Draft to be sent |
| `-email-sent` | Email | Record of sent email |
| `-email-analysis` | Email | Analysis of received reply |
| `-phone-script` | Phone | Preparation script |
| `-phone-call` | Phone | Call record |
| `-office-hour-script` | Office Hour | Preparation script |
| `-office-hour` | Office Hour | Visit record |
| `-meeting-script` | Meeting | Preparation script |
| `-meeting` | Meeting | Meeting record |

## File Header Requirement

**All files** must start with a header (100 words max) that describes the file's purpose. This enables AI to scan and index files efficiently.

Format:
```markdown
# [Title]

[100 words max: What is this file? What does it contain? What's its purpose?]

---

[File content starts here...]
```

## INDEX.md Format

Each directory must have an INDEX.md file:

```markdown
# [Directory Name] Index

[Brief description of what this directory contains]

---

- [filename.ext](./filename.ext) - 1-2 sentence description
- [subdirectory/](./subdirectory/) - 1-2 sentence description
```

Rules:
- Use bullet list (not tables)
- Use markdown links `[]()`
- Include 1-2 sentence description for each entry
- Descriptions are extracted from file headers

## README.md Format

Each directory must have a README.md file (for humans):

```markdown
# [Directory Name]

[50 words max high-level description of what this directory is for]
```
