#!/usr/bin/env python3
"""Validate mirror parity plus audit-specific structural constraints."""
from __future__ import annotations

import hashlib
import csv
import json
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
REQ_REFERENCE_FILES = {
    "00-orchestrator.md",
    "00-routing-and-boundaries.md",
    "10-input-contract.md",
    "20-corpus-audit.md",
    "30-field-cartography.md",
    "40-mental-model-extraction.md",
    "50-debate-cartography.md",
    "60-assumption-mining.md",
    "70-prerequisite-ladder.md",
    "80-diagnostic-question-design.md",
    "90-tutor-loop.md",
    "100-study-sprint-planner.md",
    "110-application-and-transfer.md",
    "120-domain-adapters.md",
    "130-mcp-and-tooling.md",
    "140-output-templates.md",
    "150-quality-gates.md",
    "160-failure-modes.md",
}
REQ_REPO_FILES = {
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "INSTALL-BY-AGENT.md",
    "VERIFIED-SUPPORT-MATRIX.md",
    "support/support-matrix.json",
    "support/support-matrix.csv",
    "support/evidence.md",
    "docs/assets/rapid-domain-mastery-hero.png",
}
REQ_WRAPPER_FILES = {
    ".agent/rules/rapid-domain-mastery.md",
    ".amazonq/rules/rapid-domain-mastery.md",
    ".cursor/rules/rapid-domain-mastery.mdc",
    ".github/copilot-instructions.md",
    ".github/instructions/rapid-domain-mastery.instructions.md",
    ".github/agents/rapid-domain-mastery.agent.md",
    ".goosehints",
    ".kiro/steering/rapid-domain-mastery.md",
    ".windsurf/rules/rapid-domain-mastery.md",
    ".clinerules/rapid-domain-mastery.md",
    ".clinerules/workflows/rapid-domain-mastery.md",
    "adapters/aider/README.md",
    "adapters/aider/CONVENTIONS.md",
    "adapters/continue/README.md",
    "adapters/gemini-cli/INSTALL.md",
    "adapters/openhands/INSTALL.md",
    "adapters/openhands/rapid-domain-mastery.md",
}
IGNORED_MANIFEST_PARTS = {"__pycache__"}
IGNORED_MANIFEST_SUFFIXES = {".pyc", ".pyo"}


def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def tree_manifest(root: Path) -> dict[str, str]:
    manifest: dict[str, str] = {}
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        if any(part in IGNORED_MANIFEST_PARTS for part in path.relative_to(root).parts):
            continue
        if path.suffix in IGNORED_MANIFEST_SUFFIXES:
            continue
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
    references = skill_dir / "references"
    if not references.exists():
        failures.append(f"Missing references/ directory: {skill_dir}")
    else:
        found_refs = {p.name for p in references.iterdir() if p.is_file()}
        missing_refs = sorted(REQ_REFERENCE_FILES - found_refs)
        if missing_refs:
            failures.append(f"Missing reference files in {skill_dir}: {', '.join(missing_refs)}")
    if not (skill_dir / "scripts" / "corpus_inventory.py").exists():
        failures.append(f"Missing scripts/corpus_inventory.py: {skill_dir}")
    return failures


def validate_required_files() -> list[str]:
    failures: list[str] = []
    for rel in sorted(REQ_REPO_FILES | REQ_WRAPPER_FILES):
        if not (ROOT / rel).exists():
            failures.append(f"Missing required file: {rel}")
    return failures


def validate_support_matrix() -> list[str]:
    failures: list[str] = []
    json_path = ROOT / "support" / "support-matrix.json"
    csv_path = ROOT / "support" / "support-matrix.csv"
    if not json_path.exists() or not csv_path.exists():
        return failures

    json_rows = json.loads(json_path.read_text())
    with csv_path.open(newline="") as handle:
        csv_rows = list(csv.DictReader(handle))

    if len(json_rows) != len(csv_rows):
        failures.append(f"Support matrix row-count mismatch: json={len(json_rows)} csv={len(csv_rows)}")
        return failures

    for idx, (json_row, csv_row) in enumerate(zip(json_rows, csv_rows), start=1):
        for key in ("name", "verification_level", "status", "notes"):
            if str(json_row.get(key, "")) != str(csv_row.get(key, "")):
                failures.append(f"Support matrix mismatch row {idx} field {key}: {json_row.get(key)!r} != {csv_row.get(key)!r}")
    return failures


def main() -> None:
    failures: list[str] = []

    failures.extend(validate_required_files())
    failures.extend(validate_support_matrix())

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
