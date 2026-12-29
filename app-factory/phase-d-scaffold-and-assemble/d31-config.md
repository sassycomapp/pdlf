---
title: "d31-config"
doc-id: "mb-d8224bb4"
updated: "2026-12-28"
type: step
tags: ["PDLF", "database", "screens", "testing"]
aliases: ["mb-d8224bb4"]
---
# Step 31 — Scaffold Plan: Configuration

The fixed values of Step 31. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d31-reference|Step 31 Reference]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d31-reference.md). What the step is and why: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d31-explainer|Step 31 Explainer]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d31-explainer.md). What it must prove: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d31-test-spec|Step 31 Test Specification]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d31-test-spec.md).

## Identity

| Item | Value |
|---|---|
| Step | 31, Scaffold plan |
| Phase | D, Scaffold and Assemble; the first step of the phase |
| Carried out by | Claude Code, with the skills below; Claude makes the technical choices; David says yes by name to each removal and each change in what the app does |
| Runs for | Every run of a route that holds it: App 1 and Mgmt as a whole application; every feature. A run with no new module records "no new structure" |
| Previous step | 26 (Steps 27 to 30 are not used) |
| Next step | 32 |
| Gate | None |
| BFT level | Full |
| Sentinel scrutiny | None; Step 34 reviews the structure at Very High |
| Conditional | No. `graphify` runs only where the app holds code beyond the files Anvil made. The full disposition list is made once, for code PDLF did not build |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `shared-features\` (the application's features), `specifications-global\`, `adr-global\`, `policy-global\`, `test-suite\` |
| The project | `docs-local\`, `adr-local\`, `features\`, `docs-standard-local\`, `pdlf-tickets\{run}\`, `pdlf-outputs\d31\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `codebase-design` | The modules: deep modules at clean seams |
| `data-models` | Where each table's behaviour lives |
| `server-code`, `client-modules` | Where each module lives, its name and its rules |
| `graphify` | Only where the app holds code beyond the files Anvil made: its code mapped for the disposition list |

## Inputs

`{app}` (the app's folder) and `{app-run}` (the app's own run) are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

| Input | Where |
|---|---|
| Reviewed plan, with architecture and data design | `{slug}-project-library\docs-local\design\{run}\design-doc.md` |
| Test plan | `{slug}-project-library\docs-local\design\{run}\test-plan.md` |
| Glossary and ADRs | `{slug}-project-library\docs-local\GLOSSARY.md`; `adr-local\` |
| Access matrix and threat model | `{slug}-project-library\docs-local\design\{app-run}\` |
| Tickets, with their "From the plan" section | `{slug}-project-library\pdlf-tickets\{run}\` |
| Feature folders | `scope.md`, `specification.md` and `tests.md` of each feature the run builds: `shared-features\shared-f-nnn\`, `features\{slug}-f-nnn\` |
| Approved screen requirements and index | the `screens.md` files the requirement index lists; `docs-local\design\{run}\requirement-index.md` |
| Tables of the application | `{slug}-project-library\docs-local\application-schema.md` |
| The app's own structure document | `{slug}-project-library\docs-standard-local\scaffold-spec.md`, where it exists |
| Existing app code | `C:\dev\dev-{slug}\{app}\client_code\`, `server_code\`, `theme\` |
| Scanner settings template | `C:\dev\project-library-global\test-suite\templates\ts-config.yaml` |
| Standards | [[[default:specifications-global/spec-anvil-platform-standards\|Anvil Platform Standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) sections 2, 3, 10 and 16; [[[default:adr-global/adr-common-architecture-across-mybizz-applications\|Common Architecture Across Mybizz Applications]]](C:/dev/project-library-global/adr-global/adr-common-architecture-across-mybizz-applications.md); [[[default:adr-global/adr-common-and-trade-modules\|Common and Trade Modules]]](C:/dev/project-library-global/adr-global/adr-common-and-trade-modules.md); [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications\|Common Aspects]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) |
| Context pack | [[[pdlf:pdlf-library/specifications-local/spec-skill-context-pack\|Spec: Skill Context Pack]]](C:/pdlf/pdlf-library/specifications-local/spec-skill-context-pack.md) |

## `scaffold-spec.md` sections

| Section | Holds |
|---|---|
| Package Structure | Every client and server package, marked common or trade; every module in it, with its role, its functions and its mark: "stub", "form, built at Step 35" or "outside the app" |
| Custom Component Conventions | Every shared custom component, its module and the forms that use it |
| Database Schema | A pointer to `application-schema.md`, and which behaviour lives on model classes, server methods or plain functions |
| M3 Component Standards | A pointer to `spec-ui-standards` and `DESIGN.md` |
| Navigation Architecture | The layouts, their menus and the forms each opens; public routes |
| Startup Configuration | The startup form or module, and the app's service settings |
| Dependencies | `m3-custom-theme` and Routing, by app ID |

## Scanner settings

The values Step 32 writes into the app's `tests\ts-config.yaml`: the access decorators; the rate-limit markers; the public functions and endpoints; the single-role modules (Vault, constants, outbound); the pure modules; the core tables; `common_packages` and `trade_packages`. A package is listed by its folder name under `client_code` or `server_code` (`auth`, `server_auth`), in one of the two lists. Every folder that holds code is listed.

## Planned function

| Field | Value |
|---|---|
| Name | As the screen requirement or ticket names it |
| Module | The module of the ticket's feature |
| Access | The decorator from the access matrix, or the reason it is public |
| Rate limit | For a public function or endpoint |
| Behaviour | One sentence |
| Test | The test plan's ID that proves it |

## For Mgmt

Mgmt (`app_number` 5) is not a client instance. Where the plan would apply a client-instance rule:

| Item | For Mgmt |
|---|---|
| Heartbeat and management token | Planned on the receiving side |
| Exit export and data rights | Mgmt's own daily copy (f-070) and its own retention rules |
| Client isolation | Each instance's token reaches only its own record |
| Roles in the browser | Owner, Staff and signed out |
| Language | English screens only: `screens_english_only: true` |

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`: `scaffold-spec.md` names each file of the repository under its own heading, marked "outside the app".

## Outputs

| Output | Where |
|---|---|
| Scaffold specification | `docs-standard-local\scaffold-spec.md` |
| Scanner settings | `pdlf-outputs\d31\{slug}-d31-{run}-scanner-settings.yaml` |
| Disposition list, existing app | `docs-local\design\{run}\disposition.md`: each listed module, server function, form and theme file as keep, rework or remove, with its ticket |
| Step-folder copies | `pdlf-outputs\d31\{slug}-d31-{run}-scaffold-spec.md`; `{slug}-d31-{run}-disposition.md` |
| Test results | `pdlf-outputs\d31\{slug}-d31-{run}-checks.xml` |
| Step Receipt | `pdlf-outputs\d31\{slug}-d31-{run}-receipt.md`, with the short plain list of technical choices for the gate of Step 34 |
| Ledger | the Step 31 `steps` row; its BFT record |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `31` |
| `step_type` | `skill` |
| `skill_family` | `matt-skills` |
| `run` | From the entry record |
| `app_number` | From the entry record |
| `status` | `complete` when the checks pass and David has said yes to each removal and each change in what the app does |
| `synthesized` | `false` |
| `artifact_path` | `docs-standard-local\scaffold-spec.md` |
| `inputs_used` | Step 26 |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-skill-context-pack]]](C:/pdlf/pdlf-library/specifications-local/spec-skill-context-pack.md) (context pack); [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (structure and code); [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) (common aspects); [[[default:adr-global/adr-common-and-trade-modules]]](C:/dev/project-library-global/adr-global/adr-common-and-trade-modules.md) (common and trade packages); [[[default:adr-global/adr-common-architecture-across-mybizz-applications]]](C:/dev/project-library-global/adr-global/adr-common-architecture-across-mybizz-applications.md) (common architecture); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (components); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names); [[[pdlf:app-factory/phase-b-discover-and-define/b15-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b15-config.md) (plan, test plan and access matrix); [[[pdlf:app-factory/phase-b-discover-and-define/b16-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b16-config.md) (glossary and ADRs); [[[pdlf:app-factory/phase-c-design-and-plan/c17-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-config.md) (application schema); [[[pdlf:app-factory/phase-c-design-and-plan/c22-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c22-config.md) (screen requirements); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/workflows/app-architecture/python-directory-structure]]](C:/dev/project-library-global/anvil-docs/workflows/app-architecture/python-directory-structure.md) (folders of an app); [[[default:anvil-docs/workflows/app-architecture/how-to-import-things]]](C:/dev/project-library-global/anvil-docs/workflows/app-architecture/how-to-import-things.md) (imports); [[[default:anvil-docs/data-tables/model-classes/_index]]](C:/dev/project-library-global/anvil-docs/data-tables/model-classes/_index.md) (model classes); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d31-test-spec]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d31-test-spec.md).
- **Topics:** PDLF; database; screens; testing.
