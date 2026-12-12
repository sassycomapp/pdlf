---
title: "change-list-pdlf-shared-app5"
updated: "2026-12-12"
doc-id: "mb-6491898b"
---
# Change List — PDLF for the Shared App 5 and `{slug}-deploy`

## Purpose

PDLF still builds App 5 inside each project and creates `{slug}-app4`. The agreed design is in `spec-client-app-and-deploy.md`, `spec-five-app-architecture-model.md` and `spec-nomenclature.md`:

- each of the four projects holds `{slug}-project-library`, `{slug}-app1`, `{slug}-app2`, `{slug}-app3` and `{slug}-deploy`;
- App 5 is one app shared by every project, built as the PDLF project `mb-5-mgmt` after the four projects are built, and tested live with them before the first client.

## The PDLF rules after the change

| # | Rule |
|---|---|
| R1 | App 5 is built in its own PDLF project, slug `mb-5-mgmt`: project folder `C:\dev\dev-mb-5-mgmt\`, app folder `mb-5-mgmt` (`C:\dev\dev-{slug}\{slug}`), project library `mb-5-mgmt-project-library`. |
| R2 | Entries 02 to 07 run for the four projects. Entry 08 runs only for `mb-5-mgmt`, once the four projects are built and shown healthy. Entries 09 and 10 run for App 3 in one of the four projects, or for App 5 in `mb-5-mgmt`. |
| R3 | App 5 is designed by Steps 12 to 16 from its own pre-project files in `mb-5-mgmt-project-library`, the approved App 1 design docs of the four projects, and the management, observability and five-app documents of `project-library-global`. |
| R4 | `mb-5-mgmt` has its own glossary, `mb-5-mgmt-project-library\docs-local\GLOSSARY.md`. Names shared by every application keep the names `spec-nomenclature` gives them. |
| R5 | In the App 3 run (entry 07), Step 11 brings `sassycomapp/{slug}-deploy` into `{slug}-deploy`, creating the GitHub repository first only if it does not exist. It is public and empty, and never an Anvil app. |
| R6 | Web addresses: App 1 is `{slug}-app1.mybizz.live` for each of the four projects; App 5 is `mb-5-mgmt.mybizz.live`. |
| R7 | At release (Step 42), the agent writes the release's table changes into App 3's `anvil.yaml`; David does the Resolve step in Anvil and pushes App 1's tag into App 2. |
| R8 | The folder name rule: every app folder bears the name of its Anvil app and GitHub repository. |

## Changes

| # | File | Change |
|---|---|---|
| 1 | `app-factory\pdlf-build-plan.md` | Folder tree: `{slug}-app4` becomes `{slug}-deploy` ("the release image definition every client instance of the project runs"); the `{slug}-app5` line is removed, and a line below the tree says App 5 is the project `mb-5-mgmt` (R1). The paragraph "Each code repository of Apps 1, 2, 3 and 5" becomes "Each code repository of Apps 1, 2 and 3, and App 5's `mb-5-mgmt`"; `{slug}-app4` becomes `{slug}-deploy`; its link becomes `spec-client-app-and-deploy`. The naming paragraph takes R8, and `{slug}-app4` becomes `{slug}-deploy`. The App 5 row becomes `mb-5-mgmt`, "The Mybizz management app, one app shared by every project: provisioning, health monitoring, billing automation and release distribution." "PDLF develops Apps 1, 3 and 5, and the release image definition in `{slug}-app4`" becomes "PDLF develops, in each project, Apps 1 and 3 and `{slug}-deploy`, and App 5 in the project `mb-5-mgmt`". The README sentence names `{slug}-deploy`. The address table lists only `mybizz.live`, the four projects' App 1 and `mb-5-mgmt.mybizz.live` (R6), dropping the stale `mb-1-edu` and `mb-5-hosp` rows. The entries table: 08 "App 5, in the project `mb-5-mgmt` only"; 09 and 10 "App 3 of a project, or App 5 of `mb-5-mgmt`" (R2). The "Must achieve" line and the workflows line: `{slug}-app4` becomes `{slug}-deploy`. |
| 2 | `app-factory\README.md` | Entry list unchanged in meaning; no change. |
| 3 | `app-factory\phase-a-init\a07-build-plan.md` | "`{slug}-app4` with App 3" becomes "`{slug}-deploy` with App 3"; link becomes `spec-client-app-and-deploy`. |
| 4 | `app-factory\phase-a-init\a08-build-plan.md`, `a08-explainer.md` | "for a business whose existing apps are shown healthy" becomes "for the project `mb-5-mgmt`, once the four projects are built and shown healthy" (R2); "from App 1's approved design doc and its role in the five-app structure" becomes the inputs of R3. |
| 5 | `app-factory\phase-a-init\a08-reference.md` | Item 1: the folder `{slug}-app5` becomes `C:\dev\dev-mb-5-mgmt\mb-5-mgmt`. |
| 6 | `app-factory\phase-a-init\a08-config.md`, `a08-test-spec.md` | The project slug is fixed as `mb-5-mgmt`; the app folder is `C:\dev\dev-mb-5-mgmt\mb-5-mgmt`. |
| 7 | `app-factory\phase-a-init\a09-config.md`, `a10-config.md` | App 5 commands: `/mnt/c/dev/dev-{slug}/{slug}-app5` becomes `/mnt/c/dev/dev-mb-5-mgmt/mb-5-mgmt`; App 5's project library is `mb-5-mgmt-project-library`. |
| 8 | `app-factory\phase-a-init\a09-*.md`, `a10-*.md` (build plan, reference, explainer, test spec) | "App 3 or App 5" stays; one sentence is added: "App 3 is worked on in its project; App 5 in the project `mb-5-mgmt`" (R2). |
| 9 | `app-factory\phase-b-discover-and-define\b11-build-plan.md` | "Produces": app folders `{slug}-app1`, `{slug}-app2`, `{slug}-app3`, `{slug}-deploy`; for entry 08, the folder `mb-5-mgmt` and its project library; `{slug}-app4` becomes `{slug}-deploy`. The address line takes R6. The App 3 run line takes R5. |
| 10 | `app-factory\phase-b-discover-and-define\b11-config.md` | App folders row: `{slug}-app1`, `-app2`, `-app3`, `-deploy`; for `mb-5-mgmt`, `mb-5-mgmt`. Repository row: `sassycomapp/{slug}-deploy`, created on GitHub only if missing (R5). |
| 11 | `app-factory\phase-b-discover-and-define\b11-reference.md` | Item 22: "App 5 for entry 08" keeps; "Do not touch the project library" becomes "Do not touch the project library, except for entry 08, where the `mb-5-mgmt` library is set up as for a new application". Item 26: App 5's address is `mb-5-mgmt.mybizz.live` (R6). Item 28 takes R5. |
| 12 | `app-factory\phase-b-discover-and-define\b12-build-plan.md`, `b12-reference.md`, `b12-config.md`, `b12-explainer.md` | "for App 5, App 1's approved design doc" becomes R3's inputs; the config row "for a new App 5: `docs-local\design\app1\design-doc.md`" becomes "for a new App 5: the four projects' `docs-local\design\app1\design-doc.md`". |
| 13 | `app-factory\phase-b-discover-and-define\b16-build-plan.md`, `b16-explainer.md`, `b16-reference.md` | "for App 5, its terms join the same glossary, because the business has one vocabulary" and "One glossary for the business … App 1, App 5" become R4: App 5's terms go in `mb-5-mgmt`'s own glossary. |
| 14 | `app-factory\phase-f-ship-and-monitor\f42-build-plan.md`, `f42-config.md`, `f42-explainer.md` | `{slug}-app4` and "App 4's repository" become `{slug}-deploy`; the config row "App 2, App 3, App 4" becomes "App 2, App 3, `{slug}-deploy`"; "David … writes the release's table changes into App 3" takes R7. |
| 15 | `pdlf-library\pdlf-explainer-docs\pdlf-explainer.md`, `app-factory-explainer.md` | "PDLF builds the whole five-app structure of the business in one pipeline" becomes "PDLF builds each project's App 1, App 2, App 3 and release image, and builds App 5 once, as the project `mb-5-mgmt`". |
| 16 | `pdlf-library\docs-local\pdlf-user-manual.md` | The address line takes R6; the entry 08 row reads "Create App 5, the management app (project `mb-5-mgmt`)". |
| 17 | `pdlf-library\pdlf-explainer-docs\pdlf-step-list.md` | Step 8 row: "Enters App 5, the management app, as the project `mb-5-mgmt`". |
| 18 | `pdlf-library\specifications-local\spec-postgres-ledger.md` | `app5_path`: "Local path of App 5, `C:\dev\dev-mb-5-mgmt\mb-5-mgmt`, held in the `mb-5-mgmt` row only". |
| 19 | `pdlf-library\adr-local\no-staging-environment-five-app-isolation.md` | The App 5 row reads "the Mybizz management app, shared by every project". |
| 20 | `project-library-global\specifications-global\spec-deployment.md` | Release step 5 takes R7: "David pushes the tag into App 2's repository; the agent writes the release's table changes into App 3's table definitions, and David does the Resolve step (Step 42)". |

## Not changed

- "Runs for | App 1 and App 5" rows of Steps 12 to 46, and the App 5 "skipped" rows of Steps 42, 42A and 43: they stay true, because App 5 still has PDLF runs.
- The run name `app5` and the ledger columns `app5_*`.
- Build records, `wip\` files and `pdlf-todo.md` item 6.

## Check after the change

`grep -rnE "app4|\{slug\}-app5|mb-1-edu|mb-5-hosp"` over `app-factory\` and `pdlf-library\` (excluding `wip\`) finds nothing.
