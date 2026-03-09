# OpenHands installation

OpenHands uses:
- always-on `AGENTS.md`
- on-demand skill files in `.agents/skills/*.md`

Because this repository already uses `.agents/skills/rapid-domain-mastery/` for the **folder-based Agent Skills standard**, the OpenHands adapter is stored separately to avoid path collision.

## Recommended setup

1. Keep the canonical portable skill in:
   - `.agents/skills/rapid-domain-mastery/`
2. Copy this file to your OpenHands skills directory as:
   - `.agents/skills/rapid-domain-mastery.md`
3. Keep `AGENTS.md` at the repository root

This gives you:
- portable Agent Skills compatibility
- OpenHands-native skill triggers
