"""LLM boundary for the body rewrite (OpenAI by default).

Isolated here so the rest of the converter stays deterministic and offline-
testable. The SDK is imported lazily; the deterministic core never needs it.

provider="claude-cli" uses the local `claude -p` binary — no API key needed.
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

_PROMPT_PATH = Path(__file__).parent / "prompts" / "rewrite_body.md"


class LLMError(RuntimeError):
    pass


def _load_system_prompt() -> str:
    return _PROMPT_PATH.read_text(encoding="utf-8")


def rewrite_body(
    original_body: str,
    detected_syntax: dict[str, list[str]],
    prepend_note: str = "",
    *,
    model: str = "gpt-5.4",
    provider: str = "openai",
    temperature: float = 0.2,
) -> str:
    """Rewrite a Claude SKILL.md body into Codex idioms via an LLM.

    provider="claude-cli"  — use `claude -p` binary, no API key needed.
    provider="openai"      — use OpenAI Python SDK (needs OPENAI_API_KEY).

    Raises LLMError if the required tool/key is unavailable.
    """
    if provider == "claude-cli":
        return _rewrite_body_claude_cli(original_body, detected_syntax, prepend_note, model=model)

    if provider != "openai":
        raise LLMError(f"Unsupported provider: {provider!r} (use 'openai' or 'claude-cli').")

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise LLMError("OPENAI_API_KEY is not set. Use --offline to skip the LLM body rewrite, or --provider claude-cli.")

    try:
        from openai import OpenAI  # lazy import
    except ImportError as e:  # pragma: no cover - environment dependent
        raise LLMError("openai SDK not installed. Run: pip install openai") from e

    flat_syntax = sorted({item for items in detected_syntax.values() for item in items})
    user_payload = json.dumps(
        {
            "ORIGINAL_BODY": original_body,
            "DETECTED_SYNTAX": flat_syntax,
            "PREPEND_NOTE": prepend_note,
        },
        ensure_ascii=False,
    )

    client = OpenAI(api_key=api_key)
    try:
        resp = client.chat.completions.create(
            model=model,
            temperature=temperature,
            messages=[
                {"role": "system", "content": _load_system_prompt()},
                {"role": "user", "content": user_payload},
            ],
        )
    except Exception as e:  # pragma: no cover - network dependent
        raise LLMError(f"OpenAI request failed: {e}") from e

    content = (resp.choices[0].message.content or "").strip()
    if not content:
        raise LLMError("LLM returned an empty body.")
    if prepend_note and not content.startswith(prepend_note.strip()[:30]):
        content = prepend_note + content
    return content


def _rewrite_body_claude_cli(
    original_body: str,
    detected_syntax: dict[str, list[str]],
    prepend_note: str,
    *,
    model: str = "claude-sonnet-4-6",
) -> str:
    """Body rewrite via `claude -p` subprocess (no API key needed)."""
    flat_syntax = sorted({item for items in detected_syntax.values() for item in items})
    user_payload = json.dumps(
        {
            "ORIGINAL_BODY": original_body,
            "DETECTED_SYNTAX": flat_syntax,
            "PREPEND_NOTE": prepend_note,
        },
        ensure_ascii=False,
    )
    try:
        result = subprocess.run(
            ["claude", "-p", user_payload, "--model", model,
             "--append-system-prompt", _load_system_prompt()],
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
            stdin=subprocess.DEVNULL,
        )
        content = result.stdout.strip()
        if not content:
            raise LLMError(f"claude CLI rewrite returned empty output: {result.stderr.strip()}")
        if prepend_note and not content.startswith(prepend_note.strip()[:30]):
            content = prepend_note + content
        return content
    except LLMError:
        raise
    except subprocess.TimeoutExpired:
        raise LLMError("claude CLI rewrite timed out")
    except FileNotFoundError:
        raise LLMError("claude not found in PATH")
    except Exception as e:
        raise LLMError(f"claude CLI rewrite failed: {e}") from e
