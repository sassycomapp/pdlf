---
title: "pdlf-build-plan"
doc-id: "mb-64817b10"
updated: "2026-12-31"
type: step
aliases: ["mb-64817b10"]
---
# PDLF Build Plan

## Preamble

### Purpose of this document

This is PDLF's one system document: what PDLF is, what it must be, the rules every step is built to, and the decisions that span more than one step. Where any other PDLF document disagrees with it, this document states the intent and the other document is corrected.

It holds only what applies to PDLF as a whole. Everything that belongs to one step is held in that step's own files (section 7).

### 1. What PDLF is, and whom it serves

PDLF, the Project Development Lifecycle Framework, is an application development system. It builds Anvil.works applications.

PDLF is a system, not a project. It has no code repository of its own. It lives at `C:\pdlf` (WSL path `/mnt/c/pdlf`), in the public GitHub repository `sassycomapp/pdlf`, and its documents form the GBrain source `pdlf`, which covers the whole of `C:\pdlf`. All work on PDLF happens there. There is no workshop and no second copy.

PDLF runs on mybizz-os, the operating system that supplies its memory, governance, documentation tools and close-out. The two are parts of one package: mybizz-os keeps the environment sound, and PDLF uses that environment to build applications.

Three names are never confused. **Mybizz** is the company. **mybizz-os** is the operating system. **PDLF** is the system that builds Mybizz's applications. Each application PDLF builds is its own Mybizz project.

PDLF is built and run by a team of three:

| Member | Role |
|---|---|
| David | Project manager and developer. Decides intent, gives the approvals reserved for David, and saves everything outside the project's own repositories. |
| Claude Code and its model | Architect, engineer and worker. Designs PDLF, resolves its technical questions and carries out the steps. |

Claude Code works inside fences on David's computer: its sandbox and permission rules allow, ask about or block every command and file write, and limit where each may write ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Writing Outside the Project's Folder). In a run, the Orchestrator saves the project's own repositories through one script, `pdlf-commit.sh`, which refuses App 2 and every other repository. David runs every gate command, and every commit and tag of a release, himself.

David is a project manager acting as developer. He reads code but is not a programmer, so he depends on PDLF and its agents to make the code correct. PDLF therefore carries the responsibility for correct code, and it explains every decision to David in plain language, so that he stays in control without having to judge code himself.

The credo for PDLF, and for everything in it, is: **simple, secure, robust, fit for purpose.** Nothing is kept for ceremony, and nothing is kept for posterity.

**What a project is.** A project is one Mybizz product that PDLF develops. Each project lives in its own folder at `C:\dev\dev-{slug}\`, where the slug is the project's short name (for example `mb-3-cs`, `mb-4-ecom`). Every project folder holds the same scaffold:

```
C:\dev\dev-{slug}\
  {slug}-app1              code repository of App 1, the development workspace
  {slug}-app2              code repository of App 2, master_template
  {slug}-app3              code repository of App 3, blank_client_template
  {slug}-deploy            the release image definition every client instance of the project runs
  {slug}-project-library   the project library: the working documentation for the whole project
  wip                      David's temporary working folder; not part of the project
```

Mgmt is not in a project folder: it is the PDLF project `mb-5-mgmt`, `C:\dev\dev-mb-5-mgmt\`, holding the app `mb-5-mgmt` and the repository `mb-5-mgmt-deploy` (the provisioning runner, the server start-up script and the web server settings) and the project library `mb-5-mgmt-project-library`, one app shared by every project. Each code repository of Apps 1, 2 and 3, and Mgmt's `mb-5-mgmt`, is one Anvil application and synchronises with Anvil through GitHub. `{slug}-deploy` is a GitHub repository only: it holds the release image definition, the container start script, the release checks and the image build workflow ([[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md)). The project library holds everything else for all of the project's apps: documents, decisions and PDLF records. Code and documentation are never mixed. One project library serves the whole project because its apps share one design, one vocabulary and one set of decisions; anything specific to one app has its own folder inside the library. The project library is the project's GBrain source.

No project data is stored in PDLF; all project data is stored in the project folders at `C:\dev\`. David makes every project folder by hand, and Step 11 checks it against the list of standard folders in [[[pdlf:app-factory/phase-b-discover-and-define/b11-config|Step 11 Configuration]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-config.md), which also states what belongs in each folder.

**Step outputs.** Every project library holds a folder `pdlf-outputs\`, with one folder per step, holding everything that step produces for the project ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 4). David makes these folders with the rest of the project library, and Step 11 checks them.

The project slug is the project's short name as recorded at Step 11, all lowercase, with its hyphens kept. Every app folder bears the name of its Anvil app and GitHub repository: `{slug}-app{n}` in the four projects, with no descriptive word, and `mb-5-mgmt` for Mgmt. Client instances run on Mybizz's Hetzner application servers and have no folder; `{slug}-deploy` holds the image they run. Application code is never a GBrain source: agents read it directly from the app folder.

### 2. Control and gates

PDLF never starts on its own: David says when a run starts or continues. That word is the permission up to the next planned stop, for the Controller and every agent it directs. Outside a run, one approval covers a whole named list of files until that work is done. A removal is always asked separately, and auto mode is never used. What reaches David is intent, reserved decisions, gates, money, passwords and actions only David can do; every technical matter is settled without David.

The gates are essential. A gate is a hard stop at which David approves a commitment before anything is built on it. PDLF never passes a gate without that approval, and never oversteps or jumps one. There are seven gates, set out in [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md). The ledger enforces them: only `pdlf_developer`, whose password David alone holds, can write a `gates` row. That the ledger refuses the agent while PDLF runs is proven by a deliberate test (section 9), not assumed.

PDLF runs under the same rules as all Claude Code work: the global `CLAUDE.md`, the Claude Code settings and Cupcake's rules. The rules of a run itself, such as who searches, who reads, faults and corrections, are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md). Its access to each application's folders is set by the settings of the project's workspace.

**What the agent decides by itself.** The agent works on by itself from one planned stop to the next: a gate, a group of about six tickets, or a point in a release. In between it stops only when a decision about intent or a hand action is David's. Technical problems are the agent's to solve: it finds the cause, corrects it and tests again until the check passes, and no step ends with a technical matter open. The technical choices of the build phase are the agent's, and David sees a short plain list of them at the next planned stop. Small design findings are the agent's too, and are listed for him. Removing something made before PDLF, or changing what the application does, needs David's yes. No test is ever made easier to pass.

**Keys and money.** The rules for keys, passwords and costs are in [[[pdlf:pdlf-library/policy-local/pol-anvil-platform|Policy: Anvil Platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md), Keys, money and periodic checks.

When a step cannot be done as written, the agent stops, sets out the options and what each one costs, and David decides. The decision is recorded in the ledger. Nothing is skipped without a recorded decision.

Why: an AI agent left to itself drifts, skips steps and decides things nobody asked it to decide. David cannot catch that by reading code. Control therefore has to be built into how PDLF runs, not left to the agent's good behaviour.

### 3. The five-app structure

PDLF builds many Anvil applications, each a separate project of Mybizz. Every project has its own dedicated set of five apps, as set out in [[[default:specifications-global/spec-five-app-architecture-model|Five-App Architecture Model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md):

| App | Name | What it is |
|---|---|---|
| App 1 | `{slug}-app1` | The development workspace. All feature work happens here. It is never a dependency of any client instance. |
| App 2 | `master_template` | The published dependency. The sole source of all server-side logic and UI forms for every client instance. |
| App 3 | `blank_client_template` | The client app: the startup module, the table definitions and the scheduled tasks every client instance runs. |
| App 4 | `[client-name]-{vertical}` | One per paying client: a dedicated, isolated client instance, running the release image in its own container with its own database. |
| Mgmt | `mb-5-mgmt` | The Mybizz management app, one app shared by every project: provisioning, health monitoring, billing automation and release distribution. |

**Which apps PDLF develops.** PDLF develops, in each project, Apps 1 and 3 and the release image definition in `{slug}-deploy`, and Mgmt in the project `mb-5-mgmt`. App 2 and the client instances are produced from them, never developed directly.

**App 2 always holds a release of App 1.** It has nothing of its own. It exists so that work in progress on App 1 never reaches clients. Only when David is satisfied with work in App 1 is it released, at Step 42: the complete file tree of App 1's approved, tagged release is copied over App 2's as one new commit, which David makes; nothing is force-pushed. App 2 equals that tag except for two lines of its `anvil.yaml`, `name` and `package_name`, which keep App 2's own values. App 3 imports from App 2's real package name, written `{app2_package}`, and an application's own code imports its own modules relatively, never by package name. The release is built into the release image, and Mgmt's Release action moves every client instance to it. There is no separate staging or production environment. App 1's documents, in the project library, cover App 2.

**App 3 changes only at a release.** It has no features or updates of its own.

**Release numbers** are `vMAJOR.MINOR.PATCH`. Numbering starts at `v1.0.0`; a feature raises the middle number and a correction the last, and David is not asked. A tag is never moved or used twice. `v0.9.x` is for the rehearsal of a first release only. An image is proved on David's computer before one is published.

**App 4 runs the release image.** Every client instance runs on the Anvil App Server, as one container on a Mybizz Hetzner application server, named after the client's business, with its own database in Mybizz's Ubicloud managed PostgreSQL service: for a client whose business is `marysyoga.com`, that container and database are the client's App 4 ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)). The only thing unique to a client instance is that client's own data, in its own database, so App 4 has nothing to document and no folder in the project. PDLF builds and verifies the release image, the test client instance, the provisioning procedure, and the README App 3 and `{slug}-deploy` carry. The test client instance is a client instance of its own, holding test data only. Only Mgmt creates, moves, rolls back or removes a client instance, the test client instance included. Provisioning each client follows the procedure as normal business operations, outside the pipeline.

**Hosting.** Apps 1, 2 and 3, and Mgmt, are hosted on Mybizz's Anvil Business account; each App 4 runs on Mybizz's Hetzner application servers, with its database in Mybizz's Ubicloud service. Every web address belongs to the Mybizz domain `mybizz.live`, except App 4's. Only the apps people open have an address: App 1, where the project is built and tested in the browser, and Mgmt, the management app. App 2 is reached only as a dependency, by its Anvil app ID, and App 3 only runs inside the release image, so neither has an address. Each App 4 uses its client's own domain, approved on its server so that Caddy obtains the domain's certificate.

| Project | Address |
|---|---|
| Mybizz (the company website) | `mybizz.live` |
| `mb-1-fda`, App 1 | `mb-1-fda-app1.mybizz.live` |
| `mb-2-subs`, App 1 | `mb-2-subs-app1.mybizz.live` |
| `mb-3-cs`, App 1 | `mb-3-cs-app1.mybizz.live` |
| `mb-4-ecom`, App 1 | `mb-4-ecom-app1.mybizz.live` |
| `mb-5-mgmt` | `mgmt.mybizz.live` |

An address is the app's repository name followed by `.mybizz.live`. It is set up in two places: in Anvil, as the app's custom domain, and in Cloudflare, as the DNS record Anvil gives, proxied. An address is set up once its app exists in Anvil.

**GBrain.** Every project library, like every other documentation repository, is a GBrain source, and all of them can be searched together. When an application re-enters PDLF, PDLF reads its repositories directly.

**Client hosting and price.** Each client instance runs in its own container with its own database. Prices are those of the Tiers Model ([[[default:adr-global/adr-tiers-model|Tiers Model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md)). Server resources are raised for that client's container alone, with no change to App 2. A client's transactions run in its own instance; App 2 carries no client load.

**Client storage and exit.** Each client has one Cloudflare R2 bucket, in a free Cloudflare account in the client's own name, where Mybizz is an invited member; it holds the raw webhook payloads, archived logs, email bodies and backups. When a client leaves Mybizz, all its data is written to that bucket and Mybizz leaves the account. PDLF builds this exit export into every application and proves it on the test client instance (Step 52): [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover|Client R2 Storage and Exit Handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md).

**Common across applications.** Whatever can be common between Mybizz applications (`mb-3-cs`, `mb-4-ecom` and later ones) is kept common, in both directions: each common aspect is defined once in `project-library-global` and built the same way in every application, and an application deviates only where its business domain requires it, recorded as an ADR in its project library. [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications|Common Aspects for Mybizz Anvil Applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md), [[[default:adr-global/adr-common-architecture-across-mybizz-applications|Common Architecture Across Mybizz Applications]]](C:/dev/project-library-global/adr-global/adr-common-architecture-across-mybizz-applications.md).

**Reference platforms.** An application may be built from a reference platform (for `mb-4-ecom`, Medusa). The reference is analysed outside the Mybizz process, and the analysis enters PDLF as context material at Step 03. PDLF takes the reference's business domain and workflows only, and rebuilds them in Python for Anvil to the common aspects; the reference's technology is never carried over.

**No application is ever multi-tenant.** This is permanent and sealed by [[[default:adr-global/adr-dependency-based-not-multi-tenant|ADR: Dependency-Based, Not Multi-Tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md). Every client has its own application instance and its own database. No application ever shares one database between clients and separates them by filtering. This rule has no exceptions. AI agents are given it as context before any code is generated, because they reach for shared-database patterns by default.

**Design.** Every application uses `m3-custom-theme` (its only theme dependency) and David's design standards in `project-library-global`. Each form is designed as a screen requirement (Steps 22 to 26), which David approves feature by feature from a short plain list, and is then built from it by `mb-form-builder`, as `mo-ui-production` in `project-library-global` sets out. David sees each real screen in Anvil before its feature is signed off. A shared screen is designed and approved once: a later application reuses it, and what it needs differently goes into its own adaptation.

**Quality.** Each feature is built and tested as one or more tickets, and David signs it off once, in the browser, at the gate of Step 39, together with the other tickets of its group and before the next group begins ([[[pdlf:pdlf-library/policy-local/pol-testing-and-quality|Policy: Testing and Quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md)). Testing follows the test suite ([[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md)), which includes the testing and quality methodology: logic on its own, then connected to the Anvil application, then by hand in the browser, each level only after the one before passes. Every step proves itself through its own test specification. The findings of every review and every quality check are written to a file; a review that left no file did not happen.

**The Mybizz projects.** PDLF builds four products and the shared management app ([[[default:docs-platform/project-suite-scope/mybizz-suite-design]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-design.md) section 3):

| Slug | Project |
|---|---|
| `mb-1-fda` | Mybizz-FDA: the Front Desk Assistant |
| `mb-2-subs` | Mybizz-Subs: subscription businesses |
| `mb-3-cs` | Mybizz-CS: consultants and service businesses |
| `mb-4-ecom` | Mybizz-Ecom: e-commerce |
| `mb-5-mgmt` | Mgmt, the Mybizz management app |

One project runs at a time. Every project has the same standard folders, and builds every shared feature from its one design in `project-library-global`. No project's code is taken by another project. PDLF's design never depends on which product enters it first.

**A product waits before release,** in the order Phase G, below, sets out. Mybizz opens for sale after the products are released, and only David opens it: "released" means a product may be sold, "open" means its registration is open.

### 4. Entry points

PDLF is one continuous pipeline. Not all work starts at its beginning: work on an app that already exists does not re-scope what the app is about. The entry point decides where the work joins the pipeline and which steps run.

David starts PDLF by running `/pdlf-init` in a Claude Code session started in the project's workspace, `Projects-<name>`. This starts Step 1, the orchestrator, which first offers to continue any unfinished run of the project, and whose first job is to offer the entry points. Steps 2 to 10 are the entry points. Their numbers imply no order, and exactly one is chosen:

| Step | Entry point | App worked on | Where the work joins the pipeline |
|---|---|---|---|
| 02 | `new-app-no-context` | App 1 | Step 11, route A. |
| 03 | `new-app-with-context` | App 1 | Step 11, route B. The application may be partly developed but has not yet run through PDLF; the entry establishes what material the project library already holds, and Step 11 checks its folders and refiles the existing documents in place. |
| 04 | `add-feature-main-app` | App 1 | Health check, then the feature path (below). |
| 05 | `update-main-app` | App 1 | Health check, then the update path (below). |
| 06 | `compile-master-template` | App 2 | Step 41, then the release. |
| 07 | `create-client-template` | App 3 | Once the product's build is complete: Step 11, route C, then Steps 47 and 48. |
| 08 | `create-management-app` | Mgmt, in the project `mb-5-mgmt` only, once the four products are built | Step 11, route C, then Steps 12 to 16. |
| 09 | `add-feature-management-app` | Mgmt | Health check, then the feature path (below). |
| 10 | `update-management-app` | Mgmt | Health check, then the update path (below). |

**The app must be finished first.** An entry that works on an existing app (04, 05, 06, 09 and 10) needs that app's own run complete to Step 41. How many runs an app may have at once is set in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

**Why Steps 12 to 16 do not run for App 3.** App 3 holds only App 1's data table definitions, one startup module, its scheduled tasks and its dependency on App 2. There is nothing in it to design.

**The entry record.** Before the run's first step, the orchestrator establishes the entry record: the entry point, the project, the app, the run's name and, for a feature or an update, a short statement of it in David's words. Every step reads it from the ledger and never asks David again for what it already says. Its fields, the names of runs, the routes each run follows, the steps each step depends on and the waits are set once, in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

**Health check.** Every entry point that works on an app that already exists (04 to 10) first runs the health check, the standard procedure [[[pdlf:pdlf-library/operating-procedures/sop-health-check|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md); Mgmt's first entry has nothing to check yet. Step 11 runs the same procedure as its closing self-audit. No work starts until every check passes. Step 11 is not repeated.

**The feature path.** A new feature is scoped, but the application is not re-scoped. The work starts at Step 12, which describes the feature and checks it against the application's existing design, then runs through the reviews and domain modelling of Steps 14 to 16 at the size of the feature.

**The update path.** The orchestrator asks David whether the update changes what the application does. A change in what the app does, or one that needs a new table or screen, is a feature and takes the feature path. Anything else is a correction: it starts at Step 35 with one ticket, written from David's words and the diagnosis, and reads the application's own documents. David is never asked to name a step.

**Scope already set.** Where an application's features are already scoped and approved, Steps 12 and 14 keep that scope and still look for gaps, conflicts, risks and legal points. A brand-new application and a new feature keep the full challenge.

**A new application.** A new application with no prior context (02) starts from three pre-project files: a brief, scoping ideas, and constraints and notes. The blank set of these files is part of PDLF and ships with it, because more than one step reads it; it is kept current with the pipeline. An application with context (03) brings its own instead.

**Where the pipeline ends.** The pipeline ends when the application, feature or update has been built, tested, released into the five-app structure and commissioned into service. Step 46, a learning step, keeps its number and runs last by the route.

Why: an update or a feature on an app that is already defined does not need the app defined again, but it does need its own scoping and a sound setup to build on.

### 5. How PDLF runs

PDLF runs inside Claude Code, in a session started in the project's workspace.

**The orchestrator** is Step 1, started by the skill `pdlf-init` (source `C:\pdlf\pdlf-library\skills-local\pdlf-init\SKILL.md`), which points the agent at the orchestrator's own reference and configuration and, for every step, at that step's. The Controller starts the Orchestrator, which offers the entry points, carries the steps of the chosen route through in order, has each task done by a subagent with the model and effort set for it, and stops at every planned stop. When it starts, it reads the ledger and offers to continue any unfinished run at the step where it stopped, so that a run is never begun again from the start. A run that waits for Mgmt or for App 3 is reported, not offered.

**Steps.** Every step lives in `app-factory/`, in the folder of its phase: `phase-a-init` (1 to 10), `phase-b-discover-and-define` (11 to 16), `phase-c-design-and-plan` (17 to 28), `phase-d-scaffold-and-assemble` (29 to 34), `phase-e-build-and-verify` (35 to 40b), `phase-f-ship-and-monitor` (41 to 46) and `phase-g-platform-and-launch` (47 to 52). A step's number is its name, not its place: only the routes set the order. Numbers are never renumbered, because the number is the step's identity in the ledger, the gates, the receipts and every document. Steps 13, 24, 25, 27, 28, 29 and 30 are not used; each has a placeholder file. Inserted steps carry a lowercase letter after the number: 35a, 38a, 40b and 42a. A new session starts after each planned stop. Anything several steps need about how PDLF itself works lives once, in `pdlf-library`.

**What goes to Anvil.** Everything committed to a code repository is pushed to Anvil and stored there, so `.gitignore` keeps out everything that must stay local, such as `.env`, credentials and test output. Anvil uses only `anvil.yaml`, `client_code`, `server_code` and `theme`. Two parts are public: every file in `theme/assets` can be opened by anyone with its link, and the code in `client_code` runs in the user's browser, where it can be read. Nothing secret, internal or for paying clients only ever goes in either. Client-facing documents, such as user guides, may be served from `theme/assets/docs`. Help and explainer videos are stored once per language in a Mybizz-owned Cloudflare R2 bucket at `media.mybizz.live` and played as direct video addresses, never placed in `theme/assets/`. An agent changes `anvil.yaml` only through Anvil's `anvil-yaml` skill, validates every change with `anvil --json validate anvil.yaml`, and writes it only as [[[pdlf:pdlf-library/policy-local/pol-anvil-platform|Policy: Anvil Platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md) allows; schema changes reach the live app only when David applies them in Anvil's Data Tables view. The code repository is pulled to local after every step in which work was done in the Anvil editor.

**Instruction files.** `AGENTS.md` is PDLF's single instruction file; it governs work on PDLF itself. A run takes its rules from the skill `pdlf-init`, the step files and the project library's `AGENTS.md`, in that order. PDLF has no settings of its own: each run starts in the project's Claude Code workspace, under the global `CLAUDE.md` and settings. Where it may write is set out in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Writing Outside the Project's Folder.

**Artifacts.** Every artifact is written to its canonical place. Where that place is outside the project's step folder, a copy is also written to the step folder (section 1), so that each step's outputs for a project are all in one place.

### 6. Knowledge, skills, learning and records

**Knowledge.** Each kind of knowledge has exactly one home, and a fact lives in only one of them:

- `pdlf-library` (in `C:\pdlf`) holds how PDLF itself works.
- `project-library-global` (`C:\dev\project-library-global`) holds what a good application is: Anvil knowledge, standards, specifications and decisions that apply to every application. It is project-agnostic and permanent, and it is the standard every application is built to.
- An application's own documentation repository (its `docs-local`) holds what is true of that one application only.

**Documentation linking.** A document links to every document it depends on, written by agents as `[[name]]` and converted by the `mb-doc-check` commit hook to the standard form `[[[source:page]]](path)`. GBrain indexes those links, so a working agent follows them to the underlying source.

The one deliberate exception is nomenclature. All names are defined in a single document, [[[default:specifications-global/spec-nomenclature|Spec: Nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md): one part for what is common to every application and system, and one for PDLF. The terms of one application are defined in that application's own `docs-local\GLOSSARY.md`, written at Step 16. A term is defined once.

**Anvil compliance is the central tenet.** All development is fully compliant with Anvil.works: Anvil's standards, specifications, principles and methods are applied throughout every application. The two principal sources of reference for all application development are `C:\mybizz\anvil-agent-references` (the skills issued directly by Anvil, which are how agents apply Anvil correctly) and `C:\dev\project-library-global\anvil-docs` (a compilation of Anvil's own documentation, without its images). They are the principal sources, not the only ones. Where two Anvil sources conflict, the conflict is raised to David, who resolves it; neither source silently wins. Standards and instructions form one consistent whole: a conflict between them is a defect, fixed at its source.

**GBrain is kept fully informed.** Every source of knowledge is submitted to GBrain, indexed and embedded, so that one GBrain search covers all of it. In a project workspace only the Librarian searches: the project's saved Librarian files first, then the catalogue, then GBrain; the actual file a search points to is read before it is applied ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Reading Canonical Sources). New knowledge enters GBrain only through the memory governor and `mb-submit-memory`. A lesson that concerns Anvil or application standards is written into `project-library-global`; a question of intent in it goes to David first.

**Skills.** PDLF consists only of the skills that best serve its objectives: nothing superfluous and nothing lacking. The curated set, and the families it comes from, is listed in `C:\mybizz\mybizz-os-docs\os-reference-docs\skills-catalog.md`, the single register of skills; most of them are installed on the computer. A skill joins PDLF only if it earns its place; once there, it is always used for its task, and the agent never improvises a task a skill covers. A skill takes precedence over the agent doing the work itself. Every skill a step runs produces an output that a named later step, or the developer at a gate, uses; a skill whose output nothing uses is not run. Each step is scoped across every layer set out in [[[pdlf:pdlf-library/docs-local/pdlf-skills-scoping-strategy|PDLF Skills Scoping Strategy]]](C:/pdlf/pdlf-library/docs-local/pdlf-skills-scoping-strategy.md), and its skills are recorded in the skill table of its configuration. The application's own diagrams (architecture, data flow, domain map, user flows and feature flows) are scoped with `mb-archify-scope` and drawn with Archify. When each step is designed, the catalog is considered as a whole and the skills that best serve the step are deployed in it. This is critical: a step designed without considering the catalog misses what the installed skills already do well.

**Learning and self-healing.** PDLF must never learn the same lesson twice or repeat a mistake. Each lesson is written once, into the source that will actually be read next time: a lesson about Anvil or about good applications goes into `project-library-global`; a lesson about how PDLF works goes into the step, rule or specification concerned; a lesson about one application goes into that application's own documentation. When a step fails, or David corrects something, the fix is made in that source, as [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Failure and Flag Rules, sets out; a question of intent in it goes to David first. Every lesson is committed to GBrain through the memory governor and `mb-submit-memory`. How each step learns is part of that step's design. Why: a lesson kept in a log is a lesson nobody reads.

**The ledger.** PDLF keeps one database record of every build: database `pdlf` on the Windows PostgreSQL 15 server, port 5433. It holds the projects, the steps, the gates, the deviations, the thinking checkpoints and the triage findings. The ledger is control, not ceremony: it lets the orchestrator refuse to pass a gate that was never approved, and lets a build resume or re-enter where it left off. Its connection details live in `.env`, which never leaves the computer. Detail: [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger|Spec: Postgres Ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md).

**Close-out and commits.** Every step is closed by the agent: its session page, the devlog, and its work saved in the project's own repositories with `pdlf-commit.sh`. At each planned stop the Controller has the stretch closed out, and David approves the lasting facts once. App 2, release tags and every shared repository are committed by David only.

**What PDLF refuses.** Ceremony: reports and logs nobody reads, duplicate records, steps that exist only to look careful (the planned stops and the checks are not ceremony; they are how David knows and controls what is built). Unearned skills. Silent decisions. Shared databases.

**What success means.** PDLF succeeds when it is perpetually learning and self-healing, so that the development lifecycle is stable and dependable; when Anvil's standards are applied throughout every application it builds; and when it consists only of the skills that best serve its objectives. These claims are earned by real builds, not by design alone. For David, using it, success is five things: agent integrity (the agent never acts first and explains afterwards; every decision has a reason recorded when it is made); build integrity (what is built matches what was agreed, and scope never drifts silently); continuity (a session can stop at any step and resume later with nothing lost); contiguity (every step's output is the next step's input, so no decision falls through a gap); and ease of use for a developer who relies on the agent's technical judgement.

### 7. The documents and their life cycle

Every PDLF document has one job, and a fact lives in only one of them.

- **This document** holds what applies to PDLF as a whole.
- **A built step has five files** in its phase folder, named with the phase letter and step number (here Step 11):
  - `b11-config.md`, agent-facing: the step's fixed values, such as its inputs, outputs, file paths, skills, gate and BFT level, with its Canonical folders table and, where it uses a skill, its skill table of what each skill is used for and the fixed answers it is given;
  - `b11-reference.md`, agent-facing: what the agent does, in order, with a link at each action to the system or source it uses;
  - `b11-explainer.md`, for the agent and for David: what the step is, how it works and why;
  - `b11-test-spec.md`: what the step must prove and which tests of the test suite (`C:\dev\project-library-global\test-suite\`) it runs;
  - `b11-decision-tree.html`: a web page picturing the reference, kept matching it. Archify is used for the applications' own diagrams.
- **A build plan** (`b11-build-plan.md`) holds a step's design only while the step is being designed. It is deleted once everything it holds is in the step's other files. No document links to a build plan; it links to a configuration or a reference.
- **The step documents are functional, not historical.** They describe the step as it is, never how it came to be.
- **A step's config, reference and explainer** are each written afresh, replacing the old text completely, and a fact lives in only one of the three.
- **A rule shared by steps lives once,** in section 8 or in a specification of `pdlf-library`; a step links to it and does not repeat it.

How documents are written and checked is in [[[pdlf:pdlf-library/docs-local/app-factory-docs-update-method|App Factory Docs Update Method]]](C:/pdlf/pdlf-library/docs-local/app-factory-docs-update-method.md).

### 8. Rules every step follows

Every step is built to these rules. They are stated once here and not repeated in each step. Every step follows [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), applies [[[pdlf:pdlf-library/specifications-local/spec-bft|Spec: BFT]]](C:/pdlf/pdlf-library/specifications-local/spec-bft.md), and names things per [[[default:specifications-global/spec-nomenclature|Spec: Nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md). References that apply to particular steps are named at those steps.

- **The pattern of a step** (the Librarian's search, the reading of canonical files, approvals, deviations, and the record it leaves) is in the execution discipline, and is not repeated here or in a step.
- **Skills take precedence,** as [[[pdlf:pdlf-library/policy-local/pol-skill-invocation|Policy: Skill Invocation]]](C:/pdlf/pdlf-library/policy-local/pol-skill-invocation.md) sets out.
- **Every output is taken up.** Every output a step produces is named as an input by a later step or used at a gate, and every input names the step that makes it.
- **The feature folder is the complete requirement.** A step that designs, builds or tests a feature reads its `scope.md`, `specification.md` and `tests.md`. No feature reaches Step 17 without a row in the feature register and a complete feature folder.
- **One file for tables.** Later steps read `docs-local\application-schema.md`, which gathers every table the application applies. "Authoritative schema" means only the global rules and the tables no feature owns.
- **After `production-released`, tables only grow:** no table or column is renamed, removed or retyped.
- **Names.** Every step names the app's folder `{app}` and the app's own run `{app-run}`, as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.
- **Mgmt is not a client instance.** It is recognised by `app_number` 5, never by a run's name alone. A rule for client instances is not applied to it, and each step that has one says what Mgmt does instead.
- **The Orchestrator saves only the project's own repositories,** with `pdlf-commit.sh`. App 2, release tags and shared repositories are David's. New knowledge and every lesson reach GBrain only through the memory governor and `mb-submit-memory`.
- **No application is ever multi-tenant.** Every step that shapes data or code keeps each client's application and database separate.
- **A change to an approved output needs the developer's authorisation,** as Spec: Gate Procedure, A Change After a Gate, sets out.
- **Every diagram is scoped before it is drawn.** A step that draws a diagram runs `mb-archify-scope`, then `archify`. When Archify's validation fails on routing (an edge through a node, two edges sharing a port, a blocked corridor), the agent makes at most one repair. If that repair fails, it runs `mb-archify-scope`'s recovery and presents the revised Scope Card for the developer's approval, instead of repairing the drawing again.

### 9. Proof and testing

- **Built and proven.** A step is built when its documents are complete and checked. It is proven when a product has run through it.
- **The gate proof:** on the first run, an agent deliberately attempts to write a gate row through `pdlf-sql.sh`, and the ledger must refuse it (test PR-03).
- **Testing:** every step has its test specification (`{step}-test-spec.md`), drawn from the test suite in `C:\dev\project-library-global\test-suite\`, and PDLF's own process tests ([[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests|Spec: PDLF Process Tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md)).

### 10. How each step is designed

**10.1 Intent first, then the step.** For each step, write its design first (what it must achieve, what it starts from, what it produces, who carries it out, what it must be built so that), and have the developer approve it before the step files are touched. The step files are then written to the design, never the other way round.

**10.2 Choose skills from the catalogue, deliberately.** For each step, read the catalogue and name the skill that best serves it, with the reason. Read that skill's own source before designing around it.

**10.3 Anvil and our standards in every step.** Every step's design names the `project-library-global` standard and the Anvil skill it applies.

**10.4 One home for every rule.** Rules that apply to every step live once. A step file holds only what is particular to that step. No step repeats a shared rule in its own words.

**10.5 A lesson goes straight into its source.** When building a step teaches something, the lesson is written at once into section 8, the specification it concerns, or `project-library-global`, never only into a log.

**10.6 Fit for purpose before thoroughness.** For each step, ask whether it earns its place. The "pull to local" steps (18 and 33) share one procedure. For each review, ask what only it covers, so that the developer is never asked the same question twice.

**10.7 Decision trees are web pages.** A step's decision tree is kept matching its reference.

---

## The Steps

The steps of Phases A to F, and what each does, are listed in [[[pdlf:pdlf-library/pdlf-explainer-docs/pdlf-step-list|PDLF Step List]]](C:/pdlf/pdlf-library/pdlf-explainer-docs/pdlf-step-list.md). Each step's detail is in its own files.

## Phase G — Platform and launch

Phase G builds what every release needs beyond the application. Its step files are in `app-factory\phase-g-platform-and-launch\`, with the file letter `g`. Routes, the order of the steps from Step 41 to launch, dependencies and waits are in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md). Phase G adds no gate: each of its steps ends with a stop for David.

| Step | Name | Run | How often it has work |
|---|---|---|---|
| 47 | Client app (App 3) | `app3` | Once per product |
| 48 | Release image definition | `app3` | Once per product |
| 49 | Platform of Mybizz | `mgmt`, and every later Mgmt run | Once; later only when the provisioning runner changed |
| 50 | Platform of the product | The product's run | Once per product |
| 51 | Test client instance | The product's run | Every release |
| 52 | Launch conditions | The product's run | First release; small parts later |

**The order to launch** ([[[default:docs-platform/project-suite-scope/mybizz-suite-design]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-design.md) section 3):

1. The four products are built, in number order, each to Step 41. Each then waits.
2. While a product waits, its App 3 run is done.
3. The standards audit, then Mgmt is built, published at its Step 44, and given its platform at Step 49.
4. The waiting products are released one at a time, in number order. The first release proves the platform.
5. When all four are released, Mybizz opens for sale. That moment is David's.
