---
name: cc-email
description: Draft, send, or analyze course-related emails. Use for communicating
  with professors, TAs, or classmates about course matters.
metadata:
  claude_argument_hint: '[action] [subject]'
---

# Email Manager

Manage course-related email communication through the `communication/` directory.

## Inputs

The user may provide optional arguments when invoking this skill:
- No arguments — display the available commands listed below
- `list` — list all email records
- `draft <subject>` — draft a new email with the given subject
- `analyze` — analyze a received email (user will paste content)
- `reply <subject>` — draft a reply to a received email
- Free text — interpret as a draft request or email content to analyze

## Available Commands

```
cc-email                       - Show this help
cc-email list                  - List all email records
cc-email draft <subject>       - Draft a new email
cc-email analyze <text>        - Analyze a received email
cc-email reply <subject>       - Draft reply to received email
```

## Working Context

This skill must be run from within a course project directory that contains:
- `COURSE_INFO.md` — course and contact information (professor, TA)
- `communication/` — directory for email records
- `communication/INDEX.md` — index of all communication files

If this structure is not present, tell the user which directory to run the skill from and stop. Do not attempt to search or read files.

## Actions

### List Emails

If `communication/INDEX.md` does not exist:
  Inform the user: "No communication index found. Run this skill from your course project directory."
  Stop here — do not continue.

1. Read `communication/INDEX.md`.
2. Filter for entries with an `-email-*` suffix.
3. Display with dates and subjects.

### Draft Email

If `COURSE_INFO.md` does not exist:
  Inform the user: "COURSE_INFO.md not found. Run this skill from your course project directory, or provide recipient details manually."
  Stop here — do not continue.

1. Read `COURSE_INFO.md` for recipient info (professor, TA).
2. Get subject and purpose from the user.
3. Draft a professional email.
4. Write the draft to `communication/YYYY-MM-DD-<subject>-email-draft.md` (create it if it does not exist), using the Email Draft Format below.
5. Update `communication/INDEX.md` to include the new file entry (create the file if it does not exist).

### Analyze Received Email

1. Ask the user to provide the email content.
2. Analyze tone, requests, deadlines, and action items.
3. Summarize key points.
4. Suggest a response approach.
5. Write the analysis to `communication/YYYY-MM-DD-<subject>-email-analysis.md` (create it if it does not exist), using the Email Analysis Format below.
6. Update `communication/INDEX.md` to include the new file entry (create the file if it does not exist).

### Draft Reply

If `communication/INDEX.md` does not exist:
  Inform the user: "No communication index found. Run this skill from your course project directory."
  Stop here — do not continue.

1. Read the original email or its analysis file.
2. Draft an appropriate reply matching the original email's formality level.
3. Write the reply draft to `communication/YYYY-MM-DD-<subject>-email-reply-draft.md` (create it if it does not exist).
4. Update `communication/INDEX.md` to include the new file entry (create the file if it does not exist).

## Email Draft Format

```markdown
# Email: [Subject]

Draft email to [Recipient] regarding [topic]. Purpose: [brief purpose].

---

## Metadata

- **To**: [Recipient name and email]
- **Subject**: [Email subject line]
- **Purpose**: [Why sending this email]

## Draft

[Email content here]

---

## Notes

[Any additional context or follow-up needed]
```

## Email Analysis Format

```markdown
# Email Analysis: [Subject]

Analysis of email received from [Sender] on [Date] regarding [topic].

---

## Summary

[2-3 sentence summary]

## Key Points

- Point 1
- Point 2
- ...

## Action Items

- [ ] Action 1
- [ ] Action 2
- ...

## Tone Assessment

[Formal/informal, positive/negative, urgent/routine]

## Suggested Response Approach

[How to respond]
```

## File Naming

- Drafts: `YYYY-MM-DD-subject-email-draft.md`
- Sent: `YYYY-MM-DD-subject-email-sent.md`
- Analysis: `YYYY-MM-DD-subject-email-analysis.md`
