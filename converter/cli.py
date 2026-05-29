"""CLI for the Claude -> Codex skill converter."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__, core, llm


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="converter",
        description="Convert a Claude Code skill into an OpenAI Codex skill.",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command", required=True)

    c = sub.add_parser("convert", help="Convert a skill directory.")
    c.add_argument("input", type=Path, help="Path to the Claude skill dir (or its SKILL.md).")
    c.add_argument("output", type=Path, help="Output dir; a Codex bundle is written here.")
    c.add_argument(
        "--offline",
        action="store_true",
        help="Skip the LLM body rewrite; do deterministic scaffolding only.",
    )
    c.add_argument("--model", default="gpt-5.4", help="Model for the body rewrite (OpenAI) or e.g. claude-sonnet-4-6 (claude-cli).")
    c.add_argument(
        "--provider",
        default="openai",
        choices=["openai", "claude-cli"],
        help="LLM provider: 'openai' (needs OPENAI_API_KEY) or 'claude-cli' (uses local `claude -p`, no key needed).",
    )
    c.add_argument(
        "--convert-agents",
        action="store_true",
        help="Also convert every nearby .claude/agents/*.md to .codex/agents/*.toml.",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "convert":
        if not args.input.exists():
            print(f"error: input not found: {args.input}", file=sys.stderr)
            return 2
        try:
            parsed, report, skill_out = core.convert(
                args.input,
                args.output,
                offline=args.offline,
                model=args.model,
                provider=args.provider,
                convert_agents=args.convert_agents,
            )
        except llm.LLMError as e:
            print(f"error: {e}", file=sys.stderr)
            return 3
        except (FileNotFoundError, ValueError) as e:
            print(f"error: {e}", file=sys.stderr)
            return 2

        print(f"Converted skill '{parsed.name}' -> {skill_out}")
        print(f"  mode: {'offline' if report.offline else 'LLM-assisted'}")
        print(f"  mapped: {len(report.mapped)}  stripped: {len(report.stripped)}  "
              f"warnings: {len(report.warnings)}  subagents: {len(report.subagents)}")
        print(f"  report: {args.output / 'CONVERSION_REPORT.md'}")
        if report.warnings:
            print("  ! review warnings in the report before using the skill.")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
