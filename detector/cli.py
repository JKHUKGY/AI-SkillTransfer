"""CLI for the independent behavioral equivalence detector."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__, core


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="detector",
        description=(
            "Check whether a converted skill behaves equivalently to the original by "
            "running both on the same prompts and judging their outputs. Independent of "
            "any converter."
        ),
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command", required=True)

    c = sub.add_parser("check", help="Compare an original and a converted skill.")
    c.add_argument("original", type=Path, help="Path to the ORIGINAL (Claude) skill dir/SKILL.md.")
    c.add_argument("converted", type=Path, help="Path to the CONVERTED (Codex) skill dir/SKILL.md.")
    c.add_argument("--prompts", type=Path, help="YAML/JSON file of test prompts/scenarios.")
    c.add_argument("--n-auto", type=int, default=3, help="How many scenarios to auto-generate/mock.")
    c.add_argument("--threshold", type=float, default=0.75, help="PASS threshold for aggregate score.")
    c.add_argument("--claude-model", default="claude-opus-4-7", help="Anthropic model for the original.")
    c.add_argument("--openai-model", default="gpt-5.4", help="OpenAI model for the converted skill.")
    c.add_argument("--judge-model", default="gpt-5.4", help="Model used as judge.")
    c.add_argument("--embeddings", action="store_true", help="Add embedding-cosine cross-check.")
    c.add_argument("--mock", action="store_true", help="Fully offline: deterministic runners + judge.")
    c.add_argument(
        "--cli",
        action="store_true",
        help="Use local CLI binaries: `claude -p` for original, `codex exec` for converted. "
             "No API keys needed — requires claude (Claude Code) and codex (npm install -g @openai/codex) "
             "to be authenticated.",
    )
    c.add_argument("--claude-cli-model", default="claude-haiku-4-5-20251001", help="Model for claude CLI calls.")
    c.add_argument("--codex-cli-model", default="", help="Model for codex CLI calls (empty = Codex default, recommended for ChatGPT accounts).")
    c.add_argument("--report-dir", type=Path, help="Write JSON+Markdown reports to this directory.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command != "check":
        return 1

    for label, path in (("original", args.original), ("converted", args.converted)):
        if not path.exists():
            print(f"error: {label} skill not found: {path}", file=sys.stderr)
            return 2

    if args.cli:
        print(
            "CLI MODE: using `claude -p` (original) + `codex exec` (converted) — no API keys needed.\n"
            "Make sure `codex login --device-auth` has been run if codex needs authentication.\n"
        )

    try:
        report = core.check(
            args.original,
            args.converted,
            prompts_file=args.prompts,
            n_auto=args.n_auto,
            threshold=args.threshold,
            claude_model=args.claude_model,
            openai_model=args.openai_model,
            judge_model=args.judge_model,
            use_embeddings=args.embeddings,
            mock=args.mock,
            runner_mode="cli" if args.cli else None,
            claude_cli_model=args.claude_cli_model,
            codex_cli_model=args.codex_cli_model,
        )
    except (FileNotFoundError, ValueError, RuntimeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    if report.mock:
        print(
            "MOCK MODE: crude token-overlap proxy for offline plumbing only — NOT a real "
            "equivalence verdict. A legitimate reworded conversion will score low here. "
            "Run with live models (ANTHROPIC_API_KEY + OPENAI_API_KEY) for a real PASS/FAIL.\n"
        )
    print(f"Verdict: {report.verdict}  (aggregate {report.aggregate_score:.3f} / threshold {report.threshold:.2f})")
    for s in report.scenarios:
        score = report.per_scenario_scores.get(s.id)
        flag = "  <-- below threshold" if (score is not None and score < report.threshold) else ""
        print(f"  {s.id}: {score:.3f}{flag}" if score is not None else f"  {s.id}: n/a")

    if args.report_dir:
        md, js = core.write_reports(report, args.report_dir)
        print(f"Reports: {md} , {js}")

    return 0 if report.verdict == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
