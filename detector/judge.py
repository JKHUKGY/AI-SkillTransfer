"""Equivalence judging: LLM-as-judge (+ optional embedding cross-check), and a
deterministic mock judge for offline plumbing tests.

claude_cli_judge uses the local `claude -p` binary — no API key needed.
"""

from __future__ import annotations

import json
import math
import os
import re
import subprocess

from .models import JudgeResult

_JUDGE_SYSTEM = (
    "You compare two AI outputs (A = original skill, B = converted skill) for the SAME task. "
    "Decide whether the converted skill preserves the original's behavior. Score two axes from "
    "0.0 to 1.0:\n"
    "- content_similarity: how similar the actual content/answer is.\n"
    "- function_preserved: whether B performs the same main function — same steps taken, same "
    "kind of result/artifact produced — even if wording differs. This is the more important axis.\n"
    "Differences in phrasing or platform-specific mechanics should NOT lower function_preserved if "
    "the core task is accomplished the same way. Return ONLY JSON: "
    '{"content_similarity": <float>, "function_preserved": <float>, "rationale": "<short>"}'
)


def _tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def mock_judge(scenario_id: str, output_a: str, output_b: str) -> JudgeResult:
    """Deterministic Jaccard-overlap scoring (offline)."""
    ta, tb = _tokens(output_a), _tokens(output_b)
    if not ta and not tb:
        sim = 1.0
    elif not ta or not tb:
        sim = 0.0
    else:
        sim = len(ta & tb) / len(ta | tb)
    return JudgeResult(
        scenario_id=scenario_id,
        content_similarity=round(sim, 4),
        function_preserved=round(min(1.0, sim + 0.1), 4),
        rationale=f"mock: token Jaccard={sim:.2f}",
    )


def llm_judge(
    scenario_id: str,
    task: str,
    output_a: str,
    output_b: str,
    *,
    model: str = "gpt-5.4",
) -> JudgeResult:
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY not set; use --mock for offline runs.")
    try:
        from openai import OpenAI
    except ImportError as e:  # pragma: no cover
        raise RuntimeError("openai SDK not installed (pip install openai).") from e

    payload = json.dumps(
        {"task": task, "A_original": output_a, "B_converted": output_b}, ensure_ascii=False
    )
    client = OpenAI()
    resp = client.chat.completions.create(
        model=model,
        temperature=0.0,
        messages=[
            {"role": "system", "content": _JUDGE_SYSTEM},
            {"role": "user", "content": payload},
        ],
    )
    content = (resp.choices[0].message.content or "").strip()
    data = _parse_json_object(content)
    return JudgeResult(
        scenario_id=scenario_id,
        content_similarity=_clamp(data.get("content_similarity", 0.0)),
        function_preserved=_clamp(data.get("function_preserved", 0.0)),
        rationale=str(data.get("rationale", "")),
    )


def claude_cli_judge(
    scenario_id: str,
    task: str,
    output_a: str,
    output_b: str,
    *,
    model: str = "claude-haiku-4-5-20251001",
) -> JudgeResult:
    """LLM-as-judge via the `claude -p` CLI (no API key needed)."""
    payload = json.dumps(
        {"task": task, "A_original": output_a, "B_converted": output_b}, ensure_ascii=False
    )
    try:
        result = subprocess.run(
            ["claude", "-p", payload, "--model", model, "--append-system-prompt", _JUDGE_SYSTEM],
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
            stdin=subprocess.DEVNULL,
        )
        content = result.stdout.strip()
        if not content:
            raise RuntimeError(f"claude CLI judge returned empty output: {result.stderr.strip()}")
        data = _parse_json_object(content)
        return JudgeResult(
            scenario_id=scenario_id,
            content_similarity=_clamp(data.get("content_similarity", 0.0)),
            function_preserved=_clamp(data.get("function_preserved", 0.0)),
            rationale=str(data.get("rationale", "")),
        )
    except RuntimeError:
        raise
    except subprocess.TimeoutExpired:
        raise RuntimeError("claude CLI judge timed out")
    except FileNotFoundError:
        raise RuntimeError("claude not found in PATH")
    except Exception as e:
        raise RuntimeError(f"claude CLI judge failed: {e}") from e


def embedding_similarity(text_a: str, text_b: str, *, model: str = "text-embedding-3-small") -> float:
    """Cosine similarity of two texts via OpenAI embeddings (optional cross-check)."""
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY not set.")
    from openai import OpenAI

    client = OpenAI()
    resp = client.embeddings.create(model=model, input=[text_a or " ", text_b or " "])
    a, b = resp.data[0].embedding, resp.data[1].embedding
    return _cosine(a, b)


def _cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return round(dot / (na * nb), 4)


def _clamp(v) -> float:
    try:
        f = float(v)
    except (TypeError, ValueError):
        return 0.0
    return max(0.0, min(1.0, f))


def _parse_json_object(content: str) -> dict:
    m = re.search(r"\{.*\}", content, re.DOTALL)
    if m:
        content = m.group(0)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {}
