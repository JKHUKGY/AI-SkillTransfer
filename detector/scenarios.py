"""Test scenario sourcing: user-provided YAML, or auto-generated from the skill."""

from __future__ import annotations

import json
import os
import re
import subprocess
from pathlib import Path

from .models import LoadedSkill, Scenario


def load_from_file(path: Path) -> list[Scenario]:
    """Load scenarios from a YAML or JSON file.

    Accepted shapes:
      - a list of strings (each becomes a prompt)
      - a list of {id?, prompt} mappings
      - {scenarios: [...]}
    """
    text = path.read_text(encoding="utf-8")
    data = _load_structured(text, path.suffix)
    if isinstance(data, dict):
        data = data.get("scenarios", [])
    scenarios: list[Scenario] = []
    for i, item in enumerate(data, 1):
        if isinstance(item, str):
            scenarios.append(Scenario(id=f"s{i}", prompt=item))
        elif isinstance(item, dict):
            scenarios.append(Scenario(id=str(item.get("id", f"s{i}")), prompt=str(item["prompt"])))
        else:
            raise ValueError(f"Unsupported scenario entry: {item!r}")
    if not scenarios:
        raise ValueError(f"No scenarios found in {path}")
    return scenarios


def _load_structured(text: str, suffix: str):
    if suffix.lower() in (".yaml", ".yml"):
        try:
            import yaml  # optional; only needed for YAML scenario files

            return yaml.safe_load(text)
        except ImportError as e:
            raise ValueError(
                "Reading YAML scenarios needs pyyaml (pip install pyyaml), "
                "or provide a .json scenarios file."
            ) from e
    return json.loads(text)


def mock_scenarios(skill: LoadedSkill, n: int) -> list[Scenario]:
    """Deterministic offline scenarios derived from the description."""
    desc = skill.description or skill.name
    base = [
        f"Use the '{skill.name}' skill: {desc}",
        f"Apply '{skill.name}' to a typical case.",
        f"Apply '{skill.name}' to an edge case with missing or empty input.",
        f"Walk through what '{skill.name}' would do step by step.",
        f"Run '{skill.name}' and report the result.",
    ]
    return [Scenario(id=f"mock{i+1}", prompt=base[i % len(base)]) for i in range(max(1, n))]


def auto_generate(
    skill: LoadedSkill, n: int, *, model: str = "gpt-5.4", provider: str = "openai"
) -> list[Scenario]:
    """Ask an LLM to propose N representative task prompts for the skill."""
    if provider != "openai":
        raise ValueError("auto-generate currently supports provider='openai'")
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY not set; provide --prompts or use --mock.")
    try:
        from openai import OpenAI
    except ImportError as e:  # pragma: no cover
        raise RuntimeError("openai SDK not installed (pip install openai).") from e

    sys_prompt = (
        "You design test prompts to verify that two implementations of the same skill "
        "behave equivalently. Given a skill's name, description, and instructions, produce "
        f"{n} concise, realistic user prompts that would trigger and exercise this skill, "
        "including at least one edge case. "
        "IMPORTANT: Write natural-language task descriptions only — do NOT generate slash "
        "commands like /skill-name or command-line invocations. The prompts should read as "
        "a user explaining what they want done. Return ONLY a JSON array of strings."
    )
    user = json.dumps(
        {"name": skill.name, "description": skill.description, "instructions": skill.body[:4000]},
        ensure_ascii=False,
    )
    client = OpenAI()
    resp = client.chat.completions.create(
        model=model,
        temperature=0.4,
        messages=[{"role": "system", "content": sys_prompt}, {"role": "user", "content": user}],
    )
    content = (resp.choices[0].message.content or "").strip()
    prompts = _parse_json_array(content)
    return [Scenario(id=f"auto{i+1}", prompt=p) for i, p in enumerate(prompts[:n])]


def auto_generate_claude_cli(
    skill: LoadedSkill, n: int, *, model: str = "claude-haiku-4-5-20251001"
) -> list[Scenario]:
    """Generate test scenarios via the `claude -p` CLI (no API key needed)."""
    sys_prompt = (
        "You design test prompts to verify that two implementations of the same skill "
        "behave equivalently. Given a skill's name, description, and instructions, produce "
        f"{n} concise, realistic user prompts that would trigger and exercise this skill, "
        "including at least one edge case. "
        "IMPORTANT: Write natural-language task descriptions only — do NOT generate slash "
        "commands like /skill-name or command-line invocations. The prompts should read as "
        "a user explaining what they want done. Return ONLY a JSON array of strings."
    )
    user = json.dumps(
        {"name": skill.name, "description": skill.description, "instructions": skill.body[:4000]},
        ensure_ascii=False,
    )
    try:
        result = subprocess.run(
            ["claude", "-p", user, "--model", model, "--append-system-prompt", sys_prompt],
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
            stdin=subprocess.DEVNULL,
        )
        prompts = _parse_json_array(result.stdout.strip())
        return [Scenario(id=f"auto{i+1}", prompt=p) for i, p in enumerate(prompts[:n])]
    except Exception as e:
        raise RuntimeError(f"auto-generate via claude CLI failed: {e}") from e


def _parse_json_array(content: str) -> list[str]:
    m = re.search(r"\[.*\]", content, re.DOTALL)
    if m:
        content = m.group(0)
    data = json.loads(content)
    return [str(x) for x in data]
