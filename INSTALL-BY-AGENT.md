# Install by Agent

## OpenAI Codex

**Support status:** native

**Persistent guidance**
- AGENTS.md

**Skill mechanism**
- .agents/skills/<name>/SKILL.md; .codex/skills/<name>/SKILL.md

**Notes**
- Use AGENTS.md for durable repo guidance and Agent Skills for on-demand workflows.

## Anthropic Claude Code

**Support status:** native

**Persistent guidance**
- CLAUDE.md

**Skill mechanism**
- .claude/skills/<name>/SKILL.md

**Notes**
- Claude Code natively supports skills and persistent project memory via CLAUDE.md.

## Google Antigravity

**Support status:** native-with-manual-install

**Persistent guidance**
- .agent/rules/*.md; ~/.gemini/GEMINI.md

**Skill mechanism**
- Install via /skills or skills.sh

**Notes**
- Antigravity supports rules, skills, and MCP. Manual skill install is safer than hardcoding an unverified project path.

## Google Gemini CLI

**Support status:** native-with-manual-install

**Persistent guidance**
- GEMINI.md; AGENTS.md via context.fileName config

**Skill mechanism**
- Install via gemini skills list / /skills / skills.sh

**Notes**
- Gemini CLI has first-class context files and skill discovery commands; the stable project skill path is less clearly documented than the command-driven flow.

## GitHub Copilot (coding agent / CLI / agent mode)

**Support status:** native

**Persistent guidance**
- AGENTS.md; .github/copilot-instructions.md; .github/instructions/*.instructions.md

**Skill mechanism**
- .github/skills/<name>/SKILL.md

**Notes**
- Copilot also supports custom agents via .github/agents/*.agent.md.

## Cursor

**Support status:** native-via-compatible-layout

**Persistent guidance**
- .cursor/rules/*.mdc; AGENTS.md via compatibility

**Skill mechanism**
- .claude/skills/<name>/SKILL.md; .agents/skills/<name>/SKILL.md (compatibility)

**Notes**
- Cursor supports its own rules format and also loads compatible skill directories.

## OpenCode

**Support status:** native

**Persistent guidance**
- AGENTS.md; ~/.config/opencode/AGENTS.md; CLAUDE.md fallback

**Skill mechanism**
- .opencode/skills/<name>/SKILL.md; .claude/skills/<name>/SKILL.md; .agents/skills/<name>/SKILL.md

**Notes**
- OpenCode supports both native and compatibility skill locations.

## Windsurf

**Support status:** native-with-manual-install

**Persistent guidance**
- AGENTS.md; .windsurf/rules/*.md

**Skill mechanism**
- Skills supported; use UI/manual import or compatible install flow

**Notes**
- Windsurf clearly documents AGENTS.md, rules, workflows, skills, and MCP.

## Kiro

**Support status:** native

**Persistent guidance**
- .kiro/steering/*.md

**Skill mechanism**
- .kiro/skills/<name>/SKILL.md; import from local folder or GitHub

**Notes**
- Kiro also has Powers, which are broader bundles of steering, validation, and MCP.

## Cline

**Support status:** native

**Persistent guidance**
- .clinerules/; .clinerules/workflows/

**Skill mechanism**
- .cline/skills/<name>/SKILL.md

**Notes**
- Cline documents explicit project and global storage for rules, workflows, and skills.

## Roo Code

**Support status:** native

**Persistent guidance**
- Rules/modes configuration

**Skill mechanism**
- .roo/skills/<name>/SKILL.md; .agents/skills/<name>/SKILL.md

**Notes**
- Roo Code follows the Agent Skills format with project, global, and mode-specific locations.

## Augment

**Support status:** native

**Persistent guidance**
- AGENTS.md; CLAUDE.md

**Skill mechanism**
- .augment/skills/<name>/SKILL.md; .claude/skills/<name>/SKILL.md

**Notes**
- Augment auto-loads skills from native and Claude-compatible locations.

## Goose

**Support status:** native

**Persistent guidance**
- .goosehints; persistent instructions

**Skill mechanism**
- .goose/skills/<name>/SKILL.md; .agents/skills/<name>/SKILL.md; .claude/skills/<name>/SKILL.md

**Notes**
- Goose explicitly documents compatibility with Agent Skills and Claude-compatible locations.

## OpenHands

**Support status:** native-but-different-skill-format

**Persistent guidance**
- AGENTS.md

**Skill mechanism**
- .agents/skills/*.md (OpenHands skill files)

**Notes**
- OpenHands uses always-on AGENTS.md plus on-demand skill files in a different format than folder-based Agent Skills.

## Factory / Droid

**Support status:** native

**Persistent guidance**
- Agent/rule files in Factory ecosystem

**Skill mechanism**
- .factory/skills/<name>/SKILL.md

**Notes**
- Factory documents skills and plugins; the Agent Skills directory refers to this ecosystem as Droid.

## Amazon Q Developer / Q CLI (legacy transition)

**Support status:** manual-legacy

**Persistent guidance**
- .amazonq/rules/*.md

**Skill mechanism**
- No current native Agent Skills flow verified in this pass; prefer Kiro migration

**Notes**
- Q CLI transitioned into Kiro CLI. Keep only a legacy compatibility note unless you still operate Q.

## Continue

**Support status:** manual

**Persistent guidance**
- No native AGENTS.md/Agent Skills support verified

**Skill mechanism**
- Manual prompt adapter only

**Notes**
- Continue clearly supports MCP-driven tool use in Agent mode, but native skills/AGENTS support was not confirmed in this pass.

## Aider

**Support status:** manual

**Persistent guidance**
- CONVENTIONS.md via /read or aider config

**Skill mechanism**
- Manual conventions adapter only

**Notes**
- Aider supports conventions files and configuration, but native Agent Skills/AGENTS integration was not confirmed in this pass.
