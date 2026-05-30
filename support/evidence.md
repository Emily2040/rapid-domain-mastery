# Support Evidence

Last refreshed: 2026-05-30

This file records the public evidence behind the support matrix. It is not a substitute for host smoke tests. If a vendor changes its skill discovery behavior, update this file, `support/support-matrix.json`, and the generated docs together.

| Area | Claim supported | Source | Accessed | Repo implication | Risk note |
|---|---|---|---|---|---|
| Agent Skills specification | Skills are directories containing `SKILL.md`; `scripts/`, `references/`, and `assets/` are recognized optional directories. | https://agentskills.io/specification | 2026-05-30 | Keep `.agents/skills/rapid-domain-mastery/SKILL.md` as the canonical portable skill. | Validate with the reference tool when available. |
| Agent Skills best practices | Skills should use progressive disclosure, reusable scripts, templates, validation loops, and concise instructions. | https://agentskills.io/skill-creation/best-practices | 2026-05-30 | Keep `SKILL.md` short and route deeper logic through `references/`, `templates/`, and `scripts/`. | Add real execution examples to prove usefulness. |
| OpenAI Codex | Codex documents Agent Skills support. | https://developers.openai.com/codex/skills | 2026-05-30 | Keep `.agents/skills/rapid-domain-mastery/` and `AGENTS.md`. | Smoke-test current Codex discovery before claiming runtime verification. |
| Claude Code | Claude Code documents skills. | https://code.claude.com/docs/en/skills | 2026-05-30 | Keep `.claude/skills/rapid-domain-mastery/` and `CLAUDE.md`. | `CLAUDE.md` should stay thin and point back to the canonical guidance. |
| GitHub Copilot coding agent | GitHub documents adding agent skills for Copilot. | https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills | 2026-05-30 | Keep `.github/skills/rapid-domain-mastery/`, `.github/instructions/`, and `.github/agents/`. | Needs repository-level smoke test after every path change. |
| Cursor | Cursor announced subagents and skills support in 2.4. | https://cursor.com/changelog/2-4 | 2026-05-30 | Keep `.cursor/rules/rapid-domain-mastery.mdc`; treat skills support as compatibility until smoke-tested. | Downgrade claims if discovery is flaky in current Cursor builds. |
| Manual adapters | Some clients support conventions or prompt-loading but not native Agent Skills discovery. | Local adapter docs in `adapters/` | 2026-05-30 | Keep Aider and Continue documented as manual adapters. | Do not promote manual adapters to native support without vendor docs and smoke tests. |

## Smoke Test Record

No host-specific smoke-test transcripts are committed yet. Before the next broad support claim, add one transcript or checklist per high-priority host showing:

1. the installed file path,
2. the command or UI flow used to start the agent,
3. the prompt that should trigger the skill,
4. the observed evidence that the skill loaded,
5. the date and host version.
