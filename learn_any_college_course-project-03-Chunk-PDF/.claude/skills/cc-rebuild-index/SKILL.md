---
name: cc-rebuild-index
description: Rebuild INDEX.md files by scanning directories and extracting file headers. Use when indexes are out of sync or after bulk file changes.
argument-hint: "[directory]"
disable-model-invocation: true
---

# Index Rebuild Tool

Rebuild INDEX.md files by scanning files and extracting headers.

## Usage

```
/cc-rebuild-index               - Rebuild all INDEX.md files
/cc-rebuild-index <directory>   - Rebuild specific directory's INDEX.md
/cc-rebuild-index verify        - Check for missing/outdated indexes
```

## How It Works

### Scanning Process

For each directory:
1. List all files and subdirectories
2. For each `.md` file:
   - Read first 10 lines
   - Extract title (first `# ` line)
   - Extract description (first paragraph after title)
3. For each subdirectory:
   - Read its README.md for description
4. Generate INDEX.md with bullet list format

### Index Format

```markdown
# [Directory Name] Index

[Brief description from README.md]

---

- [filename.md](./filename.md) - Description from file header
- [subdirectory/](./subdirectory/) - Description from subdirectory README
```

## Actions

### Rebuild All

Directories to rebuild (in order):
1. Root `INDEX.md`
2. `references/INDEX.md` and its subdirectories
3. `assignments/INDEX.md`
4. `exams/INDEX.md`
5. `practice/INDEX.md`
6. `notes/INDEX.md`
7. `communication/INDEX.md`
8. `team/INDEX.md`

### Rebuild Specific Directory

1. Validate directory exists
2. Scan directory contents
3. Extract headers from files
4. Generate new INDEX.md
5. Report changes

### Verify Indexes

1. Check each directory has INDEX.md
2. Compare INDEX.md entries against actual files
3. Report:
   - Missing INDEX.md files
   - Files not listed in INDEX.md
   - Stale entries (files that no longer exist)

## File Header Extraction

Files should have this format for proper extraction:

```markdown
# Title

Description paragraph (100 words max). This becomes the INDEX.md entry description.

---

[Rest of content]
```

If no proper header found:
- Use filename as title
- Use "[No description available]" as description

## Output

After rebuild, report:
- Number of directories processed
- Number of files indexed
- Any files skipped (non-.md files, hidden files)
- Any issues encountered

## Arguments

$ARGUMENTS
