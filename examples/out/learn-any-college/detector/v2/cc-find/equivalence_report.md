# Equivalence report: `cc-find` -> `cc-find`

**Verdict: FAIL**  (aggregate 0.100 vs threshold 0.75)

- Mode: behavioral (live models)
- Original run on: `claude-haiku-4-5-20251001` (Anthropic)
- Converted run on: `` (OpenAI)
- Judge: `claude-haiku-4-5-20251001`

## Per-scenario results

| Scenario | Score | Content sim | Function preserved | Emb sim |
|---|---|---|---|---|
| s1 ⚠️ | 0.160 | 0.10 | 0.20 | - |
| s2 ⚠️ | 0.120 | 0.15 | 0.10 | - |
| s3 ⚠️ | 0.020 | 0.05 | 0.00 | - |

## Details

### s1
**Prompt:** I need to find the lecture notes and slides about hash tables from week 3.

**Judge rationale:** Original skill diagnoses the context (wrong repo type) and offers clarifications with concrete alternatives. Converted skill assumes a different precondition (wrong directory) and tells user to navigate elsewhere. The original's core function is contextual help when the repository doesn't match expectations; the converted skill is a prescriptive validation check. Converted version doesn't investigate or offer guidance for the actual problem.

<details><summary>Original output</summary>

```
I notice this repository doesn't contain course materials. However, I found references to a "learn-any-college" example project. **Could you clarify:**

1. **Are you looking for hash table materials in a different course repository?** If so, please provide the path or repository name.
2. **Or are you trying to work with the example educational skills in this project?** The `examples/out/learn-any-college/` directory contains example skills like `cc-find` that might help search course materials if they exist.

This current repository (AI-SkillTransfer) is specifically for converting between Claude Code and OpenAI Codex skills, not for storing course content. If you have a separate course repository, I'd be happy to help search for the week 3 hash table materials there.
```
</details>

<details><summary>Converted output</summary>

```
This skill must be run from a course project directory. Please navigate to your course project folder and try again.
```
</details>

### s2
**Prompt:** Can you search for any binary search tree implementation code in the course materials?

**Judge rationale:** Output A correctly identifies the wrong repository, explains what the project actually is, and offers constructive alternatives (search elsewhere, or implement from scratch). Output B assumes a specific file-based workflow (requires INDEX.md and course project directory) that doesn't exist in the original response. B loses the ability to be context-aware and helpful—it doesn't search anything or address the user's actual need, just prescriptively redirects. The conversion fundamentally changes the response from explanatory/helpful to directive/prescriptive, and strips away the recognition that the user may be in the wrong repo.

<details><summary>Original output</summary>

```
Based on my search, this repository doesn't contain course materials with binary search tree implementations. **This is an AI-SkillTransfer project** — a tool for converting Claude Code skills to OpenAI Codex skills, not a course repository.

It looks like you may have meant to search a different repository. If you have a course materials repository with data structures content, please provide the path to that repository and I can search it for binary search tree implementation code.

Alternatively, if you'd like help implementing a binary search tree from scratch or understanding BST concepts, I'm happy to help with that directly!
```
</details>

<details><summary>Converted output</summary>

```
No `INDEX.md` found in `/workspaces/AI-SkillTransfer`.

This skill must be run from a course project directory. Please navigate to your course project folder and try again.
```
</details>

### s3
**Prompt:** I'm looking for emails or announcements from my professor about the midterm exam.

**Judge rationale:** A provides detailed findings from searching a course repository, lists what was found (empty directories, course template), and offers constructive next steps. B is a precondition error message that doesn't attempt the task. A fulfills the user's request to find midterm information; B only validates environment setup and fails to help. The core function is entirely absent in B.

<details><summary>Original output</summary>

```
I searched through the course repository, but I found **no emails or announcements about the midterm exam** in your course files. Here's what I found:

## Current Status:

- **Communication directory**: Empty (no emails or call records stored yet)
- **Exams directory**: Empty (no exam information recorded yet)
- **COURSE_INFO.md**: Course template exists but the midterm exam date and other key details are marked as [TODO]

## Next Steps:

Would you like me to help you:

1. **Capture the midterm information** — If you have the exam details from your syllabus, course website, or professor's email, I can help you organize it in COURSE_INFO.md
2. **Store any communications** — If you have emails about the midterm, I can help you save and organize them in the communication directory
3. **Look in other places** — Check your email or course platform (Canvas, Blackboard, etc.) directly for announcements

Would any of these options be helpful? If you have the professor's announcement or syllabus details, just share them and I'll organize them in your course repository.
```
</details>

<details><summary>Converted output</summary>

```
This skill must be run from a course project directory. Please navigate to your course project folder and try again.
```
</details>
