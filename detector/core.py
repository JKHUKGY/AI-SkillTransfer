"""Detector orchestration: load -> get scenarios -> dual-run -> judge -> report.

Independent of the converter (see package docstring).
"""

from __future__ import annotations

from pathlib import Path

from . import judge as judge_mod
from . import runners, scenarios, skill_loader
from .models import DetectionReport, RunOutput


def check(
    original_path: Path,
    converted_path: Path,
    *,
    prompts_file: Path | None = None,
    n_auto: int = 3,
    threshold: float = 0.75,
    claude_model: str = "claude-opus-4-7",
    openai_model: str = "gpt-5.4",
    judge_model: str = "gpt-5.4",
    use_embeddings: bool = False,
    mock: bool = False,
) -> DetectionReport:
    original = skill_loader.load_skill(original_path, platform="claude")
    converted = skill_loader.load_skill(converted_path, platform="codex")

    # --- scenarios ---
    if prompts_file:
        scen = scenarios.load_from_file(prompts_file)
    elif mock:
        scen = scenarios.mock_scenarios(original, n_auto)
    else:
        scen = scenarios.auto_generate(original, n_auto, model=openai_model)

    report = DetectionReport(
        original_skill=original.name,
        converted_skill=converted.name,
        threshold=threshold,
        judge_model="mock" if mock else judge_model,
        claude_model="mock" if mock else claude_model,
        openai_model="mock" if mock else openai_model,
        mock=mock,
        scenarios=scen,
    )

    # --- dual run + judge ---
    for s in scen:
        if mock:
            out_a = runners.mock_run(original, s.prompt, s.id, "original")
            out_b = runners.mock_run(converted, s.prompt, s.id, "converted")
        else:
            out_a = runners.run_original_anthropic(original, s.prompt, s.id, model=claude_model)
            out_b = runners.run_converted_openai(converted, s.prompt, s.id, model=openai_model)
        report.outputs.extend([out_a, out_b])

        if mock:
            jr = judge_mod.mock_judge(s.id, out_a.text, out_b.text)
        else:
            jr = judge_mod.llm_judge(s.id, s.prompt, out_a.text, out_b.text, model=judge_model)
            if use_embeddings and not out_a.error and not out_b.error:
                try:
                    jr.embedding_similarity = judge_mod.embedding_similarity(out_a.text, out_b.text)
                except Exception:  # pragma: no cover - optional cross-check
                    jr.embedding_similarity = None
        report.judgements.append(jr)

    return report


def write_reports(report: DetectionReport, report_dir: Path) -> tuple[Path, Path]:
    report_dir.mkdir(parents=True, exist_ok=True)
    md = report_dir / "equivalence_report.md"
    js = report_dir / "equivalence_report.json"
    md.write_text(report.to_markdown(), encoding="utf-8")
    js.write_text(report.to_json(), encoding="utf-8")
    return md, js
