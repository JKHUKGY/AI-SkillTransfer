"""Data models shared across the converter pipeline."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class ParsedSkill:
    """A parsed Claude skill directory."""

    name: str  # canonical name (from directory, normalized)
    raw_name: str | None  # name as written in frontmatter (may be None / differ)
    frontmatter: dict[str, Any]
    body: str
    skill_dir: Path
    skill_md_path: Path
    # bundled resource files, grouped by top-level dir name -> list of paths
    bundled: dict[str, list[Path]] = field(default_factory=dict)
    # other loose files in the skill dir (not SKILL.md, not in known dirs)
    extra_files: list[Path] = field(default_factory=list)


@dataclass
class SubagentConversion:
    """Result of converting one referenced subagent."""

    source: str  # description of where it came from
    codex_name: str
    toml: str
    warnings: list[str] = field(default_factory=list)


@dataclass
class ConversionReport:
    """Human/machine readable record of what the conversion did."""

    skill_name: str
    target_layout: str = ""
    offline: bool = False
    body_rewritten: bool = False
    mapped: list[dict[str, str]] = field(default_factory=list)
    stripped: list[dict[str, str]] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    subagents: list[dict[str, str]] = field(default_factory=list)
    detected_syntax: dict[str, list[str]] = field(default_factory=dict)

    def add_mapped(self, claude_field: str, codex_target: str, note: str = "") -> None:
        self.mapped.append({"from": claude_field, "to": codex_target, "note": note})

    def add_stripped(self, claude_field: str, note: str = "") -> None:
        self.stripped.append({"field": claude_field, "note": note})

    def warn(self, message: str) -> None:
        if message not in self.warnings:
            self.warnings.append(message)

    def to_dict(self) -> dict[str, Any]:
        return {
            "skill_name": self.skill_name,
            "target_layout": self.target_layout,
            "offline": self.offline,
            "body_rewritten": self.body_rewritten,
            "mapped": self.mapped,
            "stripped": self.stripped,
            "warnings": self.warnings,
            "subagents": self.subagents,
            "detected_syntax": self.detected_syntax,
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, ensure_ascii=False)

    def to_markdown(self) -> str:
        lines: list[str] = []
        lines.append(f"# Conversion report: `{self.skill_name}`")
        lines.append("")
        lines.append(f"- Mode: {'offline (no LLM body rewrite)' if self.offline else 'LLM-assisted'}")
        lines.append(f"- Body rewritten by LLM: {'yes' if self.body_rewritten else 'no'}")
        if self.target_layout:
            lines.append(f"- Output layout:\n\n```\n{self.target_layout}\n```")
        lines.append("")

        lines.append("## Mapped fields")
        if self.mapped:
            lines.append("")
            lines.append("| From (Claude) | To (Codex) | Note |")
            lines.append("|---|---|---|")
            for m in self.mapped:
                lines.append(f"| `{m['from']}` | {m['to']} | {m['note']} |")
        else:
            lines.append("\n_None._")
        lines.append("")

        lines.append("## Stripped / not directly portable")
        if self.stripped:
            lines.append("")
            for s in self.stripped:
                lines.append(f"- `{s['field']}` — {s['note']}")
        else:
            lines.append("\n_None._")
        lines.append("")

        lines.append("## Detected Claude-only prompt syntax")
        if any(self.detected_syntax.values()):
            lines.append("")
            for kind, hits in self.detected_syntax.items():
                if hits:
                    sample = ", ".join(f"`{h}`" for h in hits[:5])
                    more = f" (+{len(hits) - 5} more)" if len(hits) > 5 else ""
                    lines.append(f"- **{kind}**: {len(hits)} occurrence(s): {sample}{more}")
        else:
            lines.append("\n_None detected._")
        lines.append("")

        lines.append("## Sub-agents")
        if self.subagents:
            lines.append("")
            for sa in self.subagents:
                lines.append(f"- **{sa['codex_name']}** ({sa['source']}) — {sa.get('note', '')}")
        else:
            lines.append("\n_No sub-agent constructs found._")
        lines.append("")

        lines.append("## Warnings (review these manually)")
        if self.warnings:
            lines.append("")
            for w in self.warnings:
                lines.append(f"- {w}")
        else:
            lines.append("\n_None._")
        lines.append("")
        return "\n".join(lines)
