"""Behavioral runners: execute a skill on a prompt via a real model.

A skill is "run" by injecting its instructions into the system prompt and
sending the scenario as the user turn — this reproduces how a skill shapes
model behavior once activated. The original (Claude) skill runs on Anthropic;
the converted (Codex) skill runs on OpenAI.
"""

from __future__ import annotations

import hashlib
import os

from .models import LoadedSkill, RunOutput

_SYSTEM_TEMPLATE = (
    "You are an AI assistant with the following skill activated. Follow its "
    "instructions to handle the user's request.\n\n"
    "# Skill: {name}\n{description}\n\n# Instructions\n{body}"
)


def _system_for(skill: LoadedSkill) -> str:
    return _SYSTEM_TEMPLATE.format(
        name=skill.name, description=skill.description, body=skill.body
    )


def run_original_anthropic(
    skill: LoadedSkill, prompt: str, scenario_id: str, *, model: str, max_tokens: int = 1024
) -> RunOutput:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        return RunOutput(scenario_id, "original", "", model, error="ANTHROPIC_API_KEY not set")
    try:
        import anthropic
    except ImportError:  # pragma: no cover
        return RunOutput(scenario_id, "original", "", model, error="anthropic SDK not installed")
    try:
        client = anthropic.Anthropic()
        resp = client.messages.create(
            model=model,
            max_tokens=max_tokens,
            system=_system_for(skill),
            messages=[{"role": "user", "content": prompt}],
        )
        text = "".join(b.text for b in resp.content if getattr(b, "type", "") == "text")
        return RunOutput(scenario_id, "original", text.strip(), model)
    except Exception as e:  # pragma: no cover - network dependent
        return RunOutput(scenario_id, "original", "", model, error=str(e))


def run_converted_openai(
    skill: LoadedSkill, prompt: str, scenario_id: str, *, model: str, max_tokens: int = 1024
) -> RunOutput:
    if not os.environ.get("OPENAI_API_KEY"):
        return RunOutput(scenario_id, "converted", "", model, error="OPENAI_API_KEY not set")
    try:
        from openai import OpenAI
    except ImportError:  # pragma: no cover
        return RunOutput(scenario_id, "converted", "", model, error="openai SDK not installed")
    try:
        client = OpenAI()
        resp = client.chat.completions.create(
            model=model,
            max_tokens=max_tokens,
            messages=[
                {"role": "system", "content": _system_for(skill)},
                {"role": "user", "content": prompt},
            ],
        )
        return RunOutput(scenario_id, "converted", (resp.choices[0].message.content or "").strip(), model)
    except Exception as e:  # pragma: no cover - network dependent
        return RunOutput(scenario_id, "converted", "", model, error=str(e))


def mock_run(skill: LoadedSkill, prompt: str, scenario_id: str, side: str) -> RunOutput:
    """Deterministic offline stand-in: a stable pseudo-output from skill+prompt.

    Both sides derive from the same skill body so a correct "conversion" yields
    overlapping outputs the mock judge can score highly (used for plumbing tests).
    """
    seed = (skill.body + "::" + prompt).encode("utf-8")
    digest = hashlib.sha256(seed).hexdigest()[:8]
    steps = [ln.strip() for ln in skill.body.splitlines() if ln.strip().startswith(("1.", "2.", "3.", "-", "*"))]
    summary = " | ".join(steps[:4]) or skill.description
    model = f"mock-{side}"
    return RunOutput(
        scenario_id,
        side,
        f"[{side}] handling: {prompt}\nplan: {summary}\nref:{digest}",
        model,
    )
