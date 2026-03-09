#!/usr/bin/env python3
"""Sync the canonical skill directory into mirrored agent-specific locations."""
from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON = ROOT / ".agents" / "skills" / "rapid-domain-mastery"

TARGETS = [
    ROOT / ".claude" / "skills" / "rapid-domain-mastery",
    ROOT / ".opencode" / "skills" / "rapid-domain-mastery",
    ROOT / ".roo" / "skills" / "rapid-domain-mastery",
    ROOT / ".augment" / "skills" / "rapid-domain-mastery",
    ROOT / ".factory" / "skills" / "rapid-domain-mastery",
    ROOT / ".goose" / "skills" / "rapid-domain-mastery",
    ROOT / ".kiro" / "skills" / "rapid-domain-mastery",
    ROOT / ".github" / "skills" / "rapid-domain-mastery",
    ROOT / ".cline" / "skills" / "rapid-domain-mastery",
    ROOT / ".codex" / "skills" / "rapid-domain-mastery",
]

def sync_tree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)

def main() -> None:
    if not CANON.exists():
        raise SystemExit(f"Canonical skill not found: {CANON}")
    for target in TARGETS:
        target.parent.mkdir(parents=True, exist_ok=True)
        sync_tree(CANON, target)
        print(f"Synced -> {target}")

if __name__ == "__main__":
    main()
