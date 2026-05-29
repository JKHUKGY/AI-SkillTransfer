# Equivalence report: `cc-chunk-pdf` -> `cc-chunk-pdf`

**Verdict: PASS**  (aggregate 0.813 vs threshold 0.75)

- Mode: behavioral (live models)
- Original run on: `claude-haiku-4-5-20251001` (Anthropic)
- Converted run on: `` (OpenAI)
- Judge: `claude-haiku-4-5-20251001`

## Per-scenario results

| Scenario | Score | Content sim | Function preserved | Emb sim |
|---|---|---|---|---|
| auto1 | 0.840 | 0.75 | 0.90 | - |
| auto2 | 0.840 | 0.78 | 0.88 | - |
| auto3 | 0.760 | 0.70 | 0.80 | - |

## Details

### auto1
**Prompt:** Split my 650-page chemistry textbook into chapters and generate an index file.

**Judge rationale:** Both responses accomplish the core function: prompting the user for the PDF file path before proceeding. However, B proactively searches the file system and customizes the example to the actual project directory (/workspaces/AI-SkillTransfer), whereas A provides generic example paths. This makes B more context-aware and actionable in this specific environment, but both lead to the same next step (user provides path → proceed with chunking). The filesystem check in B is an enhancement rather than a functional change.

<details><summary>Original output</summary>

```
I'll help you chunk your chemistry textbook and create an index file. I need the path to your PDF file first.

What's the full path to your chemistry textbook PDF? (e.g., `textbooks/chemistry.pdf` or `/home/user/documents/chemistry_textbook.pdf`)
```
</details>

<details><summary>Converted output</summary>

```
I couldn’t find any PDF files under `/workspaces/AI-SkillTransfer`.

Please provide the path to the chemistry textbook PDF, for example:

```bash
/workspaces/AI-SkillTransfer/textbook.pdf
```

Once I have the file path, I’ll generate the chapter index and split the PDF into chapter files.
```
</details>

### auto2
**Prompt:** I have a 500-page PDF with no chapter structure or bookmarks. Can you automatically detect and chunk it into logical sections?

**Judge rationale:** Both responses offer to chunk the PDF with automatic section detection and generate an index + chunked files. B is more pragmatic (checks file presence upfront) and explicit about detection patterns (Chapter, Module, Lecture, Part), while A uses vaguer language ('patterns like'). The core function is identical: ask for PDF path → analyze → output structured chunks. B's approach is slightly more practical but functionally equivalent.

<details><summary>Original output</summary>

```
I can help you automatically detect and chunk that PDF! I have a skill specifically designed for this. 

To get started, I need the path to your PDF file. Could you provide:

1. **The full path or filename of your PDF** (e.g., `/workspaces/my-pdf.pdf` or just `my-pdf.pdf` if it's in your working directory)

Once you provide that, the tool will:
- Analyze the PDF to detect chapter/section titles by scanning page content for patterns like "Chapter", "Section", "Part", "Module", etc.
- If no clear sections are found, it will intelligently split the PDF into logical chunks (around 15-20 pages each)
- Generate a **chapter index file** (`{filename}-index.md`) listing all sections
- Create individual **chunked PDF files** in a `{filename}-chapters/` folder for easy access

What's the path to your PDF?
```
</details>

<details><summary>Converted output</summary>

```
I can do that, but there isn’t a PDF file under `/workspaces/AI-SkillTransfer` right now.

Please provide the PDF path, or place the PDF in this workspace and tell me its filename. Once I have it, I’ll generate:

- `{pdf-name}-index.md`
- `{pdf-name}-chapters/` with logical section PDFs

For a no-bookmark 500-page PDF, I’ll scan page starts for headings like `Chapter`, `Module`, `Lecture`, `Part`, numbered section titles, and large standalone title text. If detection is weak, I’ll chunk into roughly 10-20 page sections and name them from the best title text found near each split.
```
</details>

### auto3
**Prompt:** My 2000-page medical reference has some chapters exceeding 100 pages. How should I handle chunking to ensure pieces aren't too large?

**Judge rationale:** Both outputs successfully answer the core question: how to chunk 100+ page medical chapters. Both recommend similar target sizes (10-20 pages, with 30 as a soft limit) and identify section/heading structure as a splitting strategy. However, A is conversational and tool-centric (recommending `/cc-chunk-pdf` and offering to help execute), while B is prescriptive and self-contained (providing specific chunk size rules, naming conventions, and index structure examples). B is more comprehensive and actionable as standalone guidance, whereas A requires tool availability and follow-up interaction. The core function—providing chunking strategy for dense medical content—is well-preserved, though the execution modality differs: A is "here's a tool to help," B is "here's exactly how to do it."

<details><summary>Original output</summary>

```
For a medical reference with 100+ page chapters, you have a few options:

**1. Automatic sub-chapter splitting** (recommended)
If your PDF has bookmarks/outline structure that includes sub-sections, the chunking tool will use those automatically. This gives you the cleanest split aligned with the content structure.

**2. Manual target size** (if sub-chapters aren't in bookmarks)
Set a maximum chunk size around **15-20 pages** per file. For a 100-page chapter, this means splitting it into 5-7 pieces. The skill currently defaults to 30 pages as a threshold for re-splitting, but you could need smaller pieces for medical content (where precision matters and pieces are information-dense).

**3. Identify splitting points manually**
Before running the chunker, you could:
- Scan the chapter for major section headings or topic boundaries
- Note page numbers where logical breaks occur
- Let those inform the splitting

**What I'd recommend:**
Use `/cc-chunk-pdf path/to/your-medical-reference.pdf` to process the PDF. If the tool detects bookmarks, it will attempt to use them. For chapters over 30 pages, it will propose sub-chapter splits. 

If your PDF lacks fine-grained bookmarks and you get chunks that are still too large, we can refine the output afterward or adjust the splitting logic to target 15-page max chunks instead of 30.

Do you want me to:
- Run the chunking now and see what it produces?
- Help you first inspect the PDF structure to see what bookmarks/sections exist?
```
</details>

<details><summary>Converted output</summary>

```
For chapters over 30 pages, split them further by subchapter or section headings instead of keeping chapter boundaries intact.

A practical rule for a 2000-page medical reference:

- Target chunk size: `10-20 pages`
- Soft maximum: `30 pages`
- Hard maximum: `40 pages`
- If a chapter is `>30 pages`, detect second-level headings such as:
  - `1.1`, `1.2`, `1.3`
  - `Diagnosis`, `Treatment`, `Pathophysiology`, `Clinical Presentation`
  - `Section`, `Subsection`, `Part`
- If subheadings are not reliable, split the chapter into fixed windows of about `15-20 pages`, preferably ending at the nearest page break or heading.

Suggested output naming:

```text
MedicalReference-04-Cardiology-01-Overview-0120-to-0138.pdf
MedicalReference-04-Cardiology-02-Arrhythmias-0139-to-0158.pdf
MedicalReference-04-Cardiology-03-Heart-Failure-0159-to-0179.pdf
```

In the index, keep the original chapter grouping but list child chunks underneath it:

```markdown
- **04 - Cardiology** (Pages 120-240)
  - Summary: Covers major cardiovascular disorders, diagnostics, and management.
  - Chunks:
    - **04.01 - Overview** (Pages 120-138)
    - **04.02 - Arrhythmias** (Pages 139-158)
    - **04.03 - Heart Failure** (Pages 159-179)
```

For AI readability, avoid chunks over `30 pages` unless the pages are sparse. Medical references are dense, so `10-20 pages` is usually the better default.
```
</details>
