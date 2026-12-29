---
title: "config"
doc-id: "mb-dea37a55"
updated: "2026-12-28"
type: system
tags: ["PDLF", "database"]
aliases: ["mb-dea37a55"]
---
# PDLF System Configuration

The non-secret configuration of PDLF. No secret is written in any PDLF document.

---

## PostgreSQL Ledger

Database `pdlf` on the Windows PostgreSQL 15 server, port 5433, role `pdlf_agent`. Where the password is held (no agent reads it), the connection method, the WSL bridge and the tables are set in [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger|Spec: Postgres Ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md).

## Paths

| Setting | Path | Notes |
|---|---|---|
| PDLF home | `/mnt/c/pdlf/` | The app factory and the PDLF library |
| App factory | `/mnt/c/pdlf/app-factory/` | One folder per phase; each step's five files |
| Templates | `/mnt/c/pdlf/pdlf-library/templates-local/` | Step Receipt, self-test checklist, pre-project files |
| Global library | `/mnt/c/dev/project-library-global/` | Read directly, never copied |

## Claude Code

| Setting | Value |
|---|---|
| Project configuration | None: PDLF has no settings of its own. Every run starts in the project's Claude Code workspace, `/home/dev-p/claude-workspace/Projects-<name>`, under the global `CLAUDE.md` and settings and the workspace's settings |
| Orchestrator skill | `pdlf-init`: source `C:\pdlf\pdlf-library\skills-local\pdlf-init\SKILL.md`, installed at `~/.config/opencode/skills/pdlf-init/SKILL.md` and reached by Claude Code through the link `~/.claude/skills/pdlf-init`; `commit-all.sh` keeps the installed copy current |

## GStack

| Setting | Value |
|---|---|
| Binary path | `/home/dev-p/.claude/skills/gstack/bin/` |
| Project name | `sassycomapp-pdlf`, from the GitHub repository |
| GStack home | `~/.gstack/projects/sassycomapp-pdlf/` |

## GBrain

| Setting | Value |
|---|---|
| PDLF's source | `pdlf`, covering `/mnt/c/pdlf` |
| The global library's source | `default`, covering `/mnt/c/dev/project-library-global` |
| Each project's source | `{slug}-project-library`, covering its project library |
| Federation | Every documentation source is federated, so one search covers all of them |
| Application code | Never a GBrain source; agents read it directly, and Graphify answers questions about it |
| Database | GBrain's own PostgreSQL in WSL, `localhost:5432`, database `gbrain` |

The list of every repository and its GBrain source is [[[mybizz-os-docs:os-reference-docs/repo-organization|Repo Organization]]](C:/mybizz/mybizz-os-docs/os-reference-docs/repo-organization.md).

## Links

- **Uses:** [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (the ledger); [[[mybizz-os-docs:os-reference-docs/repo-organization]]](C:/mybizz/mybizz-os-docs/os-reference-docs/repo-organization.md) (repositories).
- **Topics:** PDLF; database.
