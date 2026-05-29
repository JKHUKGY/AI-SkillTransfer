# Chunk Large PDFs for Smarter AI Learning

> Got a 300-page textbook? Break it into chapters so your AI tutor can focus on what you actually need.

## Overview

Nice work getting here! In the last lesson, you learned how to convert web content into clean Markdown for AI consumption. Now we're tackling another common headache: **textbooks that are just too darn big**.

The fix is straightforward—split that monster PDF into bite-sized chapter files and create an index. That way, when you need help with Chapter 5, your AI reads just Chapter 5. Fast, focused, affordable.

We'll walk through this using a real textbook: *Statistics for Management and Economics*. But feel free to grab any PDF from your own courses.

---

## Learning Objectives

You might be thinking: "Wait, doesn't AI have massive context windows now? Can't it just read the whole thing?"

Technically, yes. Practically? Here's why that's a bad idea:

**1. Token costs add up fast**

A 300-page textbook can easily hit 100K+ tokens per read. If you're just trying to review one chapter, you're burning through your quota for no reason. That's like paying for a full tank of gas to drive down the block.

**2. Answers get unfocused**

When AI has an entire book in its context, it doesn't know what you actually care about. Ask about regression analysis, and you might get a rambling answer that starts with "Well, first let's review what data is..."

**3. Response times drag**

More content = slower processing. Chunked files load in seconds.

**The solution: Split + Index**

Break your big PDF into multiple smaller PDFs (10-20 pages each) organized by chapter. Generate an index file that tells you what's in each chunk and which pages it covers.

By the end of this tutorial, you will:

1. Understand why "small and focused" beats "big and complete" for AI workflows
2. Use the `/cc-chunk-pdf` command to automatically split any PDF textbook
3. Choose your own chunking granularity (chapters only vs. subsections)
4. Navigate your materials using the generated index

---

## Prerequisites

- Completed previous lessons (comfortable with basic AI interaction)
- A PDF textbook or lecture notes (use our sample or bring your own)
- Claude Code environment set up

---

## What You'll Build

You'll establish a complete workflow: **Large PDF → Chapter Index + Small PDF Files**. From then on, every study session just requires feeding the relevant chapter to AI—saving time, tokens, and mental energy.

---

## Key Concepts

### Why AI Struggles with Large PDFs

Picture this: you want AI to help you understand Chapter 5 of your textbook. If you dump the entire 300-page PDF into the conversation, here's what happens:

1. AI "reads" the whole book (burning tokens)
2. It hunts through all that content for Chapter 5 (might miss)
3. Its answer bleeds into other chapters (loses focus)

It's like asking a friend a quick question and they insist on reciting an entire encyclopedia first—slow and off-target.

**The better approach:** Hand AI just the Chapter 5 PDF. Less content, clear target, precise answers.

### What is PDF Chunking?

PDF chunking means splitting one large PDF file into multiple smaller PDFs along logical boundaries—usually chapters.

For example, a 200-page textbook might become:
- `Textbook-01-Introduction-0001-to-0015.pdf` (Chapter 1, pages 1-15)
- `Textbook-02-Data-Types-0016-to-0028.pdf` (Chapter 2, pages 16-28)
- `Textbook-03-Probability-0029-to-0045.pdf` (Chapter 3, pages 29-45)
- ...

Each small PDF is just 10-20 pages—AI can process these quickly and accurately.

### What is an Index File?

When you chunk a PDF, the system also generates an index file (`xxx-index.md`) that serves as your table of contents:

```
# Textbook Name Chapter Index

**Total pages**: 200
**Chapters created**: 8
**Generated**: 2024-01-15

## Chapter List

- **01 - Introduction** (pages 1-15)
  - Summary: Covers fundamental statistics concepts and real-world applications...

- **02 - Data Types** (pages 16-28)
  - Summary: Explains different data types and their characteristics...
```

With this index, you can quickly locate what you need and point AI to just that chunk.

### Chunking Granularity: Your Call

When splitting, you tell the AI what level of granularity you want using plain English:

- **"Just split by major chapters"** — Splits by Chapter 1, Chapter 2, etc. Each file might be 20-30 pages
- **"Split down to subsections"** — Splits by Section 1.1, Section 1.2, etc. Each file might be 5-10 pages
- **"Every 15 pages"** — For PDFs without clear chapter structure, split by fixed page count

Generally, **10-20 pages per chunk** hits the sweet spot. Too large and you lose the benefit; too small and you're drowning in files.

---

## Exercises

### Exercise 1: Download a Sample Textbook

**Goal:** Get a PDF ready for practice.

**What to do:**

1. Download the sample textbook: [Statistics for Management and Economics (Chapters 1-6)](https://gimmenotes.co.za/wp-content/uploads/2017/07/STA1501-_statistics_for_management_and_economics_9th_chp_1-6.pdf)

2. Save it to your project's `tmp/` directory (or anywhere you prefer).

3. Confirm the file is in place. This statistics textbook covers 6 chapters—plenty of pages to practice chunking.

**Using your own materials:**

Got a PDF from your actual courses? Even better. Anything over 50 pages works great for this exercise.

> **Pro tip:** Textbooks, lecture slides, paper compilations—any structured long PDF benefits from this approach.

---

### Exercise 2: Chunk the PDF with /cc-chunk-pdf

**Goal:** Learn to use the chunking command and split your PDF.

**What to do:**

1. In Claude Code, run the command:

   ```
   /cc-chunk-pdf tmp/your-pdf-filename.pdf
   ```

   For the sample textbook, it might look like:

   ```
   /cc-chunk-pdf tmp/STA1501-_statistics_for_management_and_economics_9th_chp_1-6.pdf
   ```

2. AI analyzes the PDF structure:
   - First, it checks for PDF bookmarks/outlines
   - If bookmarks exist, it splits along those boundaries
   - If not, it scans page content for chapter headings ("Chapter 1", "Section 2.1", etc.)
   - As a fallback, it splits by fixed page count (e.g., every 15 pages)

3. AI asks about your preferred granularity. Reply in plain English:
   - "Just major chapters"
   - "Down to subsections, about 10 pages each"
   - "Split by chapter"
   - "Every 20 pages"

4. Wait for processing. AI generates:
   - An index file: `original-filename-index.md`
   - A folder: `original-filename-chapters/` containing the split PDFs

**What you'll notice:**

Your single large PDF becomes multiple small PDFs, each with a clear filename showing the chapter name and page range. The index file acts as your roadmap to all the content.

> **Key insight:** From now on, you only need to feed the relevant chapter PDF to AI—faster processing, better focus, lower token usage.

---

### Exercise 3: Use the Index to Find Content

**Goal:** Learn to navigate your materials using the generated index.

**What to do:**

1. Open the generated index file (`xxx-index.md`).

2. Scan the chapter list for what you need. Studying regression? Look for the chunk containing "regression."

3. Point AI to just that chunk:

   ```
   Please read and summarize tmp/Textbook-chapters/Textbook-05-Regression-0060-to-0085.pdf
   ```

4. AI quickly reads that 25-page chunk and gives you a focused summary.

**Compare the experience:**

If you'd dumped the full 200-page PDF and asked the same question, AI would take longer and its answer would likely wander into unrelated chapters. With chunks, everything feels different—fast, focused, accurate.

> **Key insight:** Index + small PDFs let you pinpoint content like looking up a word in a dictionary.

---

## Reflection: What Did We Learn?

Let's recap this technique:

**Why it matters:**
- AI is slow, expensive, and unfocused with large PDFs
- Chunked PDFs mean reading only what you need
- Saves tokens, speeds up responses, improves accuracy

**How to do it:**
- Download or locate a large PDF textbook
- Run `/cc-chunk-pdf filepath`
- Tell AI your preferred granularity in plain English
- Use the generated index to find specific content
- Feed AI just the relevant chapter PDF

**Key insights:**
- Small and focused > large and complete (for AI)
- The index file is your table of contents
- Granularity is flexible—adjust to your needs

---

## Mentor's Note

**Why this technique matters:**

This technique reflects a bigger principle: **work with AI the way it works best, not just by dumping everything in**.

Lots of folks figure AI is powerful, context windows are huge, so why not throw in the whole textbook? The result? Slow responses, scattered answers, depleted quotas. It's like hiring an amazing tutor and asking them to teach you ten subjects simultaneously—nobody wins.

**Things to keep in mind:**

- Chunking is a one-time setup; reuse the files all semester
- Different study scenarios call for different granularity
- This isn't just for textbooks—paper compilations, manuals, reports, any long PDF works

**Granularity recommendations:**

- **Reviewing a full chapter:** Split by major chapters (20-30 pages each)
- **Deep-diving a specific concept:** Split to subsections (5-10 pages each)
- **Quick browsing:** Split by fixed page count (10-15 pages each)

**Next step:**

Grab a PDF from a course you're actually taking. Chunk it. Pick the chapter you need most and ask AI to walk you through it.

You'll feel the difference immediately.

---

## Quick Reference

**Chunking command:**
```
/cc-chunk-pdf <PDF-file-path>
```

**Granularity options (describe in plain English):**
- "Just major chapters"
- "Down to subsections"
- "Every 15 pages"
- "Split by chapter"

**Output files:**
- Index: `original-filename-index.md`
- Chunks: `original-filename-chapters/` folder

**File naming format:**
```
original-filename-##-ChapterName-StartPage-to-EndPage.pdf
```

**Recommended chunk size:** 10-20 pages per file
