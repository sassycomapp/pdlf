---
title: "a01-config"
doc-id: "mb-0aff45b8"
updated: "2026-12-26"
---
# Step 1 — Orchestrator: Configuration

The fixed values of Step 1, and the one home of the names, routes, dependencies, waits, resume check and entry record that every step relies on. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-a-init/a01-reference|Step 1 Reference]]](C:/pdlf/app-factory/phase-a-init/a01-reference.md). What the step is and why: [[[pdlf:app-factory/phase-a-init/a01-explainer|Step 1 Explainer]]](C:/pdlf/app-factory/phase-a-init/a01-explainer.md). What it must prove: [[[pdlf:app-factory/phase-a-init/a01-test-spec|Step 1 Test Specification]]](C:/pdlf/app-factory/phase-a-init/a01-test-spec.md).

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
| The working folder | Every file of the project is written through its real path: `/mnt/c/dev/dev-{slug}/{slug}-project-library/...`, `/mnt/c/dev/dev-{slug}/{app}/...`. The sandbox allows writes in the project folder; a write anywhere else asks David |
| The slug | The project folder the workspace settings add, `/mnt/c/dev/dev-{slug}`, without `dev-`: lowercase letters, digits and hyphens only |
| A new project | David first creates `C:\dev\dev-{slug}\{slug}-app1\`, runs `git init` in it, creates the workspace `Projects-<name>` with its run settings and proves it with the governance proof test |
| PDLF | `/mnt/c/pdlf`, read only |
| Claude Code session | One new session per step: the run resumes from the ledger, so a session never carries an earlier step's history. The one exception is the ticket run, from Step 35 to the gate of Step 39 ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline\|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), The Ticket Run) |
| Claude Code controls | `~/.claude/settings.json`, the workspace's `settings.local.json`, and `~/.claude/CLAUDE.md`; PDLF has no settings of its own |
| Skill source | `C:\pdlf\pdlf-library\skills-local\pdlf-init\SKILL.md` |
| Skill installed | `~/.config/opencode/skills/pdlf-init/SKILL.md`, reached by Claude Code through the link `~/.claude/skills/pdlf-init`; `commit-all.sh` copies the source over it when they differ |
| Ledger | Database `pdlf`, port 5433, always through `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "<SQL>"`, which signs in as `pdlf_agent` and runs outside the sandbox ([[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger\|Spec: Postgres Ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md)). No other method; no password is ever looked for |
| The apps | [[[default:specifications-global/spec-five-app-architecture-model\|Five-App Architecture Model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md): the app each entry works on |

## Session settings

At the start of every session, as soon as the step or entry is known and before its files are read, the agent sets its own session to the values of this table. The values are fixed here for each step; the agent never chooses others.

| Setting | Tool | Value |
|---|---|---|
| Model | `set_session_model`, with `session_id` `self` | **Main** is `claude-opus-5-6`; **Light** is `claude-sonnet-5-6` |
| Effort | `set_session_effort`, with `session_id` `self` | As the table below |
| Permission mode | `set_session_permission_mode`, with `session_id` `self` | `acceptEdits`, for every step |

| Entry or step | Model | Effort | Why |
|---|---|---|---|
| 02, 03, 06, 07, 08 | Light | medium | A few fixed questions and one record |
| 04, 05, 09, 10 | Main | medium | Judges fault or feature, and finds a fault's cause |
| 11 | Main | medium | Refiles a project's documents and sets its security ground |
| 12, 14, 15, 16 | Main | high | Every later step rests on these decisions |
| 17 | Main | medium | Turns the data design into tables |
| 18, 33 | Light | medium | A pull and its fixed checks |
| 19, 20, 22, 23, 26 | Main | medium | Design work inside decisions already locked |
| 21, 34 | Main | high | Audits everything before a gate |
| 31 | Main | high | Plans every module and function |
| 32 | Light | medium | Creates empty stubs from an exact plan |
| 35 to 40B, one ticket | Main | medium | Code, tests and reviews. One setting, because a ticket is one session; its helpers use the same model |
| 41, 42, 42A, 44, 46 | Main | medium | Release work, where a mistake reaches clients |
| 43, 45 | Light | medium | Fixed checks of a running app |
| 47, 50, 51 | Main | medium | Builds and joins parts from a fixed design |
| 48, 49, 52 | Main | high | The image, the platform and the launch conditions, which every client depends on |

- **The tools** belong to the Claude app and are loaded with ToolSearch: `select:mcp__ccd_session_mgmt__get_session,mcp__ccd_session_mgmt__set_session_model,mcp__ccd_session_mgmt__set_session_effort,mcp__ccd_session_mgmt__set_session_permission_mode`.
- **Read first.** `get_session` with `self` shows the present model, effort and permission mode. Only what differs is set. The model comes before the effort, because the efforts on offer depend on the model.
- **David's click.** The app shows David a card for a change of the session's model or effort, and for a permission mode that asks less than the present one. This table is David's standing request for the change; the click is the app's own protection.
- **Check.** `get_session` again shows the three values. Then the step begins.
- **Not possible.** Where a tool is missing, a value is refused or David declines, the agent names the value to choose in the app's own menu, and waits. It never goes on with another model, and never picks one itself.

## Names

| Name | Value |
|---|---|
| `{app}` | The app's folder and repository: `{slug}-app1`, `{slug}-app3`, or `mb-5-mgmt` |
| `{app-run}` | The app's own run: `app1`, or `mgmt` for Mgmt |
| `{run}` | `app1`, `app3`, `mgmt`, `app2-1`, `app2-2` and so on for Release runs, or the short name of a feature or correction |
| `{ticket}` | The ticket's file name without `.md`: `{nn}-f-nnn-{name}`, or `{nn}-f-nnn-{part}-{name}` |
| `{app2_package}` | App 2's own package name |
| The app's documents | As "The app's documents", below |

Mgmt is recognised by `app_number` 5, never by the run's name alone.

## Run names

| Run | How it is named |
|---|---|
| Fixed | `app1` (entries 02 and 03), `app3` (entry 07), `mgmt` (entry 08) |
| Release | `app2-{n}`: `{n}` is the next number no `steps` row of the project has used, retired rows included |
| Feature or correction | The short name David gives: lowercase letters, digits and hyphens. Refused: `mgmt`, any name that starts with `app` and a digit, and any name that holds `-retired-` |

Every run's name is free: no `steps` row of the project holds it, the rows of this entry's own unfinished attempt aside.

## The entries

| Entry | Name | App | Run | Route |
|---|---|---|---|---|
| 02 | `new-app-no-context` | 1 | `app1` | `application` |
| 03 | `new-app-with-context` | 1 | `app1` | `application` |
| 04 | `add-feature-main-app` | 1 | Feature slug | `feature` |
| 05 | `update-main-app` | 1 | Update slug | `feature`, or `correction` |
| 06 | `compile-master-template` | 2 | `app2-{n}` | `release` |
| 07 | `create-client-template` | 3 | `app3` | `client-template` |
| 08 | `create-management-app` | 5 | `mgmt` | `management-app` |
| 09 | `add-feature-management-app` | 5 | Feature slug | `feature` |
| 10 | `update-management-app` | 5 | Update slug | `feature`, or `correction` |

Each entry's own questions and values are in its configuration, `a{nn}-config.md`.

**Correction or feature.** A change is a correction when it repairs a fault and needs no new table, no new screen and no change in what the app does. Any other change is a feature.

**Mgmt's first entry** is entry 08 while the slug `mb-5-mgmt` has no `projects` row. David is asked the project's name, no health check runs at the entry, and Step 11 sets up the project library and runs the health check at its end.

## Conditions of the entries

Checked in the ledger before anything is written for the entry.

| Entry | Condition |
|---|---|
| 04, 05, 06 | The run `app1` has Step 41 `complete`; no active run of App 1 |
| 07 | The run `app1` has Step 41 `complete` |
| 08, first | The `app1` run of each of the four products has Step 41 `complete`; David confirms the audit is done and Mgmt's scope adjusted |
| 09, 10 | The run `mgmt` has Step 41 `complete`; no active run of Mgmt |

The four products are `mb-1-fda`, `mb-2-subs`, `mb-3-cs` and `mb-4-ecom`.

## Active and waiting runs

| Term | Meaning |
|---|---|
| A run of the app | For a product, a run of its project with `app_number` 1 or 2; for Mgmt, a run with `app_number` 5. The `app3` run and the runs of other apps do not count. Retired runs never count |
| Active | From the entry to Step 41 `complete`, and again from the start of Step 50 (for Mgmt, Step 44) to the end of Step 46 |
| Waiting | A product's run with Step 41 `complete` and Step 50 not started. It is not active |

An app has one active run at a time. Step 1 refuses a new entry while a run of the app is active, and does not start Step 50 while another run of the app is active.

## The routes

A step's number is its name; only the routes set the order.

| Part | Steps, in order |
|---|---|
| Design | 12, 14, 15, 16 (gate `domain-locked`), 17, 18, 19, 20, 21 (gate `concept-locked`), 22, 23, 26 (gate `screens-approved`), 31, 32, 33, 34 (gate `architecture-verified`) |
| Tickets | For each ticket in build order: 35, 35A, 40, 40B, 36, 37, 38, 38A, 39 (gate `build-verified`) |
| Product release | 41, the wait, 50, 42, 51, 42A, 43, 52, 44 (gate `production-released`), 45, 46 (gate `released`) |
| Mgmt release | 41, 44 (gate `production-released`), 49, 45, 46 (gate `released`) |

| Route | Its parts |
|---|---|
| `application` | 11, Design, Tickets, Product release |
| `management-app` | 11, Design, Tickets, Mgmt release |
| `feature` | Design, Tickets, then the release part of its app |
| `correction` | Tickets, with one ticket, then the release part of its app |
| `release` | Product release |
| `client-template` | 11, 47, 48 |

Every step of a run's route runs for every run; a step outside the route gets no row ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Steps With Nothing to Do).

## The dependencies

A step runs only when every step it depends on is `complete` or `skipped`, and every gate before it in the run's route is passed for the run.

| Step | Depends on |
|---|---|
| 11 | The run's entry row |
| 12 | Step 11 of the run `{app-run}`; for a `feature` run, also the gate `domain-locked` passed for the run `{app-run}` |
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
| 35 | Step 34 of the run and its gate `architecture-verified`; for a later ticket, Step 39 of the previous ticket and its gate `build-verified`; for a `correction`, and for the correction ticket of a `release` run, the entry row |
| 35A | Step 35 of the ticket |
| 40 | Step 35A of the ticket |
| 40B | Step 40 of the ticket |
| 36 | Step 40B of the ticket |
| 37 | Step 36 of the ticket |
| 38 | Step 37 of the ticket |
| 38A | Step 38 of the ticket |
| 39 | Step 38A of the ticket |
| 41 | Step 39 of the run's last ticket and its gate `build-verified`; for a `release` run, the entry row |
| 47 | Step 11 of the `app3` run, and Step 41 `complete` in the product's `app1` run |
| 48 | Step 47 |
| 50 | Step 41 of the run; Step 49 `complete` in the run `mgmt` of `mb-5-mgmt`; Step 48 `complete` in the product's `app3` run |
| 42 | Step 50 |
| 51 | Step 42 |
| 42A | Step 51 |
| 43 | Step 42A |
| 52 | Step 43 |
| 44 | Step 52; for Mgmt, Step 41. No open finding in `triage_findings` for the run |
| 49 | Step 44 and the gate `production-released`, in the same Mgmt run |
| 45 | Step 44 and the gate `production-released`; for Mgmt, Step 49 |
| 46 | Step 45 |

## The wait

A product waits after Step 41 until Mgmt's Step 49 and its own App 3 run are complete. Both waits are reported; neither is a fault.

| Run | Steps, in order |
|---|---|
| Product, first release | 41, waits, 50, 42, 51, 42A, 43, 52, 44, 45, 46 |
| Product: feature, correction, Release run | The same. Steps 50 and 52 say "nothing to do" where that is so |
| App 3 | 11 (Route C), 47, 48. Finished |
| Mgmt: first build, feature, correction | 41, 44, 49, 45, 46 |

The order across the suite:

1. The four products are built, in number order, each to Step 41. Each then waits.
2. While a product waits, its App 3 run is done.
3. The standards audit, then Mgmt is built, published at its Step 44, and given its platform at Step 49.
4. The waiting products are released one at a time, in number order. `mb-1-fda` is first, so it proves the platform.
5. When all four are released, Mybizz opens for sale. That moment is David's.

## The gates

| Gate | At step | David's command |
|---|---|---|
| `domain-locked` | 16 | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} domain-locked {run}` |
| `concept-locked` | 21 | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} concept-locked {run}` |
| `screens-approved` | 26 | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} screens-approved {run}` |
| `architecture-verified` | 34 | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} architecture-verified {run}` |
| `build-verified` | 39, once per ticket | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} build-verified {run} {ticket}` |
| `production-released` | 44 | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} production-released {run}` |
| `released` | 46 | `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} released {run}` |

Reopening a passed gate: `bash /mnt/c/mybizz/scripts/pdlf-gate.sh reopen {slug} {gate} {run} "{reason}"` (for `build-verified`, the ticket follows the run). When a gate is reopened is set in [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) and, for a failure from Step 41 on, in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md).

## The resume check

A step with no row counts as `pending`. For a waiting run, the rows on a newer waiting run and on another active run are read before the other waiting rows.

| State of a run | What Step 1 does |
|---|---|
| Its name holds `-retired-` | Never offered |
| Its entry row is not `complete` | Offers the entry again |
| Waiting for Mgmt: Step 41 `complete`, Mgmt's Step 49 not | Reports it, offers nothing |
| Waiting for App 3: Step 41 and Mgmt's Step 49 `complete`, the product's Step 48 not | Reports it, and offers entry 07, or the run `app3` where it exists |
| Waiting, and a newer run of the same app also waits | Reports "released with {newer run}" |
| Waiting, and another run of the app is active | Reports which run must finish first |
| Between Steps 35 and 39 | Continues at the first ticket without `build-verified`, by the table "Where a stopped run resumes" |
| A step that works by feature (19, 21, 22, 23, 26, 41) is `in_progress` | Continues at the first unfinished feature |
| Another step is `in_progress` or `pending` | Offers that step from its beginning; files already there are checked, not made again |
| A step is `blocked` | Presents its blocker; David decides |
| Every step of the route is `complete` or `skipped` | Finished: not offered |

The table "Where a stopped run resumes" is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Long Steps and Resuming.

**Several waiting runs.** Only the newest is released, because its Step 41 tested everything before it. A run with an open finding is not covered: it is finished first.

## The entry record

Written by the entry into the `inputs_used` of its own `steps` row, as JSON. Every step of the run reads it from there.

| Field | Value |
|---|---|
| `entry_point` | `02` to `10` |
| `route` | `application`, `management-app`, `client-template`, `feature`, `correction` or `release` |
| `app_number` | 1, 2, 3 or 5 |
| `run` | `{run}` |
| `statement` | For entries 04, 05, 09 and 10: David's statement, in his words; otherwise `null` |
| `ticket` | A correction's `{ticket}`; otherwise `null` |
| `start_commit` | For entries 04, 05, 06, 09 and 10: the app's commit when the entry was taken; otherwise `null` |
| `existing_apps` | For entries 03, 07 and 08: the app numbers that already exist; otherwise `null` |
| `library_documents` | For entry 03: the documents already in `{slug}-project-library`, as David confirmed them; otherwise `null` |
| `reference_platform` | For entry 03: the reference platform's name and where its material is kept now; otherwise `null` |

## A correction's ticket

The entry writes a correction's one ticket, `pdlf-tickets\{run}\{ticket}.md`, from David's words and the diagnosis. `{nn}` is `01`; `f-nnn` and `{name}` are those of the feature the fault is in. Its sections are those of "Ticket contents" in [[[pdlf:app-factory/phase-c-design-and-plan/c19-config|Step 19 Configuration]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md).

## The app's documents

What a step means by "the app's plan", "test plan" or "index". All are in `{slug}-project-library\`.

| Documents | Where | How they are read |
|---|---|---|
| Access matrix and threat model | `docs-local\design\{app-run}\` | Single files, always current |
| Scaffold specification | `docs-standard-local\scaffold-spec.md` | Single file, always current |
| Application schema, user flows, design system, glossary, migration log | `docs-local\application-schema.md`, `user-flows.md`, `DESIGN.md`, `GLOSSARY.md`, `schema-migration-log.md` | Single files, always current |
| ADRs | `adr-local\` | Always current |
| `design-doc.md`, `test-plan.md`, `requirement-index.md` | `docs-local\design\{app-run}\`, and `docs-local\design\{run}\` of every feature run of the app that is finished to Step 41 | In the order those runs were finished. Where two disagree, the later one is right |

A correction's ticket reads the plan, test plan and index of the feature the fault is in.

## The baseline suite

The app's whole test suite, run once at entries 04, 05, 06, 09 and 10, before the app is changed. `{app}` is the app worked on: `{slug}-app1` for entries 04, 05 and 06, `mb-5-mgmt` for entries 09 and 10.

| Item | Value |
|---|---|
| Start | `bash /mnt/c/dev/project-library-global/test-suite/tools/ts_local.sh /mnt/c/dev/dev-{slug}/{app} start` |
| Run | `bash /mnt/c/dev/project-library-global/test-suite/tools/ts_local.sh /mnt/c/dev/dev-{slug}/{app} run pytest tests --junitxml=/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/a{nn}/{slug}-a{nn}-{run}-suite.xml` |
| Stop | `bash /mnt/c/dev/project-library-global/test-suite/tools/ts_local.sh /mnt/c/dev/dev-{slug}/{app} stop` |
| A failure at entry 06 | Stops the entry: a release starts only from a passing app |
| A failure at entries 04, 05, 09, 10 | Recorded in the checks file as a finding of the existing app; the entry continues |

## Outputs of an entry point

All are in `{slug}-project-library\pdlf-outputs\a{nn}\`, except the ticket.

| Output | Name | Entries |
|---|---|---|
| Health check report | `{slug}-a{nn}-{run}-health-check.md` | 04 to 10, except Mgmt's first entry |
| Baseline suite results | `{slug}-a{nn}-{run}-suite.xml` | 04, 05, 06, 09, 10 |
| Diagnosis of a fault | `{slug}-a{nn}-{run}-diagnosis.md` | A correction |
| The correction's ticket | `{slug}-project-library\pdlf-tickets\{run}\{ticket}.md` | A correction |
| Test results | `{slug}-a{nn}-{run}-checks.xml` (JUnit XML, [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 5) | All |
| Step Receipt | `{slug}-a{nn}-{run}-receipt.md` | All |

For entries 02 and 03, Step 11 writes the receipt and test results from the entry row, because at the entry the project library has not yet been made or checked by Step 11.

## The devlog

One file in each project, `{slug}-project-library\planned-work\devlog.md`. For each run it lists all 49 steps by number and name, and says whether the run needs the step, whether the step is a gate, and where the step stands.

| Column | Values |
|---|---|
| Required | `Required` or `Not required`, from the run's route |
| Gate | `Gate`; `Gate (passed)`; `Gate (reopened)`; for Step 39, how many tickets have passed |
| Status | `Not started`; `WIP`, with the number of finished tickets for Steps 35 to 40B; `WIP (blocked)`; `Run Completed`; `To run again`; `Skipped` |
| Result | `Build Complete (without open issues)` or `Build Complete (with open issues: {n})`. An open issue is an unresolved finding or an undecided deviation of the step |

It is made whole from the ledger, never edited by hand. Two commands, each run as a command of its own, in this order:

1. `bash /mnt/c/mybizz/scripts/pdlf-sql.sh '\set slug {slug} \\ \i C:/mybizz/scripts/pdlf-devlog.sql'` reads the ledger into `{slug}-project-library\temp\devlog.json`, which Git ignores.
2. `python3 /mnt/c/mybizz/scripts/pdlf-devlog.py {slug}` writes the devlog and removes that file. With `--check` it writes nothing and says whether the devlog matches the ledger.

When it is made and updated: [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), The Devlog. The script reads the routes and gates from this file and the step names from [[[pdlf:pdlf-library/pdlf-explainer-docs/pdlf-step-list|PDLF — Step List]]](C:/pdlf/pdlf-library/pdlf-explainer-docs/pdlf-step-list.md), so those tables keep their form.

## Ledger values

| Row | Column | Value |
|---|---|---|
| `projects` (entries 02 and 03, and Mgmt's first entry) | `slug`, `project_name`, `mode` | The slug from the folder; the name from David; `mode` always `full` |
| Entry `steps` row | `step_number` | `02` to `10` |
| | `sort_order` | 2 to 10 |
| | `phase` | `A` |
| | `run`, `app_number` | From the entry record |
| | `step_type` | `skill` |
| | `skill_family` | `claude-code` |
| | `skill_name` | `pdlf-init` |
| | `inputs_used` | The entry record |
| | `status` | `in_progress` when written; `complete` after the receipt is shown |
| | `artifact_path` | `pdlf-outputs\a{nn}\{slug}-a{nn}-{run}-receipt.md` |

## Retiring a run

| Item | Value |
|---|---|
| Retired name | `{run}-retired-{id}`, where `{id}` is the `id` of the run's entry row |
| Statement | `UPDATE steps SET run = '{run}-retired-{id}' WHERE project_slug = '{slug}' AND run = '{run}'` |

## Canonical folders

For every entry, 02 to 10.

| Body | Folders |
|---|---|
| `project-library-global` | None |
| The project | `planned-work\`; the concept document `docs-local\{slug}-concept.md`, where it exists |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `pdlf-init` | Starting the orchestrator |
| [[[pdlf:pdlf-library/operating-procedures/sop-health-check\|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) | The health check of entries 04 to 10 |
| `ts_local.sh` | The baseline suite |
| `pdlf-devlog.sql`, `pdlf-devlog.py` | The devlog |
| The Claude app's session tools | The session settings |
| `writing-for-agents` | Writing or changing `pdlf-init`'s `SKILL.md` |
| `pdlf-gate.sh` | David's record of a gate's approval; never run by the agent |
