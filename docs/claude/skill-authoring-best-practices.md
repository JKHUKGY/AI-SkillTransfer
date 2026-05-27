<!-- Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | Fetched: 2026-05-27 -->

# Skill authoring best practices

Learn how to write effective Skills that Claude can discover and use successfully.

---

Good Skills are concise, well-structured, and tested with real usage.

## Core principles

### Concise is key

The context window is a public good. At startup, only the metadata (name and description) from all Skills is pre-loaded. Claude reads SKILL.md only when the Skill becomes relevant, and reads additional files only as needed. Being concise in SKILL.md still matters: once Claude loads it, every token competes with conversation history and other context.

**Default assumption: Claude is already very smart.** Only add context Claude doesn't already have.

**Good (concise, ~50 tokens):**
````markdown
## Extract PDF text

Use pdfplumber for text extraction:

```python
import pdfplumber

with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```
````

**Bad (too verbose, ~150 tokens):** long explanation of what PDFs are and why pdfplumber is recommended.

### Set appropriate degrees of freedom

Match the level of specificity to the task's fragility and variability.

* **High freedom** (text-based instructions): multiple approaches valid, decisions depend on context. E.g. code review process.
* **Medium freedom** (pseudocode or scripts with parameters): a preferred pattern exists, some variation acceptable. E.g. report generation with template.
* **Low freedom** (specific scripts, few/no parameters): operations are fragile, consistency critical, a specific sequence must be followed. E.g. database migration: "Run exactly this script. Do not modify the command."

**Analogy:** narrow bridge with cliffs = one safe way = low freedom; open field = many paths = high freedom.

### Test with all models you plan to use

Skills act as additions to models, so effectiveness depends on the underlying model. What works for Opus might need more detail for Haiku.

## Skill structure

**YAML Frontmatter requires two fields:**

`name`:
- Maximum 64 characters
- Must contain only lowercase letters, numbers, and hyphens
- Cannot contain XML tags
- Cannot contain reserved words: "anthropic", "claude"

`description`:
- Must be non-empty
- Maximum 1024 characters
- Cannot contain XML tags
- Should describe what the Skill does and when to use it

### Naming conventions

Consider using **gerund form** (verb + -ing). The `name` field must use lowercase letters, numbers, and hyphens only.

**Good (gerund form):** `processing-pdfs`, `analyzing-spreadsheets`, `managing-databases`, `testing-code`, `writing-documentation`

**Acceptable alternatives:** noun phrases (`pdf-processing`, `spreadsheet-analysis`), action-oriented (`process-pdfs`)

**Avoid:** vague names (`helper`, `utils`, `tools`), overly generic (`documents`, `data`, `files`), reserved words (`anthropic-helper`, `claude-tools`), inconsistent patterns.

### Writing effective descriptions

The `description` field enables Skill discovery and should include both what the Skill does and when to use it.

> **Warning: Always write in third person.** The description is injected into the system prompt.
> - **Good:** "Processes Excel files and generates reports"
> - **Avoid:** "I can help you process Excel files" / "You can use this to process Excel files"

Be specific and include key terms. Claude uses the description to choose the right Skill from potentially 100+ available Skills.

**Effective examples:**
```yaml
description: Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
```
```yaml
description: Analyze Excel spreadsheets, create pivot tables, generate charts. Use when analyzing Excel files, spreadsheets, tabular data, or .xlsx files.
```
```yaml
description: Generate descriptive commit messages by analyzing git diffs. Use when the user asks for help writing commit messages or reviewing staged changes.
```

**Avoid vague descriptions:** `Helps with documents`, `Processes data`, `Does stuff with files`.

### Progressive disclosure patterns

SKILL.md serves as an overview that points Claude to detailed materials as needed.

**Practical guidance:**
- Keep SKILL.md body under 500 lines for optimal performance
- Split content into separate files when approaching this limit

Complete Skill directory structure example:
```text
pdf/
├── SKILL.md              # Main instructions (loaded when triggered)
├── FORMS.md              # Form-filling guide (loaded as needed)
├── reference.md          # API reference (loaded as needed)
├── examples.md           # Usage examples (loaded as needed)
└── scripts/
    ├── analyze_form.py   # Utility script (executed, not loaded)
    ├── fill_form.py      # Form filling script
    └── validate.py       # Validation script
```

**Pattern 1: High-level guide with references** — SKILL.md links to FORMS.md, REFERENCE.md, EXAMPLES.md loaded only when needed.

**Pattern 2: Domain-specific organization** — organize content by domain (e.g. `reference/finance.md`, `reference/sales.md`) to avoid loading irrelevant context.

**Pattern 3: Conditional details** — show basic content, link to advanced content.

### Avoid deeply nested references

**Keep references one level deep from SKILL.md.** All reference files should link directly from SKILL.md so Claude reads complete files when needed.

### Structure longer reference files with table of contents

For reference files longer than 100 lines, include a table of contents at the top.

## Workflows and feedback loops

### Use workflows for complex tasks

Break complex operations into clear, sequential steps. For complex workflows, provide a checklist Claude can copy and check off. Examples shown for research synthesis (no code) and PDF form filling (with code).

### Implement feedback loops

**Common pattern:** Run validator → fix errors → repeat. Example for style-guide compliance (no code) and document editing (with code: validate.py → fix → pack.py).

## Content guidelines

### Avoid time-sensitive information

Don't include information that will become outdated. Use an "Old patterns" section with `<details>` for legacy context.

### Use consistent terminology

Choose one term and use it throughout (always "API endpoint", always "field", always "extract").

## Common patterns

* **Template pattern**: provide templates for output format. Match strictness (ALWAYS use this exact template vs sensible default with judgment).
* **Examples pattern**: provide input/output pairs (e.g. commit message format examples).
* **Conditional workflow pattern**: guide Claude through decision points (creating vs editing).

> **Tip:** If workflows become large/complicated with many steps, push them into separate files and tell Claude to read the appropriate file based on the task.

## Evaluation and iteration

### Build evaluations first

Create evaluations BEFORE writing extensive documentation. Evaluation-driven development:
1. Identify gaps (run Claude without a Skill, document failures)
2. Create evaluations (three scenarios)
3. Establish baseline
4. Write minimal instructions
5. Iterate

**Evaluation structure:**
```json
{
  "skills": ["pdf-processing"],
  "query": "Extract all text from this PDF file and save it to output.txt",
  "files": ["test-files/document.pdf"],
  "expected_behavior": [
    "Successfully reads the PDF file using an appropriate PDF processing library or command-line tool",
    "Extracts text content from all pages in the document without missing any pages",
    "Saves the extracted text to a file named output.txt in a clear, readable format"
  ]
}
```

### Develop Skills iteratively with Claude

Work with one instance ("Claude A") to create a Skill used by other instances ("Claude B"). Claude A helps design/refine; Claude B tests in real tasks. Claude models understand the Skill format natively — no special prompts needed.

### Observe how Claude navigates Skills

Watch for: unexpected exploration paths, missed connections (links not followed), overreliance on certain sections, ignored content. The `name` and `description` metadata are particularly critical for triggering.

## Anti-patterns to avoid

### Avoid Windows-style paths

Always use forward slashes, even on Windows: `scripts/helper.py` not `scripts\helper.py`.

### Avoid offering too many options

Provide a default with an escape hatch rather than many choices.

## Advanced: Skills with executable code

* **Solve, don't punt:** handle error conditions in scripts rather than failing. Avoid "voodoo constants" (document why values are chosen).
* **Provide utility scripts:** more reliable than generated code, save tokens and time, ensure consistency. Make execution intent clear ("Run X" vs "See X for the algorithm").
* **Use visual analysis:** render inputs as images for Claude's vision.
* **Create verifiable intermediate outputs:** "plan-validate-execute" pattern. Workflow: analyze → create plan file → validate plan → execute → verify.
* **Package dependencies:** claude.ai can install from npm/PyPI/GitHub; Claude API has no network access / no runtime install. List required packages in SKILL.md.

### Runtime environment

Skills run in a code execution environment with filesystem access, bash commands, and code execution.

How Claude accesses Skills:
1. **Metadata pre-loaded:** name + description from all Skills' YAML loaded into system prompt at startup
2. **Files read on-demand:** Claude uses bash/Read to access SKILL.md and other files when needed
3. **Scripts executed efficiently:** utility scripts executed via bash without loading full contents; only output consumes tokens
4. **No context penalty for large files** until actually read

Authoring tips: forward slashes; descriptive file names; organize by domain; bundle comprehensive resources (no penalty until accessed); prefer scripts for deterministic operations; make execution intent clear.

### MCP tool references

Use fully qualified tool names: `ServerName:tool_name` (e.g. `BigQuery:bigquery_schema`, `GitHub:create_issue`).

### Avoid assuming tools are installed

Be explicit about dependencies (`pip install pypdf`).

## Technical notes

### YAML frontmatter requirements
- `name`: Max 64 chars, lowercase letters/numbers/hyphens only, no XML tags, no reserved words
- `description`: Max 1024 chars, non-empty, no XML tags

### Token budgets
Keep SKILL.md body under 500 lines. Split into separate files using progressive disclosure if exceeded.

## Checklist for effective Skills

**Core quality:**
- [ ] Description is specific and includes key terms
- [ ] Description includes both what the Skill does and when to use it
- [ ] SKILL.md body is under 500 lines
- [ ] Additional details in separate files (if needed)
- [ ] No time-sensitive information (or in "old patterns" section)
- [ ] Consistent terminology throughout
- [ ] Examples are concrete, not abstract
- [ ] File references are one level deep
- [ ] Progressive disclosure used appropriately
- [ ] Workflows have clear steps

**Code and scripts:**
- [ ] Scripts solve problems rather than punt to Claude
- [ ] Error handling is explicit and helpful
- [ ] No "voodoo constants"
- [ ] Required packages listed and verified as available
- [ ] Scripts have clear documentation
- [ ] No Windows-style paths (all forward slashes)
- [ ] Validation/verification steps for critical operations
- [ ] Feedback loops included for quality-critical tasks

**Testing:**
- [ ] At least three evaluations created
- [ ] Tested with Haiku, Sonnet, and Opus
- [ ] Tested with real usage scenarios
- [ ] Team feedback incorporated (if applicable)

## Related links

* Skills overview: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
* Quickstart: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/quickstart
* Use Skills in Claude Code: https://code.claude.com/docs/en/skills
* Use Skills with the API: https://platform.claude.com/docs/en/build-with-claude/skills-guide
