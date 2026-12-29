---
title: "README"
doc-id: "mb-1e7a8e2e"
updated: "2026-12-28"
type: system
aliases: ["mb-1e7a8e2e"]
---
# skills-local

PDLF's own skills, one folder per skill, each holding its `SKILL.md`. A skill here is the source; the installed copy is `~/.config/opencode/skills/{skill}/SKILL.md`, which Claude Code reaches through its link in `~/.claude/skills/`, and `commit-all.sh` copies the source over it whenever they differ. The commit hook never touches a `SKILL.md` file, so its frontmatter stays in the skill form (`name`, `description`) and its paths are written plainly.

| Skill | What it does | Used at |
|---|---|---|
| `pdlf-init` | Starts the orchestrator, Step 1: resumes an unfinished run or takes a new entry point, then runs the run's steps | Step 1 |

Every skill is registered in `C:\mybizz\mybizz-os-docs\os-reference-docs\skills-catalog.md`, with the PDLF steps that use it.
