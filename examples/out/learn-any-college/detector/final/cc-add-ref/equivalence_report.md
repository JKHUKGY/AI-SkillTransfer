# Equivalence report: `cc-add-ref` -> `cc-add-ref`

**Verdict: FAIL**  (aggregate 0.150 vs threshold 0.75)

- Mode: behavioral (live models)
- Original run on: `claude-haiku-4-5-20251001` (Anthropic)
- Converted run on: `` (OpenAI)
- Judge: `claude-haiku-4-5-20251001`

## Per-scenario results

| Scenario | Score | Content sim | Function preserved | Emb sim |
|---|---|---|---|---|
| s1 ⚠️ | 0.110 | 0.05 | 0.15 | - |
| s2 ⚠️ | 0.260 | 0.35 | 0.20 | - |
| s3 ⚠️ | 0.080 | 0.05 | 0.10 | - |

## Details

### s1
**Prompt:** I found a great paper on graph algorithms at https://arxiv.org/abs/1234. Add it to my references.

**Judge rationale:** A validates the input URL, identifies the format issue, and guides the user on how to proceed with the reference addition. B reports a missing directory structure and redirects the user to reconfigure—it fails to attempt the core task. A preserves the reference-management workflow; B errors out with a generic configuration failure. Function is not preserved.

<details><summary>Original output</summary>

```
I notice the URL https://arxiv.org/abs/1234 isn't a valid arXiv paper ID (arXiv IDs are formatted like `2305.12345` or `cs/0512077`). 

To add your paper to references, I need:
1. **A valid arXiv URL** (or direct PDF link), like `https://arxiv.org/abs/2403.12345`
2. Or you can **paste the paper details** directly

Could you provide the correct paper details? Once you do, I'll:
- Download the PDF to `references/readings/`
- Create an INDEX.md to track all your references
- Organize them by category (slides, textbooks, readings, supplementary)
```
</details>

<details><summary>Converted output</summary>

```
The expected course directory structure is not set up. Please navigate to a valid course project directory that contains `references/directory-structure.md`.
```
</details>

### s2
**Prompt:** Add the textbook 'Introduction to Algorithms' by CLRS to the course references.

**Judge rationale:** Both identify the missing directory structure, but A tries to solve the user's problem by asking clarifying questions and offering help, while B acts as a prerequisite check that rejects the request and redirects. A is conversational and solution-oriented; B is dismissive. The core function—helping the user add a reference—is not preserved in B, which instead acts as a gatekeeper.

<details><summary>Original output</summary>

```
I see this is the AI-SkillTransfer project, which doesn't have a course references directory yet. To add the "Introduction to Algorithms" textbook by CLRS using `/cc-add-ref`, I need one of the following:

1. **URL** to the textbook (e.g., a direct PDF link, course website, or archive link)
2. **Pasted text** with course information or links
3. **Screenshot path** if you have an image with the resource

Could you provide:
- A URL where the textbook can be accessed or downloaded?
- Or should I create a new course references directory structure first for this project?
```
</details>

<details><summary>Converted output</summary>

```
The expected course directory structure is not set up. Please navigate to a valid course project directory that contains `references/directory-structure.md`.
```
</details>

### s3
**Prompt:** I want to add a Khan Academy video on sorting algorithms as a reference resource.

**Judge rationale:** A actively helps the user add a Khan Academy reference by asking for the URL or offering to search, with a clear implementation plan. B checks for directory structure prerequisites and fails fast with an error message. These perform fundamentally different functions: A guides the user through the task; B blocks execution and defers to external instructions. B doesn't help accomplish the stated goal—it just validates preconditions.

<details><summary>Original output</summary>

```
I can help you add a Khan Academy video on sorting algorithms. Do you have a specific Khan Academy URL for the video you'd like to add? For example, it could be a URL like:
- A specific sorting algorithm tutorial (e.g., quicksort, merge sort, bubble sort)
- A playlist of sorting algorithm videos
- A course module on algorithms

Once you provide the URL, I'll:
1. Fetch and organize the resource
2. Create the `references/` directory structure if needed
3. Update an INDEX.md to track the resource

Alternatively, if you'd like me to search for a popular Khan Academy sorting algorithms resource, just let me know and I can find and add it for you.
```
</details>

<details><summary>Converted output</summary>

```
The expected course directory structure is not set up. Please navigate to a valid course project directory that contains `references/directory-structure.md`.

I stopped before reading or modifying anything else, per the active `cc-add-ref` instructions.
```
</details>
