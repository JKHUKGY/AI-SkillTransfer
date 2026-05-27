"""Offline tests for the deterministic converter core (no network/LLM needed).

Run directly:  python tests/test_converter.py
Or with pytest: pytest tests/test_converter.py
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from converter import core, mapping, subagents  # noqa: E402
from converter.models import ConversionReport, ParsedSkill  # noqa: E402
from converter.parser import normalize_name, parse_skill, split_frontmatter  # noqa: E402

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "pr-review" / ".claude" / "skills" / "review-pr"


def test_split_frontmatter():
    fm, body = split_frontmatter("---\nname: x\ndescription: d\n---\n\nhello\n")
    assert fm == {"name": "x", "description": "d"}
    assert body.strip() == "hello"

    fm2, body2 = split_frontmatter("no frontmatter here")
    assert fm2 == {}
    assert body2 == "no frontmatter here"


def test_normalize_name():
    assert normalize_name("PDF-Processing") == "pdf-processing"
    assert normalize_name("pdf--processing") == "pdf-processing"
    assert normalize_name("-pdf-") == "pdf"
    assert normalize_name("My Cool Skill!") == "my-cool-skill"
    assert len(normalize_name("a" * 100)) <= 64


def test_detect_private_syntax():
    body = (
        "Run !`git diff` now.\n"
        "```!\nnode --version\n```\n"
        "Use $ARGUMENTS and $ARGUMENTS[0] and $1 and ${CLAUDE_SKILL_DIR}.\n"
        "Please ultrathink.\n"
    )
    d = mapping.detect_private_syntax(body)
    assert d["dynamic_injection_inline"], "should find inline injection"
    assert d["dynamic_injection_block"], "should find block injection"
    assert "$ARGUMENTS" in d["arguments_all"]
    assert any("$ARGUMENTS[0]" == x for x in d["arguments_indexed"])
    assert any(x == "$1" for x in d["arguments_indexed"])
    assert "${CLAUDE_SKILL_DIR}" in d["arguments_named_or_env"]
    assert d["ultrathink"]


def test_merge_description():
    fm = {"description": "Do a thing.", "when_to_use": "Use when X happens."}
    assert mapping.merge_description(fm) == "Do a thing. Use when X happens."
    # idempotent if already contained
    fm2 = {"description": "Do a thing. Use when X happens.", "when_to_use": "Use when X happens."}
    assert mapping.merge_description(fm2) == "Do a thing. Use when X happens."


def test_build_codex_frontmatter_strips_and_maps():
    parsed = parse_skill(EXAMPLE)
    report = ConversionReport(skill_name=parsed.name)
    fm = mapping.build_codex_frontmatter(parsed, report)
    assert fm["name"] == "review-pr"
    assert "review a PR" in fm["description"] or "audit a diff" in fm["description"]
    # private fields recorded in metadata, not as top-level skill fields
    assert "claude_argument_hint" in fm["metadata"]
    assert "claude_paths" in fm["metadata"]
    for forbidden in ("when_to_use", "disable-model-invocation", "allowed-tools", "context", "agent"):
        assert forbidden not in fm
    # allowed-tools should be reported as stripped
    assert any(s["field"] == "allowed-tools" for s in report.stripped)


def test_build_openai_yaml():
    parsed = parse_skill(EXAMPLE)
    report = ConversionReport(skill_name=parsed.name)
    oy = mapping.build_openai_yaml(parsed, report)
    assert oy["policy"]["allow_implicit_invocation"] is False
    tools = oy["dependencies"]["tools"]
    assert any(t["value"] == "github" for t in tools)


def test_convert_agent_md():
    agent = EXAMPLE.parents[1] / "agents" / "deep-reviewer.md"
    conv = subagents.convert_agent_md(agent)
    assert conv.codex_name == "deep_reviewer"
    assert "developer_instructions" in conv.toml
    assert 'model = "gpt-5.4"' in conv.toml
    assert 'model_reasoning_effort = "high"' in conv.toml
    assert 'sandbox_mode = "read-only"' in conv.toml
    assert conv.warnings  # model + permission warnings


def test_end_to_end_offline():
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "bundle"
        parsed, report, skill_out = core.convert(
            EXAMPLE, out, offline=True, convert_agents=True
        )
        assert parsed.name == "review-pr"
        assert (skill_out / "SKILL.md").is_file()
        assert (skill_out / "agents" / "openai.yaml").is_file()
        assert (skill_out / "references" / "checklist.md").is_file()
        assert (skill_out / "scripts" / "collect.sh").is_file()
        assert (out / ".codex" / "agents" / "deep_reviewer.toml").is_file()
        assert (out / "CONVERSION_REPORT.md").is_file()
        assert (out / "conversion_report.json").is_file()
        # offline => body NOT rewritten, fork note prepended
        skill_text = (skill_out / "SKILL.md").read_text()
        assert "Conversion note (sub-agent)" in skill_text
        assert report.offline is True
        assert report.body_rewritten is False


def _run_all() -> int:
    funcs = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for fn in funcs:
        try:
            fn()
            print(f"PASS  {fn.__name__}")
        except Exception as e:  # noqa: BLE001
            failed += 1
            print(f"FAIL  {fn.__name__}: {type(e).__name__}: {e}")
    print(f"\n{len(funcs) - failed}/{len(funcs)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(_run_all())
