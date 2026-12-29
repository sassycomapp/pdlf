---
title: "e35-config"
doc-id: "mb-d062d332"
updated: "2026-12-28"
type: step
tags: ["PDLF", "screens", "database", "testing"]
aliases: ["mb-d062d332"]
---
# Step 35 — Build: Configuration

The fixed values of Step 35. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-e-build-and-verify/e35-reference|Step 35 Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-reference.md). What the step is and why: [[[pdlf:app-factory/phase-e-build-and-verify/e35-explainer|Step 35 Explainer]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-explainer.md). What it must prove: [[[pdlf:app-factory/phase-e-build-and-verify/e35-test-spec|Step 35 Test Specification]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-test-spec.md).

`{app}` (the app's folder), `{app-run}` (the app's own run), `{run}`, `{ticket}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

## Identity

| Item | Value |
|---|---|
| Step | 35, Build |
| Phase | E, Build and Verify |
| Carried out by | Claude Code, with the skills below; helpers review |
| Runs for | Every ticket of the run, once each, in build order |
| Previous step | As "The dependencies" of Step 1 Configuration sets |
| Next step | 35A |
| Gate | None |
| BFT level | Full |
| Sentinel scrutiny | High |
| Conditional | No. Forms, wiring, rework items and removals only where the ticket has them |

## Start check

| Ticket | Must be true |
|---|---|
| The first ticket of a run | Step 34 of the run is `complete`, and its gate `architecture-verified` is passed |
| A later ticket of the same group | Step 39 of the previous ticket is `complete`, or ready for the group review |
| The first ticket of a later group, also a ticket Step 41 writes | Step 39 of every ticket before it is `complete`, and its gate `build-verified` is passed |
| A correction's ticket | The run's entry row is `complete`, and the app's own run is `complete` to Step 41 |
| The correction ticket of a `release` run | The run's entry row is `complete` |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `shared-features\` (the ticket's feature); `docs-platform\` (`mo-ui-production`, the authoritative schema's global rules); `specifications-global\`; `test-suite\` |
| The project | `pdlf-tickets\{run}\`; `features\`; `docs-local\`; `docs-standard-local\`; `adr-local\`; `pdlf-outputs\a05\` or `a10\` (a correction) |
| `m3-custom-theme-project-library` | `docs\` |

## Skills and tools

| Skill or tool | Used for, with its fixed answers |
|---|---|
| `tdd` | Every behaviour test-first. Seams: those `scaffold-spec.md` sets. Behaviours: those of the ticket and the test plan. No question goes to David |
| `server-code`, `client-modules`, `data-models` | Server code, client modules and data flow. The ticket's files only; the architecture `scaffold-spec.md` sets |
| `anvil-yaml` | An app setting the ticket needs. Never `db_schema`: tables are Step 17's |
| `codebase-design` | The code inside its planned modules. No new module |
| `secure-software-engineering` | The ticket's security criteria, built and tested |
| `diagnosing-bugs` | The root cause of every failing test, before its fix |
| `mb-form-builder`, which follows `client-forms` | The ticket's forms and no others. When its gate stops it, the step stops |
| `client-forms` | The wiring: filling the empty event handlers, each as the form's spec sheet states. Handler bodies only; no component, layout, name or style of a form is changed |
| `browse` | Level 3. GStack's own browser, not Aside (`GSTACK_SKIP_ASIDE=1`). Actions on hosted App 1 with `TEST_` data are allowed. Signs in only with a session `ts_signin.py` saved; never types a password or code. Reports go to `pdlf-outputs\e35\`. No web search, no mock-ups, no second AI, no upgrade, no project `CLAUDE.md` rules ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover\|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8) |
| `mb-sentinel-review` | The security review, High, as `/mb-sentinel-review 35` with the ticket. A Flag or Escalate is recorded and the run goes on |
| `ts_local.sh`, `ts_scan.py`, `ts_signin.py`, `ts_report.py` | As [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) sets out |
| `gitleaks` | The secret scan |

Not used: Matt Pocock's `implement`, because it commits its own work.

## Inputs

| Input | Where |
|---|---|
| Ticket | `{slug}-project-library\pdlf-tickets\{run}\{ticket}.md`. `ticket-list.md` in the same folder is not a ticket |
| Entry record | The `inputs_used` of the run's entry `steps` row |
| Feature folder | `scope.md`, `specification.md` and `tests.md` of the ticket's feature, with its adaptation: `project-library-global\shared-features\shared-f-nnn\` and `{slug}-project-library\features\{slug}-f-nnn\` and `-a\` |
| Screens | The `screens.md` of the ticket's feature and its adaptation: the sections of the ticket's forms |
| Scaffold specification | `{slug}-project-library\docs-standard-local\scaffold-spec.md` |
| Application schema | `{slug}-project-library\docs-local\application-schema.md` |
| Access matrix and threat model | `{slug}-project-library\docs-local\design\{app-run}\` |
| Test plan | `{slug}-project-library\docs-local\design\{run}\test-plan.md` |
| User flows | `{slug}-project-library\docs-local\user-flows.md` |
| Rework and disposition lists | `{slug}-project-library\docs-local\design\{run}\rework.md` and `disposition.md`, where the run has them |
| The app and its test settings | `C:\dev\dev-{slug}\{app}`; `tests\ts-config.yaml`, `tests\component-inventory.yaml` |
| Theme components | `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\` |
| Method | [[[default:docs-platform/mo-ui-production\|UI Production Method]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md), section 4 |
| Standards, also given to helpers | [[[default:specifications-global/spec-ui-standards\|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md); [[[default:specifications-global/spec-anvil-platform-standards\|Anvil Platform Standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) sections 2, 3, 6 and 9; [[[default:specifications-global/spec-testing-methodology-standards\|Testing Methodology Standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md) |

## For a correction

| Input | Where a correction finds it |
|---|---|
| Ticket and diagnosis | The entry writes both: `pdlf-tickets\{run}\{ticket}.md` and `pdlf-outputs\a05\` or `a10\{slug}-a{nn}-{run}-diagnosis.md` |
| Screens, application schema, scaffold specification, access matrix, threat model | The app's current ones |
| Test plan | The test plan of the feature the fault is in, among the app's documents. Steps 35A, 37 and 38 read the same one |
| For a ticket Step 41 writes | The ticket is the diagnosis: it holds each failure with its test and evidence, and names the findings file of the step that failed |
| Rework and disposition lists | None |
| First commit to compare with | `start_commit` of the entry record |

A new table, screen or module makes the correction a feature: the step stops. A change to an existing screen is made in its `screens.md` after David's yes.

## For Mgmt

Mgmt (`app_number` 5) is not a client instance.

| Item | For Mgmt |
|---|---|
| Roles in the browser | Owner, Staff and signed out |
| Language | English screens only: `screens_english_only: true` |
| Level 3 once `production-released` is passed for the run `mgmt` | On the local runtime, as `ts-method` section 3, "Mgmt after launch", sets out |

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`, in `C:\dev\dev-mb-5-mgmt\mb-5-mgmt-deploy`:

| Item | For that repository |
|---|---|
| Level 0 | `bandit` on its Python, `pip-audit` on its requirements, `gitleaks`. No Anvil checks |
| Level 1 | Its `pytest` tests |
| Levels 2 and 3 | The runner's jobs, its refusals included, run against Docker on this computer |
| Forms, wiring, `TEST_` users | None |
| Saving | `bash /mnt/c/mybizz/scripts/pdlf-commit.sh mb-5-mgmt mb-5-mgmt-deploy "{ticket}"` |

## Saving the app

Each with `bash /mnt/c/mybizz/scripts/pdlf-commit.sh {slug} {app} "{ticket}"` (for Mgmt, `{app}` is `mb-5-mgmt`). The code reaches GitHub, and from there Anvil.

| When | Why |
|---|---|
| After the forms pass their checks, before the wiring | The wiring review compares with this commit |
| After the wiring review is corrected, before Level 3 | Hosted App 1 is tested only from saved code |
| After a correction at Level 3 or by Sentinel | The corrected flow is run again on hosted App 1 |

Saving says `SAVED` when the app is level with GitHub. Where hosted App 1 does not yet show the saved code, wait a minute and read it again. Where Anvil reports that the app and GitHub are out of step, David chooses **Merge changes** in the Anvil editor, never **Discard the remote changes**: a hand action only he can do.

## Where a stopped ticket resumes

By [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Long Steps and Resuming. The last finished item of the reference is in the row's `notes_for_next_session`.

## Outputs

| Output | Where | Read by |
|---|---|---|
| Server code, client modules, forms, tests | `{app}\server_code\`, `client_code\`, `tests\` | 35A, 40, 36, 37, 38, 41 |
| Spec sheets | `{app}\theme\assets\docs\app{n}\`, `{n}` being the app's own number | 36, 38 |
| Phrase keys | `{app}\client_code\shared\translations\en.py` | 36, 38 |
| Access matrix, confirmed | `docs-local\design\{app-run}\access-matrix.yaml` | 36, 38, 41 |
| Scaffold specification, when a planned module gains a function | `docs-standard-local\scaffold-spec.md` | 37, 40 |
| Review notes | `pdlf-outputs\e35\{slug}-e35-{run}-{ticket}-reviews.md` | 39 |
| Browser report | `pdlf-outputs\e35\{slug}-e35-{run}-{ticket}-browser.md` | 39 |
| Test results | `pdlf-outputs\e35\{slug}-e35-{run}-{ticket}-checks.xml`; `…-suite.xml`; `…-ts-scan.xml` | 39, 41 |
| Step Receipt | `pdlf-outputs\e35\{slug}-e35-{run}-{ticket}-receipt.md` | 39 |
| Ledger | the Step 35 `steps` row for the ticket; its BFT record; its `triage_findings` rows | 39 |

All paths without a repository name are inside `{slug}-project-library\`.

The review notes have these headings:

| Heading | Holds |
|---|---|
| `## Start check` | The start-check helper's findings, and what was corrected |
| `## Code and forms review` | The helper's findings and each outcome |
| `## Wiring review` | The helper's findings and each outcome |
| `## Choices` | The technical choices to show at the group review |
| `## For the gate block` | New server functions, functions missing from the access matrix, Sentinel findings carried to Step 39 |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `35` |
| `step_type` | `skill` |
| `skill_family` | `claude-code` |
| `run` | From the entry record |
| `ticket` | The ticket's slug |
| `app_number` | From the entry record |
| `status` | `in_progress` from the start; `complete` when every check passes |
| `synthesized` | `false` |
| `artifact_path` | `{app}`, or `mb-5-mgmt-deploy` for a ticket outside the app |
| `inputs_used` | Step 34; Step 39 of the previous ticket; or the entry row |

## Links

- **Governs:** [[[default:docs-platform/mo-ui-production]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md) (building forms); [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (Anvil patterns); [[[default:specifications-global/spec-testing-methodology-standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md) (tests first); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (every form); [[[pdlf:pdlf-library/policy-local/pol-testing-and-quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md) (signing in for tests); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (server functions); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-b-discover-and-define/b15-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b15-config.md) (test plan and threat model); [[[pdlf:app-factory/phase-c-design-and-plan/c17-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-config.md) (application schema); [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (the ticket); [[[pdlf:app-factory/phase-c-design-and-plan/c22-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c22-config.md) (screen requirements); [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d31-config]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d31-config.md) (scaffold specification); [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d34-config]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d34-config.md) (the approved structure); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/client/forms/forms-as-html]]](C:/dev/project-library-global/anvil-docs/client/forms/forms-as-html.md) (form templates); [[[default:anvil-docs/client/component-properties/data-bindings]]](C:/dev/project-library-global/anvil-docs/client/component-properties/data-bindings.md) (data bindings); [[[default:anvil-docs/server/server-modules/_index]]](C:/dev/project-library-global/anvil-docs/server/server-modules/_index.md) (server modules); [[[default:anvil-docs/data-tables/model-classes/patterns]]](C:/dev/project-library-global/anvil-docs/data-tables/model-classes/patterns.md) (model classes); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (transactions); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-e-build-and-verify/e35-test-spec]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-test-spec.md).
- **Topics:** PDLF; screens; database; testing.
