"""Behavioral runners: execute a skill on a prompt via a real model.

A skill is "run" by injecting its instructions into the system prompt and
sending the scenario as the user turn — this reproduces how a skill shapes
model behavior once activated. The original (Claude) skill runs on Anthropic;
the converted (Codex) skill runs on OpenAI.

CLI variants (run_original_claude_cli / run_converted_codex_cli) use the
local `claude` and `codex` binaries — no API key required; auth via the
CLI's own login flow.
"""

from __future__ import annotations

import hashlib
import os
import subprocess
import tempfile
from pathlib import Path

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


def run_original_claude_cli(
    skill: LoadedSkill,
    prompt: str,
    scenario_id: str,
    *,
    model: str = "claude-haiku-4-5-20251001",
) -> RunOutput:
    """Run the original Claude skill via the `claude -p` CLI (no API key needed)."""
    try:
        result = subprocess.run(
            ["claude", "-p", prompt, "--model", model, "--append-system-prompt", _system_for(skill)],
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
            stdin=subprocess.DEVNULL,
        )
        text = result.stdout.strip()
        if not text and result.returncode != 0:
            return RunOutput(scenario_id, "original", "", model, error=result.stderr.strip() or "claude CLI error")
        return RunOutput(scenario_id, "original", text, model)
    except subprocess.TimeoutExpired:
        return RunOutput(scenario_id, "original", "", model, error="claude CLI timed out")
    except FileNotFoundError:
        return RunOutput(scenario_id, "original", "", model, error="claude not found in PATH")
    except Exception as e:
        return RunOutput(scenario_id, "original", "", model, error=str(e))


def run_converted_codex_cli(
    skill: LoadedSkill,
    prompt: str,
    scenario_id: str,
    *,
    model: str = "",
) -> RunOutput:
    """Run the converted Codex skill via `codex exec` (needs: codex login --device-auth).

    model="" uses Codex's default model (recommended for ChatGPT accounts).
    """
    full_prompt = (
        f"You are operating with the following skill active:\n\n{_system_for(skill)}\n\n---\n\nTask: {prompt}"
    )
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False)
    out_path = Path(tmp.name)
    tmp.close()
    cmd = [
        "codex", "exec", full_prompt,
        "--output-last-message", str(out_path),
        "--dangerously-bypass-approvals-and-sandbox",
        "--ephemeral",
    ]
    if model:
        cmd += ["-m", model]
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=180,
            check=False,
            stdin=subprocess.DEVNULL,
        )
        text = out_path.read_text(encoding="utf-8").strip() if out_path.exists() else ""
        if not text:
            err = result.stderr.strip() or result.stdout.strip() or "codex CLI returned no output"
            return RunOutput(scenario_id, "converted", "", model, error=err)
        return RunOutput(scenario_id, "converted", text, model)
    except subprocess.TimeoutExpired:
        return RunOutput(scenario_id, "converted", "", model, error="codex CLI timed out")
    except FileNotFoundError:
        return RunOutput(scenario_id, "converted", "", model, error="codex not found (run: npm install -g @openai/codex)")
    except Exception as e:
        return RunOutput(scenario_id, "converted", "", model, error=str(e))
    finally:
        out_path.unlink(missing_ok=True)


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
