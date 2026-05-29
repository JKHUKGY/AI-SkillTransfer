---
name: cc-find
description: Search text content in the course repository. Find textbooks, lectures,
  notes, assignments, emails, phone records, etc. Automatically lists files and searches
  by filename, extension, and content layer by layer. Use when users need to find
  information.
metadata:
  claude_argument_hint: '[search description or topic] or leave empty for AI to ask'
---

# Course Content Search System

## Inputs

The user may provide a search description directly (e.g., "week 3 lecture" or "hash table implementation code"). If no input is provided, the skill enters interactive mode and asks the user what to find.

## Working Context

This skill must be run from within a course project directory that contains:
- `INDEX.md` — project index describing directory structure
- `references/` — course materials (textbooks, lectures, readings)
- `assignments/` — assignments and exercises
- `notes/` — personal notes
- `communication/` — emails, phone records, announcements
- (other directories such as `study/`, `exams/`, `team/` may also be present)

If this structure is not present, tell the user which directory to run the skill from and stop. Do not attempt to search or read files.

## Core Capabilities

### File Discovery Logic

Search flow: **List → Filter by name → Filter by extension → Search content**

1. **List all files**: Run `find` or `ls` to list all files in the target directory
2. **Filter by filename**: Check if filename contains the user's keywords
3. **Categorize by extension**: Understand the 70%-30% principle
   - **70% text content** (textbooks, lectures, assignments): `.md`, `.txt`, `.pdf`, `.docx`, `.pptx`
   - **30% data/code** (code, data, emails, phone records): `.py`, `.c`, `.cpp`, `.js`, `.json`, `.csv`, `.log`, `.eml`, `.txt`
4. **Search content**: Run `grep` or `rg` to search keywords in relevant files

### PDF Handling Rules

**Do not read PDF text content directly**. Instead, tell the user:
- To extract text: Use the `cc-extract-to-md` skill to convert the PDF to Markdown
- To translate content: Use the `cc-translate-to-<lang>` skill to translate to another language

## Execution Modes

### Mode 1: With Input (User specifies search content)

**Example input**: "week 3 lecture" or "hash table implementation code"

**Execution steps**:
1. Understand the user query (materials, code, emails, etc.)
2. Read `INDEX.md` to understand directory structure and categories.
   If `INDEX.md` does not exist, inform the user: "INDEX.md is not found. Please run this skill from within a course project directory that contains an INDEX.md file." Stop here — do not continue.
3. Decide search scope based on query type:
   - Looking for materials/lectures → Search `references/` first
   - Looking for code/data → Search `assignments/` or `references/` first
   - Looking for notes → Search `notes/`
   - Looking for emails/call records → Search `communication/`
   - Other → Global search
4. In the decided directory:
   - List all files
   - Sort by filename match relevance
   - Show top 10–15 relevant files (with file type markers)
5. If content relevance exists, run `grep` to search and show snippets

### Mode 2: No Input (Interactive mode)

**Execution steps**:

#### Step 1: Ask search type

Ask the user what type of information they are looking for, offering these options:
- Textbooks, lectures, reference materials
- Assignments, projects, exercises
- Code examples, program implementations
- Emails, phone records, announcements
- Other (user provides their own description)

#### Step 2: Ask search scope

Based on the user's selection, ask whether to search a specific directory or globally:
- Specific directory (faster)
- Global search (comprehensive)
- Other: search in a specific directory the user names

#### Step 3: Ask search keywords

Ask the user what they are looking for. Let them know they can use:
- Specific names (e.g., "hash table")
- Time references (e.g., "week 3")
- Topics (e.g., "binary search tree")
- Filename fragments (e.g., "assignment3")

#### Step 4: Execute search

After the user inputs keywords, execute steps 4–5 from Mode 1.

## Search Results Display

### Format

```
================================================================================
        🔍 Search Results: [keyword] in [directory]
================================================================================

📂 Relevant Files (N total):

[1] 📄 references/lectures/week-03-hashing.md
    └─ Match: filename contains "hashing"

[2] 📘 references/readings/chapter-7-hash-tables.pdf
    └─ Match: filename contains "hash"
    └─ 💡 Tip: PDF file, use the cc-extract-to-md skill to extract text

[3] 💻 assignments/assignment-3-hashtable-impl.c
    └─ Match: filename and content contain related keywords
    └─ Snippet: "...implement a hash table with..."

[4] 📝 notes/2026-03-05-hash-table-notes.md
    └─ Match: content contains "hash table"
    └─ Snippet: "A hash table is a fast lookup data structure..."

================================================================================

Next steps?
  • Enter number 1-4 to view detailed content
  • Enter a new search term to continue searching
  • Type "back" to return to the previous menu
  • Ask me directly about something (e.g., "tell me about this hash table implementation")
```

### File Type Markers

- `📄` = .md, .txt (text documents)
- `📘` = .pdf (PDF, use the cc-extract-to-md skill to extract text)
- `📊` = .pptx, .docx (presentations/documents)
- `💻` = .py, .c, .cpp, .js (code)
- `📧` = .eml, .log (emails/logs)
- `📝` = notes-related files

## Smart Routing (Read INDEX.md)

The skill will automatically:
1. Read `INDEX.md` to understand directory structure.
   If `INDEX.md` does not exist, inform the user: "INDEX.md is not found. Please run this skill from a course project directory that contains an INDEX.md file." Stop here — do not continue.
2. Parse the purpose of each directory:
   - `references/` → Course materials
   - `assignments/` → Assignments
   - `notes/` → Personal notes
   - `communication/` → Emails, phone calls
   - `study/` → Study sessions
   - `exams/` → Exam preparation
   - `team/` → Team projects
3. Intelligently recommend search scope based on user query

## Special Case Handling

### User selected a PDF file

Display:
```
📘 references/textbooks/DS-textbook.pdf

This is a PDF file. To read its content, please:

1️⃣  Extract to Markdown:
   Use the cc-extract-to-md skill on: references/textbooks/DS-textbook.pdf

2️⃣  Translate to another language:
   Use the cc-translate-to-<lang> skill on: references/textbooks/DS-textbook.pdf

3️⃣  Ask me questions about the PDF content:
   I can help you analyze or discuss this file, just tell me what you want to know
```

### Multiple similar results

Show top 10–15, then give filtering options:
```
Found 45 relevant files, showing top 15 here.

Would you like to:
  • See more results
  • Narrow down (enter more specific keywords)
  • Only see certain file types (code/notes/PDF etc.)
```

## Tips and Best Practices

1. **Filename first**: Same keywords — filename matches are usually more relevant than content matches
2. **Support fuzzy matching**: "week3" "week-3" "week 3" should all match the same files
3. **Case insensitive**: Ignore case when searching
4. **Preserve original paths**: Show full relative paths in results for easy copying
5. **Encourage follow-up questions**: After searching, the user can directly ask "tell me about this file" or "explain..."

---

## Internal Tools and Methods

Use these tools to implement search:
- **Glob** — Fast file pattern matching
- **Grep** — Content search
- **Read** — Read `INDEX.md` and file snippets
- Ask the user questions interactively (plain conversational prompts) for both modes
