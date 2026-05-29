# Equivalence report: `code-tutor` -> `code-tutor`

**Verdict: FAIL**  (aggregate 0.390 vs threshold 0.75)

- Mode: behavioral (live models)
- Original run on: `claude-haiku-4-5-20251001` (Anthropic)
- Converted run on: `` (OpenAI)
- Judge: `claude-haiku-4-5-20251001`

## Per-scenario results

| Scenario | Score | Content sim | Function preserved | Emb sim |
|---|---|---|---|---|
| auto1 | 0.780 | 0.72 | 0.82 | - |
| auto2 ⚠️ | 0.000 | 0.00 | 0.00 | - |

## Details

### auto1
**Prompt:** teach me how the detector module determines skill equivalence

**Judge rationale:** B teaches the same core concepts and achieves the main educational goal, but replaces detailed code walkthroughs and a complete worked example with file/test references. Function preserved because both accomplish the core task of explaining equivalence detection, but content similarity is lower due to less guidance and fewer worked details.

<details><summary>Original output</summary>

```
## Skill Equivalence Detection: A Lesson

**Definition:** The detector module determines if a converted skill preserves the original skill's behavior by running both on identical test prompts, comparing their outputs on two independent scales (content similarity and function preservation), and blending those scores with a weighted formula.

### How It Works

The detector follows this pipeline:

1. **Generate test scenarios** — creates prompts (e.g., "teach me X", "explain Y") from the skill's metadata
2. **Run both skills** — executes the original Claude skill and the converted Codex skill on each prompt
3. **Judge the outputs** — compares outputs using an LLM (or mock) judge that scores:
   - **content_similarity**: How similar the answers are (0–1)
   - **function_preserved**: Whether the same task is accomplished the same way, regardless of phrasing (0–1)
4. **Blend the scores** — weights function preservation more heavily (60%) than content (40%)
5. **Aggregate across scenarios** — averages scores across all test scenarios
6. **Render a verdict** — **PASS** if aggregate score ≥ 0.75, else **FAIL**

### Real Examples from This Repo

**1. The Main Orchestrator** (`detector/core.py:15-93`)
```python
def check(original: dict, converted: dict, n_auto: int = 5, mock: bool = False) -> DetectionReport:
    original_skill = Skill.load(original)
    converted_skill = Skill.load(converted)
    scenarios = Scenario.generate_from_skill(original_skill, n=n_auto)
    
    judgements = []
    for scenario in scenarios:
        # Run both skills on the same prompt
        out_a = original_skill.invoke(scenario.prompt)
        out_b = converted_skill.invoke(scenario.prompt)
        
        # Judge them
        j = judge.judge(scenario.id, out_a, out_b, ..., mock=mock)
        judgements.append(j)
    
    return DetectionReport(judgements=judgements, threshold=0.75)
```
This is the heartbeat: load skills, generate prompts, invoke both in parallel, judge, aggregate.

**2. The Scoring Formula** (`detector/models.py:42-49`)
```python
@property
def score(self) -> float:
    # 60% function, 40% content
    base = 0.4 * self.content_similarity + 0.6 * self.function_preserved
    if self.embedding_similarity is not None:
        # Optional: nudge with semantic embedding similarity (15% weight)
        base = 0.85 * base + 0.15 * self.embedding_similarity
    return round(base, 4)
```
Function preservation is the primary axis—phrasing differences don't hurt equivalence if the work gets done.

**3. The Mock Judge (Token Overlap)** (`detector/judge.py:30-48`)
```python
def mock_judge(scenario_id: str, output_a: str, output_b: str) -> JudgeResult:
    ta, tb = _tokens(output_a), _tokens(output_b)
    sim = len(ta & tb) / len(ta | tb)  # Jaccard similarity
    return JudgeResult(
        scenario_id=scenario_id,
        content_similarity=round(sim, 4),
        function_preserved=round(min(1.0, sim + 0.1), 4),  # +0.1 bonus
        rationale=f"mock: token Jaccard={sim:.2f}",
    )
```
Fast offline check: tokenize both outputs, count overlapping tokens (Jaccard), and bump function_preserved slightly (assumes overlap → same function).

### Common Pitfall

**Treating content_similarity and function_preserved as the same.**

If Skill A outputs "Here's how to use X" and Skill B outputs "First do Y, then Z, done," their token overlap is low → `content_similarity ≈ 0.3`. But if both accomplish the same goal, `function_preserved ≈ 1.0`. The final score blends these: `0.4 * 0.3 + 0.6 * 1.0 = 0.72`. Many people think "low overlap = failure," but the detector's weighting says otherwise. The LLM judge handles this; the mock judge assumes overlap correlates with function, which can fail on rewrites.

### Guided Exercise

Let's trace a concrete equivalence check. Suppose the original skill's test prompt is:
```
"Teach me generators in Python"
```

Original outputs: "Generators use `yield` to produce values lazily. Here's an example..."
Converted outputs: "A generator is a function that yields values one at a time instead of returning all at once."

**Step 1:** Tokenize both (lowercase, alphanumeric only):
- Original tokens: {generators, use, yield, produce, values, lazily, ...}
- Converted tokens: {generator, function, yields, values, one, at, time, instead, returning, all, once, ...}
- Common: {generator, yield, values, ...}
- Jaccard: `|intersection| / |union|` ≈ 0.35

**Step 2:** Apply mock judge:
- `content_similarity = 0.35` (token Jaccard)
- `function_preserved = min(1.0, 0.35 + 0.1) = 0.45`

**Step 3:** Blend the scores:
- `score = 0.4 * 0.35 + 0.6 * 0.45 = 0.41`

**Step 4:** If you had 5 scenarios, average them. If the mean ≥ 0.75, verdict is PASS.

What would you need to change to raise the score?

### Check Your Understanding

1. **Why is function_preserved weighted 60% instead of 50%?**
   <details>
   <summary>Click to reveal</summary>
   The detector prioritizes whether the task is accomplished the same way, even if the explanation differs. Content similarity (phrasing) is secondary. A rewritten but functionally identical skill should pass.
   </details>

2. **If the LLM judge assigns `content_similarity=0.8` and `function_preserved=0.9`, what is the final score (without embedding similarity)?**
   <details>
   <summary>Click to reveal</summary>
   `0.4 * 0.8 + 0.6 * 0.9 = 0.32 + 0.54 = 0.86`
   </details>
```
</details>

<details><summary>Converted output</summary>

```
**Definition**

In this repo, “skill equivalence” means: when the original Claude skill and converted Codex/OpenAI skill are given the same tasks, their outputs preserve the same behavior closely enough to pass a score threshold.

**How It Works**

The detector does not mainly compare the skill files text-to-text. It runs both skills on the same scenarios, judges the resulting outputs, blends the scores, averages across scenarios, then returns `PASS` or `FAIL`.

**Example 1: Same Prompt, Two Skill Runs**

[detector/core.py](/workspaces/AI-SkillTransfer/detector/core.py:67)

```python
for s in scen:
    if mock:
        out_a = runners.mock_run(original, s.prompt, s.id, "original")
        out_b = runners.mock_run(converted, s.prompt, s.id, "converted")
    elif use_cli:
        out_a = runners.run_original_claude_cli(original, s.prompt, s.id, model=claude_cli_model)
        out_b = runners.run_converted_codex_cli(converted, s.prompt, s.id, model=codex_cli_model)
    else:
        out_a = runners.run_original_anthropic(original, s.prompt, s.id, model=claude_model)
        out_b = runners.run_converted_openai(converted, s.prompt, s.id, model=openai_model)
```

For each scenario, the detector asks both skills to do the same task. That gives it two outputs: `out_a` from the original skill and `out_b` from the converted skill.

**Example 2: The Judge Scores Behavior, Not Just Wording**

[detector/judge.py](/workspaces/AI-SkillTransfer/detector/judge.py:17)

```python
"- content_similarity: how similar the actual content/answer is.\n"
"- function_preserved: whether B performs the same main function — same steps taken, same "
"kind of result/artifact produced — even if wording differs. This is the more important axis.\n"
```

The detector asks the judge for two numbers:

`content_similarity`: are the answers textually/content-wise similar?

`function_preserved`: did the converted skill do the same kind of job, with the same useful result?

The second one matters more. A conversion can use different wording and still be equivalent if it preserves the workflow and output type.

**Example 3: Weighted Score and Final Verdict**

[detector/models.py](/workspaces/AI-SkillTransfer/detector/models.py:42)

```python
base = 0.4 * self.content_similarity + 0.6 * self.function_preserved
if self.embedding_similarity is not None:
    base = 0.85 * base + 0.15 * self.embedding_similarity
return round(base, 4)
```

Each scenario gets a score. The formula weights behavior preservation at `60%` and content similarity at `40%`.

Then the detector averages all scenario scores:

[detector/models.py](/workspaces/AI-SkillTransfer/detector/models.py:69)

```python
return round(sum(j.score for j in self.judgements) / len(self.judgements), 4)
```

Finally, it compares that average to the threshold:

```python
return "PASS" if self.aggregate_score >= self.threshold else "FAIL"
```

The default threshold in `core.check()` is `0.75`, so an aggregate score of `0.75` or higher passes.

**Common Pitfall**

Do not read `PASS` as “the converted skill text is identical.” The detector is behavioral: it cares whether both skills produce equivalent results on test scenarios. A rewritten skill can pass; a textually similar but behaviorally broken skill can fail.

**Guided Exercise**

Open [tests/test_detector.py](/workspaces/AI-SkillTransfer/tests/test_detector.py:60) and inspect `test_judgeresult_score_blend`.

Try calculating this by hand:

```python
content_similarity = 0.5
function_preserved = 1.0
score = 0.4 * 0.5 + 0.6 * 1.0
```

You should get `0.8`, which passes a `0.75` threshold.

**Check Your Understanding**

1. Why does the detector run both skills on the same scenario instead of only comparing `SKILL.md` files?

2. If `content_similarity` is low but `function_preserved` is high, why might the detector still consider the skills equivalent?
```
</details>

### auto2
**Prompt:** I don't get how the LLM judge works—can you walk me through it with examples from this codebase?

<details><summary>Original output</summary>

```
You've hit your session limit · resets 10am (UTC)
```
</details>

<details><summary>Converted output</summary>

```
**LLM Judge**

An LLM judge is a model call that compares two outputs and returns structured scores instead of producing the final user-facing answer.

**How It Works**

In this repo, the judge answers: “Did the converted skill behave like the original skill on the same task?”

The flow is:

1. Run the original skill on a scenario.
2. Run the converted skill on the same scenario.
3. Send both outputs to a separate LLM judge.
4. Ask the judge for JSON scores.
5. Combine those scores into a final pass/fail result.

**Example 1: The Judge Prompt**

In [detector/judge.py](/workspaces/AI-SkillTransfer/detector/judge.py:17), the judge is told exactly what to compare:

```python
_JUDGE_SYSTEM = (
    "You compare two AI outputs (A = original skill, B = converted skill) for the SAME task. "
    ...
    "Return ONLY JSON: "
    '{"content_similarity": <float>, "function_preserved": <float>, "rationale": "<short>"}'
)
```

So the judge does not just say “good” or “bad.” It must return:

```json
{
  "content_similarity": 0.9,
  "function_preserved": 0.8,
  "rationale": "Short explanation"
}
```

The key idea: the judge is grading whether output B preserved the behavior of output A.

**Example 2: The Judge Call**

Also in [detector/judge.py](/workspaces/AI-SkillTransfer/detector/judge.py:17), the code packages the task and both outputs into JSON:

```python
payload = json.dumps(
    {"task": task, "A_original": output_a, "B_converted": output_b},
    ensure_ascii=False
)
```

Then it sends that to the judging model:

```python
resp = client.chat.completions.create(
    model=model,
    temperature=0.0,
    messages=[
        {"role": "system", "content": _JUDGE_SYSTEM},
        {"role": "user", "content": payload},
    ],
)
```

`temperature=0.0` matters: the judge should be as consistent as possible, not creative.

After the model replies, the repo parses the JSON and clamps the scores so they stay in a valid range.

**Example 3: Where Judging Happens**

The orchestration is in [detector/core.py](/workspaces/AI-SkillTransfer/detector/core.py:67):

```python
out_a = runners.run_original_anthropic(original, s.prompt, s.id, model=claude_model)
out_b = runners.run_converted_openai(converted, s.prompt, s.id, model=openai_model)

jr = judge_mod.llm_judge(
    s.id,
    s.prompt,
    out_a.text,
    out_b.text,
    model=judge_model
)
```

This is the full comparison loop: same scenario, two outputs, one judge result.

**How The Score Becomes PASS/FAIL**

In [detector/models.py](/workspaces/AI-SkillTransfer/detector/models.py:42):

```python
base = 0.4 * self.content_similarity + 0.6 * self.function_preserved
```

Function preservation matters more than wording similarity. That is sensible here: a converted skill can phrase things differently, but it should still do the same job.

Then the report averages all scenario scores:

```python
return round(sum(j.score for j in self.judgements) / len(self.judgements), 4)
```

And the verdict is:

```python
return "PASS" if self.aggregate_score >= self.threshold else "FAIL"
```

**Common Pitfall**

Do not treat the LLM judge as absolute truth. It is another model making a judgment. The repo reduces risk by using structured JSON, `temperature=0.0`, multiple scenarios, and weighted scoring, but the judge can still miss subtle behavior changes.

**Guided Exercise**

Pick one scenario output pair and manually predict:

```text
content_similarity: ?
function_preserved: ?
rationale: ?
```

Then compare your intuition with the judge result. The useful question is not “is the wording identical?” but “would a user relying on the skill get equivalent behavior?”

**Check Yourself**

1. Why does this repo weight `function_preserved` at `0.6` but `content_similarity` at `0.4`?

2. What could go wrong if the judge returned free-form prose instead of strict JSON?
```
</details>
