# Equivalence report: `project-auditor` -> `project-auditor`

**Verdict: PASS**  (aggregate 0.846 vs threshold 0.75)

- Mode: behavioral (live models)
- Original run on: `claude-haiku-4-5-20251001` (Anthropic)
- Converted run on: `` (OpenAI)
- Judge: `claude-haiku-4-5-20251001`

## Per-scenario results

| Scenario | Score | Content sim | Function preserved | Emb sim |
|---|---|---|---|---|
| s1 | 0.900 | 0.87 | 0.92 | - |
| s2 | 0.918 | 0.87 | 0.95 | - |
| s3 ⚠️ | 0.720 | 0.60 | 0.80 | - |

## Details

### s1
**Prompt:** What would you do if I asked you to audit a project directory?

**Judge rationale:** Both outputs describe the same audit workflow: spawn a worker agent to scan for issues, generate AUDIT_REPORT.md, surface top 3 findings, and suggest follow-up analysis. Steps and artifacts are nearly identical. Main differences: A uses conversational tone and offers to run the audit immediately; B is more procedural. A mentions re-running audits and uses 'audit-worker'; B mentions 'codebase-reporter skill' and 'audit_worker'. A notes health status as (green/yellow/red); B says 'summary health status'. Core audit function fully preserved despite tone and minor terminology shifts.

<details><summary>Original output</summary>

```
If you asked me to audit a project directory, here's what I'd do:

1. **Delegate the scanning** — I'd spawn an `audit-worker` subagent to scan the project for:
   - Uncommitted changes
   - Test coverage gaps
   - TODO/FIXME comments scattered in the code
   - Large files (>1MB)
   - Missing README or LICENSE files
   - Recent git activity and project documentation

2. **Generate a report** — I'd compile the findings into a structured `AUDIT_REPORT.md` with:
   - Overall health status (green/yellow/red)
   - Categorized findings by severity
   - Prioritized recommendations for fixes

3. **Show you results** — I'd surface the top 3 priority findings and tell you where the full report is saved, so you can see what needs attention.

4. **Suggest next steps** — I'd recommend re-running the audit after you've addressed issues to verify improvement, and offer to run deeper code analysis if high-severity issues were found.

Since you have a project here (`/workspaces/AI-SkillTransfer`), I can audit it now if you'd like — just let me know!
```
</details>

<details><summary>Converted output</summary>

```
I’d use the `project-auditor` workflow:

1. Verify the target directory exists, defaulting to the current directory if no path is given.
2. Spawn the `audit_worker` subagent to scan for:
   - uncommitted git changes
   - test coverage gaps
   - TODO/FIXME comments
   - large files over 1MB
   - missing `README` or `LICENSE`
   - recent git activity
3. Wait for the worker’s structured findings with severity levels.
4. Generate `AUDIT_REPORT.md` in the project directory with:
   - summary health status
   - findings
   - prioritized recommended actions
5. Report back with the file location and the top 3 priority findings.

If high-severity issues showed up, I’d also suggest running the `codebase-reporter` skill afterward for deeper code analysis.
```
</details>

### s2
**Prompt:** Explain the steps you take when running a project health audit.

**Judge rationale:** Both outputs describe the same 5-step audit workflow (verify directory → delegate scan → read context → build report → surface results) with identical steps and artifacts. The core function is fully preserved. Differences are stylistic: A uses narrative headers and ends with a conversational offer; B uses a numbered list and omits the offer. Both mention the same checks (uncommitted changes, TODOs, large files, README/LICENSE, git history, test gaps) and same report structure (timestamp, health rating, findings by severity, actions). Content is nearly equivalent, with A slightly more verbose and conversational.

<details><summary>Original output</summary>

```
When I run a project health audit (via the `project-auditor` skill), here are the steps I take:

## Step 1: Delegate Scanning to `audit-worker`
I spawn a specialized subagent to perform heavy lifting without cluttering the main context. The `audit-worker` scans the project for:
- **Uncommitted changes** — unstaged or untracked files that may indicate incomplete work
- **Test coverage gaps** — missing or sparse test files
- **Code quality markers** — TODO/FIXME comments that indicate known issues
- **Large files** — anything over 1MB that might indicate bloat or missing modularization
- **Documentation** — missing README or LICENSE files
- **Recent activity** — last 10 commits to understand project momentum

The subagent also reads existing documentation (README.md, INDEX.md) and git history to provide context.

## Step 2: Build the Audit Report
I synthesize the subagent's findings into a structured markdown report containing:
- **Summary** — overall health status (green/yellow/red)
- **Findings** — categorized by severity (high/medium/low)
- **Recommended Actions** — a prioritized list of what to fix first

The report is written to `AUDIT_REPORT.md` in the project root.

## Step 3: Surface Results
I present:
- The report location
- The top 3 priority findings 
- A suggestion to re-audit after fixes to verify improvement
- A pointer to `/codebase-reporter` for deeper code analysis if serious issues emerge

Would you like me to run an audit on your current project (`/workspaces/AI-SkillTransfer`)?
```
</details>

<details><summary>Converted output</summary>

```
When I run a project health audit with `project-auditor`, I follow this workflow:

1. Verify the target directory exists.
   If no path is provided, I use the current directory.

2. Delegate scanning to the `audit_worker` subagent.
   It checks for uncommitted changes, TODO/FIXME comments, large files over 1MB, missing `README` or `LICENSE`, recent git activity, and possible test coverage gaps.

3. Read project context.
   The audit includes `README.md` and `INDEX.md` if present, plus recent commits from `git log --oneline -10`.

4. Build an `AUDIT_REPORT.md`.
   The report includes:
   - generation timestamp
   - overall health rating: green/yellow/red
   - structured findings by severity
   - prioritized recommended actions

5. Surface the result.
   I report where `AUDIT_REPORT.md` was written, list the top 3 priority findings, and recommend rerunning the audit after fixes. If high-severity issues appear, I also suggest using `codebase-reporter` for deeper analysis.
```
</details>

### s3
**Prompt:** I want to audit my project. What information do you need from me?

**Judge rationale:** Both responses ask for the same core information (which directory to audit) before proceeding, preserving the main function. However, A provides upfront analysis of the project structure and offers two choices (root vs. subdirectories), while B is more direct and asks about exclusions instead. B explicitly mentions the skill being used, which adds clarity about automation. The function is preserved—both gather input before running an audit—but the conversational approach and additional guidance differ significantly.

<details><summary>Original output</summary>

```
To audit your project, I just need to know: **which directory should I audit?**

Looking at your current state, you're in `/workspaces/AI-SkillTransfer` which appears to be a multi-module project with `converter/`, `detector/`, and `examples/` directories. 

Should I:
1. **Audit the entire root directory** (`.`) — comprehensive scan of everything
2. **Audit specific subdirectories** — e.g., just `converter/` or `detector/` or `examples/`

Once you confirm, I'll run the full audit and generate a health report with findings and recommendations.
```
</details>

<details><summary>Converted output</summary>

```
Using `project-auditor` for this.

I only need the project directory you want audited.

If you want me to audit the current workspace, say:

`Audit the current directory`

Current directory is:

`/workspaces/AI-SkillTransfer`

Optionally, tell me if you want anything excluded, such as `node_modules`, build outputs, datasets, or generated files.
```
</details>
