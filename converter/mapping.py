"""Frontmatter mapping + Claude-only syntax detection (deterministic, offline).

This module encodes the conversion rules documented in
research/concepts-comparison.md (sections 4, 5, 6).
"""

from __future__ import annotations

import re
from typing import Any

from .models import ConversionReport, ParsedSkill

# Fields defined by the agentskills.io open standard (portable as-is).
STANDARD_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}

# Claude Code private extensions (not understood by Codex). Each must be
# mapped, moved to metadata, or stripped with a warning.
CLAUDE_PRIVATE_FIELDS = {
    "when_to_use",
    "argument-hint",
    "arguments",
    "disable-model-invocation",
    "user-invocable",
    "model",
    "effort",
    "context",
    "agent",
    "hooks",
    "paths",
    "shell",
}

# Claude model name -> Codex model.
# All tiers map to "gpt-5.5" (the only confirmed-working model for ChatGPT accounts
# as of 2026-05). API-key users with o-series access can override via --model.
# "inherit"/None -> omit model line entirely, letting Codex use its runtime default.
MODEL_MAP = {
    "opus": "gpt-5.5",
    "sonnet": "gpt-5.5",
    "haiku": "gpt-5.5",
    "inherit": None,  # omit -> inherit
}

EFFORT_MAP = {
    "low": "low",
    "medium": "medium",
    "high": "high",
    "xhigh": "high",
    "max": "high",
}


def detect_private_syntax(body: str) -> dict[str, list[str]]:
    """Find Claude-only prompt syntax in the SKILL.md body."""
    found: dict[str, list[str]] = {
        "dynamic_injection_inline": [],
        "dynamic_injection_block": [],
        "arguments_all": [],
        "arguments_indexed": [],
        "arguments_named_or_env": [],
        "ultrathink": [],
    }

    # inline !`cmd` : ! at line start or after whitespace, then backtick cmd
    for m in re.finditer(r"(?:(?<=\s)|^)!`([^`]+)`", body, re.MULTILINE):
        found["dynamic_injection_inline"].append("!`" + m.group(1).strip()[:40] + "`")

    # fenced ```! ... ``` block opener
    for m in re.finditer(r"^```!", body, re.MULTILINE):
        found["dynamic_injection_block"].append("```! block")

    # $ARGUMENTS and $ARGUMENTS[N]
    for m in re.finditer(r"\$ARGUMENTS(\[\d+\])?", body):
        token = "$ARGUMENTS" + (m.group(1) or "")
        if m.group(1):
            found["arguments_indexed"].append(token)
        else:
            found["arguments_all"].append(token)

    # $N positional shorthand ($0, $1, ...)
    for m in re.finditer(r"(?<![\w$])\$(\d+)\b", body):
        found["arguments_indexed"].append("$" + m.group(1))

    # ${CLAUDE_*} env vars
    for m in re.finditer(r"\$\{CLAUDE_[A-Z_]+\}", body):
        found["arguments_named_or_env"].append(m.group(0))

    # ultrathink keyword
    if re.search(r"\bultrathink\b", body):
        found["ultrathink"].append("ultrathink")

    return found


def merge_description(frontmatter: dict[str, Any]) -> str:
    """Combine description + when_to_use into a single Codex description."""
    desc = str(frontmatter.get("description", "")).strip()
    wtu = frontmatter.get("when_to_use")
    if wtu:
        wtu = str(wtu).strip()
        if wtu and wtu not in desc:
            desc = f"{desc} {wtu}".strip() if desc else wtu
    if not desc:
        desc = "TODO: add a description of what this skill does and when to use it."
    return desc[:1024]


def build_codex_frontmatter(
    parsed: ParsedSkill, report: ConversionReport
) -> dict[str, Any]:
    """Produce the SKILL.md frontmatter for the Codex skill."""
    fm = parsed.frontmatter
    codex_fm: dict[str, Any] = {"name": parsed.name, "description": merge_description(fm)}

    report.add_mapped("name", "SKILL.md name", f"normalized to `{parsed.name}`")
    if parsed.raw_name and parsed.name != parsed.raw_name:
        report.warn(
            f"frontmatter name `{parsed.raw_name}` normalized to `{parsed.name}` "
            "to satisfy the open standard (must match directory name)."
        )
    report.add_mapped("description", "SKILL.md description", "kept")
    if fm.get("when_to_use"):
        report.add_mapped("when_to_use", "SKILL.md description", "merged into description")

    # Portable standard optional fields pass through unchanged.
    for f in ("license", "compatibility", "metadata"):
        if f in fm:
            codex_fm[f] = fm[f]
            report.add_mapped(f, f"SKILL.md {f}", "passthrough (standard field)")

    # collect leftover metadata for non-portable but worth-keeping fields
    metadata: dict[str, str] = dict(codex_fm.get("metadata") or {})

    if "argument-hint" in fm:
        metadata["claude_argument_hint"] = str(fm["argument-hint"])
        report.add_mapped("argument-hint", "SKILL.md metadata.claude_argument_hint", "no Codex equivalent")
    if "arguments" in fm:
        metadata["claude_arguments"] = str(fm["arguments"])
        report.warn(
            "`arguments` (named positional args) has no Codex equivalent; the body "
            "rewrite turns argument placeholders into explicit natural-language inputs."
        )
    if fm.get("user-invocable") is False:
        metadata["claude_user_invocable"] = "false"
        report.add_mapped("user-invocable", "SKILL.md metadata", "Codex has no hide-from-menu flag; recorded in metadata")
    if "paths" in fm:
        metadata["claude_paths"] = str(fm["paths"])
        report.warn("`paths` (glob auto-activation) has no Codex equivalent; recorded in metadata.")

    if metadata:
        codex_fm["metadata"] = {k: str(v) for k, v in metadata.items()}

    # Fields that don't belong on the skill at all -> stripped/handled elsewhere.
    if "allowed-tools" in fm:
        report.warn(
            "`allowed-tools` is not a Codex skill field; tool/permission policy lives in "
            "config.toml (sandbox/approval) and MCP deps in agents/openai.yaml. "
            "Original value preserved in the report; configure the Codex equivalent manually."
        )
        report.add_stripped("allowed-tools", f"value was: {fm['allowed-tools']!r}")
    if "hooks" in fm:
        report.add_stripped("hooks", "Codex uses config.toml-based mechanisms; not portable into a skill.")
    if "shell" in fm:
        report.add_stripped("shell", "only relevant to Claude !`cmd` preprocessing; handled in body rewrite.")
    # model/effort/context/agent are handled by subagents.py + openai.yaml builder.

    return codex_fm


def build_openai_yaml(parsed: ParsedSkill, report: ConversionReport) -> dict[str, Any] | None:
    """Build agents/openai.yaml content, or None if nothing to declare."""
    fm = parsed.frontmatter
    out: dict[str, Any] = {}

    if fm.get("disable-model-invocation") is True:
        out.setdefault("policy", {})["allow_implicit_invocation"] = False
        report.add_mapped(
            "disable-model-invocation",
            "agents/openai.yaml policy.allow_implicit_invocation=false",
            "explicit-only invocation",
        )

    # Map allowed-tools MCP-style entries into dependencies.tools when recognizable.
    allowed = fm.get("allowed-tools")
    mcp_tools = _extract_mcp_tools(allowed)
    if mcp_tools:
        out.setdefault("dependencies", {})["tools"] = mcp_tools
        report.add_mapped("allowed-tools (mcp)", "agents/openai.yaml dependencies.tools", "best-effort MCP mapping")

    return out or None


def _extract_mcp_tools(allowed: Any) -> list[dict[str, str]]:
    """Heuristically pull MCP tool references out of an allowed-tools value.

    Claude MCP tools look like `mcp__<server>__<tool>`. We surface the server
    as a declared dependency so the user can fill in transport/url.
    """
    if not allowed:
        return []
    if isinstance(allowed, list):
        tokens = [str(t) for t in allowed]
    else:
        tokens = str(allowed).split()
    servers: list[str] = []
    for t in tokens:
        m = re.match(r"mcp__([A-Za-z0-9_-]+)__", t)
        if m and m.group(1) not in servers:
            servers.append(m.group(1))
    return [
        {
            "type": "mcp",
            "value": s,
            "description": f"MCP server '{s}' referenced by the original skill (fill in transport/url).",
        }
        for s in servers
    ]
