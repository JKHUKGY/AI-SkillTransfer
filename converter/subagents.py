"""Sub-agent handling: the biggest concept mismatch (concepts-comparison.md §7).

Claude subagents are Markdown+frontmatter in .claude/agents/<name>.md.
Codex subagents are TOML in .codex/agents/<name>.toml with different fields.
Claude skills can also run in a forked subagent via `context: fork` + `agent`,
which has no 1:1 Codex equivalent.
"""

from __future__ import annotations

from pathlib import Path

import yaml

from .mapping import EFFORT_MAP, MODEL_MAP
from .models import ConversionReport, ParsedSkill, SubagentConversion
from .parser import normalize_name, split_frontmatter

BUILTIN_AGENT_MAP = {
    "explore": "explorer",
    "plan": "explorer",
    "general-purpose": "default",
}


def _toml_escape_multiline(text: str) -> str:
    # TOML basic multiline strings: escape backslashes and triple-quotes.
    return text.replace("\\", "\\\\").replace('"""', '\\"\\"\\"')


def _emit_toml(fields: dict[str, object], multiline_keys: set[str]) -> str:
    lines: list[str] = []
    for key, val in fields.items():
        if val is None:
            continue
        if key in multiline_keys and isinstance(val, str):
            lines.append(f'{key} = """\n{_toml_escape_multiline(val).strip()}\n"""')
        elif isinstance(val, bool):
            lines.append(f"{key} = {str(val).lower()}")
        elif isinstance(val, (int, float)):
            lines.append(f"{key} = {val}")
        elif isinstance(val, list):
            inner = ", ".join('"' + str(v).replace('"', '\\"') + '"' for v in val)
            lines.append(f"{key} = [{inner}]")
        else:
            s = str(val).replace("\\", "\\\\").replace('"', '\\"')
            lines.append(f'{key} = "{s}"')
    return "\n".join(lines) + "\n"


def convert_agent_md(agent_md: Path, model_map: dict | None = None) -> SubagentConversion:
    """Convert a Claude .claude/agents/<name>.md file into a Codex agent TOML."""
    model_map = model_map or MODEL_MAP
    text = agent_md.read_text(encoding="utf-8")
    fm, body = split_frontmatter(text)

    raw_name = str(fm.get("name") or agent_md.stem)
    codex_name = normalize_name(raw_name).replace("-", "_")  # TOML names: underscore style
    warnings: list[str] = []

    fields: dict[str, object] = {
        "name": codex_name,
        "description": str(fm.get("description", "")).strip()
        or "TODO: when Codex should use this agent",
        "developer_instructions": body.strip()
        or "TODO: core behavior guidance for this agent",
    }

    claude_model = fm.get("model")
    if claude_model:
        mapped = model_map.get(str(claude_model).lower(), str(claude_model))
        if mapped:
            fields["model"] = mapped
        warnings.append(
            f"agent `{raw_name}` model `{claude_model}` mapped to `{mapped}` "
            "(adjust to your available Codex models)."
        )

    effort = fm.get("effort")
    if effort:
        fields["model_reasoning_effort"] = EFFORT_MAP.get(str(effort).lower(), "medium")

    # tools / permissionMode -> sandbox_mode (not 1:1).
    perm = str(fm.get("permissionMode", "")).lower()
    if "read" in perm or fm.get("tools") in (None, "", []):
        fields["sandbox_mode"] = "read-only"
    if fm.get("tools") or fm.get("disallowedTools") or perm:
        warnings.append(
            f"agent `{raw_name}` tool/permission settings (tools/disallowedTools/"
            f"permissionMode={perm or 'n/a'}) don't map 1:1; review sandbox_mode and "
            "Codex config.toml approval/sandbox policy."
        )

    toml = _emit_toml(fields, multiline_keys={"developer_instructions"})
    return SubagentConversion(
        source=f".claude/agents/{agent_md.name}",
        codex_name=codex_name,
        toml=toml,
        warnings=warnings,
    )


def handle_skill_fork(parsed: ParsedSkill, report: ConversionReport) -> str:
    """Handle a skill that uses `context: fork`.

    Returns a markdown note to prepend to the converted SKILL.md body
    (empty string if the skill does not fork).
    """
    fm = parsed.frontmatter
    if fm.get("context") != "fork":
        return ""

    agent = str(fm.get("agent", "general-purpose"))
    report.add_stripped("context: fork", "Codex skills do not auto-fork a subagent.")
    report.add_stripped("agent", f"referenced agent `{agent}`")

    builtin = BUILTIN_AGENT_MAP.get(agent.lower())
    if builtin:
        report.warn(
            f"This skill ran in an isolated `{agent}` subagent in Claude. Codex does not "
            f"auto-fork; to get isolation/parallelism, explicitly ask Codex to spawn a "
            f"`{builtin}` subagent to run this skill."
        )
        report.subagents.append(
            {
                "codex_name": builtin,
                "source": f"skill context:fork + builtin agent `{agent}`",
                "note": f"mapped to Codex builtin `{builtin}`; invoke by asking Codex to spawn it",
            }
        )
        note = (
            "> **Conversion note (sub-agent):** In Claude this workflow ran in an isolated "
            f"`{agent}` subagent (`context: fork`). Codex does not auto-fork. If you need "
            f"isolation or parallelism, explicitly ask Codex to *spawn a `{builtin}` subagent* "
            "to run this skill.\n\n"
        )
        return note

    # custom agent reference -> will be converted from .claude/agents/<agent>.md if found
    report.warn(
        f"This skill forks into custom agent `{agent}`. If `.claude/agents/{agent}.md` exists "
        "it is converted to `.codex/agents/`; otherwise define that Codex subagent manually."
    )
    note = (
        "> **Conversion note (sub-agent):** In Claude this workflow ran in a forked custom "
        f"subagent `{agent}`. A matching Codex subagent is generated at `.codex/agents/` when "
        "the source agent file is available; ask Codex to spawn it to run this skill.\n\n"
    )
    return note


def find_referenced_agent_file(parsed: ParsedSkill) -> Path | None:
    """Locate a custom .claude/agents/<agent>.md referenced by context:fork."""
    fm = parsed.frontmatter
    if fm.get("context") != "fork":
        return None
    agent = str(fm.get("agent", "")).strip()
    if not agent or agent.lower() in BUILTIN_AGENT_MAP:
        return None
    # search upward from the skill dir for a .claude/agents/<agent>.md
    for base in [parsed.skill_dir, *parsed.skill_dir.parents]:
        candidate = base / ".claude" / "agents" / f"{agent}.md"
        if candidate.is_file():
            return candidate
    return None


def discover_all_agent_files(parsed: ParsedSkill) -> list[Path]:
    """Find all .claude/agents/*.md near the skill (for --convert-agents)."""
    seen: dict[str, Path] = {}
    for base in [parsed.skill_dir, *parsed.skill_dir.parents]:
        agents_dir = base / ".claude" / "agents"
        if agents_dir.is_dir():
            for p in sorted(agents_dir.glob("*.md")):
                seen.setdefault(p.name, p)
    return list(seen.values())
