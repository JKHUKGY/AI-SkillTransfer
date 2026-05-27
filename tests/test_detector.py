"""Offline tests for the detector (mock mode; no network/LLM).

Run directly:  python tests/test_detector.py
Or with pytest: pytest tests/test_detector.py
"""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from detector import core, judge, scenarios, skill_loader  # noqa: E402
from detector.models import DetectionReport, JudgeResult, Scenario  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = ROOT / "examples" / "pr-review" / ".claude" / "skills" / "review-pr"


def _make_faithful_conversion(tmp: str) -> Path:
    """Build a self-contained 'converted' skill fixture (no converter import).

    A faithful conversion keeps the same name/description/body, so the mock
    judge should score it highly. Kept independent of examples/out (a generated
    artifact) so tests pass on a fresh clone.
    """
    src = (ORIGINAL / "SKILL.md").read_text(encoding="utf-8")
    dest = Path(tmp) / "review-pr"
    dest.mkdir()
    (dest / "SKILL.md").write_text(src, encoding="utf-8")
    return dest


def test_skill_loader_independent_parse():
    sk = skill_loader.load_skill(ORIGINAL, platform="claude")
    assert sk.name == "review-pr"
    assert "review a pull request" in sk.description.lower()
    assert sk.body  # body captured
    # loader must not pull in YAML nested maps as top-level keys
    assert sk.platform == "claude"


def test_mock_judge_scoring():
    same = judge.mock_judge("s", "alpha beta gamma", "alpha beta gamma")
    assert same.content_similarity == 1.0
    none = judge.mock_judge("s", "alpha beta", "delta epsilon")
    assert none.content_similarity == 0.0
    partial = judge.mock_judge("s", "alpha beta gamma", "alpha beta delta")
    assert 0.0 < partial.content_similarity < 1.0


def test_cosine():
    assert judge._cosine([1, 0], [1, 0]) == 1.0
    assert judge._cosine([1, 0], [0, 1]) == 0.0


def test_judgeresult_score_blend():
    jr = JudgeResult("s", content_similarity=0.5, function_preserved=1.0)
    # 0.4*0.5 + 0.6*1.0 = 0.8
    assert abs(jr.score - 0.8) < 1e-6
    jr2 = JudgeResult("s", content_similarity=0.5, function_preserved=1.0, embedding_similarity=0.0)
    # 0.85*0.8 + 0.15*0.0 = 0.68
    assert abs(jr2.score - 0.68) < 1e-6


def test_scenarios_load_json_and_mock():
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "p.json"
        f.write_text(json.dumps(["do A", {"id": "x2", "prompt": "do B"}]))
        scen = scenarios.load_from_file(f)
        assert [s.prompt for s in scen] == ["do A", "do B"]
        assert scen[1].id == "x2"
    sk = skill_loader.load_skill(ORIGINAL, platform="claude")
    m = scenarios.mock_scenarios(sk, 4)
    assert len(m) == 4


def test_report_verdict_threshold():
    r = DetectionReport(
        original_skill="a", converted_skill="b", threshold=0.8,
        judge_model="mock", claude_model="mock", openai_model="mock", mock=True,
        scenarios=[Scenario("s1", "p")],
    )
    r.judgements.append(JudgeResult("s1", content_similarity=0.9, function_preserved=0.9))
    assert r.aggregate_score >= 0.8
    assert r.verdict == "PASS"
    r.threshold = 0.95
    assert r.verdict == "FAIL"


def test_end_to_end_mock_pass():
    with tempfile.TemporaryDirectory() as tmp:
        converted = _make_faithful_conversion(tmp)
        report = core.check(ORIGINAL, converted, n_auto=3, mock=True)
        assert report.mock is True
        assert len(report.judgements) == 3
        assert report.verdict == "PASS"  # converted body ~ original => high overlap
        assert "Equivalence report" in report.to_markdown()
        json.loads(report.to_json())  # valid JSON


def test_end_to_end_mock_fail_on_empty_converted():
    with tempfile.TemporaryDirectory() as tmp:
        bad = Path(tmp) / "empty-skill"
        bad.mkdir()
        (bad / "SKILL.md").write_text("---\nname: empty-skill\ndescription: nothing\n---\n\n")
        report = core.check(ORIGINAL, bad, n_auto=2, mock=True, threshold=0.75)
        # near-empty converted body shares few tokens with the rich original
        assert report.verdict == "FAIL"


def _run_all() -> int:
    funcs = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for fn in funcs:
        try:
            fn()
            print(f"PASS  {fn.__name__}")
        except Exception as e:  # noqa: BLE001
            failed += 1
            print(f"FAIL  {fn.__name__}: {type(e).__name__}: {e}")
    print(f"\n{len(funcs) - failed}/{len(funcs)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(_run_all())
