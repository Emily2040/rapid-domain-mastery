#!/usr/bin/env python3
"""Validate mirror parity plus audit-specific structural constraints."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path
import sys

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
ALL_SKILLS = [CANON, *TARGETS]
REQ_TEMPLATE_FILES = {
    "corpus-audit-template.md",
    "debate-map-template.md",
    "field-map-template.md",
    "sprint-plan-template.md",
    "tutor-scorecard.md",
}


def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def tree_manifest(root: Path) -> dict[str, str]:
    manifest: dict[str, str] = {}
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        manifest[str(path.relative_to(root))] = file_hash(path)
    return manifest


def extract_frontmatter(text: str) -> str:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else ""


def has_license(frontmatter: str) -> bool:
    return bool(re.search(r"(?m)^license:\s*.+$", frontmatter))


def validate_skill_dir(skill_dir: Path) -> list[str]:
    failures: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return [f"Missing SKILL.md: {skill_dir}"]
    text = skill_md.read_text()
    if len(text) >= 500:
        failures.append(f"SKILL.md >= 500 chars: {skill_dir} ({len(text)})")
    frontmatter = extract_frontmatter(text)
    if not frontmatter:
        failures.append(f"Missing YAML frontmatter: {skill_dir}")
    elif not has_license(frontmatter):
        failures.append(f"Missing license field: {skill_dir}")
    if (skill_dir / "README.md").exists():
        failures.append(f"Skill-local README.md should not exist: {skill_dir}")
    if (skill_dir / "assets").exists():
        failures.append(f"Unexpected assets/ directory in skill: {skill_dir}")
    templates = skill_dir / "templates"
    if not templates.exists():
        failures.append(f"Missing templates/ directory: {skill_dir}")
    else:
        found = {p.name for p in templates.iterdir() if p.is_file()}
        missing = sorted(REQ_TEMPLATE_FILES - found)
        if missing:
            failures.append(f"Missing template files in {skill_dir}: {', '.join(missing)}")
    if not (skill_dir / "references" / "00-orchestrator.md").exists():
        failures.append(f"Missing references/00-orchestrator.md: {skill_dir}")
    return failures


def main() -> None:
    failures: list[str] = []

    canon_manifest = tree_manifest(CANON)
    for target in TARGETS:
        if not target.exists():
            failures.append(f"Missing target: {target}")
            continue
        target_manifest = tree_manifest(target)
        if canon_manifest != target_manifest:
            failures.append(f"Drift detected: {target}")

    for skill_dir in ALL_SKILLS:
        if skill_dir.exists():
            failures.extend(validate_skill_dir(skill_dir))

    if failures:
        print("Validation failed:")
        for item in failures:
            print(f" - {item}")
        sys.exit(1)

    print("Validation passed: mirrored skill trees match canonical and audit checks passed.")


if __name__ == "__main__":
    main()
