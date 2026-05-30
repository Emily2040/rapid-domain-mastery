#!/usr/bin/env python3
"""Sync the canonical skill directory into mirrored agent-specific locations."""
from __future__ import annotations

import argparse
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

def assert_safe_target(dst: Path) -> None:
    root = ROOT.resolve()
    resolved = dst.resolve(strict=False)
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise SystemExit(f"Refusing to sync outside repository: {dst}") from exc
    if resolved == root:
        raise SystemExit("Refusing to sync into repository root")
    if resolved == CANON.resolve(strict=False):
        raise SystemExit("Refusing to overwrite canonical skill source")


def sync_tree(src: Path, dst: Path, *, dry_run: bool) -> None:
    assert_safe_target(dst)
    action = "Would sync" if dry_run else "Synced"
    if dry_run:
        print(f"{action} -> {dst}")
        return
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
    print(f"{action} -> {dst}")

def main() -> None:
    parser = argparse.ArgumentParser(description="Sync canonical skill files into mirrored agent directories.")
    parser.add_argument("--dry-run", action="store_true", help="Print sync targets without modifying files.")
    args = parser.parse_args()

    if not CANON.exists():
        raise SystemExit(f"Canonical skill not found: {CANON}")
    for target in TARGETS:
        target.parent.mkdir(parents=True, exist_ok=True)
        sync_tree(CANON, target, dry_run=args.dry_run)

if __name__ == "__main__":
    main()
