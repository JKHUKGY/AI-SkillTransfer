"""Orchestration of the Claude -> Codex skill conversion pipeline.

Pipeline (see research/conversion-strategy.md A.3):
  1. parse (deterministic)
  2. map frontmatter (deterministic)
  3. rewrite body (LLM, skipped in --offline)
  4. handle sub-agents (deterministic + optional)
  5. emit Codex artifacts (deterministic)
  6. report (deterministic)
"""

from __future__ import annotations

from pathlib import Path

from . import llm, mapping, subagents, writer
from .models import ConversionReport, ParsedSkill
from .parser import parse_skill


def convert(
    input_path: Path,
    output_dir: Path,
    *,
    offline: bool = False,
    model: str = "gpt-5.4",
    provider: str = "openai",
    convert_agents: bool = False,
) -> tuple[ParsedSkill, ConversionReport, Path]:
    """Convert a Claude skill at input_path into a Codex skill under output_dir.

    Returns (parsed_skill, report, skill_output_dir).
    """
    parsed = parse_skill(input_path)
    report = ConversionReport(skill_name=parsed.name, offline=offline)

    # [1+2] frontmatter mapping
    report.detected_syntax = mapping.detect_private_syntax(parsed.body)
    codex_fm = mapping.build_codex_frontmatter(parsed, report)
    openai_yaml = mapping.build_openai_yaml(parsed, report)

    # [4a] sub-agent: skill-level context:fork
    prepend_note = subagents.handle_skill_fork(parsed, report)

    # [3] body rewrite
    body = parsed.body
    if offline:
        if any(report.detected_syntax.values()):
            report.warn(
                "Offline mode: body left verbatim. Claude-only syntax was detected "
                "(see report) and NOT rewritten — run without --offline to translate it."
            )
        body = (prepend_note + body) if prepend_note else body
    else:
        body = llm.rewrite_body(
            parsed.body,
            report.detected_syntax,
            prepend_note=prepend_note,
            model=model,
            provider=provider,
        )
        report.body_rewritten = True

    # [5] write the Codex skill
    skill_out = output_dir / ".agents" / "skills" / parsed.name
    skill_out.mkdir(parents=True, exist_ok=True)
    writer.write_text(skill_out / "SKILL.md", writer.serialize_skill_md(codex_fm, body))
    writer.copy_bundles(parsed, skill_out)
    if openai_yaml:
        writer.write_text(skill_out / "agents" / "openai.yaml", writer.dump_yaml(openai_yaml))

    # [4b] sub-agents -> .codex/agents/*.toml
    agent_files: list[Path] = []
    referenced = subagents.find_referenced_agent_file(parsed)
    if referenced:
        agent_files.append(referenced)
    if convert_agents:
        for f in subagents.discover_all_agent_files(parsed):
            if f not in agent_files:
                agent_files.append(f)

    for af in agent_files:
        conv = subagents.convert_agent_md(af, model_map=mapping.MODEL_MAP)
        writer.write_text(output_dir / ".codex" / "agents" / f"{conv.codex_name}.toml", conv.toml)
        for w in conv.warnings:
            report.warn(w)
        report.subagents.append(
            {
                "codex_name": conv.codex_name,
                "source": conv.source,
                "note": f"written to .codex/agents/{conv.codex_name}.toml",
            }
        )

    # [6] report
    report.target_layout = writer.build_tree(output_dir)
    writer.write_text(output_dir / "CONVERSION_REPORT.md", report.to_markdown())
    writer.write_text(output_dir / "conversion_report.json", report.to_json())

    return parsed, report, skill_out
