---
title: "pdlf-build-plan"
doc-id: "mb-64817b10"
updated: "2026-12-14"
---
# PDLF Build Plan

## Preamble

### Purpose of this document

This is the system build plan for PDLF. It is the single forward-looking document for the PDLF system as a whole: what PDLF is, what it must be, the rules every step is built to, and the decisions that span more than one step. Where any other PDLF document disagrees with this plan, this plan states the intent and the other document is corrected.

This plan is a work in progress. PDLF is in its discovery and conceptualisation stage, and this plan changes whenever a better idea replaces an earlier one. An earlier agreement is never a reason to keep something that a better one has replaced.

This plan holds only what applies to PDLF as a whole. Each step carries its own build plan, as section 7 sets out. Each step's entry, and everything else that belongs to one step, is held in that step's own files.

The work proceeds in three stages. First, PDLF is conceptualised as far as possible and the concept is written into this plan. Second, the steps are scoped one at a time, and this plan is refined as they are. Third, once every step is scoped and the design is known to produce the kind of application wanted, the steps are built.

### 1. What PDLF is, and whom it serves

PDLF, the Project Development Lifecycle Framework, is an application development system. It builds Anvil.works applications.

PDLF is a system, not a project. It has no code repository of its own. It lives at `C:\pdlf` (WSL path `/mnt/c/pdlf`), in the public GitHub repository `sassycomapp/pdlf`, and its documents form the GBrain source `pdlf`, which covers the whole of `C:\pdlf`. All work on PDLF happens there. There is no workshop and no second copy.

PDLF runs on mybizz-os, the operating system that supplies its memory, governance, documentation tools and close-out. The two are parts of one package: mybizz-os keeps the environment sound, and PDLF uses that environment to build applications.

Three names are never confused. **Mybizz** is the company. **mybizz-os** is the operating system. **PDLF** is the system that builds Mybizz's applications. Each application PDLF builds is its own Mybizz project.

PDLF is built and run by a team of three:

| Member | Role |
|---|---|
| David | Project manager and developer. Decides intent, approves every change, and alone commits. |
| Claude (Anthropic, web interface) | Architect and engineer. Designs PDLF and resolves its technical questions. |
| Claude Code and its model | The worker. Carries out the steps. |

Claude Code works inside fences on David's computer: its sandbox and permission rules allow, ask about or block every command and file write, and every write outside the project asks David. David runs every commit, push and gate command himself.

David is a project manager acting as developer. He reads code but is not a programmer, so he depends on PDLF and its agents to make the code correct. PDLF therefore carries the responsibility for correct code, and it explains every decision to David in plain language, so that he stays in control without having to judge code himself.

The credo for PDLF, and for everything in it, is: **simple, secure, robust, fit for purpose.** Nothing is kept for ceremony, and nothing is kept for posterity.

**What a project is.** A project is one Mybizz product that PDLF develops. Each project lives in its own folder at `C:\dev\dev-{slug}\`, where the slug is the project's short name (for example `mb-3-cs`, `mb-4-ecom`). Every project folder holds the same scaffold:

```
C:\dev\dev-{slug}\
  README.md
  {slug}-app1              code repository of App 1, the development workspace
  {slug}-app2              code repository of App 2, master_template
  {slug}-app3              code repository of App 3, blank_client_template
  {slug}-deploy            the release image definition every client instance of the project runs
  {slug}-project-library   the project library: the working documentation for the whole project
  wip                      David's temporary working folder; not part of the project
```

App 5 is not in a project folder: it is the PDLF project `mb-5-mgmt`, `C:\dev\dev-mb-5-mgmt\`, holding the app `mb-5-mgmt` and the project library `mb-5-mgmt-project-library`, one app shared by every project. Each code repository of Apps 1, 2 and 3, and App 5's `mb-5-mgmt`, is one Anvil application and synchronises with Anvil through GitHub. `{slug}-deploy` is a GitHub repository only: it holds the release image definition, the container start script, the release checks and the image build workflow ([[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md)). The project library holds everything else for all of the project's apps: documents, decisions and PDLF records. Code and documentation are never mixed. One project library serves the whole project because its apps share one design, one vocabulary and one set of decisions; anything specific to one app has its own folder inside the library. The project library is the project's GBrain source.

No project data is stored in PDLF; all project data is stored in the project folders at `C:\dev\`. Every project folder is made by Step 11 from the project template, `C:\dev\project-template\dev-(SLUG)\`, in which each folder's `README.md` states what belongs in it.

**Step outputs.** Every project library holds a folder `pdlf-outputs\`, with one folder per step, named as in the app factory: `a01\` to `a10\`, `b11\` to `b16\`, `c17\` to `c28\`, `d29\` to `d34\`, `e35\` to `e40b\` and `f41\` to `f46\`, including `b13\`, `c24\` and `c25\`. Everything a step produces for that project is kept in its folder, whichever skill produced it: the step's receipt, a copy of every artifact a skill saved elsewhere (GStack, for example, saves in its own place), and the artifacts of skills that are told where to save (such as Archify, the Magdoub wireframe skills and Sentinel), which save there directly. Each file name begins with the slug, the step and the run (`app{n}` for a whole application, or the feature's short name), for example `mb-3-cs-b15-app1-test-plan.md`, so the step and the run that produced it are clear and a feature never overwrites the application's files. The project template holds these folders, and Step 11 copies them for a new project.

The project slug is the project's short name as recorded at Step 11, all lowercase, with its hyphens kept. Every app folder bears the name of its Anvil app and GitHub repository: `{slug}-app{n}` in the four projects, with no descriptive word, and `mb-5-mgmt` for App 5. Client instances run on Mybizz's Hetzner application servers and have no folder; `{slug}-deploy` holds the image they run. Application code is never a GBrain source: agents read it directly from the app folder.

### 2. Control and gates

PDLF never runs on its own. The orchestrator is David's tool for building an application, not an autonomous agent.

Every change PDLF makes needs David's approval, until David says that a particular approval is no longer needed. More interaction is preferred to less. Interaction can be reduced later, as confidence in PDLF grows, but only by David, never by PDLF itself.

The gates are essential. A gate is a hard stop at which David approves a commitment before anything is built on it. PDLF never passes a gate without that approval, and never oversteps or jumps one. The ledger enforces this: only `pdlf_developer`, whose password David alone holds, can write a `gates` row. That the ledger actually refuses the agent while PDLF runs must be proven by a deliberate test, not assumed.

PDLF runs under the same rules as all Claude Code work: the global `CLAUDE.md` and the Claude Code settings. It has no separate rule system of its own. Its access to each application's folders is set when the orchestrator is designed.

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
| App 5 | `mb-5-mgmt` | The Mybizz management app, one app shared by every project: provisioning, health monitoring, billing automation and release distribution. |

**Which apps PDLF develops.** PDLF develops, in each project, Apps 1 and 3 and the release image definition in `{slug}-deploy`, and App 5 in the project `mb-5-mgmt`. App 2 and the client instances are produced from them, never developed directly.

**App 2 always holds a release of App 1.** It has nothing of its own. It exists so that work in progress on App 1 never reaches clients. Only when David is satisfied with work in App 1 is it released: David pushes App 1's approved, tagged release into App 2's repository, as a gated step (Step 42). That release is built into the release image, and App 5's Release action moves every client instance to it. There is no separate staging or production environment. App 1's documents, in the project library, cover App 2.

**App 4 runs the release image.** Every client instance runs on the Anvil App Server, as one container on a Mybizz Hetzner application server, named after the client's business, with its own database in Mybizz's Ubicloud managed PostgreSQL service: for a client whose business is `marysyoga.com`, that container and database are the client's App 4 ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)). The only thing unique to a client instance is that client's own data, in its own database, so App 4 has nothing to document and no folder in the project. PDLF builds and verifies the release image, the test client instance, the provisioning procedure, and the README App 3 and `{slug}-deploy` carry. The test client instance is a client instance of its own, holding test data only. Provisioning each client follows the procedure as normal business operations, outside the pipeline.

**Hosting.** Apps 1, 2, 3 and 5 are hosted on Mybizz's Anvil Business account; each App 4 runs on Mybizz's Hetzner application servers, with its database in Mybizz's Ubicloud service. Every web address belongs to the Mybizz domain `mybizz.live`, except App 4's. Only the apps people open have an address: App 1, where the project is built and tested in the browser, and App 5, the management app. App 2 is reached only as a dependency, by its Anvil app ID, and App 3 only runs inside the release image, so neither has an address. Each App 4 uses its client's own domain, approved on its server so that Caddy obtains the domain's certificate.

| Project | Address |
|---|---|
| Mybizz (the company website) | `mybizz.live` |
| `mb-1-fda`, App 1 | `mb-1-fda-app1.mybizz.live` |
| `mb-2-subs`, App 1 | `mb-2-subs-app1.mybizz.live` |
| `mb-3-cs`, App 1 | `mb-3-cs-app1.mybizz.live` |
| `mb-4-ecom`, App 1 | `mb-4-ecom-app1.mybizz.live` |
| `mb-5-mgmt`, App 5 | `mb-5-mgmt.mybizz.live` |

An address is the app's repository name followed by `.mybizz.live`. It is set up in two places: in Anvil, as the app's custom domain, and in Cloudflare, as the DNS record Anvil gives, proxied. An address is set up once its app exists in Anvil.

**GBrain.** Every project library, like every other documentation repository, is a GBrain source, and all of them can be searched together. When an application re-enters PDLF, PDLF reads its repositories directly.

**Client hosting and price.** Each client instance runs in its own container with its own database, at £119 a month or £1,190 a year per client, or the fixed price in the client's currency ([[[default:adr-global/adr-tiers-model|Tiers Model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md)). Server resources are raised for that client's container alone, with no change to App 2. A client's transactions run in its own instance; App 2 carries no client load.

**Client storage and exit.** Each client has one Cloudflare R2 bucket, in a free Cloudflare account in the client's own name, where Mybizz is an invited member; it holds the raw webhook payloads, archived logs, email bodies and backups. When a client leaves Mybizz, all its data is written to that bucket and Mybizz leaves the account. PDLF builds this exit export into every application and proves it on the test client instance: [[[default:adr-global/adr-client-r2-storage-and-exit-handover|Client R2 Storage and Exit Handover]]](C:/dev/project-library-global/adr-global/adr-client-r2-storage-and-exit-handover.md).

**Common across applications.** Whatever can be common between Mybizz applications (`mb-3-cs`, `mb-4-ecom` and later ones) is kept common, in both directions: each common aspect is defined once in `project-library-global` and built the same way in every application, and an application deviates only where its business domain requires it, recorded as an ADR in its project library. [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications|Common Aspects for Mybizz Anvil Applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md), [[[default:adr-global/adr-common-architecture-across-mybizz-applications|Common Architecture Across Mybizz Applications]]](C:/dev/project-library-global/adr-global/adr-common-architecture-across-mybizz-applications.md).

**Reference platforms.** An application may be built from a reference platform (for `mb-4-ecom`, Medusa). The reference is analysed outside the Mybizz process, and the analysis enters PDLF as context material at Step 03. PDLF takes the reference's business domain and workflows only, and rebuilds them in Python for Anvil to the common aspects; the reference's technology is never carried over.

**No application is ever multi-tenant.** This is permanent and sealed by [[[default:adr-global/adr-dependency-based-not-multi-tenant|ADR: Dependency-Based, Not Multi-Tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md). Every client has its own application instance and its own database. No application ever shares one database between clients and separates them by filtering. This rule has no exceptions. AI agents are given it as context before any code is generated, because they reach for shared-database patterns by default.

**Design.** Every application uses `m3-custom-theme` (its only theme dependency) and David's design standards in `project-library-global`. Each form is designed as a screen requirement that David approves (Steps 22 to 26), and is then built from it, feature by feature, by `mb-form-builder`, as `mo-ui-production` in `project-library-global` sets out.

**Quality.** Every feature is built, tested and signed off by David before the next feature begins. Each feature is tested as the test suite sets out ([[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md)), which includes the testing and quality methodology: its logic on its own, then connected to the Anvil application, then by hand in the browser, each level only after the one before passes. Every step proves itself through its own test specification. The findings of every review and every quality check are written to a file; a review that left no file did not happen.

**First builds.** `mb-3-cs` (Mybizz-CS, consulting and services) is the first application pulled through PDLF, to prove it. It runs through PDLF phase by phase, as each phase is built, and resumes where it stopped each time a phase is added; it is made in a copy of the project template; and David backs it up before every run ([[[pdlf:pdlf-library/docs-local/app-factory-docs-update-method|App Factory Docs Update Method]]](C:/pdlf/pdlf-library/docs-local/app-factory-docs-update-method.md)). The other Mybizz projects follow, one at a time.

**The Mybizz projects.** PDLF builds four projects and the shared management app, in this order ([[[default:project-suite-scope/mybizz-suite-design]]](C:/dev/project-library-global/project-suite-scope/mybizz-suite-design.md) section 3.1):

| Order | Slug | Project |
|---|---|---|
| 1 | `mb-3-cs` | Mybizz-CS: consultants and service businesses |
| 1, alongside `mb-3-cs` | `mb-1-fda` | Mybizz-FDA: the Front Desk Assistant |
| 2, after `mb-3-cs` | `mb-4-ecom` | Mybizz-Ecom: e-commerce |
| 3, after `mb-4-ecom` | `mb-2-subs` | Mybizz-Subs: subscription businesses |
| 4, after the four projects | `mb-5-mgmt` | App 5, the Mybizz management app |

At most two projects run at once. Every project is built from the project template, and after each project is finished, what it added that every project needs is made general and placed in the project template, so each later project starts from a broader template.

### 4. Entry points

PDLF is one continuous pipeline. Not all work starts at its beginning: work on an app that already exists does not re-scope what the app is about. The entry point decides where the work joins the pipeline and which steps run.

David starts PDLF by running `/pdlf-init` in a Claude Code session started in the project's workspace, `Projects-<name>`. This starts Step 1, the orchestrator, which first offers to continue any unfinished run of the project, and whose first job is to offer the entry points. Steps 2 to 10 are the entry points. Their numbers imply no order, and exactly one is chosen:

| Step | Entry point | App worked on | Where the work joins the pipeline |
|---|---|---|---|
| 02 | `new-app-no-context` | App 1 | Step 11, route A. |
| 03 | `new-app-with-context` | App 1 | Step 11, route B. The application may be partly developed but has not yet run through PDLF; the entry establishes what material the project library already holds, and Step 11 adds what the template lacks and refiles the existing documents in place. |
| 04 | `add-feature-main-app` | App 1 | Health check, then the feature path (below). |
| 05 | `update-main-app` | App 1 | Health check, then the update path (below). |
| 06 | `compile-master-template` | App 2 | Step 41, then the release in Steps 42 to 44. |
| 07 | `create-client-template` | App 3 | Step 11, route C. Steps 12 to 16 do not run for App 3. |
| 08 | `create-management-app` | App 5, in the project `mb-5-mgmt` only, once the four projects are built | Step 11, route C, then Steps 12 to 16. |
| 09 | `add-feature-management-app` | App 3 of a project, or App 5 of `mb-5-mgmt` | Health check, then the feature path (below). |
| 10 | `update-management-app` | App 3 of a project, or App 5 of `mb-5-mgmt` | Health check, then the update path (below). |

For every entry point except 02 and 03, the orchestrator asks David questions to establish which application is meant, and for 04, 05, 09 and 10 also where the work begins.

**Why Steps 12 to 16 do not run for App 3.** App 3 holds only App 1's data table schema, one startup module and its dependency on App 2. There is nothing in it to design.

**The entry record.** Before Step 11 or Step 12 runs, the orchestrator establishes the entry record: the entry point chosen; the project slug and the app worked on (1, 3 or 5); the path (a whole application, a feature or an update); for a feature or an update, a short statement of it in David's words and a short name for it (the feature slug), which the orchestrator asks David for, checks is not already used in the project's ledger rows, and never accepts in the form `app{n}`, so that every run of a step has its own name; and the project's mode, `full` or `test`. The entry point writes the entry record into its own ledger row, the row of Step 2 to 10 for the run. For entries 02 and 03 no project row exists yet, so the entry first writes it, with the slug, the project's name and the mode. The mode is kept in the project row, because it belongs to the project, not to one entry. Every step reads the entry record from the ledger and never asks David again for what it already says. Its fields, the routes each run follows and the steps each step depends on are set once, in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

**Health check.** Every entry point that works on an app that already exists (04 to 10) first runs the health check, the standard procedure [[[pdlf:pdlf-library/operating-procedures/sop-health-check|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md). Step 11 runs the same procedure as its closing self-audit. No work starts until every check passes. Step 11 is not repeated.

**The feature path.** A new feature is scoped, but the application is not re-scoped. The work starts at Step 12, which describes the feature and checks it against the application's existing design, then runs through the reviews and domain modelling of Steps 14 to 16 at the size of the feature.

**The update path.** The orchestrator asks David whether the update changes what the application does. If it does, it is a feature and takes the feature path. If it only corrects or adjusts what already exists, the work goes to the step David nominates.

**A new application.** A new application with no prior context (02) starts from three pre-project files: a brief, scoping ideas, and constraints and notes. The blank set of these files is part of PDLF and ships with it, because more than one step reads it; it is kept current with the pipeline. An application with context (03) brings its own instead.

**Where the pipeline ends.** The pipeline ends when the application, feature or update has been built, tested and deployed into the five-app structure, and commissioned into service. The steps that build the remaining apps are added after the current Step 46, in `phase-g`. The current Step 46 is a learning step and moves to the end of the whole pipeline.

Why: an update or a feature on an app that is already defined does not need the app defined again, but it does need its own scoping and a sound setup to build on.

### 5. How PDLF runs

PDLF runs inside Claude Code, in a session started in the project's workspace.

**The orchestrator** is Step 1, started by the skill `pdlf-init` (source `C:\pdlf\pdlf-library\skills-local\pdlf-init\SKILL.md`), which points the agent at the orchestrator's own reference and configuration and, for every step, at that step's. It offers the entry points, runs the steps selected for the chosen entry point in order, and stops at every gate. Its design is completed in parts, alongside the steps it runs, and is finished only when every step is designed. When it starts, it reads the ledger and offers to continue any unfinished run at the step where it stopped, so that a run is never begun again from the start.

**Steps and modules.** Every step lives in `app-factory/`, in the folder of its phase: `phase-a-init` (1 to 10), `phase-b-discover-and-define` (11 to 16), `phase-c-design-and-plan` (17 to 28), `phase-d-scaffold-and-assemble` (29 to 34), `phase-e-build-and-verify` (35 to 40b) and `phase-f-ship-and-monitor` (41 to 46); `phase-g` is added for the remaining apps when they are designed. Step numbers are global and never renumbered within a phase, because the number is the step's identity in the ledger, the gates, the receipts and every document. Steps 13, 24 and 25 are not used. Inserted steps carry a lowercase letter after the number, only to keep the files in order: 35a, 38a, 40b and 42a. Every step has the same seven files, the set of seven (section 7), named with the phase letter and the step number, for example `b11-module.md`. Steps 13, 24 and 25 each keep one placeholder file instead. When a step is built, it is compiled into its module: a single, self-contained unit holding the finished step and everything only that step needs. Until then the module is empty. Anything several modules need about how PDLF itself works lives once, in `pdlf-library`.

**What goes to Anvil.** Everything committed to a code repository is pushed to Anvil and stored there, so `.gitignore` keeps out everything that must stay local, such as `.env`, credentials and test output. Anvil uses only `anvil.yaml`, `client_code`, `server_code` and `theme`. Two parts are public: every file in `theme/assets` can be opened by anyone with its link, and the code in `client_code` runs in the user's browser, where it can be read. Nothing secret, internal or for paying clients only ever goes in either. Client-facing documents, such as user guides, may be served from `theme/assets/docs`. Help and explainer videos are stored once per language in a Mybizz-owned Cloudflare R2 bucket at `media.mybizz.live` and played as direct video addresses, never placed in `theme/assets/`. An agent changes `anvil.yaml` only through Anvil's `anvil-yaml` skill, validates every change with `anvil --json validate anvil.yaml`, and never changes its `dependencies`; schema changes reach the live app only when David applies them in Anvil's Data Tables view. The code repository is pulled to local after every step in which work was done in the Anvil editor.

**Instruction files.** `AGENTS.md` is PDLF's single instruction file; it governs work on PDLF itself. A run takes its rules from the skill `pdlf-init` and the step files. PDLF has no settings of its own: each run starts in the project's Claude Code workspace, whose settings let it write within its own project and ask David before any other write, under the global `CLAUDE.md` and settings.

**Artifacts.** Every artifact is written to its canonical place. Where that place is outside the project's step folder, a copy is also written to the step folder (section 1), so that each step's outputs for a project are all in one place.

### 6. Knowledge, skills, learning and records

**Knowledge.** Each kind of knowledge has exactly one home, and a fact lives in only one of them:

- `pdlf-library` (in `C:\pdlf`) holds how PDLF itself works.
- `project-library-global` (`C:\dev\project-library-global`) holds what a good application is: Anvil knowledge, standards, specifications and decisions that apply to every application. It is project-agnostic and permanent, and it is the standard every application is built to.
- An application's own documentation repository (its `docs-local`) holds what is true of that one application only.

**Documentation linking.** A document links to every document it depends on, written by agents as `[[name]]` and converted by the `mb-doc-check` commit hook to the standard form `[[[source:page]]](path)`. GBrain indexes those links, so a working agent follows them to the underlying source.

The one deliberate exception is nomenclature. All names are defined in a single document, [[[default:specifications-global/spec-nomenclature|Spec: Nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md): one part for what is common to every application and system, and one for PDLF. The terms of one application are defined in that application's own `docs-local\GLOSSARY.md`, written at Step 16. A term is defined once.

**Anvil compliance is the central tenet.** All development is fully compliant with Anvil.works: Anvil's standards, specifications, principles and methods are applied throughout every application. The two principal sources of reference for all application development are `C:\mybizz\anvil-agent-references` (the skills issued directly by Anvil, which are how agents apply Anvil correctly) and `C:\dev\project-library-global\anvil-docs` (a compilation of Anvil's own documentation, without its images). They are the principal sources, not the only ones. Where two Anvil sources conflict, the conflict is raised to David, who resolves it; neither source silently wins. Standards and instructions form one consistent whole: a conflict between them is a defect, fixed at its source.

**GBrain is consulted at all times.** Every source of knowledge is submitted to GBrain, indexed and embedded, so that GBrain is fully informed, and one GBrain search covers all of it. Every step starts with a GBrain search, GBrain is consulted whenever knowledge is needed, and the actual file a search points to is read before it is applied. New knowledge enters GBrain only through the memory governor and `mb-submit-memory`. PDLF may propose changes to `project-library-global` when a lesson concerns Anvil or application standards, and David approves them.

**Skills.** PDLF consists only of the skills that best serve its objectives: nothing superfluous and nothing lacking. Its skills come from GStack, Matt Pocock, Magnus919, Anvil's `anvil-agent-references` and MyBizz's own skills. The curated set is listed in `C:\mybizz\mybizz-os-docs\os-reference-docs\skills-catalog.md`, the single register of skills; most of them are installed on the computer. A skill joins PDLF only if it earns its place; once there, it is always used for its task, and the agent never improvises a task a skill covers. A skill takes precedence over the agent doing the work itself. Every skill a step runs produces an output that a named later step, or the developer at a gate, uses; a skill whose output nothing uses is not run. Each step is scoped across every layer set out in [[[pdlf:pdlf-library/docs-local/pdlf-skills-scoping-strategy|PDLF Skills Scoping Strategy]]](C:/pdlf/pdlf-library/docs-local/pdlf-skills-scoping-strategy.md), and its skills are recorded in its own build plan. The application's own diagrams (architecture, data flow, domain map, user flows and feature flows) are scoped with `mb-archify-scope` and drawn with Archify. When each step is designed, the catalog is considered as a whole and the skills that best serve the step are deployed in it. This is critical: a step designed without considering the catalog misses what the installed skills already do well.

**Learning and self-healing.** PDLF must never learn the same lesson twice or repeat a mistake. Each lesson is written once, into the source that will actually be read next time: a lesson about Anvil or about good applications goes into `project-library-global`; a lesson about how PDLF works goes into the step, rule or specification concerned; a lesson about one application goes into that application's own documentation. When a step fails, or David corrects something, PDLF proposes the fix to that source and David approves it. Every lesson is committed to GBrain through the memory governor and `mb-submit-memory`. How each step learns is part of that step's design. Why: a lesson kept in a log is a lesson nobody reads.

**The ledger.** PDLF keeps one database record of every build: database `pdlf` on the Windows PostgreSQL 15 server, port 5433. It holds seven tables: projects, steps, gates, deviations, BFT records, ISC records and triage findings. The ledger is control, not ceremony: it lets the orchestrator refuse to pass a gate that was never approved, and lets a build resume or re-enter where it left off. Its connection details live in `.env`, which never leaves the computer. Detail: [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger|Spec: Postgres Ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md).

**Close-out and commits.** Close-out is the mybizz-os skill `/mb-close-out`, run when David asks for it. Only David commits and pushes, using `commit-all`; agents never do.

**What PDLF refuses.** Ceremony: reports and logs nobody reads, duplicate records, steps that exist only to look careful (stops and checks are not ceremony; they are how David controls the build). Unearned skills. Silent decisions. Shared databases.

**What success means.** PDLF succeeds when it is perpetually learning and self-healing, so that the development lifecycle is stable and dependable; when Anvil's standards are applied throughout every application it builds; and when it consists only of the skills that best serve its objectives. These claims are earned by real builds, starting with `mb-3-cs`, not by design alone. For David, using it, success is five things: agent integrity (the agent never acts first and explains afterwards; every decision has a reason recorded when it is made); build integrity (what is built matches what was agreed, and scope never drifts silently); continuity (a session can stop at any step and resume later with nothing lost); contiguity (every step's output is the next step's input, so no decision falls through a gap); and ease of use for a developer who relies on the agent's technical judgement.

### 7. The documents and their life cycle

Every PDLF document has one job, and a fact lives in only one of them.

- **This system build plan** holds what applies to PDLF as a whole. It is forward-looking.
- **The set of seven.** Every step has seven files in its phase folder, named with the phase letter and step number (here Step 11): `b11-build-plan.md`, `b11-test-spec.md`, `b11-config.md`, `b11-reference.md`, `b11-explainer.md`, `b11-decision-tree.html` and `b11-module.md`. They exist for every step from the start, empty until the step is worked on.
- **Each step's build plan** (`b11-build-plan.md`) holds that step's design while it is being worked out. Every step's entry, and all other material that belongs to that step, is held there, so that each step carries everything it needs when it is designed.
- **When a step is built,** its build plan is turned into three documents, the same pattern as the rest of mybizz-os: `b11-config.md` (agent-facing: the step's fixed values, such as its inputs, outputs, file paths, skills, gate and BFT level); `b11-reference.md` (agent-facing: what the agent does, in order, with a link at each action to the system or source it uses); and `b11-explainer.md` (for the agent and for David: what the step is, how it works and why). Its decision tree (`b11-decision-tree.html`) stays beside them, as the picture of the reference, and is kept matching it. Its test specification (`b11-test-spec.md`) states what the step must prove and which tests of the test suite (`C:\dev\project-library-global\test-suite\`) it runs, and is kept matching the step as it changes. The step's module is compiled from these files. The step's build plan is then deleted. A fact lives in only one of the three documents.
- **The step documents are functional, not historical.** They describe the step as it is, never how it came to be.
- **The built report** (`pdlf-library/docs-local/pdlf-built-report.md`) tracks the work done, and being done, to build PDLF, and only PDLF, never the applications PDLF builds. It is a working tool, deleted when PDLF is finished.
- **When the last step is built,** this plan's system-wide content moves into small, single-subject documents in `pdlf-library/docs-local/`, and this plan is deleted.
- **A step's existing config, reference and explainer** are source material only. Each is written afresh from the step's closed build plan, replacing the old text completely.

Why: each step is complex enough to need its own plan, and one plan for every step would grow too large to work with. A plan that dissolves into the step's own documents as the step is built leaves nothing behind to drift.

### 8. Rules every step follows

Every step is built to these rules. They are stated once here and not repeated in each step. Every step follows [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), applies [[[pdlf:pdlf-library/specifications-local/spec-bft|Spec: BFT]]](C:/pdlf/pdlf-library/specifications-local/spec-bft.md), and names things per [[[default:specifications-global/spec-nomenclature|Spec: Nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md). References that apply to particular steps are named at those steps.

- **It starts with a GBrain search** of the federated documentation sources (one search covers the project library `{slug}-project-library`, `default`, which is `project-library-global`, and `pdlf`). A step that needs Anvil knowledge also names `anvil-agent-references-code`. Application code is never searched in GBrain; it is read directly from the app folder. The step reads the actual file a search points to before applying it.
- **The developer approves every change.** The step explains each decision in plain language, never jumps a gate, and never passes one without the developer's approval.
- **Skills take precedence.** When a skill in PDLF's library covers a task, the step uses it and does not improvise.
- **Deviations are decided by the developer.** If the step cannot be done as written, it stops, sets out the options and what each costs, and the developer decides. The decision is recorded in the ledger.
- **It leaves its record:** a row in the ledger, its BFT record at its level, and a Step Receipt at `{slug}-project-library\pdlf-outputs\{step}\{slug}-{step}-{run}-receipt.md`.
- **Every artifact goes to its canonical place,** with a copy in the step's output folder, `{slug}-project-library\pdlf-outputs\{step}\`, when its canonical place is elsewhere.
- **The agent never commits or pushes.** Close-out is `/mb-close-out`, run when the developer asks for it; new knowledge and every lesson reach GBrain only through the memory governor and `mb-submit-memory`.
- **No application is ever multi-tenant.** Every step that shapes data or code keeps each client's application and database separate.
- **A change to an approved output needs the developer's authorisation.** When the developer authorises a change to an output that an earlier step produced and he approved, the current step applies the change and records the authorisation on its Step Receipt. The earlier step's copies in `pdlf-outputs` stay unchanged, because its receipt is checked against them.
- **Every diagram is scoped before it is drawn.** A step that draws a diagram runs `mb-archify-scope`, then `archify`. When Archify's validation fails on routing (an edge through a node, two edges sharing a port, a blocked corridor), the agent makes at most one repair. If that repair fails, it runs `mb-archify-scope`'s recovery and presents the revised Scope Card for the developer's approval, instead of repairing the drawing again.

### 9. What is still to be settled

- **Steps work:** which gates exist, where they sit and what each approves; the place and weight of the BFT thinking checkpoints; which `project-library-global` standard each step applies; whether applications receive a `CLAUDE.md`; the steps that build the remaining apps in `phase-g`; and the design of every step, one at a time. The detailed list is kept in the [[[data-mybizz-mgt:desktop/master-task-list|Master Task List]]](C:/data-mybizz-mgt/desktop/master-task-list.md).
- **The gate proof:** on the first run, an agent deliberately attempts to write a gate row through `pdlf-sql.sh`, and the ledger must refuse it (test PR-03).
- **Testing:** every step has its test specification (`{step}-test-spec.md`), drawn from the test suite in `C:\dev\project-library-global\test-suite\`, which includes the testing and quality methodology.

### 10. How each step is designed

**4.1 Intent first, then the plan, then the step.** For each step, write its build-plan entry first (what it must achieve, what it starts from, what it produces, who carries it out, what it must be built so that), and have the developer approve the entry before the step file is touched. The step file is then written to the entry, never the other way round.

**4.2 Choose skills from the catalogue, deliberately.** For each step, read the catalogue and name the skill that best serves it, with the reason. Read that skill's own source before designing around it, and record what it really does in the build-plan entry. Phase C has clear candidates that were not used in Phase B: Anvil's `data-models`, `anvil-yaml` and `client-forms` for the tables and forms; `wizard`, which walks a person through steps only they can perform, for the manual steps in the Anvil editor (Step 17); and `writing-for-agents` whenever a step file is written, because step files are instructions for an agent.

**4.3 Anvil and our standards in every step.** Every build-plan entry names the `project-library-global` standard and the Anvil skill it applies. This is the table "which standard each step applies", built step by step instead of afterwards.

**4.4 One home for every rule.** Rules that apply to every step live once in the build plan. A step file holds only what is particular to that step. No step repeats a shared rule in its own words.

**4.5 One step file, nothing beside it.** No new build notes and no hand-drawn decision trees. If a picture is needed, it is generated from the step file, so that it cannot drift.

**4.6 A lesson goes straight into its source.** When building a step teaches something, the lesson is written at once into the build plan's rules, the specification it concerns, or `project-library-global`, never only into a log.

**4.7 Fit for purpose before thoroughness.** For each step, ask whether it earns its place. The "pull to local" steps (18 and 33) share one procedure. For each review, ask what only it covers, so that the developer is never asked the same question twice.

**4.8 Proven before finished.** A step is recorded as built when its documents are complete, as proven when `mb-3-cs` has run through it, and as finished when it has been packaged as its module. The order in which the phases pass through these stages is set out in the [[[pdlf:pdlf-library/docs-local/app-factory-docs-update-method|App Factory Docs Update Method]]](C:/pdlf/pdlf-library/docs-local/app-factory-docs-update-method.md).

---

## The Build Plan

### The steps

Every step's entry is held in its own build plan, `{letter}{number}-build-plan.md`, in its phase folder (section 7). Steps 13, 24, 25, 27, 28, 29 and 30 are not used; each has a placeholder file.

### Phase G — Remaining apps

**Must achieve:** the steps that build the rest of the five-app set in the same pipeline: `blank_client_template`, the release image and the test client instance, the provisioning procedure and the README App 3 and `{slug}-deploy` carry; App 5 is built in the project `mb-5-mgmt`. Provisioning a client instance creates its container on a Hetzner application server, its database in the Ubicloud service and its R2 storage in the client's own Cloudflare account, and follows [[[default:specifications-global/spec-client-activation-runbook|Client Instance Activation Runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md), with `wizard` instructions for every manual step. App 5 receives the client instances' health metrics, as the observability ADR sets out. Not yet designed.

Phase G must also achieve, each item checked as it is set up:

- **App 3 as every client runs it:** App 3 depends on App 2, `master_template`, and on no other app directly, so `m3` and Anvil Routing reach it through App 2; it holds one startup module and no form or server module; `{slug}-deploy` holds the release image definition, its checks and its build workflow, as [[[default:specifications-global/spec-client-app-and-deploy|Client App and Deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) sets out.
- **The platform of Mybizz,** as the runbook's platform set-up sets out: Mybizz's Ubicloud database service at its stage, with its standby, the Sunday 06:00 UK maintenance window, its firewall admitting only Mybizz's Hetzner servers and the provisioning database role that creates each client's database user with its three limits; the project's Hetzner project, its firewall and its first `CPX42` application server running Docker, Caddy and the provisioning runner ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 4); the release image in GitHub's container registry; the test client instance.
- **The test client instance set up exactly as every client is:** its domain proxied through Cloudflare with the web application firewall, DDoS protection and bot blocking on, and its R2 bucket's backup lock rules set.
- **App 5's operating keys and checks:** the Hetzner API key of Mybizz's Hetzner project, the Ubicloud API key and each runner's Uplink key in App 5's Vault ([[[default:security-global/cloud/sec-client-provisioning-security|Client Provisioning Security]]](C:/dev/project-library-global/security-global/cloud/sec-client-provisioning-security.md)); the UptimeRobot check on App 5's status endpoint; the two CloudWatch alarms on Mybizz's SES account; the Groq organisation spend limit with its alerts ([[[default:adr-global/adr-fair-use-limits|Fair-Use Limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md)).
- **The `{slug}-deploy` workflows:** the release image scanned at every build and every week, each finding reported to App 5 with its 14-day countdown for high and critical findings, a build containing end-of-life software failed, each image signed at build, and the registry cleaned at every release ([[[default:adr-global/adr-dependency-update-model|Dependency Update Model]]](C:/dev/project-library-global/adr-global/adr-dependency-update-model.md)).
- **The pre-launch conditions** of Client Instance Hosting section 10, each proved by its test in the catalogue (RL-13 to RL-22).
