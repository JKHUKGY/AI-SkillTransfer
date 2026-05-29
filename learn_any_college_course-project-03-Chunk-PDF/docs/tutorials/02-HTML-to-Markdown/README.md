# Quick Tip: HTML to Markdown

> Before diving into AI-powered learning, here's a simple trick that'll save you time and money.

## Overview

Before you start using our AI learning system, there are a few handy tricks worth knowing. These techniques make your collaboration with AI more efficient, more affordable, and more accurate. Today we're learning the most important one: **converting web content into Markdown format**.

## Learning Objectives

Your teacher is AI. AI works with text, not web pages. Here's the problem: professors hand out tons of web links — syllabi, assignment pages, reference materials, online textbooks. What happens if you just throw raw web pages at AI?

HTML (the code behind web pages) is bloated with junk: styling code, ad scripts, navigation bars, footers, sidebars... None of this helps you understand the content, but AI has to process all of it, burning through tokens. The consequences are real:

- AI responds slower
- AI answers get less accurate (distracted by irrelevant content)
- Your AI quota gets eaten up fast

**Markdown** is different. It's a plain text format that keeps only the content itself: headings, paragraphs, lists, links, code blocks... No fluff. Clean, efficient, AI-friendly.

After this lesson, you'll be able to:

1. Use Chrome DevTools to select specific content areas on any web page
2. Copy the HTML code for that region
3. Use online tools to convert HTML to Markdown
4. Hand off the cleaned-up content to AI for further processing

## Prerequisites

- A computer (Windows or Mac)
- Chrome browser (or any modern browser)
- Internet access

No coding skills required.

## What You'll Build

You'll learn a complete workflow: **Web page → HTML → Markdown → AI-digestible content**. It's simple, it's fast, and we'll be using it constantly throughout this course.

---

## Key Concepts

### Why is HTML-to-Markdown a Critical Skill?

Imagine this: you want AI to summarize an online article. If you just copy the text from the page, you might also grab ad copy, reader comments, recommended articles... AI will treat all of that as "main content."

Even worse, if you copy the raw HTML, it's total chaos — a mess of `<div>`, `<span>`, `class="xxx"`, `style="yyy"`... None of this helps AI understand the content. It just burns tokens, slows things down, and reduces accuracy.

**Markdown** captures the essence of content. It preserves only:
- Heading structure (# ## ###)
- Body text
- Lists (- or 1. 2. 3.)
- Links and images
- Code blocks

Converting web content to Markdown is like noise-canceling for AI — it helps AI focus on what actually matters.

### What Are Chrome DevTools?

Every modern browser comes with built-in "Developer Tools" (DevTools). They're designed for web developers to debug code, but we can borrow the "element selector" feature to precisely copy the HTML code for any region on a web page.

Don't worry — you don't need to know how to code. You just need to know where to click.

---

## Walkthrough

### Step 1: Copy Web Content with DevTools

**Goal:** Learn to use Chrome DevTools to select and copy HTML for any element on a web page.

**Here's what to do:**

1. Open Chrome and navigate to any web page. It could be a course page from your professor, or any page you want to extract content from.

2. Open DevTools:
   - **Mac:** Press `Cmd + Option + I`
   - **Windows:** Press `F12` or `Ctrl + Shift + I`

3. See the panel that popped up on the right (or bottom)? That's DevTools.

4. Look for the "element selector" tool in the top-left corner of the panel (an arrow icon, marked by the red arrow in the image below):

   ![Element Selector Tool](./img/02-HTML-to-Markdown/02-HTML-to-Markdown-1.png)

5. Click the arrow icon to activate it, then move your mouse over the web page. You'll see elements highlight as you hover.

6. Click the content area you want (article body, course syllabus, assignment list... avoid ads and comment sections).

7. In the Elements panel of DevTools, your selected element will be highlighted. Right-click it and choose **Copy → Copy outerHTML**.

8. Done! You've copied the HTML code for that region.

**Pro tip:**

You can select just a portion of the page — you don't have to grab everything. Many pages have ads, reader comments, recommended articles... Skip all that and just grab the main content.

> **Hint:** If you don't select quite the right element at first, try a few times. Click higher or lower in the element tree until you find the one that contains exactly what you need.

---

### Step 2: Convert to Markdown with an Online Tool

**Goal:** Turn the HTML code you copied into clean Markdown.

**Here's what to do:**

1. Open any HTML-to-Markdown converter online. There are tons of free ones — just search "html to markdown converter."

2. Paste the HTML code you copied into the left input box.

3. Click the convert button (something like "HTML to Markdown").

4. The right output box will show the converted Markdown text.

   ![HTML to Markdown Converter](./img/02-HTML-to-Markdown/02-HTML-to-Markdown-2.png)

5. Copy the Markdown text — now you can hand it off to AI.

**What you'll notice:**

The converted text is so much cleaner! No more `<div>`, `<span>`, `class="..."` tags. Just pure content structure.

> **Key takeaway:** This is the format AI loves — simple, focused, noise-free.

---

### Step 3: Let AI Clean It Up Further

**Goal:** Hand off the converted Markdown to AI for further cleanup and optimization.

**Here's what to do:**

1. Paste the converted Markdown into AI (like Claude).

2. Give AI a simple instruction, such as:
   - "Remove any ads or irrelevant content from this, keep only the main body."
   - "Reformat this to make it easier to read."
   - "Extract the key information from this course syllabus."

3. AI will return a cleaner, better-organized version.

**Why bother with this extra step?**

Sure, you could ask AI to convert HTML directly. But:
- Converting to Markdown first saves a ton of tokens
- AI processes Markdown faster and more accurately
- Once you get the hang of it, the whole thing takes seconds

This is human-AI collaboration at its best: you handle the simple mechanical work (copying, converting), AI handles the complex cognitive work (organizing, extracting, summarizing).

---

## Reflection: What Did We Learn?

Let's recap this simple but powerful technique:

**Why it matters:**
- AI processing HTML is slow, expensive, and error-prone
- Markdown is a plain-text format AI loves
- This technique saves you money, time, and gets better results

**How to do it:**
- Open Chrome DevTools (Mac: Cmd+Option+I / Windows: F12)
- Use the element selector to click the content area
- Right-click → Copy → Copy outerHTML
- Paste into an HTML-to-Markdown online tool
- Hand the Markdown to AI

**Key insights:**
- You can select just part of a page (skip ads, comments, etc.)
- You can have AI clean up the output even further
- This is an efficient human-AI collaboration pattern

---

## Mentor's Note

**Why this exercise matters:**

This looks like a small trick, but there's a bigger idea behind it: **always prepare clean input before asking AI to work**.

A lot of people get poor results from AI not because AI is bad, but because they feed it messy content. Garbage in, garbage out — that old computing maxim applies to AI too.

**Things to think about:**
- This technique requires zero coding skills, but can double your AI efficiency
- Once you're comfortable with it, the whole process takes about 10 seconds
- Your professor will give you tons of web links — this method turns them all into AI-digestible documents

**Next steps:**

Find a course webpage your professor gave you, or any webpage you'd like to clean up, and try it yourself. The images above are just examples — use that page, or pick your own.

No submission required. No grading. Just play around with it.

Once you've got the hang of it, you're set. We'll be using this technique constantly.

---

## Quick Reference

**DevTools Shortcuts:**
- Mac: `Cmd + Option + I`
- Windows: `F12` or `Ctrl + Shift + I`

**Workflow:**
1. Open DevTools
2. Click the element selector (arrow icon)
3. Click the content area on the page
4. Right-click → Copy → Copy outerHTML
5. Paste into an HTML-to-Markdown tool
6. Copy the Markdown result to AI

**Recommended tools:**
- Search "html to markdown converter" to find plenty of free online options
