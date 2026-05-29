#!/usr/bin/env python3
"""
List all study session directories.

Usage:
    python scripts/study/list_studies.py        # Show all studies with summaries
    python scripts/study/list_studies.py --json # Output JSON format
"""

import json
import sys
from pathlib import Path
from datetime import datetime


def load_meta(study_dir: Path) -> dict | None:
    """Load meta.json from a study directory"""
    meta_path = study_dir / "meta.json"
    if not meta_path.exists():
        return None

    try:
        with open(meta_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return None


def list_studies(study_root: Path) -> list[dict]:
    """
    List all study directories

    Returns: [
        {
            "path": "2026-03-13-graph-dfs-bfs",
            "title": "Graph Algorithms: DFS & BFS",
            "summary": "...",
            "created": "2026-03-13T10:30:00Z"
        },
        ...
    ]
    """
    results = []

    if not study_root.exists():
        return results

    for subdir in study_root.iterdir():
        if not subdir.is_dir():
            continue
        if subdir.name.startswith("."):
            continue
        if subdir.name in ("INDEX.md", "README.md"):
            continue

        meta = load_meta(subdir)
        if meta:
            results.append(
                {
                    "path": subdir.name,
                    "title": meta.get("title", "(no title)"),
                    "summary": meta.get("summary", "(no summary)"),
                    "created": meta.get("created", ""),
                }
            )
        else:
            # List directories without meta.json but mark as unconfigured
            results.append(
                {
                    "path": subdir.name,
                    "title": "(not configured)",
                    "summary": "missing meta.json",
                    "created": "",
                }
            )

    # Sort by creation date descending (newest first)
    def sort_key(item):
        if item["created"]:
            try:
                return datetime.fromisoformat(item["created"].replace("Z", "+00:00"))
            except ValueError:
                pass
        return datetime.min

    results.sort(key=sort_key, reverse=True)

    return results


def format_default(studies: list[dict]) -> str:
    """Format with summaries (default output)"""
    if not studies:
        return "No study instances found."

    lines = []
    lines.append("=" * 80)
    lines.append("Available Study Sessions")
    lines.append("=" * 80)

    for i, p in enumerate(studies, 1):
        created = p["created"][:10] if p["created"] else "-"
        lines.append(f"[{i}] {p['path']}")
        lines.append(f"    Title:   {p['title']}")
        lines.append(f"    Summary: {p['summary']}")
        lines.append(f"    Created: {created}")
        lines.append("")

    lines.append("-" * 80)
    lines.append(f"Total: {len(studies)} study instance(s)")
    lines.append("Enter number to select, or provide new file paths/URLs to create new study.")

    return "\n".join(lines)


def main():
    # Get repo root
    repo_root = Path(__file__).parent.parent.parent
    study_root = repo_root / "study"

    studies = list_studies(study_root)

    if "--json" in sys.argv:
        print(json.dumps(studies, ensure_ascii=False, indent=2))
    else:
        print(format_default(studies))


if __name__ == "__main__":
    main()
