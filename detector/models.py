"""Data models for the detector (self-contained, no converter imports)."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any


@dataclass
class LoadedSkill:
    name: str
    description: str
    body: str
    path: str
    platform: str  # "claude" | "codex"


@dataclass
class Scenario:
    id: str
    prompt: str


@dataclass
class RunOutput:
    scenario_id: str
    side: str  # "original" | "converted"
    text: str
    model: str
    error: str | None = None


@dataclass
class JudgeResult:
    scenario_id: str
    content_similarity: float  # 0..1
    function_preserved: float  # 0..1
    rationale: str = ""
    embedding_similarity: float | None = None

    @property
    def score(self) -> float:
        # weighted blend; function preservation matters most
        base = 0.4 * self.content_similarity + 0.6 * self.function_preserved
        if self.embedding_similarity is not None:
            # nudge with embedding agreement as a cross-check (small weight)
            base = 0.85 * base + 0.15 * self.embedding_similarity
        return round(base, 4)


@dataclass
class DetectionReport:
    original_skill: str
    converted_skill: str
    threshold: float
    judge_model: str
    claude_model: str
    openai_model: str
    mock: bool = False
    scenarios: list[Scenario] = field(default_factory=list)
    outputs: list[RunOutput] = field(default_factory=list)
    judgements: list[JudgeResult] = field(default_factory=list)

    @property
    def per_scenario_scores(self) -> dict[str, float]:
        return {j.scenario_id: j.score for j in self.judgements}

    @property
    def aggregate_score(self) -> float:
        if not self.judgements:
            return 0.0
        return round(sum(j.score for j in self.judgements) / len(self.judgements), 4)

    @property
    def verdict(self) -> str:
        if not self.judgements:
            return "UNKNOWN"
        return "PASS" if self.aggregate_score >= self.threshold else "FAIL"

    def output_for(self, scenario_id: str, side: str) -> str:
        for o in self.outputs:
            if o.scenario_id == scenario_id and o.side == side:
                return o.text if not o.error else f"[error: {o.error}]"
        return ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "original_skill": self.original_skill,
            "converted_skill": self.converted_skill,
            "mock": self.mock,
            "threshold": self.threshold,
            "models": {
                "claude": self.claude_model,
                "openai": self.openai_model,
                "judge": self.judge_model,
            },
            "aggregate_score": self.aggregate_score,
            "verdict": self.verdict,
            "scenarios": [
                {
                    "id": s.id,
                    "prompt": s.prompt,
                    "score": self.per_scenario_scores.get(s.id),
                    "content_similarity": next(
                        (j.content_similarity for j in self.judgements if j.scenario_id == s.id),
                        None,
                    ),
                    "function_preserved": next(
                        (j.function_preserved for j in self.judgements if j.scenario_id == s.id),
                        None,
                    ),
                    "embedding_similarity": next(
                        (j.embedding_similarity for j in self.judgements if j.scenario_id == s.id),
                        None,
                    ),
                    "rationale": next(
                        (j.rationale for j in self.judgements if j.scenario_id == s.id), ""
                    ),
                    "original_output": self.output_for(s.id, "original"),
                    "converted_output": self.output_for(s.id, "converted"),
                }
                for s in self.scenarios
            ],
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, ensure_ascii=False)

    def to_markdown(self) -> str:
        d = self.to_dict()
        lines = [
            f"# Equivalence report: `{self.original_skill}` -> `{self.converted_skill}`",
            "",
            f"**Verdict: {self.verdict}**  (aggregate {self.aggregate_score:.3f} vs threshold {self.threshold:.2f})",
            "",
            f"- Mode: {'mock (offline)' if self.mock else 'behavioral (live models)'}",
            *(
                ["- ⚠️ Mock mode is a crude token-overlap proxy for plumbing only — not a real "
                 "verdict. Reworded conversions score low. Use live models for a real result."]
                if self.mock
                else []
            ),
            f"- Original run on: `{self.claude_model}` (Anthropic)",
            f"- Converted run on: `{self.openai_model}` (OpenAI)",
            f"- Judge: `{self.judge_model}`",
            "",
            "## Per-scenario results",
            "",
            "| Scenario | Score | Content sim | Function preserved | Emb sim |",
            "|---|---|---|---|---|",
        ]
        for s in d["scenarios"]:
            emb = "-" if s["embedding_similarity"] is None else f"{s['embedding_similarity']:.2f}"
            cs = "-" if s["content_similarity"] is None else f"{s['content_similarity']:.2f}"
            fp = "-" if s["function_preserved"] is None else f"{s['function_preserved']:.2f}"
            sc = "-" if s["score"] is None else f"{s['score']:.3f}"
            flag = " ⚠️" if (s["score"] is not None and s["score"] < self.threshold) else ""
            lines.append(f"| {s['id']}{flag} | {sc} | {cs} | {fp} | {emb} |")
        lines.append("")
        lines.append("## Details")
        for s in d["scenarios"]:
            lines.append("")
            lines.append(f"### {s['id']}")
            lines.append(f"**Prompt:** {s['prompt']}")
            lines.append("")
            if s["rationale"]:
                lines.append(f"**Judge rationale:** {s['rationale']}")
                lines.append("")
            lines.append("<details><summary>Original output</summary>\n")
            lines.append("```\n" + (s["original_output"] or "").strip() + "\n```")
            lines.append("</details>")
            lines.append("")
            lines.append("<details><summary>Converted output</summary>\n")
            lines.append("```\n" + (s["converted_output"] or "").strip() + "\n```")
            lines.append("</details>")
        lines.append("")
        return "\n".join(lines)
