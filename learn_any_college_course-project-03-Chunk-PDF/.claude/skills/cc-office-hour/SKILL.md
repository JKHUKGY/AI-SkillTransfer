---
name: cc-office-hour
description: Prepare for office hour visits or record what was discussed. Use when planning to visit professor/TA office hours or documenting visits.
argument-hint: "[action] [subject]"
---

# Office Hour Manager

Manage office hour preparation and records through the `communication/` directory.

## Usage

If no arguments provided, show this help:

```
/cc-office-hour                     - Show this help
/cc-office-hour list                - List all office hour records
/cc-office-hour script <subject>    - Prepare for office hour visit
/cc-office-hour record <subject>    - Record office hour notes
```

If user provides arguments, interpret their intent:
- `list` → Show all office hour files
- `script <subject>` → Create preparation script
- `record <subject>` → Document a completed visit
- Free text → Interpret as prep request or visit notes

## Actions

### List Office Hour Records
1. Read `communication/INDEX.md`
2. Filter for `-office-hour*` suffix files
3. Display with dates and subjects

### Prepare Office Hour Script
1. Read `COURSE_INFO.md` for office hour times/location
2. Check `CLAUDE.md` for second language preference
3. Get topics and questions from user
4. Create structured script following [script-format.md](../references/script-format.md)
5. Include bilingual content if second language configured
6. Save as `communication/YYYY-MM-DD-<subject>-office-hour-script.md`
7. Update `communication/INDEX.md`

### Record Office Hour Visit
1. Get visit details from user
2. Document what was discussed
3. Capture advice, clarifications, action items
4. Save as `communication/YYYY-MM-DD-<subject>-office-hour.md`
5. Update `communication/INDEX.md`

## Script Format

See [script-format.md](../references/script-format.md) for full template.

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

## Arguments

$ARGUMENTS
