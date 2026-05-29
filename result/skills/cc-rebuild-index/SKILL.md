---
name: cc-rebuild-index
description: Rebuild INDEX.md files by scanning directories and extracting file headers.
  Use when indexes are out of sync or after bulk file changes.
metadata:
  claude_argument_hint: '[directory]'
---

# Index Rebuild Tool

Rebuild INDEX.md files by scanning files and extracting headers.

## Inputs

The user may provide an optional argument:
- **No argument** — rebuild all INDEX.md files.
- **A directory path** (e.g. `references/`) — rebuild only that directory's INDEX.md.
- **The word `verify`** — check for missing or outdated indexes without writing any files.

## Working Context

This skill must be run from within a course or project directory that contains some or all of the following:
- `INDEX.md` — root index file
- `references/` — reference materials
- `assignments/` — assignment files
- `exams/` — exam files
- `practice/` — practice files
- `notes/` — notes
- `communication/` — communication files
- `team/` — team files

If this directory structure is not present, tell the user which directory to run the skill from and stop. Do not attempt to scan or read files.

## How It Works

### Scanning Process

For each directory:
1. List all files and subdirectories.
2. For each `.md` file:
   - Read the first 10 lines.
   - Extract the title (first `# ` line).
   - Extract the description (first paragraph after the title).
3. For each subdirectory:
   - Read its `README.md` for a description.
4. Write `INDEX.md` in the following format:

```markdown
# [Directory Name] Index

[Brief description from README.md]

---

- [filename.md](./filename.md) - Description from file header
- [subdirectory/](./subdirectory/) - Description from subdirectory README
```

## Actions

### Rebuild All

Process directories in this order:
1. Root `INDEX.md`
2. `references/INDEX.md` and its subdirectories
3. `assignments/INDEX.md`
4. `exams/INDEX.md`
5. `practice/INDEX.md`
6. `notes/INDEX.md`
7. `communication/INDEX.md`
8. `team/INDEX.md`

For each directory in the list: if it does not exist on disk, skip it and note it in the final report.

### Rebuild Specific Directory

1. Validate the directory exists. If it does not exist, inform the user and stop.
2. Scan directory contents.
3. Extract headers from files.
4. Write the new `INDEX.md` to disk (create it if it does not exist; overwrite it if it does).
5. Report changes.

### Verify Indexes

1. Check each expected directory for an `INDEX.md`.
2. Compare `INDEX.md` entries against actual files on disk.
3. Report:
   - Missing `INDEX.md` files
   - Files present on disk but not listed in `INDEX.md`
   - Stale entries (files listed in `INDEX.md` that no longer exist on disk)

Do not write any files during verification.

## File Header Extraction

Files should have this format for proper extraction:

```markdown
# Title

Description paragraph (100 words max). This becomes the INDEX.md entry description.

---

[Rest of content]
```

If no proper header is found:
- Use the filename as the title.
- Use `[No description available]` as the description.

## Output

After completing the requested action, report:
- Number of directories processed
- Number of files indexed
- Any files skipped (non-`.md` files, hidden files)
- Any issues encountered
