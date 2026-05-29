---
name: cc-find-communication
description: Search emails, phone records, office hour notes, and communications with
  professors/TAs in the communication/ directory. Use when users need to find emails
  or call records.
metadata:
  claude_argument_hint: '[search description or contact name] or leave empty for AI
    to ask'
---

# Search Communication Records

Search email drafts, phone scripts, office hour records, and all communications with professors/TAs in the `communication/` directory.

**Uses the `cc-find` core search capability, but limited to the `communication/` directory.**

## Inputs

The user may provide one or more search terms describing what to find (for example: "professor reply", "office hours", "last week"). If no search terms are provided, ask the user what they want to find before proceeding.

## Working Context

This skill must be run from within a course project directory that contains:
- `communication/` — email drafts, phone scripts, office hour records, and other professor/TA communications

If this structure is not present, tell the user which project directory to run the skill from and stop. Do not attempt to search or read files.

## Usage Examples

```
cc-find-communication professor reply   # Find communications with professor
cc-find-communication office hours       # Find office hour records
cc-find-communication                    # No arguments — ask the user what to find
```

## Search Scope

- Email drafts and records (`.md`, `.eml`, `.txt`)
- Phone scripts and call records
- Office hour visit records
- All communications with professors/TAs

## Execution

Use the `cc-find` core search logic, but with these constraints:
1. Limit the search scope to the `communication/` directory only.
2. Recognize contact names (professor names, TA names, etc.) within the search terms for matching.
3. Support time-based search terms ("recent", "last week", "March", etc.).
4. Display each file's modification time alongside results to help the user quickly locate records.
