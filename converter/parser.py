"""Parse a Claude skill directory into a ParsedSkill (deterministic, offline)."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import yaml

from .models import ParsedSkill

KNOWN_BUNDLE_DIRS = ("scripts", "references", "assets")
_FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.DOTALL)


def split_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Split YAML frontmatter from the markdown body.

    Returns (frontmatter_dict, body). If there is no frontmatter block,
    returns ({}, original_text).
    """
    text = text.lstrip("﻿")  # strip BOM if present
    m = _FRONTMATTER_RE.match(text)
    if not m:
        return {}, text
    raw_fm, body = m.group(1), m.group(2)
    data = yaml.safe_load(raw_fm) if raw_fm.strip() else {}
    if data is None:
        data = {}
    if not isinstance(data, dict):
        raise ValueError("SKILL.md frontmatter must be a YAML mapping")
    return data, body


def normalize_name(raw: str) -> str:
    """Normalize a name to the agentskills.io standard.

    lowercase; only [a-z0-9-]; no leading/trailing or consecutive hyphens; <=64.
    """
    s = raw.strip().lower()
    s = re.sub(r"[^a-z0-9-]+", "-", s)
    s = re.sub(r"-{2,}", "-", s).strip("-")
    if len(s) > 64:
        s = s[:64].rstrip("-")
    return s or "skill"


def find_skill_md(path: Path) -> Path:
    """Resolve a path that may be a skill dir or a SKILL.md file."""
    if path.is_file():
        return path
    candidate = path / "SKILL.md"
    if candidate.is_file():
        return candidate
    raise FileNotFoundError(f"No SKILL.md found at {path}")


def parse_skill(path: Path) -> ParsedSkill:
    skill_md = find_skill_md(path)
    skill_dir = skill_md.parent
    text = skill_md.read_text(encoding="utf-8")
    frontmatter, body = split_frontmatter(text)

    raw_name = frontmatter.get("name")
    # The command/identity in both ecosystems derives from the directory name.
    canonical = normalize_name(str(raw_name) if raw_name else skill_dir.name)

    bundled: dict[str, list[Path]] = {}
    for d in KNOWN_BUNDLE_DIRS:
        sub = skill_dir / d
        if sub.is_dir():
            bundled[d] = sorted(p for p in sub.rglob("*") if p.is_file())

    extra_files: list[Path] = []
    for p in sorted(skill_dir.iterdir()):
        if p.name == "SKILL.md":
            continue
        if p.is_dir() and p.name in KNOWN_BUNDLE_DIRS:
            continue
        if p.is_dir() and p.name == "agents":
            # an existing agents/ dir (e.g. openai.yaml) - keep as extra
            extra_files.extend(sorted(x for x in p.rglob("*") if x.is_file()))
            continue
        if p.is_file():
            extra_files.append(p)
        elif p.is_dir():
            extra_files.extend(sorted(x for x in p.rglob("*") if x.is_file()))

    return ParsedSkill(
        name=canonical,
        raw_name=str(raw_name) if raw_name is not None else None,
        frontmatter=frontmatter,
        body=body,
        skill_dir=skill_dir,
        skill_md_path=skill_md,
        bundled=bundled,
        extra_files=extra_files,
    )
