"""Minimal, self-contained skill loader for the detector.

Deliberately NOT shared with the converter — the detector must stay independent.
Parses just enough (name, description, body) to run a skill behaviorally.
"""

from __future__ import annotations

import re
from pathlib import Path

from .models import LoadedSkill

_FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.DOTALL)


def _parse_frontmatter(text: str) -> tuple[dict, str]:
    text = text.lstrip("﻿")
    m = _FM_RE.match(text)
    if not m:
        return {}, text
    raw, body = m.group(1), m.group(2)
    fm: dict[str, str] = {}
    # tiny YAML-subset parser: top-level "key: value" pairs only (enough for
    # name/description). Avoids depending on a YAML lib for independence.
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if re.match(r"^\s", line):  # nested mapping line -> ignore
            continue
        if ":" in line:
            key, _, val = line.partition(":")
            fm[key.strip()] = val.strip().strip("'\"")
    return fm, body


def _find_skill_md(path: Path) -> Path:
    if path.is_file():
        return path
    candidate = path / "SKILL.md"
    if candidate.is_file():
        return candidate
    raise FileNotFoundError(f"No SKILL.md found at {path}")


def load_skill(path: Path, platform: str) -> LoadedSkill:
    skill_md = _find_skill_md(path)
    text = skill_md.read_text(encoding="utf-8")
    fm, body = _parse_frontmatter(text)
    name = fm.get("name") or skill_md.parent.name
    description = fm.get("description", "")
    return LoadedSkill(
        name=name,
        description=description,
        body=body.strip(),
        path=str(skill_md),
        platform=platform,
    )
