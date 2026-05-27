<!-- Source: https://agentskills.io/specification | Fetched: 2026-05-27 -->

# Agent Skills Specification (formal open standard)

> The complete format specification for Agent Skills.

This is the authoritative format spec that Claude Code skills follow (Claude Code docs explicitly state skills follow the agentskills.io open standard). It is the most important reference for converting skills between platforms.

## Directory structure

A skill is a directory containing, at minimum, a `SKILL.md` file:

```
skill-name/
├── SKILL.md          # Required: metadata + instructions
├── scripts/          # Optional: executable code
├── references/       # Optional: documentation
├── assets/           # Optional: templates, resources
└── ...               # Any additional files or directories
```

## `SKILL.md` format

The `SKILL.md` file must contain YAML frontmatter followed by Markdown content.

### Frontmatter fields

| Field           | Required | Constraints |
| --------------- | -------- | ----------- |
| `name`          | Yes      | Max 64 characters. Lowercase letters, numbers, and hyphens only. Must not start or end with a hyphen. Must match the parent directory name. |
| `description`   | Yes      | Max 1024 characters. Non-empty. Describes what the skill does and when to use it. |
| `license`       | No       | License name or reference to a bundled license file. |
| `compatibility` | No       | Max 500 characters. Indicates environment requirements (intended product, system packages, network access, etc.). |
| `metadata`      | No       | Arbitrary key-value mapping (string→string) for additional metadata. |
| `allowed-tools` | No       | Space-separated string of pre-approved tools the skill may use. (Experimental) |

**Minimal example:**
```markdown
---
name: skill-name
description: A description of what this skill does and when to use it.
---
```

**Example with optional fields:**
```markdown
---
name: pdf-processing
description: Extract PDF text, fill forms, merge files. Use when handling PDFs.
license: Apache-2.0
metadata:
  author: example-org
  version: "1.0"
---
```

#### `name` field
* Must be 1-64 characters
* May only contain unicode lowercase alphanumeric characters (`a-z`, `0-9`) and hyphens (`-`)
* Must not start or end with a hyphen
* Must not contain consecutive hyphens (`--`)
* Must match the parent directory name

Valid: `pdf-processing`, `data-analysis`, `code-review`
Invalid: `PDF-Processing` (uppercase), `-pdf` (starts with hyphen), `pdf--processing` (consecutive hyphens)

#### `description` field
* Must be 1-1024 characters
* Should describe both what the skill does and when to use it
* Should include specific keywords that help agents identify relevant tasks

Good: `Extracts text and tables from PDF files, fills PDF forms, and merges multiple PDFs. Use when working with PDF documents or when the user mentions PDFs, forms, or document extraction.`
Poor: `Helps with PDFs.`

#### `license` field
Specifies the license applied to the skill. Keep it short. Example: `license: Proprietary. LICENSE.txt has complete terms`

#### `compatibility` field
* Must be 1-500 characters if provided
* Only include if the skill has specific environment requirements
* Can indicate intended product, required system packages, network access needs

Examples:
```yaml
compatibility: Designed for Claude Code (or similar products)
```
```yaml
compatibility: Requires git, docker, jq, and access to the internet
```
```yaml
compatibility: Requires Python 3.14+ and uv
```
(Most skills do not need this field.)

#### `metadata` field
A map from string keys to string values. Clients can use this to store additional properties not defined by the spec. Use reasonably unique key names to avoid conflicts.
```yaml
metadata:
  author: example-org
  version: "1.0"
```

#### `allowed-tools` field
A space-separated string of tools pre-approved to run. Experimental; support varies between agent implementations.
```yaml
allowed-tools: Bash(git:*) Bash(jq:*) Read
```

### Body content

The Markdown body after the frontmatter contains the skill instructions. No format restrictions. Recommended sections: step-by-step instructions, examples of inputs and outputs, common edge cases. The agent loads this entire file once it decides to activate a skill — consider splitting longer content into referenced files.

## Optional directories

* **`scripts/`**: executable code agents can run. Self-contained or clearly document dependencies; helpful error messages; handle edge cases. Supported languages depend on the agent (commonly Python, Bash, JavaScript).
* **`references/`**: additional docs read on demand (`REFERENCE.md`, `FORMS.md`, domain-specific files). Keep focused/small.
* **`assets/`**: static resources (templates, images, data files / schemas).

## Progressive disclosure

1. **Metadata** (~100 tokens): `name` and `description` loaded at startup for all skills
2. **Instructions** (< 5000 tokens recommended): the full `SKILL.md` body loaded when the skill is activated
3. **Resources** (as needed): files in `scripts/`, `references/`, `assets/` loaded only when required

Keep your main `SKILL.md` under 500 lines. Move detailed reference material to separate files.

## File references

Use relative paths from the skill root:
```markdown
See [the reference guide](references/REFERENCE.md) for details.

Run the extraction script:
scripts/extract.py
```
Keep file references one level deep from `SKILL.md`. Avoid deeply nested reference chains.

## Validation

Use the `skills-ref` reference library to validate skills:
```bash
skills-ref validate ./my-skill
```
This checks that the `SKILL.md` frontmatter is valid and follows naming conventions.

Reference library: https://github.com/agentskills/agentskills/tree/main/skills-ref

## Comparison note: standard spec vs Claude Code extensions

The standard spec defines only: `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`.

Claude Code EXTENDS this with additional (non-standard) frontmatter fields: `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `model`, `effort`, `context` (fork), `agent`, `hooks`, `paths`, `shell`. These extensions will NOT be understood by other tools and are the main thing a converter must handle/strip/map when targeting another platform.

## Links
* Quickstart: https://agentskills.io/skill-creation/quickstart
* Clients showcase: https://agentskills.io/clients
* GitHub: https://github.com/agentskills/agentskills
* llms.txt: https://agentskills.io/llms.txt
