#!/usr/bin/env python3
"""Deterministic scaffolder for the skill-transfer skill.

Produces the Codex skill skeleton (file relocation, frontmatter mapping,
agents/openai.yaml, sub-agent TOML, and a report listing every Claude-only
construct that still needs an LLM rewrite). The agent running the skill then
rewrites the SKILL.md body using references/mapping-rules.md.

This wraps the repo's deterministic converter engine in --offline mode, so no
API key is needed for the scaffolding step.

Usage:
    python scripts/scaffold.py <claude_skill_dir> <output_dir> [--convert-agents]
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path


def _find_converter_root() -> Path:
    """Locate the directory that contains the `converter` package."""
    if os.environ.get("CONVERTER_ROOT"):
        return Path(os.environ["CONVERTER_ROOT"]).resolve()
    here = Path(__file__).resolve()
    for base in [here.parent, *here.parents]:
        if (base / "converter" / "core.py").is_file():
            return base
    raise SystemExit(
        "error: could not locate the 'converter' package. Set CONVERTER_ROOT to the "
        "repo root that contains converter/core.py."
    )


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Scaffold a Codex skill from a Claude skill (deterministic).")
    p.add_argument("input", type=Path, help="Path to the Claude skill dir (or SKILL.md).")
    p.add_argument("output", type=Path, help="Output dir for the Codex bundle.")
    p.add_argument("--convert-agents", action="store_true", help="Also convert nearby .claude/agents/*.md.")
    args = p.parse_args(argv)

    root = _find_converter_root()
    sys.path.insert(0, str(root))
    from converter import core  # noqa: E402

    parsed, report, skill_out = core.convert(
        args.input, args.output, offline=True, convert_agents=args.convert_agents
    )

    print(f"Scaffolded Codex skill '{parsed.name}' -> {skill_out}")
    print(f"Report: {args.output / 'CONVERSION_REPORT.md'}")
    print()
    detected = {k: v for k, v in report.detected_syntax.items() if v}
    if detected:
        print("Claude-only constructs still in the body — REWRITE these next "
              "(see references/mapping-rules.md):")
        print(json.dumps(detected, indent=2, ensure_ascii=False))
    else:
        print("No Claude-only prompt syntax detected; the scaffolded body is already portable.")
    if report.warnings:
        print("\nWarnings to review:")
        for w in report.warnings:
            print(f"  - {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
