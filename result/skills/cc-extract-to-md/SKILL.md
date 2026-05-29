---
name: cc-extract-to-md
description: Extract text from URLs, PDFs, or any source files and convert to clean
  Markdown format. Extracts and formats only - never translates. Use when user wants
  to convert files or web pages to Markdown.
metadata:
  claude_argument_hint: '[file/url ...] or leave empty to be prompted'
---

# Extract to Markdown

Extract text from URLs, PDFs, or any source files and convert to Markdown format.

**Critical**: Extract and format only. Never translate. Keep original language as-is.

## Inputs

The user provides zero or more file paths and/or URLs as arguments. If arguments are provided, use them as the sources to extract. If no arguments are provided, ask the user to supply file paths or URLs before proceeding.

## Working Context

When processing URLs and determining output paths, this skill expects the working directory to contain:
- `references/` — course reference materials (may include subdirectories such as `supplementary/`)
- `assignments/` — assignment files
- `references/directory-structure.md` — describes the project's directory layout

If this structure is not present, tell the user which project directory to run the skill from and stop. Do not attempt to write files into missing directories.

## Execution Flow

### Step 1: Determine Sources

**If the user supplied file paths or URLs**:
- Use them as the list of sources to extract.
- Distinguish between file paths and URLs.

**If no sources were supplied**:
- Ask the user for the file paths or URLs they want to extract.

### Step 2: Process Each Source

#### For Local Files (PDF, TXT, DOC, etc.):

1. **Read the source file** using the Read tool (PDFs are auto-parsed).

2. **Write the Markdown output file**:
   - Determine the output path: same directory and base name as the source, with a `.md` extension.
   - Example: `/path/to/document.pdf` → `/path/to/document.md`
   - If the source already has a `.md` extension, skip it and inform the user.
   - Create the `.md` file with the extracted and formatted content.

3. **Extraction rules**:
   - **Never translate** — keep the original language exactly as-is.
   - Format to Markdown based on your judgment of the content structure.
   - Remove headers, footers, and page numbers if present.
   - Use placeholders for images/figures: `[Image: description]` or `[Figure: description]`
   - Rebuild tables as Markdown tables when possible.

#### For URLs:

1. **Fetch the content** using WebFetch with the prompt: "Extract all text content from this page, preserving structure".

2. **Determine the output path** based on content type (consult `references/directory-structure.md`):
   - Course materials → appropriate subdirectory under `references/`
   - Assignments → `assignments/`
   - General resources → `references/supplementary/`
   - Filename format: `YYYY-MM-DD-title.md`

   If the expected output directory does not exist, inform the user and stop rather than creating arbitrary directories.

3. **Write the output file** at the determined path with the extracted and formatted content.

4. **Extraction rules**: Same as local files — extract and format only, never translate.

### Step 3: Report Results

Report:
- Successfully extracted sources and their output paths.
- Any failures with reasons.
