# Directory Structure Reference

This document defines the course directory structure for AI navigation.

## Root Level Files

| File | Purpose |
|------|---------|
| `INDEX.md` | Root index for AI navigation |
| `PROGRESS.md` | Student learning progress tracker |
| `COURSE_INFO.md` | Course metadata, syllabus, contacts |
| `CLAUDE.md` | AI configuration and user preferences |
| `README.md` | Project documentation |

## Directory Structure

```
course-root/
├── references/           # Course materials (read-only)
│   ├── textbooks/        # Required/recommended textbooks
│   ├── readings/         # Assigned readings
│   ├── slides/           # Lecture slides
│   ├── schedule/         # Course schedule and calendar
│   └── supplementary/    # Additional resources
│
├── assignments/          # Homework and projects (to submit)
│   └── YYYY-MM-DD-name/  # Each assignment in dated folder
│       ├── requirements.md
│       ├── submission/
│       └── feedback/
│
├── exams/                # Exam preparation
│   └── YYYY-MM-DD-name/  # Each exam in dated folder
│       ├── review-materials/
│       ├── practice-problems/
│       └── post-exam/
│
├── study/                # AI-assisted interactive study sessions
│   └── YYYY-MM-DD-topic/ # Each session in dated folder
│       ├── meta.json     # Session metadata
│       └── sources/      # Source materials for study
│
├── notes/                # Personal study notes
│   └── YYYY-MM-DD-topic.md
│
├── communication/        # All communication records (flat)
│   └── YYYY-MM-DD-topic-[suffix].md
│
├── team/                 # Group projects
│   └── project-name/     # Each project separate
│       ├── MEMBERS.md
│       ├── TASKS.md
│       └── deliverables/
│
├── scripts/              # Development scripts (internal)
│   └── study/            # Study-related scripts
│
├── docs/                 # Documentation
│   └── tutorials/        # Tutorial documents
│
└── tmp/                  # Temporary files (gitignored)
```

## Navigation Pattern

AI should follow this pattern for context loading:

1. Read root `INDEX.md` to understand available directories
2. Navigate to relevant directory's `INDEX.md`
3. Load specific files as needed
4. Only load what's necessary for the current task
