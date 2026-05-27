"""Deterministic file output for the converted Codex skill."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

import yaml

from .models import ParsedSkill


def serialize_skill_md(frontmatter: dict[str, Any], body: str) -> str:
    """Render a SKILL.md from frontmatter + body."""
    fm = yaml.safe_dump(frontmatter, sort_keys=False, allow_unicode=True).strip()
    body = body.strip("\n")
    return f"---\n{fm}\n---\n\n{body}\n"


def dump_yaml(data: dict[str, Any]) -> str:
    return yaml.safe_dump(data, sort_keys=False, allow_unicode=True)


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def copy_bundles(parsed: ParsedSkill, dest_skill_dir: Path) -> list[str]:
    """Copy scripts/references/assets (and loose extra files) into the new skill dir.

    Returns a list of relative paths copied.
    """
    copied: list[str] = []
    for dirname, files in parsed.bundled.items():
        for f in files:
            rel = f.relative_to(parsed.skill_dir)
            dest = dest_skill_dir / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dest)
            copied.append(str(rel))
    for f in parsed.extra_files:
        try:
            rel = f.relative_to(parsed.skill_dir)
        except ValueError:
            continue
        # Skip a pre-existing agents/ dir; we regenerate openai.yaml.
        if str(rel).startswith("agents/"):
            continue
        dest = dest_skill_dir / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, dest)
        copied.append(str(rel))
    return copied


def build_tree(root: Path) -> str:
    """A compact `tree`-like rendering of the output for the report."""
    lines: list[str] = [root.name + "/"]
    paths = sorted(p for p in root.rglob("*"))
    base = len(root.parts)
    for p in paths:
        depth = len(p.parts) - base
        indent = "  " * depth
        suffix = "/" if p.is_dir() else ""
        lines.append(f"{indent}{p.name}{suffix}")
    return "\n".join(lines)
