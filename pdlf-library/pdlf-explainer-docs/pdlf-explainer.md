---
title: "pdlf-explainer"
doc-id: "mb-4ba5a053"
updated: "2026-12-30"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-4ba5a053"]
---
# PDLF — How It Works

This document explains how PDLF works: its parts, how a run goes, and why it runs that way. What PDLF is for, and what it must always be, is stated in [[[pdlf:app-factory/pdlf-build-plan|PDLF Build Plan]]](C:/pdlf/app-factory/pdlf-build-plan.md). Where the two seem to disagree, the build plan is right and this document is corrected.

---

## 1. The parts of PDLF

PDLF lives at `C:\pdlf`. It has four parts, and each does one job.

| Part | Where | What it does |
|---|---|---|
| The app factory | `app-factory/` | One folder per phase. Each step has five files: configuration, reference, test specification, explainer and decision tree. A run works from the configuration, reference and test specification |
| The library | `pdlf-library/` | What every step shares: specifications, policies, decisions (ADRs), procedures, templates and these explainers |
| The orchestrator | Step 1 | Runs a build. It establishes where to begin, runs the steps of the route in order, and stops for David at every step and gate |
| The ledger | PostgreSQL database `pdlf` | PDLF's record of each run: steps done, gates passed, deviations decided, findings |

PDLF also depends on things it does not own:

- **Claude Code** runs PDLF. It is architect, engineer and worker, signed in with David's Claude subscription.
- **mybizz-os** supplies memory (GBrain and governed memory), governance (the global `CLAUDE.md` and the Claude Code settings), documentation upkeep and close-out.
- **`project-library-global`** holds the standards every application is built to.
- **The skill library** supplies specialised skills.

A run takes its rules from the skill `pdlf-init`, the step files and the project library's `AGENTS.md`, in that order; `C:\pdlf\AGENTS.md` governs work on PDLF itself. PDLF has no settings of its own: every run starts in the project's Claude Code workspace.

## 2. The steps and phases

PDLF has 49 steps in seven phases. A step's number is its name, not its place: only the route sets the order.

| Phase | Steps | What it does |
|---|---|---|
| A, Init | 1 to 10 | The orchestrator and the entry points |
| B, Discover and Define | 11, 12, 14 to 16 | Sets up the project and defines the application |
| C, Design and Plan | 17 to 23, 26 | Tables, tickets, design system and screens |
| D, Scaffold and Assemble | 31 to 34 | The skeleton of the application |
| E, Build and Verify | 35 to 40B | Builds and proves one ticket at a time |
| F, Ship and Monitor | 41 to 46 | Releases the application and learns from the run |
| G, Platform and Launch | 47 to 52 | The client app, the release image, the platform, the test client and the launch |

Each step is named and described in [[[pdlf:pdlf-library/pdlf-explainer-docs/pdlf-step-list|PDLF Step List]]](C:/pdlf/pdlf-library/pdlf-explainer-docs/pdlf-step-list.md).

## 3. How a run goes

### Starting

David starts a Claude Code session in the project's workspace, `Projects-<name>`, and types `/pdlf-init`. The orchestrator first offers to continue any unfinished run, at the point where it stopped. Otherwise it offers the entry points, Steps 2 to 10, and David chooses exactly one:

| Work | Entry |
|---|---|
| A new application with no material yet | 02 |
| A new application that already has material | 03 |
| A new feature in App 1 | 04 |
| A change to App 1 | 05 |
| A release of App 1 into App 2 | 06 |
| App 3, the client app | 07 |
| Mgmt, the management app | 08 |
| A new feature in Mgmt | 09 |
| A change to Mgmt | 10 |

A change that repairs a fault, and needs no new table, screen or change in what the application does, is a correction: it starts at Step 35 with one ticket. Any other change is a feature and starts at Step 12.

### The routes

| Run | What it goes through |
|---|---|
| A new application | Step 11, the design steps, the tickets, the release |
| Mgmt | Step 11, the design steps, the tickets, Mgmt's release |
| A feature | The design steps, the tickets, the release |
| A correction | One ticket, the release |
| A release | The release |
| App 3 | Step 11, then Steps 47 and 48 |

The exact order of every route, what each step depends on and how runs are named are in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

### The pattern of every step

The step's own files say what the step does; how every step is carried out is the same everywhere:

1. **Job sheet.** The Controller cuts the step into tasks that each fit one session. For each task the Librarian supplies the rules that govern it, by document and section, and the QC states what the work must meet. The task opens each rule at its source before the work it governs. A GBrain search result is a pointer, never the source.
2. **Do.** It does the step's work, using the skill the step names. Where the work is David's, it gives exact instructions and waits.
3. **Verify.** It checks that every expected output exists, runs the security review where the step has one, and scans for secrets.
4. **Think.** It answers the step's thinking checkpoint (section 8).
5. **Record.** It writes the step's row to the ledger and produces the Step Receipt from that row.
6. **Close and report.** It saves its work, updates the devlog and gives David a report of five lines: done, fixed, open, you, next.

No step ends with a technical matter open: the agent finds the cause of a problem and corrects it until the check passes. The full sequence is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md).

Why the same pattern everywhere: a pattern written once and run by the orchestrator cannot be kept by one step and forgotten by another, and David learns it once.

### Sessions and planned stops

David opens a session and types `/pdlf-init`. That session is the Controller. It cuts each step into tasks, and the Orchestrator gives each task to a subagent with the lightest model and effort that do it well, has the result passed and starts the next. It goes on until a planned stop: a gate, the end of a group of tickets, or a point in a release where David acts. In between, David is asked only about intent, or for something only he can do. After each planned stop he opens a new session. The stops are listed in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), and `planned-work\devlog.md` in the project library shows how far the run is.

Why: David always knows what was done without having to steer it, and no session grows so long that it forgets.

### The ticket

The application is built one ticket at a time. One ticket is done by one subagent, from Step 35 to Step 39, in the order 35, 35A, 40, 40B, 36, 37, 38, 38A, 39. The subagent builds the server code and the forms and connects them itself. About six tickets that follow each other form a group; when all of them are ready, David tries their features in the browser and signs them off at one gate. Every review runs in a helper, a separate agent with an empty memory, so the agent that wrote the code never reviews it. Findings from the reviews are fixed together at Step 39.

### Gates

A gate is a hard stop where David approves a commitment before anything is built on it. There are seven:

| Gate | At Step |
|---|---|
| `domain-locked` | 16 |
| `concept-locked` | 21 |
| `screens-approved` | 26 |
| `architecture-verified` | 34 |
| `build-verified` | 39, for each ticket, asked once for a group |
| `production-released` | 44 |
| `released` | 46 |

PDLF never passes a gate without David's approval, and the ledger enforces this: only David's sign-in can write a gate row. A passed gate is never silently undone. The procedure is in [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md).

### Testing

Each ticket is tested in levels, each only after the one before passes: logic on its own, then connected to the application on David's computer, then by real use in the browser. David tries each feature and signs it off at the gate. See [[[pdlf:pdlf-library/pdlf-explainer-docs/pdlf-testing-explainer|PDLF Testing]]](C:/pdlf/pdlf-library/pdlf-explainer-docs/pdlf-testing-explainer.md).

### Release and launch

A release copies App 1's approved, tagged release into App 2. The release is built with App 3 into the release image, and Mgmt moves the client instances to it. There is no staging environment.

A product runs to Step 41 and then waits, because the release needs Mgmt and the product's own App 3 run. The order across the suite is:

1. The four products are built, in number order, each to Step 41.
2. While a product waits, its App 3 run is done.
3. Mgmt is built, published at its Step 44 and given its platform at Step 49.
4. The waiting products are released one at a time, in number order. The first release proves the platform.
5. When all four are released, Mybizz opens for sale. That moment is David's.

"Released" means a product may be sold. "Open" means its registration is open, and only David opens it.

## 4. The ledger

The ledger is PDLF's own PostgreSQL database, `pdlf`, on Windows. Claude Code reaches it through `pdlf-sql.sh`, as [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger|Spec: Postgres Ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) sets out. It holds the projects, steps, gates, deviations, thinking checkpoints and triage findings.

It is control, not ceremony. Because every step, gate and deviation is a row, the orchestrator can refuse a step whose predecessors are not done, the ledger itself refuses to close a task or step whose rules were not opened and followed, the orchestrator can refuse a gate that was never approved, and resume a run exactly where it stopped. The Step Receipt David reads is produced from the row just written, so the report cannot differ from the record.

## 5. Knowledge

Each fact lives in one of three homes:

- `pdlf-library` holds how PDLF works;
- `project-library-global` holds what a good application is, for every application;
- each project's library holds what is true of that project only.

Every documentation repository is a GBrain source, so one search covers all of them. New knowledge enters GBrain only through `mb-submit-memory`, with David's approval. When a build teaches something, or a step fails, the lesson is written once, into the source the next build will read. The rules are in [[[pdlf:pdlf-library/policy-local/pol-memory-and-knowledge|Policy: Memory and Knowledge]]](C:/pdlf/pdlf-library/policy-local/pol-memory-and-knowledge.md).

## 6. Skills

The [[[mybizz-os-docs:os-reference-docs/skills-catalog|Skills Catalog]]](C:/mybizz/mybizz-os-docs/os-reference-docs/skills-catalog.md) is the single register of skills. Which skill each step uses is set in the step's configuration. Where a skill covers a task, the agent uses it and never improvises the task, and it reads the skill's own file first. The rules are in [[[pdlf:pdlf-library/policy-local/pol-skill-invocation|Policy: Skill Invocation]]](C:/pdlf/pdlf-library/policy-local/pol-skill-invocation.md).

## 7. Deviations and outputs

When a step cannot be done as written, the agent stops and sets out the options with what each costs. David decides, and the decision is recorded ([[[pdlf:pdlf-library/policy-local/pol-sequential-enforcement-and-deviation|Policy: Sequential Enforcement and Deviation]]](C:/pdlf/pdlf-library/policy-local/pol-sequential-enforcement-and-deviation.md)).

Everything a step produces for a project is also kept in that project library's `pdlf-outputs\{step}\` folder. Nothing an application produces is kept in `C:\pdlf` ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md)).

## 8. Thinking checkpoints (BFT)

At each step the agent answers a thinking checkpoint based on Edward de Bono's BODY Frame Thinking: what the essential structure is, what does the work, how the parts connect, what is unnecessary, how the result is presented, and whether it is sound. Steps with real decisions get the full set, mechanical steps a short one or none, every gate the full set. A blank or generic answer counts as none ([[[pdlf:pdlf-library/policy-local/pol-bft-discipline|Policy: BFT Discipline]]](C:/pdlf/pdlf-library/policy-local/pol-bft-discipline.md)).

## 9. Git

The agent saves the project's own repositories with one script, `pdlf-commit.sh`, after its tests and a scan for secrets. The script refuses App 2 and everything outside the project. David commits App 2, makes every release tag, and commits shared repositories with `commit-all`. So work is never left unsaved, and whatever reaches a client passes through David's hands.

## 10. Anvil

PDLF builds for Anvil.works only. The rules are in [[[pdlf:pdlf-library/policy-local/pol-anvil-platform|Policy: Anvil Platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md); the essentials are these.

- **Two repositories per application.** The code repository is the Anvil app. The documentation repository holds everything else.
- **What goes to Anvil.** Everything committed to a code repository is pushed to Anvil. Files in `theme/assets` and code in `client_code` are public, so nothing secret goes there. Explainer videos are served from `media.mybizz.live`.
- **`anvil.yaml`** is changed only through Anvil's `anvil-yaml` skill, and validated; David applies schema changes in Anvil.
- **No multi-tenancy, ever.** Every client has its own app instance and database: [[[default:adr-global/adr-dependency-based-not-multi-tenant|ADR: Dependency-Based, Not Multi-Tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md).
- **Each client** runs in its own container on a Mybizz Hetzner server, with its own database and its own R2 bucket in its own Cloudflare account ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)).
- **Never add forms or server modules to App 3.** They would override the master template for every client ([[[default:specifications-global/spec-five-app-architecture-model|Five-App Architecture Model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md)).
- **Material 3.** Every application uses `m3-custom-theme` as its only theme. David approves each screen before it is built.

## 11. Where things live

| Subject | Document |
|---|---|
| What PDLF is for | [[[pdlf:app-factory/pdlf-build-plan\|PDLF Build Plan]]](C:/pdlf/app-factory/pdlf-build-plan.md) |
| Each phase and step | [[[pdlf:pdlf-library/pdlf-explainer-docs/pdlf-step-list\|PDLF Step List]]](C:/pdlf/pdlf-library/pdlf-explainer-docs/pdlf-step-list.md) |
| The orchestrator | [[[pdlf:app-factory/phase-a-init/a01-explainer\|Step 1 Explainer]]](C:/pdlf/app-factory/phase-a-init/a01-explainer.md) |
| Routes and the order of steps | [[[pdlf:app-factory/phase-a-init/a01-config\|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) |
| The binding rules | [[[pdlf:pdlf-library/policy-local/pol-index\|Policy Index]]](C:/pdlf/pdlf-library/policy-local/pol-INDEX.md) |
| Operating PDLF | [[[pdlf:pdlf-library/docs-local/pdlf-user-manual\|PDLF User Manual]]](C:/pdlf/pdlf-library/docs-local/pdlf-user-manual.md) |
| Configuration | [[[pdlf:pdlf-library/docs-local/config\|PDLF Configuration]]](C:/pdlf/pdlf-library/docs-local/config.md) |

## Links

- **Uses:** [[[pdlf:pdlf-library/pdlf-explainer-docs/pdlf-step-list]]](C:/pdlf/pdlf-library/pdlf-explainer-docs/pdlf-step-list.md) (the steps); [[[pdlf:pdlf-library/pdlf-explainer-docs/pdlf-testing-explainer]]](C:/pdlf/pdlf-library/pdlf-explainer-docs/pdlf-testing-explainer.md) (testing); [[[pdlf:pdlf-library/docs-local/pdlf-user-manual]]](C:/pdlf/pdlf-library/docs-local/pdlf-user-manual.md) (how to run it); [[[pdlf:pdlf-library/docs-local/config]]](C:/pdlf/pdlf-library/docs-local/config.md) (configuration); [[[pdlf:pdlf-library/policy-local/pol-anvil-platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md) (Anvil rules); [[[pdlf:pdlf-library/policy-local/pol-bft-discipline]]](C:/pdlf/pdlf-library/policy-local/pol-bft-discipline.md) (thinking discipline); [[[pdlf:app-factory/pdlf-build-plan]]](C:/pdlf/app-factory/pdlf-build-plan.md) (the plan); [[[mybizz-os-docs:os-reference-docs/skills-catalog]]](C:/mybizz/mybizz-os-docs/os-reference-docs/skills-catalog.md) (skills).
- **Topics:** PDLF; documents.
