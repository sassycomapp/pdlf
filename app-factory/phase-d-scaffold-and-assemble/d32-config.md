---
title: "d32-config"
doc-id: "mb-a141bf99"
updated: "2026-12-28"
type: step
tags: ["PDLF", "database", "testing"]
aliases: ["mb-a141bf99"]
---
# Step 32 — Create the Scaffold: Configuration

The fixed values of Step 32. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d32-reference|Step 32 Reference]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d32-reference.md). What the step is and why: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d32-explainer|Step 32 Explainer]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d32-explainer.md). What it must prove: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d32-test-spec|Step 32 Test Specification]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d32-test-spec.md).

## Identity

| Item | Value |
|---|---|
| Step | 32, Create the scaffold |
| Phase | D, Scaffold and Assemble |
| Carried out by | Claude Code, with the skills below |
| Runs for | Every run that reached Step 31. With nothing to create and no setting to change, it says so on its receipt and gives David no command |
| Previous step | 31 |
| Next step | 33 |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None; Step 34 reviews the structure at Very High |
| Conditional | No |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (Anvil platform standards), `test-suite\` |
| The project | `docs-standard-local\`, `docs-local\design\{run}\`, `pdlf-outputs\d31\`, `pdlf-outputs\d32\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `server-code`, `client-modules` | Each stub, written as planned |

## Inputs

`{app}` (the app's folder) and `{app-run}` (the app's own run) are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

| Input | Where |
|---|---|
| Scaffold specification | `{slug}-project-library\docs-standard-local\scaffold-spec.md` |
| Scanner settings | `{slug}-project-library\pdlf-outputs\d31\{slug}-d31-{run}-scanner-settings.yaml` |
| Disposition list, existing app | `{slug}-project-library\docs-local\design\{run}\disposition.md` |
| The app | `C:\dev\dev-{slug}\{app}` |
| Standards | [[[default:specifications-global/spec-anvil-platform-standards\|Anvil Platform Standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) sections 2, 3 and 16 |

## Stub form

A stub is made only for an entry `scaffold-spec.md` marks "stub". Each carries a one-line docstring: the behaviour and the test ID. Each body that can be called is `raise NotImplementedError("{name}: {test ID}")`.

| Kind | Form |
|---|---|
| Server function | `@anvil.server.callable` or the planned endpoint decorator, the planned access decorator, and the rate-limit marker where planned |
| Server function called only by other server code | A plain function, with no callable decorator |
| Client module function | A plain function in its client module |
| Model class | The class for its table, with each planned method |
| Pure module function | A plain function that imports nothing from Anvil |

## Command

After the stubs pass their checks and the secret scan, only when `git status --short` lists a change: `bash /mnt/c/mybizz/scripts/pdlf-commit.sh {slug} {app} "Step 32: stubs"`, run by the agent.

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`: no stub.

## Outputs

| Output | Where |
|---|---|
| Stubs | `{app}\client_code\`, `server_code\` |
| Scanner configuration | `{app}\tests\ts-config.yaml` |
| Stub list | `pdlf-outputs\d32\{slug}-d32-{run}-stubs.md`: every module and function created, or "none" |
| Test results | `pdlf-outputs\d32\{slug}-d32-{run}-checks.xml`; the scanner report `{slug}-d32-{run}-ts-scan.xml` |
| Step Receipt | `pdlf-outputs\d32\{slug}-d32-{run}-receipt.md`, recording the app's commit before the stubs were created |
| Ledger | the Step 32 `steps` row; its BFT record |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `32` |
| `step_type` | `skill` |
| `skill_family` | `anvil` |
| `run` | From the entry record |
| `app_number` | From the entry record |
| `status` | `complete` after David confirms the push, or when the checks pass and there is nothing to push |
| `synthesized` | `false` |
| `artifact_path` | `{app}` |
| `inputs_used` | Step 31 |

## Links

- **Governs:** [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (structure and code); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names); [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d31-config]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d31-config.md) (the scaffold specification); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/client/client-code/modules]]](C:/dev/project-library-global/anvil-docs/client/client-code/modules.md) (client modules); [[[default:anvil-docs/server/server-modules/_index]]](C:/dev/project-library-global/anvil-docs/server/server-modules/_index.md) (server modules); [[[default:anvil-docs/data-tables/model-classes/creating]]](C:/dev/project-library-global/anvil-docs/data-tables/model-classes/creating.md) (model classes); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d32-test-spec]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d32-test-spec.md).
- **Topics:** PDLF; database; testing.
