---
title: "final-readiness-audit-2026-12-13"
updated: "2026-12-14"
doc-id: "mb-d42898a5"
---
# Final Readiness Audit Before the PDLF Build

Audit of the four projects, `project-library-global`, `project-template`, the project-context concept and the PDLF set-up under Claude Code, against `handover-2026-12-13-final-readiness-audit.md`. Every fact below was checked live on 2026-12-14 unless labelled otherwise.

Labels: **verified** (checked live, sound), **outstanding** (checked live, wrong or missing), **partly done**, **decision** (needs David's intent).

---

## Part A — How Step 11 works without the project-context folder

### A.1 How Step 11 works today (as written, verified)

1. **Route A, a new project (entry 02):** Step 11 copies `C:\dev\project-template\dev-(SLUG)\` into `C:\dev\dev-{slug}\`. It then creates the project library on GitHub and places three blank pre-project files in `{slug}-project-library\pre-project\`. David fills them in before Step 12.
2. **Route B, a project that already has material (entry 03):** Step 11 renames the existing library's GitHub repository to `{slug}-project-context`. It moves the library's whole contents into that folder and makes a new, empty library from the template. Claude then writes a migration map. The script `migrate-project-context.py` moves every file into the new library, and the context folder is retired.
3. **Route C, a new app in an existing project (entries 07 and 08):** sets up only that app. The project library is not touched.

### A.2 How Step 11 must work now (Claude's design, for approval)

1. **Where the developer puts pre-development material:** directly into the project library, `C:\dev\dev-{slug}\{slug}-project-library\`, in its `pre-project\` folder. No second folder, no second repository, no rename.
2. **First run of `/pdlf-init` on a new project (route A):** Step 11 copies the template and places the material in `pre-project\`. This is what happens today; only the instruction about where David puts his material changes.
3. **First run on a project whose library already exists (route B):** Step 11 works **in place**, in five stages:
   - (a) it compares the existing library with the template's `(slug)-project-library\`;
   - (b) it adds only the folders and files the library lacks;
   - (c) it writes a refiling map (`wip\context-migration-map.md`) that names each existing file's correct folder, using the same rules as today;
   - (d) David approves the map;
   - (e) the files are moved inside the same repository, keeping each `doc-id`, so the commit hook repairs every link.
4. **What disappears:** the GitHub rename, the `{slug}-project-context` folder and its GBrain source, the retirement commands, and `migrate-project-context.py` in its present form. The script becomes an in-place refiling script: same map format, source and target in one repository.
5. **Answer to David's question:** yes. On its first run, Step 11 compares the active project library with the project template, adds the missing folders, and then refiles the existing material into the library's proper folders, with David approving the map first.

---

## Part B — Close-out and PDLF under Claude Code

1. **Is `/mb-close-out` invoked the same way in Claude Code?** No, not today (**outstanding**). The skill is installed only for OpenCode (`~/.config/opencode/skills/mb-close-out/`). Claude Code reads skills from `~/.claude/skills/`, and no `mb-close-out` is there. Typing `/mb-close-out` in a Claude Code session finds nothing.
2. **Does the close-out work the same way once installed?** Mostly yes:
   - Its steps are the same: session page, candidate facts, project documents, `commit-all.sh --status`, one approval gate, then David's terminal block.
   - Three parts are wrong under Claude Code:
     - Rule 2 hands David `mg-grant` lines. Claude Code has no `mg-grant`: a blocked write is an approval button in the app.
     - Step 3 names only `mb-3-cs`, `mb-4-ecom` and `pdlf`.
     - The installed copy and the source differ only in front matter (`name`/`description` against `title`/`doc-id`/`updated`). That difference is the standing rule for installed skills, so it is not a defect.
3. **The same gap covers PDLF as a whole** (**outstanding**). The PDLF steps call 36 skills by name: `pdlf-init`, `mb-sentinel-review`, `wizard`, `graphify`, `anvil-yaml`, `setup-matt-pocock-skills` and others. All 36 are installed only in OpenCode's folders (`~/.config/opencode/skills`, `~/.agents/skills`), so none is installed for Claude Code.
4. **What is sound** (**verified**):
   - The ledger answers through `pdlf-sql.sh`.
   - Gates are locked to `pdlf_developer`.
   - `commit-all.sh` lists all five documentation repositories, and every GBrain source is registered and synced on 2026-12-13.
   - The Claude Code controls passed their proof test for `Projects-CS`.
5. **The fix:**
   - David links each skill folder into `~/.claude/skills/` with one command. A link, not a copy, so `commit-all.sh` keeps one source up to date.
   - A new session proves that the skills are listed.
   - `mb-close-out` gets its three corrections.
   - PDLF's "carried out by OpenCode" wording becomes "Claude Code" (finding 2).

---

## Part C — Findings, in dependency order

| No. | Where | What is wrong | Why it matters | Exact fix | Who | Label |
|---|---|---|---|---|---|---|
| 1 | `~/.claude/skills/` | None of the 36 PDLF skills is installed for Claude Code | PDLF cannot run in Claude Code; `/pdlf-init` and `/mb-close-out` do not exist there | David runs the link command in task R1; a new session lists the skills; Claude adds a "Skills" table to `claude-code-config.md` | David, Claude | outstanding |
| 2 | PDLF: 100 files, 170 mentions of OpenCode; `pdlf-init` description; ledger value `skill_family = 'opencode'` | PDLF names OpenCode as the executor and `~/projects/{slug}-app1` as the place to start | The agent would follow OpenCode-only instructions (Plan/Build mode, `opencode.json`, Cupcake proofs) | Sweep: executor becomes Claude Code; start place becomes the workspace `Projects-<name>`; `skill_family` value `claude-code` for new rows (old rows kept) | Claude | outstanding |
| 3 | `C:\mybizz\mb-close-out\mb-close-out.md` Rule 2, Step 3 | `mg-grant`; only three projects named | Wrong instructions to David; Mybizz-FDA and Mybizz-Subs project documents skipped | Rule 2: a blocked write is approved by David in the app; Step 3: `mb-1-fda`, `mb-2-subs`, `mb-3-cs`, `mb-4-ecom`, `pdlf` | Claude | outstanding |
| 4 | Step 11 and 22 other places (list in task R4) | Project-context concept still described | Step 11 would rename a library and create a context folder that the design dropped | Part A.2 design written into every listed file; `migrate-project-context.py` becomes in-place | Claude | outstanding |
| 5 | Restart point of `mb-3-cs` | `mybizz-suite-design.md` 3.1 item 3 says "continues where it stopped" (Step 23). `pdlf-todo.md` G5.2 and `master-task-list.md` mb-3-cs item 1 say Steps 12 to 16 are reopened first | The Step 12 to 22 outputs predate the shared selling module, the practitioner rename, recurring meetings and the 96-table scope; Step 23 would review a stale design | **Decision Q1** | David | decision |
| 6 | `mybizz-suite-design.md` 3.1 item 3 | Names migration rows 2026-12-08 and 2026-12-11; omits 2026-12-13 | The practitioner rename could be missed | Add the 2026-12-13 row | Claude | outstanding |
| 7 | Easyship research (suite decision 10) | Not done | Decision 10: all research finishes before any build | Claude researches Easyship's public documentation; new file `project-library-global/docs-platform/mybizz-easyship-research.md` (beside `mybizz-stripe-research.md`) | Claude | outstanding |
| 8 | Paddle price overrides and local-price page script | Not confirmed | Same rule; no cost | Claude checks Paddle's public documentation; records the result in `spec-client-billing.md` | Claude | outstanding |
| 9 | `adr-common-and-trade-modules` | Cited by nine Mybizz-CS documents; does not exist (`master-task-list.md` project-library-global item 1) | Broken design reference read at Step 12 | Claude writes the ADR from the rule the CS design doc records | Claude | outstanding |
| 10 | 41 files in `security-global`, 3 ADRs, 3 PDLF specifications | About 165 links written as `` `[[name]]` `` in code marks; the hook never converts them | Not clickable, invisible to link checks and GBrain links | Remove the code marks so the hook converts each link; every target was checked and exists. `adr-form-architecture-and-state.md` line 131: `[[architecture]]` becomes `[[spec-anvil-platform-standards]]`. Example lines in `adr-document-frontmatter-and-identity.md` and `spec-nomenclature.md` stay | Claude | outstanding |
| 11 | `mb-4-ecom-app1` (Anvil) | No dependencies at all: no `m3-custom-theme`, no Routing v0.7.0 | Every app carries both | David adds both in Anvil; Claude checks `anvil.yaml` after the pull | David | outstanding |
| 12 | `mb-1-fda-architecture-reference.md` | "Anvil dependencies: `master_template`; through it, `m3`" omits Routing, which FDA App 1 and App 2 carry | Two statements of one fact disagree | Add Anvil Routing (`3PIDO5P3H4VPEMPL`) | Claude | outstanding |
| 13 | All four App 3s | Depend directly on `m3` and Routing; no dependency on App 2; no startup module | `spec-client-app-and-deploy.md` 2.1 requires App 2 only | Added as an explicit item to Phase G's "must achieve" in `pdlf-build-plan.md`, done by the App 3 run | Claude | partly done (by design) |
| 14 | All four `{slug}-deploy` repositories | Empty: no commits | Spec 3.1 contents are built in Phase G | Same Phase G item as finding 13 | Claude | partly done (by design) |
| 15 | `pdlf-build-plan.md` Phase G | "Not yet designed" | PDLF builds each phase when the run reaches it (`pdlf-todo.md` A1); not needed to start development | **Decision Q3** | David | decision |
| 16 | `C:\dev\dev-mb-1-fda\`, `C:\dev\dev-mb-2-subs\` | No `README.md`, no `wip\` (the template places both) | Two of the four project folders do not match the template | Claude creates both from the template | Claude | outstanding |
| 17 | `C:\dev\dev-mb-3-cs\wip\` (11 files) | October notes, OpenCode blocked-command notes, Python dumps; every note's issue is already resolved (checked: `contact-id` gone, glossary holds the terms) | Obsolete material an agent may read as current | Claude deletes the 11 files; `wip\` stays with `.gitkeep` | Claude | outstanding |
| 18 | `C:\dev\dev-mb-4-ecom\mb4ecom-config.yaml` | August snapshot naming `dev-mb4ecom`, `mb4ecom`, GBrain source `mb4ecom-code` (none exists) | Stale facts | Claude deletes it | Claude | outstanding |
| 19 | "shop" names | Folder `C:\data-mybizz-mgt\business\mybizz-shop`; workspace `~/claude-workspace/Projects-Shop`; `mybizz-structure.md` line 81. The container suffix in `mb-4-ecom-architecture-reference.md` and the hosting specification is already `-ecom` (verified) | One name per project | **Decision Q2**; then: Claude renames the folder and fixes line 81; David renames the workspace | Claude, David | decision |
| 20 | `~/claude-workspace/Projects-FDA/.claude/settings.local.json` | Missing | Mybizz-FDA runs alongside Mybizz-CS (suite design 3.1 item 4); without the file its session has no write fence | Claude drafts it from the `Projects-CS` file (approval button); David runs the governance proof test in a new FDA session | Claude, David | outstanding |
| 21 | `C:\mybizz\mb-project-docs\mb-project-docs.md` lines 41–42 | Rows for `mb-3-cs` and `mb-4-ecom` only | Mybizz-FDA and Mybizz-Subs documents never refreshed | Add `mb-1-fda` and `mb-2-subs` rows | Claude | outstanding |
| 22 | `C:\mybizz\mybizz-os-docs\os-reference-docs\repo-organization.md` | No mention of `mb-5-mgmt` | A reader cannot tell that the project is absent on purpose | One line: `mb-5-mgmt` is created by its own PDLF run (entry 08) and listed then | Claude | outstanding |
| 23 | `mybizz-structure.md` line 115 | "Last updated: 14 November 2026"; the docmap was rebuilt 2026-12-11 | Wrong date | Remove the date (the docmap is rebuilt by `build-docmap.py`) | Claude | outstanding |
| 24 | `master-task-list.md` (7 places), `mb-3-cs-app1` code comments (7 files), `access-matrix.yaml` line 1 | "Mybizz CS", "Mybizz Shop" without hyphen or with the old name | Naming rule | Correct each | Claude | outstanding |
| 25 | `pdlf-todo.md` A2, G, G5 | A2 (prove Phases A and B with OpenCode and Cupcake) is complete per the ledger; G still speaks of the project context | Stale to-do items | Remove A2; reword G; G5 follows Decision Q1 | Claude | outstanding |
| 26 | `master-task-list.md` project-library-global item 2 (Enterprise plan) | Already in `spec-client-billing`, `spec-client-instance-hosting` and the activation runbook | A done item still listed | Remove the item | Claude | outstanding |
| 27 | PDLF wording | 216 uses of "business" meaning a project (task 4 item 6) | Naming rule | Sweep, reviewed line by line | Claude | outstanding |
| 28 | `b16-build-plan.md`, `b16-reference.md` | Step 16 writes every term to the project glossary | Common terms belong in the global `GLOSSARY.md` | Step 16 writes common terms to the global glossary, trade terms to the project glossary | Claude | outstanding |
| 29 | `C:\mybizz\mybizz-config-docs\.sources\` | Git-ignored leftover from September, 5 files without front matter | Stray copy | Claude deletes the folder | Claude | outstanding |
| 30 | `docs-platform/stripe-config.md` "misfiled" | It is one of the six documents of the Stripe platform suite in `docs-platform` | Moving one file splits the suite | No move; close the item | David accepts | decision |
| 31 | Developer duties 4 and 5 | `ANTHROPIC_API_KEY` export; 904 GBrain lint warnings | Wrong sign-in risk; growing backlog | Claude gives the read-only locate command, then the removal line; Claude lists the lint types and fixes in one batch | David, Claude | outstanding |

---

## Part D — The 17 open items of the handover

| No. | Item | Live state | Closure |
|---|---|---|---|
| 1 | `project-template` not pushed | **Verified closed**: 0 ahead, 0 behind | Done |
| 2 | Project context still described | Outstanding, 22 files | Finding 4 |
| 3 | "business" wording in PDLF | Outstanding, 216 | Finding 27 |
| 4 | Step 16 global glossary | Outstanding | Finding 28 |
| 5 | `mb-project-docs` lacks FDA, Subs | Outstanding | Finding 21 |
| 6 | Easyship research | Outstanding | Finding 7 |
| 7 | Paddle confirmation | Outstanding | Finding 8 |
| 8 | CS schema migration (3 rows) | **Verified**: not applied; `anvil.yaml` holds `provider_id` 9 times | First task of the CS run by design (suite design 3.1 item 3); Finding 6 fixes the row list |
| 9 | Shop names | Container suffix verified fixed; folder, workspace and one line remain | Finding 19 |
| 10 | Stray items | Investigated: both obsolete | Findings 17, 18 |
| 11 | `mb-5-mgmt` absent | Verified absent; not stated | Finding 22 |
| 12 | App 3 schedules for David's review | Tables in `spec-client-app-and-deploy.md` section 6 and each architecture reference's App 3 table | Reviewed by Claude 2026-12-14: the four global tasks run 02:00 to 03:00 UTC, each project's daily tasks at 00:30 and from 03:30, so no two daily tasks share a time; every task names its feature; sound |
| 13 | Backup key pair | Belongs to the `mb-5-mgmt` design | Accepted until `mb-5-mgmt` (App 5 out of scope) |
| 14 | `mb-close-out`, docmap date, `stripe-config` | Skill difference is front matter only; date wrong; Stripe file correctly placed | Findings 3, 23, 30 |
| 15 | Videos without hyphen | Not spoken | Accepted |
| 16 | Developer duties 4, 5 | Recorded | Finding 31 |
| 17 | Ledger state | **Verified**: `mb-3-cs` only; Step 22 complete 2026-11-18, Step 23 next; `domain-locked` and `concept-locked` passed | Restart point is Decision Q1 |

---

## Part E — Remedial task list (for one approval)

| Task | Files and exact change | Who |
|---|---|---|
| R1 | One WSL command links every skill folder of `~/.config/opencode/skills/` and `~/.agents/skills/` into `~/.claude/skills/`; new session lists them; `claude-code-config.md`: new section "Skills" stating the link and its source folders | David, then Claude |
| R2 | PDLF executor sweep (finding 2): every step file, `pdlf-build-plan.md`, `pdlf-user-manual.md`, `spec-execution-discipline.md`; `pdlf-init` skill source description | Claude |
| R3 | `mb-close-out.md` Rule 2 and Step 3 (finding 3) | Claude |
| R4 | Step 11 redesign (finding 4): `b11-explainer.md`, `b11-build-plan.md`, `b11-reference.md`, `b11-config.md`, `b11-test-spec.md`, `a01-config.md`, `a03-build-plan.md`, `a03-reference.md`, `a03-explainer.md`, `a03-test-spec.md`, `pdlf-build-plan.md`, `pdlf-user-manual.md`, `pdlf-todo.md`, `spec-execution-discipline.md`, `global-content-discovery-and-application-discipline.md`, `pol-memory-and-knowledge.md`, `project-template/README.md`, `project-template/dev-(SLUG)/README.md`, `repo-organization.md`, `rules-cupcake-global/no_cross_project_filesystem_access_by_default.md`, `migrate-project-context.py` (in-place) | Claude |
| R5 | `mybizz-suite-design.md` 3.1 item 3: add row 2026-12-13, and the restart point per Decision Q1; `pdlf-todo.md` G5 and `master-task-list.md` mb-3-cs item 1 to match | Claude |
| R6 | Easyship and Paddle research (findings 7, 8): new `mybizz-easyship-research.md`; `spec-client-billing.md` Paddle lines. Web reads ask David's approval each time | Claude |
| R7 | New `adr-global/adr-common-and-trade-modules.md` (finding 9) | Claude |
| R8 | Link code marks removed in the files of finding 10 | Claude |
| R9 | Ecom App 1 dependencies in Anvil (finding 11); FDA architecture reference Routing line (finding 12); Phase G item for App 3 dependency, startup module and `{slug}-deploy` contents (findings 13, 14) | David, Claude |
| R10 | Folders: `README.md` and `wip\.gitkeep` in `dev-mb-1-fda` and `dev-mb-2-subs`; delete 11 files in `dev-mb-3-cs\wip\`, `mb4ecom-config.yaml`, `mybizz-config-docs\.sources\` (findings 16, 17, 18, 29) | Claude |
| R11 | Shop names per Decision Q2 (finding 19); `Projects-FDA` settings and proof test (finding 20) | Claude, David |
| R12 | App 3 schedules reviewed (item 12) | Claude, done |
| R13 | Text fixes: findings 21, 22, 23, 24, 25, 26, 28 | Claude |
| R14 | "business" to "project" PDLF sweep (finding 27) | Claude |
| R15 | Developer duties 4 and 5 (finding 31) | David, Claude |
| R16 | Re-check every finding live; David runs `commit-all.sh`; app-repository commit lines for `mb-3-cs-app1` | Claude, David |

---

## Part F — Outcome of the tasks

| Task | Outcome |
|---|---|
| R1, R3 | Done by Claude: `install-claude-skills.sh` and `verify-claude-skills.sh` written and tested on a copy (49 PASS); `mb-close-out`, `mb-project-docs`, `mb-sysdoc-creator`, `mb-archify-scope`, `mb-form-builder` and `pdlf-init` corrected; `claude-code-config.md`, `-reference.md`, `-explainer.md`, `gstack-config.md`, `gstack-reference.md`, `graphify-config.md` and `skills-catalog.md` state the Claude Code install. Open: David's commands 1, 2 and 7 |
| R2 | Done: every PDLF step, specification, explainer, the build plan, the user manual (rewritten) and `pdlf-init` name Claude Code, the project workspace and `pdlf-sql.sh`; gate protection is the ledger (`pdlf_agent` may only read `gates`, verified live); `mg-grant` and `net-grant` replaced by the workspace's `~/.gstack` permission and the app's approval box; reasons that cited Cupcake or blocked sub-agents corrected. Open: David's command 4 (`claude-code` skill family) |
| R4 | Done: Step 11 refiles in place (all five files); `migrate-project-context.py` rewritten and tested; Routing `v0.7.0` added to Step 11; Step 11's App 3 run now copies the deploy README and `.gitignore`; re-run procedure written in `a01-reference.md` section 6, `a01-config.md` and `spec-gate-procedure.md` |
| R5 | Done: suite design 3.1 item 3, `pdlf-todo.md` G5 and `master-task-list.md` mb-3-cs item 1 agree: re-run from Step 12, then the schema migration (A6), then Step 23 |
| R6 | Done from public documentation: `docs-platform/mybizz-easyship-research.md`; Paddle overrides and pricing-page script in `spec-client-billing.md` section 2. Four Easyship points and two Paddle points are unstated publicly and go to the free test accounts before Phase E (`pdlf-todo.md` G4) |
| R7 | Done: `adr-global/adr-common-and-trade-modules.md` |
| R8 | Done: code marks removed in 44 files; the `architecture` link points to `spec-anvil-platform-standards`; the three deliberate `[[name]]` examples kept |
| R9 | Done by Claude: FDA Routing line; Phase G item for App 3. Open: David's command 5 (Ecom App 1 dependencies in Anvil) |
| R10 | Done: 11 files deleted from `dev-mb-3-cs\wip\` (folder kept with `.gitkeep`); `mb4ecom-config.yaml` and `mybizz-config-docs\.sources\` deleted; `V2\README.md` added to the CS library. The FDA and Subs project `README.md` and `wip\`, and every `{slug}-deploy` README and `.gitignore`, are created by Step 11 at each project's run, one rule for every project |
| R11 | Done: `business\mybizz-shop` renamed `mybizz-ecom`; `mybizz-structure.md` line 81; settings for `Projects-CS`, `Projects-FDA`, `Projects-Shop` (to become `Projects-Ecom`) and `Projects-Subs`, each with `~/.gstack`. Open: David's commands 6 and 8 |
| R12 | Done: Claude reviewed the App 3 schedules; sound |
| R13 | Done: findings 21 to 25, 28 (Step 16 uses the common glossary). Finding 26 corrected: the Enterprise item was only partly done; Claude finished the four references, and the remaining hosting section belongs to the `mb-5-mgmt` run, as the master task list now states |
| R14 | Done: 209 uses of "business" meaning a project changed; uses meaning a real business kept |
| R15 | Duty 5 closed: the 900 lint warnings are two rules Mybizz's front matter omits by design, recorded in `gbrain-reference.md`. Duty 4 open: David's command 3 |
| R16 | Done by Claude: no broken link in any changed repository; every plain link has a target; scripts and settings files parse. Open: David's commands |

## Part G — Verdict

**GO for PDLF development, once David's command list is complete.** Every Claude task is done and re-checked. The remaining steps are David's: install the skills, commit, add the ledger value, set the Ecom App 1 dependencies, rename the Ecom workspace, and prove each workspace in a new session. When the check script passes in a new session and the session lists the skills, the GO is confirmed and `mb-3-cs` re-runs from Step 12.

## Part H — Underlying structure of the four projects (second pass)

Checked live on 2026-12-14 for `mb-1-fda`, `mb-2-subs`, `mb-3-cs` and `mb-4-ecom`.

| No. | Item | State |
|---|---|---|
| H1 | 20 repositories (4 libraries, 12 apps, 4 deploy): on GitHub, right branch, clean, pushed | Verified; deploy repositories empty until Phase G |
| H2 | GBrain: the four libraries registered (federated) and synced; Claude's search reaches every source | Verified |
| H3 | `mb-doc-check`: 18 documentation repositories clear, hook installed in each, slug self-test 0 differences, sources match GBrain | Verified |
| H4 | App dependencies: 11 of 12 apps carry `m3-custom-theme` and Routing `v0.7.0`; `mb-4-ecom-app1` carries neither, on GitHub as locally | Step 11 item 10 now checks both on every app and reports a gap; David checks Ecom App 1 in Anvil |
| H5 | `mb-close-out` in a project workspace | Fixed: session page and governed facts go to the project library; a write the workspace refuses becomes a line in David's terminal block (`mb-close-out` Rule 2, `mb-submit-memory` Steps 8 and 9) |
| H6 | `skills-catalog.md` | Updated: Claude Code invocation values (six skills `User`), Claude Code system row, Cupcake scoped to OpenCode, PDLF covers four projects |
| H7 | Approval before edits to `CLAUDE.md` and `AGENTS.md` | `protected-files-hook.sh` refuses every agent write to `CLAUDE.md` and `AGENTS.md` (an "ask" answer proved unreliable in the app); the agent drafts, David copies; proof test 7 |
| H8 | Project workspaces load no project rules | Fixed: each of the four project workspaces has a `CLAUDE.md` that imports the project library's `AGENTS.md` |
| H9 | Repository register | Four missing app rows added |
| H10 | Secrets in plain text: OpenAI key (twice), Voyage key and OpenCode server password in `~/.bashrc`; OpenAI and Voyage keys in `~/.claude.json` | David moves every secret into `~/.secrets/env`, rotates the OpenAI key, and re-registers the GBrain connection to read `~/.secrets/env` |
| H11 | Task lists | Fixed: `master-task-list.md` is the one task list; every task states why it waits and what releases it. `pdlf-todo.md`, `system-adjustments-task-list.md`, `current-critical-tasks-and-system-setup.md`, `mb-1-fda-pre-pdlf-todo.md` and the once-off section of `developers-duties.md` are retired, and every reference points to the master list. Paddle sits under `mb-5-mgmt` |
| H12 | Brevo in the `mb-3-cs` library | Fixed: no Brevo mention remains in the library; the decision record is named `adr-amazon-ses-email-and-crm` everywhere. The empty module `brevo_campaigns_integration.py` is deleted from App 1 in Anvil by David, then pulled. Brevo is named correctly in Mybizz's own business mail documents (`marketing\web-and-email`) and in the secret scanner `ts_scan.py` |

## Part I — Verdict

Governance proof test (8 tests, `claude-code-reference.md`) run on 2026-12-14 in each project workspace. Every test passed in each.

| Project | Workspace | Proof test | Underlying structure | Verdict |
|---|---|---|---|---|
| `mb-1-fda` | Projects-FDA | 8 of 8 pass | Repositories, GBrain, close-out, dependencies sound | GO |
| `mb-2-subs` | Projects-Subs | 8 of 8 pass | Repositories, GBrain, close-out, dependencies sound | GO |
| `mb-3-cs` | Projects-CS | 8 of 8 pass | Repositories, GBrain, close-out, dependencies sound; App 1 schema matches the design | GO |
| `mb-4-ecom` | Projects-Ecom | 8 of 8 pass | Repositories, GBrain, close-out sound; App 1 in step with Anvil, dependencies on GitHub | GO |

PDLF is GO under Claude Code. Every open task is on `C:\data-mybizz-mgt\desktop\master-task-list.md`, with why it waits and what releases it.
