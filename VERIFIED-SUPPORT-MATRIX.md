# Verified Support Matrix

This matrix was refreshed on **2026-03-09**.

It deliberately separates three buckets:

1. **official-docs** — confirmed in the vendor's own documentation
2. **official-docs-plus-ecosystem-name** — core behavior confirmed in official docs, but one client name comes from the Agent Skills directory branding
3. **agent-skills-directory** — listed by the Agent Skills directory, but not independently verified against vendor docs in this pass

Do not flatten those buckets into one blob. That is how people end up confidently wrong on the internet, which is a weird hobby.

| Agent / client | Verification | Support status | Persistent guidance | Skills path / mechanism | MCP | Custom agents / subagents | Notes |
|---|---|---|---|---|---:|---:|---|
| OpenAI Codex | official-docs | native | AGENTS.md | .agents/skills/<name>/SKILL.md, .codex/skills/<name>/SKILL.md | True | True | Use AGENTS.md for durable repo guidance and Agent Skills for on-demand workflows. |
| Anthropic Claude Code | official-docs | native | CLAUDE.md | .claude/skills/<name>/SKILL.md | True | True | Claude Code natively supports skills and persistent project memory via CLAUDE.md. |
| Google Antigravity | official-docs | native-with-manual-install | .agent/rules/*.md, ~/.gemini/GEMINI.md | Install via /skills or skills.sh | True | True | Antigravity supports rules, skills, and MCP. Manual skill install is safer than hardcoding an unverified project path. |
| Google Gemini CLI | official-docs | native-with-manual-install | GEMINI.md, AGENTS.md via context.fileName config | Install via gemini skills list / /skills / skills.sh | True | False | Gemini CLI has first-class context files and skill discovery commands; the stable project skill path is less clearly documented than the command-driven flow. |
| GitHub Copilot (coding agent / CLI / agent mode) | official-docs | native | AGENTS.md, .github/copilot-instructions.md, .github/instructions/*.instructions.md | .github/skills/<name>/SKILL.md | True | True | Copilot also supports custom agents via .github/agents/*.agent.md. |
| Cursor | official-docs | native-via-compatible-layout | .cursor/rules/*.mdc, AGENTS.md via compatibility | .claude/skills/<name>/SKILL.md, .agents/skills/<name>/SKILL.md (compatibility) | True | True | Cursor supports its own rules format and also loads compatible skill directories. |
| OpenCode | official-docs | native | AGENTS.md, ~/.config/opencode/AGENTS.md, CLAUDE.md fallback | .opencode/skills/<name>/SKILL.md, .claude/skills/<name>/SKILL.md, .agents/skills/<name>/SKILL.md | True | True | OpenCode supports both native and compatibility skill locations. |
| Windsurf | official-docs | native-with-manual-install | AGENTS.md, .windsurf/rules/*.md | Skills supported; use UI/manual import or compatible install flow | True | True | Windsurf clearly documents AGENTS.md, rules, workflows, skills, and MCP. |
| Kiro | official-docs | native | .kiro/steering/*.md | .kiro/skills/<name>/SKILL.md, import from local folder or GitHub | True | True | Kiro also has Powers, which are broader bundles of steering, validation, and MCP. |
| Cline | official-docs | native | .clinerules/, .clinerules/workflows/ | .cline/skills/<name>/SKILL.md | True | True | Cline documents explicit project and global storage for rules, workflows, and skills. |
| Roo Code | official-docs | native | Rules/modes configuration | .roo/skills/<name>/SKILL.md, .agents/skills/<name>/SKILL.md | True | True | Roo Code follows the Agent Skills format with project, global, and mode-specific locations. |
| Augment | official-docs | native | AGENTS.md, CLAUDE.md | .augment/skills/<name>/SKILL.md, .claude/skills/<name>/SKILL.md | True | True | Augment auto-loads skills from native and Claude-compatible locations. |
| Goose | official-docs | native | .goosehints, persistent instructions | .goose/skills/<name>/SKILL.md, .agents/skills/<name>/SKILL.md, .claude/skills/<name>/SKILL.md | True | True | Goose explicitly documents compatibility with Agent Skills and Claude-compatible locations. |
| OpenHands | official-docs | native-but-different-skill-format | AGENTS.md | .agents/skills/*.md (OpenHands skill files) | True | True | OpenHands uses always-on AGENTS.md plus on-demand skill files in a different format than folder-based Agent Skills. |
| Factory / Droid | official-docs-plus-ecosystem-name | native | Agent/rule files in Factory ecosystem | .factory/skills/<name>/SKILL.md | True | True | Factory documents skills and plugins; the Agent Skills directory refers to this ecosystem as Droid. |
| Amazon Q Developer / Q CLI (legacy transition) | official-docs | manual-legacy | .amazonq/rules/*.md | No current native Agent Skills flow verified in this pass; prefer Kiro migration | True | True | Q CLI transitioned into Kiro CLI. Keep only a legacy compatibility note unless you still operate Q. |
| Continue | official-docs | manual | No native AGENTS.md/Agent Skills support verified | Manual prompt adapter only | True | False | Continue clearly supports MCP-driven tool use in Agent mode, but native skills/AGENTS support was not confirmed in this pass. |
| Aider | official-docs | manual | CONVENTIONS.md via /read or aider config | Manual conventions adapter only | False | False | Aider supports conventions files and configuration, but native Agent Skills/AGENTS integration was not confirmed in this pass. |
| AMP | agent-skills-directory | directory-listed | Unknown in this pass | Agent Skills directory advertises support | None | None | Listed by skills.sh as a compatible client, not independently verified here. |
| ClawdBot | agent-skills-directory | directory-listed | Unknown in this pass | Agent Skills directory advertises support | None | None | Listed by skills.sh as a compatible client, not independently verified here. |
| Kilo | agent-skills-directory | directory-listed | Unknown in this pass | Agent Skills directory advertises support | None | None | Listed by skills.sh as a compatible client, not independently verified here. |
| Trae | agent-skills-directory | directory-listed | Unknown in this pass | Agent Skills directory advertises support | None | None | Listed by skills.sh as a compatible client, not independently verified here. |
| VS Code (generic skills client listing) | agent-skills-directory | directory-listed | Varies by extension/provider | Agent Skills directory advertises support | None | None | Treat this as an ecosystem indicator, not a single official implementation. |
