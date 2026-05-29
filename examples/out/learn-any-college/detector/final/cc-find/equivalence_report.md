# Equivalence report: `cc-find` -> `cc-find`

**Verdict: FAIL**  (aggregate 0.127 vs threshold 0.75)

- Mode: behavioral (live models)
- Original run on: `claude-haiku-4-5-20251001` (Anthropic)
- Converted run on: `` (OpenAI)
- Judge: `claude-haiku-4-5-20251001`

## Per-scenario results

| Scenario | Score | Content sim | Function preserved | Emb sim |
|---|---|---|---|---|
| s1 ⚠️ | 0.190 | 0.25 | 0.15 | - |
| s2 ⚠️ | 0.070 | 0.10 | 0.05 | - |
| s3 ⚠️ | 0.120 | 0.15 | 0.10 | - |

## Details

### s1
**Prompt:** I need to find lecture notes about hash tables from week 3.

**Judge rationale:** Output A gracefully handles the missing lecture notes by explaining the repository structure, identifying what's absent, and offering three actionable next steps with specific skills to help. Output B is an error message that aborts entirely and directs the user to run from a different directory—it doesn't attempt to find, search, or help with lecture notes at all. The converted skill lost the original's core function of attempting to locate or assist with accessing course materials.

<details><summary>Original output</summary>

```
I found the course learning repository structure, but it appears the lecture notes about hash tables from week 3 haven't been populated yet. The repository has empty placeholder directories for:

- **references/slides/** - For lecture slides
- **references/schedule/** - For materials organized by week
- **study/** - For study notes

The repository is set up as a template with course structure but lacks the actual course content. 

Do you have:
1. **A PDF or document** with the week 3 hash table lecture notes that you'd like me to organize into this system?
2. **A URL** to the course materials?
3. Or would you like me to help you **set up a template** for organizing these materials once you have them?

I can use the `cc-chunk-pdf` or `cc-add-ref` skills to help process and organize course materials when you have them available.
```
</details>

<details><summary>Converted output</summary>

```
`INDEX.md` is not found in `/workspaces/AI-SkillTransfer`.

Please run this search from within a course project directory that contains an `INDEX.md` file, along with course folders like `references/`, `assignments/`, `notes/`, and `communication/`.
```
</details>

### s2
**Prompt:** Can you search for any binary search tree implementation code?

**Judge rationale:** Original searches the repository directly for binary search tree code and describes findings. Converted skill expects a course project structure (INDEX.md, references/, assignments/) and fails when that structure is missing. These are fundamentally different functions — original is a general repo search, converted is a course-specific search tool. The conversion appears to be a different skill entirely rather than a port of the original.

<details><summary>Original output</summary>

```
I searched the repository for binary search tree implementation code, but didn't find any. The codebase appears to be focused on skill conversion and detection tools rather than data structure implementations. 

The repository contains:
- **Converter**: Tool to convert Claude Code skills to OpenAI Codex skills
- **Detector**: Tool to detect and analyze skills
- **Examples**: Sample skill outputs and projects
- **Tests**: Test files for the converter and detector

If you have binary search tree code you'd like to add to this repository or were looking in a different project, let me know!
```
</details>

<details><summary>Converted output</summary>

```
`INDEX.md` is not found in `/workspaces/AI-SkillTransfer`, so I can’t run the `cc-find` course-content search here.

Please run this skill from a course project directory that contains an `INDEX.md` file, plus course folders like `references/`, `assignments/`, `notes/`, or `communication/`. This workspace looks like a tooling repo, not the course repository.
```
</details>

### s3
**Prompt:** Find emails or announcements from my professor about the midterm.

**Judge rationale:** The converted skill (B) does not preserve the original's behavior. A executes the search task and reports findings (nothing found) with helpful next steps, while B fails to even attempt the search — it blocks execution by requiring INDEX.md to exist in the current directory. B adds a prerequisite condition that prevents the core task from running, fundamentally breaking the skill's function. The only similarity is both mention searching 'communication/', but B's approach is a hard error rather than a search result.

<details><summary>Original output</summary>

```
I searched through your course repository, but unfortunately **there are no emails or announcements from your professor about the midterm yet**. Here's what I found:

**Status:**
- ✗ Communication directory is empty (no stored emails)
- ✗ Course Info template hasn't been filled in with midterm details
- ✗ No professor announcements in the system

**What to do next:**

1. **Add professor emails manually**: You can save emails to the `communication/` directory by creating files like:
   - `2026-05-29-midterm-announcement-email-sent.md`
   - Or use `/cc-email` to draft and manage communications

2. **Import from your email**: Check your actual email client for messages from your professor about:
   - Midterm exam date and time
   - Exam format (in-person, online, hybrid)
   - Topics covered
   - Study materials provided
   - Room location or exam link

3. **Check the LMS**: Look at your Canvas/Blackboard/course website for announcements pinned to the course homepage

4. **Look in course syllabus**: Your professor may have mentioned the midterm date in the syllabus

Would you like me to help you set up the course information with the actual midterm details once you find them?
```
</details>

<details><summary>Converted output</summary>

```
INDEX.md is not found in `/workspaces/AI-SkillTransfer`.

Please run this search from within a course project directory that contains `INDEX.md`, likely:

`/workspaces/AI-SkillTransfer/learn_any_college_course-project-03-Chunk-PDF`

Then I can search `communication/` for professor emails or announcements about the midterm.
```
</details>
