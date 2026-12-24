---
title: "a01-config"
doc-id: "mb-0aff45b8"
updated: "2026-12-25"
---
# Step 1 — Orchestrator: Configuration

The fixed values of Step 1. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-a-init/a01-reference|Step 1 Reference]]](C:/pdlf/app-factory/phase-a-init/a01-reference.md). What the step is and why: [[[pdlf:app-factory/phase-a-init/a01-explainer|Step 1 Explainer]]](C:/pdlf/app-factory/phase-a-init/a01-explainer.md). What it must prove: [[[pdlf:app-factory/phase-a-init/a01-test-spec|Step 1 Test Specification]]](C:/pdlf/app-factory/phase-a-init/a01-test-spec.md).

## Identity

| Item | Value |
|---|---|
| Step | 1, Orchestrator |
| Phase | A, Init |
| Carried out by | Claude Code, through the skill `pdlf-init` |
| Started by | David, with `/pdlf-init` |
| Gate | None of its own; it stops at every gate of the steps it runs |
| BFT level | None for itself; each step at its own level; every gate Full |
| Sentinel scrutiny | None for itself; each step at its own scrutiny |

## Where it runs

| Item | Value |
|---|---|
| Session started in | The project's Claude Code workspace, `/home/dev-p/claude-workspace/Projects-<name>` (`Projects-CS`, `Projects-FDA`, `Projects-Ecom`, `Projects-Subs`, `Projects-Mgmt`), whose `.claude/settings.local.json` fences writes to the project folder ([[[mybizz-config-docs:claude-code/claude-code-config]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-config.md)) |
| The working folder | Every file of the project is written through its real path: `/mnt/c/dev/dev-{slug}/{slug}-project-library/...`, `/mnt/c/dev/dev-{slug}/{slug}-app{n}/...`. The sandbox allows writes in the project folder; a write anywhere else asks David |
| The slug | The project folder the workspace settings add, `/mnt/c/dev/dev-{slug}`, without `dev-`: lowercase letters, digits and hyphens only |
| A new project | David first creates the workspace `Projects-<name>` with its run settings and proves it with the governance proof test |
| PDLF | `/mnt/c/pdlf`, read only |
| Claude Code session | One new session per step: the run resumes from the ledger, so a session never carries an earlier step's history |
| Claude Code controls | `~/.claude/settings.json`, the workspace's `settings.local.json`, and `~/.claude/CLAUDE.md`; PDLF has no settings of its own |
| Skill source | `C:\pdlf\pdlf-library\skills-local\pdlf-init\SKILL.md` |
| Skill installed | `~/.config/opencode/skills/pdlf-init/SKILL.md`, reached by Claude Code through the link `~/.claude/skills/pdlf-init`; `commit-all.sh` copies the source over it when they differ |
| Ledger | Database `pdlf`, port 5433, always through `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "<SQL>"`, which signs in as `pdlf_agent` and runs outside the sandbox ([[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger\|Spec: Postgres Ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md)). No other method; no password is ever looked for |

## The built phases

The orchestrator runs only the steps of these phases. A run that reaches a step of any other phase pauses there.

| Phase | Steps | Built |
|---|---|---|
| A, Init | 1 to 10 | Yes |
| B, Discover and Define | 11, 12, 14, 15, 16 | Yes |
| C, Design and Plan | 17 to 23, 26 | Yes |
| D, Scaffold and Assemble | 31 to 34 | Yes |
| E, Build and Verify | 35, 35A, 40, 40B, 36, 37, 38, 38A, 39 | Yes |
| F, Ship and Monitor | 41, 42, 42A, 43 to 46 | Yes |

## The entry points

| Entry | Name | App | Run | Health check first | Route |
|---|---|---|---|---|---|
| 02 | `new-app-no-context` | 1 | `app1` | No | Application |
| 03 | `new-app-with-context` | 1 | `app1` | No | Application |
| 04 | `add-feature-main-app` | 1 | the feature slug | Yes | Feature |
| 05 | `update-main-app` | 1 | the update slug | Yes | Feature, when the update changes what the app does; otherwise Update |
| 06 | `compile-master-template` | 2 | `app2` | Yes | Release |
| 07 | `create-client-template` | 3 | `app3` | Yes | Client template |
| 08 | `create-management-app` | 5 | `mgmt` | Yes, except Mgmt's first entry | Management app |
| 09 | `add-feature-management-app` | 3 or 5 | the feature slug | Yes | Feature |
| 10 | `update-management-app` | 3 or 5 | the update slug | Yes | Feature, when the update changes what the app does; otherwise Update |

Each entry point's questions and values are in its own configuration, `a{nn}-config.md`.

**Mgmt's first entry** is entry 08 while the slug `mb-5-mgmt` has no `projects` row. David is asked the project's name and mode, the `projects` row is written, no health check runs at the entry, and Step 11 sets up the project library and runs the health check at its end.

## The routes

Every run follows one route: its steps, in this order. A phase not yet built is listed by its name only; its steps are added here when it is built.

| Route | Steps, in order |
|---|---|
| Application | 11, 12, 14, 15, 16 (gate `domain-locked`), 17, 18, 19, 20, 21 (gate `concept-locked`), 22, 23, 26 (gate `screens-approved`), 31, 32, 33, 34 (gate `architecture-verified`), then for each ticket in build order 35, 35A, 40, 40B, 36, 37, 38, 38A, 39 (gate `build-verified` for the ticket), then 41, 42, 42A, 43, 44 (gate `production-released`), 45, 46 (gate `released`) |
| Management app | 11, 12, 14, 15, 16 (gate `domain-locked`), 17, 18, 19, 20, 21 (gate `concept-locked`), 22, 23, 26 (gate `screens-approved`), 31, 32, 33, 34 (gate `architecture-verified`), then for each ticket in build order 35, 35A, 40, 40B, 36, 37, 38, 38A, 39 (gate `build-verified` for the ticket), then 41, 42, 42A, 43 (each of 42 to 43 recorded `skipped`), 44 (gate `production-released`), 45, 46 (gate `released`) |
| Client template | 11, then Phase G |
| Feature | 12, 14, 15, 16 (gate `domain-locked`), 17, 18, 19, 20, 21 (gate `concept-locked`), 22, 23, 26 (gate `screens-approved`), 31, 32, 33, 34 (gate `architecture-verified`), then for each ticket in build order 35, 35A, 40, 40B, 36, 37, 38, 38A, 39 (gate `build-verified` for the ticket), then 41, 42, 42A, 43, 44 (gate `production-released`), 45, 46 (gate `released`) |
| Update | The step David names at the entry, then every later step of the Application route |
| Release | 41, 42, 42A, 43, 44 (gate `production-released`), 45, 46 (gate `released`) |

## The dependencies

A step runs only when every step it depends on is `complete` or `skipped`, and every gate before it in the route is passed for the run.

| Step | Depends on |
|---|---|
| 11 | The run's entry-point row |
| 12 | Step 11 of the app worked on (run `app{n}`); for a Feature or Update run, also the gate `domain-locked` passed for that app's run `app{n}` |
| 14 | Step 12 of the run |
| 15 | Steps 12 and 14 of the run |
| 16 | Step 15 of the run |
| 17 | Step 16 of the run, and the gate `domain-locked` passed for the run |
| 18 | Step 17 of the run |
| 19 | Step 18 of the run |
| 20 | Step 19 of the run |
| 21 | Step 20 of the run |
| 22 | Step 21 of the run, and the gate `concept-locked` passed for the run |
| 23 | Step 22 of the run |
| 26 | Step 23 of the run |
| 31 | Step 26 of the run, and the gate `screens-approved` passed for the run |
| 32 | Step 31 of the run |
| 33 | Step 32 of the run |
| 34 | Step 33 of the run |
| 35 | Step 34 of the run and the gate `architecture-verified` passed; for every ticket after the first, Step 39 of the previous ticket and its gate `build-verified` passed |
| 35A | Step 35 of the ticket |
| 40 | Step 35A of the ticket |
| 40B | Step 40 of the ticket |
| 36 | Step 40B of the ticket |
| 37 | Step 36 of the ticket |
| 38 | Step 37 of the ticket |
| 38A | Step 38 of the ticket |
| 39 | Step 38A of the ticket |
| 41 | Step 39 of the run's last ticket and its gate `build-verified` passed; for the Release route, the entry |
| 42 | Step 41 |
| 42A | Step 42 |
| 43 | Step 42A |
| 44 | Step 43, and no open finding in `triage_findings` for the run |
| 45 | Step 44 and the gate `production-released` passed |
| 46 | Step 45 |

## The gates in the built phases

| Gate | At step | David's command |
|---|---|---|
| `domain-locked` | 16 | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} domain-locked {run}` |
| `concept-locked` | 21 | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} concept-locked {run}` |
| `screens-approved` | 26 | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} screens-approved {run}` |
| `architecture-verified` | 34 | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} architecture-verified {run}` |
| `build-verified` | 39, once per ticket | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} build-verified {run} {ticket}` |
| `production-released` | 44 | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} production-released {run}` |
| `released` | 46 | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} released {run}` |

Reopening a passed gate, for the re-run of [[[pdlf:app-factory/phase-a-init/a01-reference|Step 1 Reference]]](C:/pdlf/app-factory/phase-a-init/a01-reference.md) section 6: `bash /mnt/c/mybizz/scripts/pdlf-gate.sh reopen {slug} {gate} {run} "{reason}"` (for `build-verified`, the ticket follows the run).

## The resume check

| Ledger state of a run | What the orchestrator does |
|---|---|
| The run's name holds `-retired-` | Retired: never offered, never resumed, never re-run |
| The entry row is `complete`, and a step of the route has no row, or a row that is not `complete` or `skipped` | Unfinished: offer to continue it at the first such step |
| That step's row is `in_progress` | Offer to start that step again from its beginning; files an earlier attempt wrote are kept and checked, never overwritten without David's permission |
| That step's row is `blocked` | Present its `blockers` as a deviation; David decides |
| That step's phase is not built | Paused: report the run and the step; do not offer it |
| The run is in Phase E | Unfinished: offer to continue at the first ticket, in build order, without `build-verified`, at its first step that is not `complete` or `skipped` |
| Every step of the route is `complete` or `skipped` | Finished: not offered |

## Retiring a run

| Item | Value |
|---|---|
| Retired name | `{run}-retired-{id}`, where `{id}` is the `id` of the run's entry-point row |
| Statement | `UPDATE steps SET run = '{run}-retired-{id}' WHERE project_slug = '{slug}' AND run = '{run}'` |

## The entry record

Written by the entry point into the `inputs_used` of its own `steps` row, as JSON. Every step of the run reads it from there.

| Field | Value |
|---|---|
| `entry_point` | `02` to `10` |
| `route` | `application`, `management-app`, `client-template`, `feature`, `update` or `release` |
| `app_number` | 1, 2, 3 or 5 |
| `run` | `app1`, `app2`, `app3`, `mgmt`, or the feature or update slug |
| `statement` | For a feature or an update: David's statement of it, in his words; otherwise `null` |
| `start_step` | For an Update run: the step David names; otherwise the route's first step |
| `fault` | For an update: `true` when it corrects a fault; otherwise `false` |
| `existing_apps` | For entries 03, 07 and 08: the app numbers that already exist; otherwise `null` |
| `library_documents` | For entry 03: the documents already in `{slug}-project-library`, as David confirmed them; otherwise `null` |
| `reference_platform` | For entry 03: the reference platform's name and where its material is kept now; otherwise `null` |

## Ledger values

| Row | Column | Value |
|---|---|---|
| `projects` (entries 02 and 03, and Mgmt's first entry) | `slug`, `project_name`, `mode` | The slug from the folder; the name and the mode (`full` or `test`) from David |
| Entry-point `steps` row | `step_number` | `02` to `10` |
| | `sort_order` | 2 to 10 |
| | `phase` | `A` |
| | `run`, `app_number` | From the entry record |
| | `step_type` | `skill` |
| | `skill_family` | `claude-code` |
| | `skill_name` | `pdlf-init` |
| | `inputs_used` | The entry record |
| | `status` | `complete` |
| | `artifact_path` | `pdlf-outputs\a{nn}\{slug}-a{nn}-{run}-receipt.md` |

## Outputs of an entry point

| Output | Where |
|---|---|
| Health check report (entries 04 to 10) | `{slug}-project-library\pdlf-outputs\a{nn}\{slug}-a{nn}-{run}-health-check.md` |
| Test results | `{slug}-project-library\pdlf-outputs\a{nn}\{slug}-a{nn}-{run}-checks.xml` (JUnit XML, `ts-method` section 5) |
| Step Receipt | `{slug}-project-library\pdlf-outputs\a{nn}\{slug}-a{nn}-{run}-receipt.md` |

For entries 02 and 03 the project library does not exist yet when the entry is taken: Step 11 writes their receipt and test results from the entry row once it has made the library.

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `pdlf-init` | Starting the orchestrator |
| [[[pdlf:pdlf-library/operating-procedures/sop-health-check\|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) | The health check of entries 04 to 10 |
| `writing-for-agents` | Writing or changing `pdlf-init`'s `SKILL.md` |
| `pdlf-gate.sh` | David's record of a gate's approval; never run by the agent |
