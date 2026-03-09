# Repository Purpose

This repository packages a **portable, source-heavy learning workflow** for AI coding agents.

The core capability is `rapid-domain-mastery`, a reusable skill for:
- corpus audit
- field mapping
- mental model extraction
- debate mapping
- assumption mining
- prerequisite planning
- diagnostic questioning
- oral-exam tutoring
- compressed study sprints

## Source of truth

Treat these as canonical:

- `AGENTS.md`
- `.agents/skills/rapid-domain-mastery/`
- `support/support-matrix.json`

All vendor-specific wrappers should stay semantically aligned with the canonical skill.

## How to work in this repo

1. Prefer editing the canonical skill under `.agents/skills/rapid-domain-mastery/`.
2. After semantic changes, sync mirrored skill folders.
3. Do not silently change behavior in one wrapper and not the others.
4. Keep wrappers thin. They should adapt placement and host format, not rewrite the workflow.
5. Keep support claims conservative. If vendor docs are unclear, mark the adapter as manual or compatibility-based.

## Guidance for agents

When asked to improve this pack:
- first update the canonical skill
- then update references, templates, and validation scripts
- then update wrappers
- then update the support matrix

When asked whether a client is supported:
- check `VERIFIED-SUPPORT-MATRIX.md`
- distinguish official-docs vs directory-listed vs manual
- never claim that one file layout works everywhere if the docs do not say that

## Editing rule

Do not turn `AGENTS.md` into a giant workflow dump.
Persistent guidance belongs here.
Deep procedures belong in the skill.
