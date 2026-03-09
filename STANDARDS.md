# Standards Strategy

There is **not one single open agent standard** that covers everything cleanly. The portable design in this pack uses a layered model:

## Layer 1 — Persistent guidance
Use repository or workspace guidance files for always-on instructions.

Primary portable choice:
- `AGENTS.md`

Important ecosystem variants:
- `CLAUDE.md`
- `GEMINI.md`
- vendor-specific rule files such as `.cursor/rules/*.mdc`, `.windsurf/rules/*.md`, `.clinerules/*`, `.kiro/steering/*.md`

Use this layer for:
- repo structure
- build/test commands
- recurring conventions
- source-of-truth locations
- warnings about common mistakes

Do **not** stuff huge workflows here. That becomes instruction wallpaper.

## Layer 2 — Portable capabilities
Use **Agent Skills** for reusable, on-demand workflows.

Portable choice:
- `.agents/skills/<skill-name>/SKILL.md`

Common compatible mirrors:
- `.claude/skills/<skill-name>/SKILL.md`
- `.opencode/skills/<skill-name>/SKILL.md`
- `.roo/skills/<skill-name>/SKILL.md`
- `.augment/skills/<skill-name>/SKILL.md`
- `.factory/skills/<skill-name>/SKILL.md`
- `.kiro/skills/<skill-name>/SKILL.md`
- `.goose/skills/<skill-name>/SKILL.md`
- `.github/skills/<skill-name>/SKILL.md`
- `.cline/skills/<skill-name>/SKILL.md`
- `.codex/skills/<skill-name>/SKILL.md`

Use this layer for:
- structured workflows
- domain expertise
- repeatable reasoning procedures
- templates, scripts, and references

## Layer 3 — Tool and data interoperability
Use **MCP** for external tools, data sources, and live systems.

Use MCP when the agent needs:
- search
- databases
- browser control
- issue trackers
- cloud tooling
- document stores
- live docs or APIs

Do not misuse a skill as a fake tool layer. Skills tell the agent *how to think and work*. MCP gives it *what it can access*.

## Layer 4 — Agent-to-agent interoperability
Use **A2A** when separate agents or services need to discover each other and collaborate across boundaries.

This pack is A2A-friendly because it keeps expertise modular and avoids assuming one monolithic host.

## Layer 5 — Client-to-agent interoperability
Use **ACP** when an editor, shell, or host environment needs a clean way to talk to an agent runtime.

This pack does not implement an ACP server. It stays ACP-compatible by using portable files and avoiding product-locked assumptions.

## Design rule

Use the thinnest vendor-specific wrapper possible.

The canonical source of truth in this repository is:

- `AGENTS.md`
- `.agents/skills/rapid-domain-mastery/`

Everything else should be:
- a mirror,
- a shim,
- or an installation note.

That keeps drift under control.
