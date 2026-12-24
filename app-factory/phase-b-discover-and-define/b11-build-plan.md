---
title: "b11-build-plan"
doc-id: "mb-4f446919"
updated: "2026-12-25"
---
# Step 11 — Init: Build Plan

## Step entry

### Phase B — Discover and Define

Ends with the gate `domain-locked` (Step 16).

#### Step 11: Init

**Must achieve:** a sound foundation for the project and the app being started: its folders and repositories exist and are linked to GitHub, its project library has the standard structure, it is registered in GBrain and covered by the commit tools, its record is in the ledger, and the app is ready to be tested, so that every later step can rely on all of it without checking again.

**Starts from:** the entry record and the `projects` row the orchestrator wrote ([[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md)); for route B, the project's existing apps and project library; David's answers; the project's folders, which David made by hand, and the list of standard folders in [[[pdlf:app-factory/phase-b-discover-and-define/b11-config|Step 11 Configuration]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-config.md); the blank pre-project files at `C:\pdlf\pdlf-library\templates-local\pre-project\`; the test suite's templates and `ts_local.sh` at `C:\dev\project-library-global\test-suite\`; the ledger; GBrain.

**Produces:** the project folder `C:\dev\dev-{slug}\` shown to hold every standard folder: the app folders `{slug}-app1`, `{slug}-app2`, `{slug}-app3` and `{slug}-deploy` (for entry 08, the project `mb-5-mgmt`: the folder `mb-5-mgmt` and its project library), and the project library `{slug}-project-library`; App 1 (or, for entries 07 and 08, App 3 or App 5) cloned from GitHub into its folder, with the Users service switched on; for entry 07, also the `{slug}-deploy` repository cloned into its folder; for an app that holds code (App 1 or App 5), its `tests\` folder with the test templates, its `.env` and a working local runtime; a `.gitignore` in every repository; for a new application, the three blank pre-project files in `pre-project\`; the Matt Pocock configuration in `docs\agents\`; for route B, the refile map in the project library's `wip\`, and every existing document refiled in place under the library's folder rules; for entries 02 and 03, the entry's checks file and Step Receipt in `pdlf-outputs\a02\` or `a03\`; the GBrain source `{slug}-project-library`; the `projects` row; the PR-09 evidence, the Step Receipt and the BFT record in `pdlf-outputs\b11\`.

**Carried out by:** Claude Code. Four actions belong to David and are never done by the agent: creating each app in Anvil (which creates its code repository on GitHub); switching on the app's Users service and adding its `role` column; writing the app's `.env`; and every commit and push.

**Must be built so that:**
- it reads the entry record and runs one of three routes: **A**, a new project (entry 02); **B**, an application with material (entry 03); **C**, a new app in an existing project (entries 07 and 08);
- before anything is created, it runs the foundation checks: the ledger answers on port 5433 with its seven tables; GBrain answers and the sources `default` and `pdlf` are registered; the clone of Anvil's skills is present at `C:\mybizz\anvil-agent-references`; the Anvil command-line tool `anvil` is installed; every skill this step and Steps 12 to 16 use is installed; the test tools of the test suite are installed at their approved versions (Java 21, `gitleaks`, and in `~/mybizz-test-tools/venv` the Anvil App Server, Anvil Uplink, pytest, pyotp, aiosmtpd and PyYAML); any failure stops the step with a deviation;
- the slug, the project's name and the mode are read from the `projects` row the orchestrator wrote at the entry; the slug is the App 1 repository's name without `-app1`, all lowercase, with its hyphens kept; Step 11 asks David only for the domain;
- David makes every project folder by hand; the agent checks the project folder and the project library against the list of standard folders in [[[pdlf:app-factory/phase-b-discover-and-define/b11-config|Step 11 Configuration]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-config.md), names every missing folder to David, and stops until he has made it; the agent creates none of them;
- the code repository of App 1, 2, 3 or 5 always comes from Anvil: David creates the app in his Anvil account and connects it to GitHub as `{slug}-app{n}`; the agent gives him exact numbered instructions made with the `wizard` skill, then brings the repository into the app folder, which may already hold files, with `git init`, `git remote add origin`, `git fetch origin` and `git checkout` of the repository's default branch, because `git clone` needs an empty folder; it checks the clone holds `anvil.yaml`, and writes in it only the sign-in settings below;
- the same `wizard` instructions have App 1 and App 5 depend on `m3-custom-theme` on its `master` branch, the only theme every Mybizz application uses ([[[default:specifications-global/spec-ui-standards|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md)), so no app starts on Anvil's own Material 3 Theme, and on Anvil Routing at version tag `v0.7.0`, which every Mybizz app carries;
- the same `wizard` instructions have David switch on the app's Users service, allowing authenticator apps, security keys (FIDO2) and two-factor reset by email, and add a text column `role` to the Users table in the Data Tables view; the agent then pulls the app, checks `anvil.yaml` holds the Users service, and sets every sign-in setting of [[[default:shared-features/shared-f-001/specification|f-001 Specification]]](C:/dev/project-library-global/shared-features/shared-f-001/specification.md) section 1.1 in `anvil.yaml` with the `anvil-yaml` skill and David's permission: email and password only, email confirmation required, remember-me off, the second factor never remembered, self sign-up off, embedding off; every package of an app that holds code is given its exact version;
- every app folder has a `.gitignore`, which keeps out `.env`, credentials, `__pycache__`, test output, the code graph and development files, because everything committed is pushed to Anvil; a repository without one gets the text in the Step 11 configuration, and one that lacks lines of it has them added with David's permission; the `.gitignore` is in place before `.env` exists;
- an app that holds code (App 1, App 5) gets its test setup; App 3 holds no code and gets none: the folders `tests\logic\`, `tests\integration\` and `tests\security\`; the templates `conftest.py`, `pytest.ini` and `ts-config.yaml` copied into `tests\`, with `role: app1` in `ts-config.yaml`; and `test_pr09_environment.py` copied into `tests\integration\`; a copy that exists and differs from its template is replaced with David's permission;
- App 1 and App 5 each get their web address, `{slug}-app1.mybizz.live` for App 1 and `mb-5-mgmt.mybizz.live` for Mgmt, set by David in Anvil and Cloudflare with the `wizard` instructions, as [[[pdlf:app-factory/pdlf-build-plan]]](C:/pdlf/app-factory/pdlf-build-plan.md) sets out under Hosting; App 2 and App 3 have none, because App 2 is reached only as a dependency and App 3 only runs inside the release image;
- for the App 3 run (entry 07), the agent brings `sassycomapp/{slug}-deploy` into `{slug}-deploy`; David first creates the repository on GitHub, public and empty, with the same `wizard` instructions, only if it does not exist; `{slug}-deploy` is a GitHub repository only, never an Anvil app, because it holds the release image definition ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)), which Phase G builds;
- for an existing application, only the app the run works on is set up and checked; the project's other apps are set up in their own runs;
- the agent gives David the one command that writes the app's `.env` (`ts_local.sh {app folder} init`), because no agent reads or writes `.env`; the step waits until David confirms;
- the agent starts the local runtime with `ts_local.sh {app folder} start`, runs the PR-09 test through `ts_local.sh {app folder} run`, saves its JUnit output in `pdlf-outputs\b11\`, and stops the runtime; a failure stops the step with a deviation;
- the project library is created on GitHub as a public repository only with David's permission; David's refusal stops the step, because there is no project without it;
- the blank pre-project files are placed in `pre-project\` for a new application, and David is asked to fill them in;
- the Matt Pocock setup runs `setup-matt-pocock-skills` in the project library with PDLF's answers fixed in advance, so David only confirms: tickets are local markdown files in `pdlf-tickets\`; the five standard triage labels; single context, with the glossary at `docs-local\GLOSSARY.md` and decisions in `adr-local\`; the skill never creates a `CLAUDE.md`;
- the project library is registered in GBrain as the federated source `{slug}-project-library`;
- the agent gives David the exact lines that add the project library to `mb-doc-check.sources` and to `commit-all.sh`, and the command that installs the commit hook; the step does not finish until David confirms, because otherwise the project's first commit bypasses the hook;
- for an application with material, the existing project library is worked on in place: it keeps its folder, its GitHub repository and its GBrain source; its `AGENTS.md` holds the library's standing rules and applies in every step; where it and a PDLF step disagree, the step wins;
- for an application with material, the project folder and the project library pass the same folder check as a new project, so every project has the same structure;
- for an application with material, each existing document that is not in the folder the library's rules give it is refiled in place, as a refile map sets out, which the agent writes and David approves, by the script `migrate-project-context.py`: each file is moved with `git mv`, so its history follows it, and takes the place and name the folder rules give it, replacing a placeholder where one stands; each document keeps its `doc-id`, so the commit hook rewrites every link to it; the commit tool's link check must then find no broken link; Step 12 reads the refiled documents;
- for an application with material, the only changes to what exists are missing `.gitignore` lines, sign-in settings, package versions and test templates that differ, and broken links or registrations, each made only with David's permission; David confirms each repository's data is sound, and an old name is reported, never renamed; where the app's Users service, its `role` column, its test setup or its `.env` is missing, it is added as in route A, the Users service and `.env` by David;
- for an application with material, a reference platform's material held anywhere in the project library other than `reference-platform-local\` is reported, and moved there only with David's permission, because that folder is ignored by git, so its material is never committed and never indexed by GBrain;
- for an application with material, `graphify` builds the code graph of the app the run works on, from its code files only, because forms, tables and services are read directly from `anvil.yaml` and the form files, and GStack `/cso` scans the existing public repositories for secrets; a secret found is removed and rotated before the step ends;
- for a new app in an existing project, the health check runs first, then only that app's part is done; the project library is not touched; at Mgmt's first entry, while `mb-5-mgmt` is not yet in PDLF, there is no opening health check, and its project library is set up too: folders, Matt Pocock setup, GBrain, commit tools and the `projects` row;
- the `projects` row, written by the orchestrator, is completed with the library path, the GBrain source and every app's path and Anvil address known so far;
- after a project library joins GBrain, David gives Claude Code the prompt that refreshes the system documents of GBrain and `mb-doc-check`, because each lists every source;
- for entries 02 and 03, whose project library does not exist when the entry is taken, Step 11 writes the entry's checks file and Step Receipt from its entry row once the library exists;
- the security review `mb-sentinel-review` runs on the step's output at High scrutiny, because the app repositories are public and nothing secret may enter them; a Flag or Escalate stops the step; its `triage_findings` row is checked before the step finishes;
- the step ends with [[[pdlf:pdlf-library/operating-procedures/sop-health-check|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) as its self-audit: every failure is reported, nothing is fixed without David's permission;
- its ledger row is `step_type = 'skill'`, `skill_family = 'claude-code'`, `run = 'app{n}'` and `app_number` = `n`, for the app worked on.

**BFT level:** Full, because Step 11 makes the structural decisions everything else stands on.

**References:** [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger|Spec: Postgres Ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md), [[[default:specifications-global/spec-five-app-architecture-model|Five-App Architecture Model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md), [[[pdlf:pdlf-library/specifications-local/spec-skill-context-pack|Spec: Skill Context Pack]]](C:/pdlf/pdlf-library/specifications-local/spec-skill-context-pack.md), [[[default:specifications-global/spec-security|Security Specification]]](C:/dev/project-library-global/specifications-global/spec-security.md), [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md).

**Skills.** Every skill's output is used by the step named after the arrow.
- `setup-matt-pocock-skills` (Matt Pocock): configures Matt's skills for the project, once → every later Matt Pocock skill.
- `wizard` (Matt Pocock): numbered instructions for creating each app in Anvil and switching on its Users service → the clone of each app's repository and test PR-09.
- `graphify`: for an existing application (route B), builds the code graph of the existing app → Steps 12 and 16.
- `/cso` (GStack), static scan: for an existing application (route B), scans the existing public repositories for secrets → this step's Sentinel review.
- `mb-sentinel-review`, High → `triage_findings`, checked before the step finishes.

**Layers with no skill:** display (no design exists yet); GStack workflow (the step only sets up).

**Testing:** [[[pdlf:app-factory/phase-b-discover-and-define/b11-test-spec|Step 11 Test Specification]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-test-spec.md): the foundation is sound, nothing secret is public, and the app is ready to be tested.

**Standards:** [[[default:specifications-global/spec-five-app-architecture-model|Five-App Architecture Model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md).

## Why it is built this way

- **Three routes, one end.** A new project, an existing one and a new app differ only in how their repositories are obtained and checked. The same closing health check proves each is sound, so every later step can rely on the same foundation.
- **Foundation checks first.** A missing tool found at Step 15 costs a half-finished review; found at Step 11 it costs nothing.
- **Anvil creates the code repository.** An Anvil app's repository must come from Anvil, or Anvil cannot synchronise with it.
- **David makes the folders; Step 11 checks them.** One list of standard folders gives every project the same structure, and the check stops a run on an incomplete project. An app's repository is brought in with `git init` and `git fetch`, because `git clone` works only into an empty folder.
- **David switches on the Users service; the agent sets it.** A service is switched on in Anvil, and its settings are then written in `anvil.yaml` by the agent as f-001 sets them, so they are the same for every Mybizz app. David adds the `role` column in the Data Tables view on the same visit, the simplest route for a brand-new app.
- **The test setup at the start.** PR-09 proves the local runtime, both Uplink connections, a `TEST_` user's second factor and the mail catcher once, before any later step relies on them.
- **David writes `.env`.** It holds keys, and no agent reads or writes it; `ts_local.sh` loads it into the processes it starts without showing its values.
- **The `.gitignore` texts are in the configuration.** Every repository is public, so each one starts with the same protection against publishing a secret.
- **Tickets in the project library.** Tickets are documentation, so they live with the project's documents, never in an app's code.
- **Commit coverage confirmed before the end.** A project library outside the hook would be committed without identities, link repair or a GBrain update.
- **Nothing existing is changed without permission.** An existing application's material is David's.
- **Existing material refiled in place.** Moving each document with `git mv` inside the one repository keeps its history; keeping its identity lets the commit hook carry every link with it. The project library stays the one place every later step reads, with no second copy for agents to search.
