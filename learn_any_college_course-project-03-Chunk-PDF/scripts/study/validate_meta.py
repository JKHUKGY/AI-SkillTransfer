#!/usr/bin/env python3
"""
Validate meta.json files in study session directories.

Usage:
    python scripts/study/validate_meta.py study/2026-03-13-graph-dfs-bfs/meta.json
    python scripts/study/validate_meta.py --all  # Validate all study instances
"""

import json
import sys
import re
from pathlib import Path
from datetime import datetime
from urllib.parse import urlparse


def validate_uri(uri: str, uri_type: str) -> list[str]:
    """Validate URI format"""
    errors = []

    if uri_type == "file":
        if not uri.startswith("file://"):
            errors.append(f"File URI must start with 'file://': {uri}")
        else:
            # Extract relative path
            rel_path = uri[7:]  # Remove "file://"
            if rel_path.startswith("/"):
                errors.append(f"File path must be relative, cannot start with '/': {uri}")
            # Check for illegal characters
            if ".." in rel_path:
                errors.append(f"File path cannot contain '..': {uri}")

    elif uri_type == "url":
        parsed = urlparse(uri)
        if not parsed.scheme in ("http", "https"):
            errors.append(f"URL must use http or https protocol: {uri}")
        if not parsed.netloc:
            errors.append(f"URL missing domain: {uri}")

    return errors


def validate_source(source: dict, index: int) -> list[str]:
    """Validate a single source entry"""
    errors = []

    # Check required fields
    if "type" not in source:
        errors.append(f"sources[{index}]: missing 'type' field")
        return errors

    if "uri" not in source:
        errors.append(f"sources[{index}]: missing 'uri' field")
        return errors

    source_type = source["type"]
    if source_type not in ("file", "url"):
        errors.append(f"sources[{index}]: type must be 'file' or 'url', got: {source_type}")
        return errors

    # Validate URI format
    uri_errors = validate_uri(source["uri"], source_type)
    for err in uri_errors:
        errors.append(f"sources[{index}]: {err}")

    return errors


def validate_meta(meta_path: Path) -> tuple[bool, list[str]]:
    """
    Validate a meta.json file

    Returns: (is_valid, errors)
    """
    errors = []

    # Check file exists
    if not meta_path.exists():
        return False, [f"File not found: {meta_path}"]

    # Read and parse JSON
    try:
        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)
    except json.JSONDecodeError as e:
        return False, [f"JSON parse error: {e}"]

    # Check required fields
    required_fields = ["created", "title", "summary", "sources"]
    for field in required_fields:
        if field not in meta:
            errors.append(f"Missing required field: {field}")

    if errors:
        return False, errors

    # Validate created timestamp format
    try:
        # ISO 8601 format
        datetime.fromisoformat(meta["created"].replace("Z", "+00:00"))
    except (ValueError, AttributeError) as e:
        errors.append(f"Invalid 'created' field format, expected ISO 8601: {e}")

    # Validate title
    if not isinstance(meta["title"], str) or len(meta["title"]) == 0:
        errors.append("title must be a non-empty string")
    elif len(meta["title"]) > 50:
        errors.append(f"title too long ({len(meta['title'])} chars), max 50 recommended")

    # Validate summary
    if not isinstance(meta["summary"], str) or len(meta["summary"]) == 0:
        errors.append("summary must be a non-empty string")
    elif len(meta["summary"]) > 500:
        errors.append(f"summary too long ({len(meta['summary'])} chars), max 500 recommended")

    # Validate sources
    if not isinstance(meta["sources"], list):
        errors.append("sources must be an array")
    elif len(meta["sources"]) == 0:
        errors.append("sources cannot be empty")
    else:
        for i, source in enumerate(meta["sources"]):
            if not isinstance(source, dict):
                errors.append(f"sources[{i}] must be an object")
            else:
                errors.extend(validate_source(source, i))

    # Validate directory structure
    meta_dir = meta_path.parent

    # Check directory naming format
    dir_name = meta_dir.name
    date_pattern = r"^\d{4}-\d{2}-\d{2}-[\w-]+$"
    if not re.match(date_pattern, dir_name):
        errors.append(f"Invalid directory name format: {dir_name}, expected YYYY-MM-DD-description")

    return len(errors) == 0, errors


def validate_all_studies(study_dir: Path) -> dict[str, tuple[bool, list[str]]]:
    """Validate all study directories"""
    results = {}

    if not study_dir.exists():
        return {"error": (False, [f"study directory not found: {study_dir}"])}

    for subdir in sorted(study_dir.iterdir()):
        if subdir.is_dir() and not subdir.name.startswith("."):
            meta_path = subdir / "meta.json"
            if meta_path.exists():
                results[str(subdir.name)] = validate_meta(meta_path)
            else:
                results[str(subdir.name)] = (False, ["meta.json not found"])

    return results


def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python validate_meta.py <path-to-meta.json>")
        print("  python validate_meta.py --all")
        sys.exit(1)

    if sys.argv[1] == "--all":
        # Validate all study instances
        repo_root = Path(__file__).parent.parent.parent
        study_dir = repo_root / "study"

        results = validate_all_studies(study_dir)

        if not results:
            print("No study instances found")
            sys.exit(0)

        all_valid = True
        for name, (is_valid, errors) in results.items():
            status = "✓" if is_valid else "✗"
            print(f"{status} {name}")
            if not is_valid:
                all_valid = False
                for err in errors:
                    print(f"    - {err}")

        sys.exit(0 if all_valid else 1)

    else:
        # Validate single file
        meta_path = Path(sys.argv[1])
        is_valid, errors = validate_meta(meta_path)

        if is_valid:
            print(f"✓ {meta_path}: validation passed")
            sys.exit(0)
        else:
            print(f"✗ {meta_path}: validation failed")
            for err in errors:
                print(f"  - {err}")
            sys.exit(1)


if __name__ == "__main__":
    main()
