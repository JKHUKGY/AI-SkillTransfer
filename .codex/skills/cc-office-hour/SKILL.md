---
name: cc-office-hour
description: Prepare for office hour visits or record what was discussed. Use when
  planning to visit professor/TA office hours or documenting visits.
metadata:
  claude_argument_hint: '[action] [subject]'
---

# Office Hour Manager

Manage office hour preparation and records through the `communication/` directory.

## Working Context

This skill must be run from within a course project directory that contains:
- `COURSE_INFO.md` — course details including office hour times and location
- `CLAUDE.md` — project configuration including second language preference
- `communication/` — directory for all communication records
- `communication/INDEX.md` — index of all communication files
- `references/script-format.md` — template for preparing office hour scripts

If this structure is not present, tell the user which directory to run the skill from and stop. Do not attempt to search or read files.

## Inputs

The user provides an optional action and subject. Interpret the input as follows:
- No input → Show this help
- `list` → List all office hour records
- `script <subject>` → Create a preparation script for office hours on the given subject
- `record <subject>` → Document a completed office hour visit for the given subject
- Free text → Interpret as a preparation request or visit notes

## Actions

### List Office Hour Records
1. Read `communication/INDEX.md`. If it does not exist, inform the user that no office hour records have been created yet and stop.
2. Filter for entries with `-office-hour*` suffix files.
3. Display with dates and subjects.

### Prepare Office Hour Script
1. Read `COURSE_INFO.md` for office hour times/location. If it does not exist, inform the user: "`COURSE_INFO.md` is not set up. Create it with course details before using this skill." Stop here — do not continue.
2. Read `CLAUDE.md` for second language preference.
3. Ask the user for the topics and questions they want to address.
4. Create a structured script following the template in `references/script-format.md`.
5. Include bilingual content if a second language is configured in `CLAUDE.md`.
6. Write the script to `communication/YYYY-MM-DD-<subject>-office-hour-script.md` (create the file if it does not exist, substituting today's date and the provided subject).
7. Add an entry for the new file to `communication/INDEX.md`.

### Record Office Hour Visit
1. Ask the user for visit details: date/time, who they met with, location, duration, topics discussed, advice received, and action items.
2. Write a visit record to `communication/YYYY-MM-DD-<subject>-office-hour.md` (create the file if it does not exist) using the Visit Record Format below.
3. Add an entry for the new file to `communication/INDEX.md`.

## Script Format

See `references/script-format.md` for the full template.

Specific to office hours:
- Include relevant assignment/exam context
- Prepare specific code snippets or examples to show
- Have questions prioritized (in case time runs short)

## Visit Record Format

```markdown
# Office Hour: [Subject]

Record of office hour visit with [Professor/TA] on [Date].

---

## Visit Details

- **Date/Time**: YYYY-MM-DD HH:MM
- **With**: [Name, Role]
- **Location**: [Office/Zoom]
- **Duration**: [X minutes]

## Topics Discussed

### Topic 1
[What was discussed, clarifications received]

### Topic 2
[What was discussed, clarifications received]

## Key Insights

- Insight 1
- Insight 2

## Action Items

- [ ] Action 1
- [ ] Action 2

## Questions Still Unanswered

[Any questions that weren't covered due to time]

## Follow-up

[Need to return? Email follow-up needed?]
```

## File Naming

- Scripts: `YYYY-MM-DD-subject-office-hour-script.md`
- Records: `YYYY-MM-DD-subject-office-hour.md`
