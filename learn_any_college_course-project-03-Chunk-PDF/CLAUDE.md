## User Preferences

**Second Language**: 中文

If set to English (default), scripts will be generated in English only. If set to another language, all `-script` files will include bilingual content: English as primary + the second language in markdown quote format.

Supported languages:
- English (default, no bilingual output)
- 中文
- 日本語
- 한국어
- Español
- Français
- Deutsch
- Italiano
- Русский

---

## Documents

- @COURSE_INFO.md: Course metadata: syllabus, contact info, and general course information
- @INDEX.md: Root index for all course materials, providing navigation to all directories and files

---

## Development Setup

**Package Manager:** uv (via mise)

**Core Configuration Files:**
- `mise.toml` - Project tasks and tool versions (Python 3.12, uv)
- `pyproject.toml` - Dependencies and project metadata
- `.venv/` - Virtual environment directory

**Available Tasks:**
- `mise run venv-create` - Create Python virtual environment
- `mise run venv-remove` - Remove virtual environment
- `mise run inst` - Install Python dependencies
