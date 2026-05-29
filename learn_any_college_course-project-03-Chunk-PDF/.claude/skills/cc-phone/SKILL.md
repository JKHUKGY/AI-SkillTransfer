---
name: cc-phone
description: Prepare phone call scripts or record call notes. Use when planning to call professor, TA, or classmates, or documenting calls.
argument-hint: "[action] [subject]"
---

# Phone Communication Manager

Manage phone call preparation and records through the `communication/` directory.

## Usage

If no arguments provided, show this help:

```
/cc-phone                       - Show this help
/cc-phone list                  - List all phone records
/cc-phone script <subject>      - Create call preparation script
/cc-phone record <subject>      - Record call notes after a call
```

If user provides arguments, interpret their intent:
- `list` → Show all phone-related files
- `script <subject>` → Create preparation script
- `record <subject>` → Document a completed call
- Free text → Interpret as script request or call notes

## Actions

### List Phone Records
1. Read `communication/INDEX.md`
2. Filter for `-phone-*` suffix files
3. Display with dates and subjects

### Create Phone Script
1. Read `COURSE_INFO.md` for contact info
2. Check `CLAUDE.md` for user's second language preference
3. Get purpose and key points from user
4. Create structured script following [script-format.md](../references/script-format.md)
5. If second language configured, include bilingual script
6. Save as `communication/YYYY-MM-DD-<subject>-phone-script.md`
7. Update `communication/INDEX.md`

### Record Phone Call
1. Get call details from user
2. Document what was discussed
3. Capture action items and outcomes
4. Save as `communication/YYYY-MM-DD-<subject>-phone-call.md`
5. Update `communication/INDEX.md`

## Script Format

See [script-format.md](../references/script-format.md) for full template.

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

## Arguments

$ARGUMENTS
