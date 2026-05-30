#!/usr/bin/env python3
"""Create a quick inventory of a corpus directory.

This script is intentionally simple and portable. It does not inspect file contents;
it summarizes file counts, extensions, and total sizes so an agent can quickly audit
what kind of corpus it has been given.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

DEFAULT_EXCLUDE_DIRS = {
    ".git",
    ".hg",
    ".svn",
    "__pycache__",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
    "node_modules",
}


def iter_files(root: Path, *, include_hidden: bool) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        rel_parts = path.relative_to(root).parts
        if not include_hidden and any(part in DEFAULT_EXCLUDE_DIRS or part.startswith(".") for part in rel_parts[:-1]):
            continue
        if path.is_file():
            files.append(path)
    return files


def build_inventory(root: Path, *, include_hidden: bool = False) -> dict:
    if not root.exists():
        raise FileNotFoundError(f"Corpus root does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Corpus root is not a directory: {root}")

    files = iter_files(root, include_hidden=include_hidden)
    ext_counter = Counter((p.suffix.lower() or "[no extension]") for p in files)
    total_bytes = sum(p.stat().st_size for p in files)
    return {
        "root": str(root.resolve()),
        "file_count": len(files),
        "total_bytes": total_bytes,
        "by_extension": dict(sorted(ext_counter.items(), key=lambda kv: (-kv[1], kv[0]))),
        "sample_files": [str(p.relative_to(root)) for p in files[:25]],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Inventory a corpus directory.")
    parser.add_argument("root", type=Path, help="Corpus root directory")
    parser.add_argument("--include-hidden", action="store_true", help="Include hidden/tooling directories such as .git.")
    args = parser.parse_args()

    try:
        data = build_inventory(args.root, include_hidden=args.include_hidden)
    except (FileNotFoundError, NotADirectoryError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
