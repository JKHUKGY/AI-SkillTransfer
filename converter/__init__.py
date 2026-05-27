"""Claude Skill -> OpenAI Codex Skill converter.

A hybrid converter: deterministic code guarantees structure (frontmatter
mapping, file relocation, openai.yaml / codex subagent generation, report),
while an optional LLM pass rewrites the SKILL.md body into Codex idioms.

See research/conversion-strategy.md for the design rationale.
"""

__version__ = "0.1.0"
