#!/usr/bin/env python3
"""Check local Markdown links and image references."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SKIP_PREFIXES = ("http://", "https://", "mailto:", "#")


def normalize_target(raw_target: str) -> str:
    target = raw_target.strip()
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    target = target.split("#", 1)[0]
    return unquote(target)


def main() -> None:
    failures: list[str] = []
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        rel_parent = path.parent
        for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            for match in LINK_RE.finditer(line):
                target = normalize_target(match.group(1))
                if not target or target.startswith(SKIP_PREFIXES):
                    continue
                if "://" in target:
                    continue
                resolved = (rel_parent / target).resolve()
                try:
                    resolved.relative_to(ROOT.resolve())
                except ValueError:
                    failures.append(f"{path.relative_to(ROOT)}:{line_no}: link escapes repo: {target}")
                    continue
                if not resolved.exists():
                    failures.append(f"{path.relative_to(ROOT)}:{line_no}: missing local link target: {target}")

    if failures:
        print("Local link check failed:")
        for failure in failures:
            print(f" - {failure}")
        sys.exit(1)

    print("Local link check passed.")


if __name__ == "__main__":
    main()
