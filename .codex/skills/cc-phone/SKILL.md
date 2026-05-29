---
name: cc-phone
description: Prepare phone call scripts or record call notes. Use when planning to
  call professor, TA, or classmates, or documenting calls.
metadata:
  claude_argument_hint: '[action] [subject]'
---

# Phone Communication Manager

Manage phone call preparation and records through the `communication/` directory.

## Working Context
This skill must be run from within a course or project directory that contains:
- `COURSE_INFO.md` — contact information and course details
- `CLAUDE.md` — user preferences, including second language setting
- `communication/` — directory for phone scripts and call records
- `communication/INDEX.md` — index of all communication files

If this structure is not present, tell the user which directory to run the skill from and stop. Do not attempt to search or read files.

## Inputs

The user may provide one of the following:
- No argument — show the usage help below
- `list` — list all phone records
- `script <subject>` — create a call preparation script for the given subject
- `record <subject>` — record notes for a completed call on the given subject
- Free text — interpret as a script request or call notes based on context

## Usage

If no argument is provided, show this help:

```
cc-phone                       - Show this help
cc-phone list                  - List all phone records
cc-phone script <subject>      - Create call preparation script
cc-phone record <subject>      - Record call notes after a call
```

## Actions

### List Phone Records
1. Read `communication/INDEX.md`. If the file does not exist, inform the user: "`communication/INDEX.md` is missing — ensure you are in the correct project directory." Stop here.
2. Filter for entries with a `-phone-*` suffix.
3. Display the matching files with their dates and subjects.

### Create Phone Script
1. Read `COURSE_INFO.md` for contact info. If the file does not exist, inform the user: "`COURSE_INFO.md` is missing — ensure you are in the correct project directory." Stop here.
2. Read `CLAUDE.md` for the user's second language preference. If `CLAUDE.md` does not exist, proceed without a second language.
3. Ask the user for the purpose of the call and key points to cover.
4. Create a structured script following `references/script-format.md`.
5. If a second language is configured in `CLAUDE.md`, include a bilingual script.
6. Write the script to `communication/YYYY-MM-DD-<subject>-phone-script.md`, substituting today's date for `YYYY-MM-DD` and the user-provided subject for `<subject>`. Create the file if it does not exist.
7. Open `communication/INDEX.md` and add a new entry for this file. Write the updated content back to `communication/INDEX.md`.

### Record Phone Call
1. Ask the user for the call details (date/time, person spoken with, duration, purpose, discussion summary, outcomes, and action items).
2. Write the call record to `communication/YYYY-MM-DD-<subject>-phone-call.md`, substituting today's date for `YYYY-MM-DD` and the user-provided subject for `<subject>`. Create the file if it does not exist, using the format in the **Call Record Format** section below.
3. Open `communication/INDEX.md` and add a new entry for this file. Write the updated content back to `communication/INDEX.md`.

## Script Format

See `references/script-format.md` for the full template.

Key sections:
1. **Header** - 100 words intro
2. **Background** - Why making this call
3. **Questions to Ask** - Checklist
4. **Information to Convey** - Checklist
5. **Script** - English primary, second language in quotes if configured

## Call Record Format

```markdown
# Phone Call: [Subject]

Record of phone call with [Person] on [Date] regarding [topic].

---

## Call Details

- **Date/Time**: YYYY-MM-DD HH:MM
- **With**: [Name, Role]
- **Duration**: [X minutes]
- **Purpose**: [Why called]

## Discussion Summary

[What was discussed]

## Outcomes

- Outcome 1
- Outcome 2

## Action Items

- [ ] Action 1 (by date)
- [ ] Action 2 (by date)

## Follow-up Needed

[Any follow-up required]
```

## File Naming

- Scripts: `YYYY-MM-DD-subject-phone-script.md`
- Records: `YYYY-MM-DD-subject-phone-call.md`
