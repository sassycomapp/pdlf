---
title: "g47-config"
updated: "2026-12-28"
doc-id: "mb-59448466"
type: step
tags: ["PDLF", "hosting", "database"]
aliases: ["mb-59448466"]
---
# Step 47 — Client App (App 3): Configuration

The fixed values of Step 47. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-g-platform-and-launch/g47-reference|Step 47 Reference]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g47-reference.md). What the step is and why: [[[pdlf:app-factory/phase-g-platform-and-launch/g47-explainer|Step 47 Explainer]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g47-explainer.md). What it must prove: [[[pdlf:app-factory/phase-g-platform-and-launch/g47-test-spec|Step 47 Test Specification]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g47-test-spec.md).

`{app}`, `{app-run}`, `{run}` and `{app2_package}` are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Names, sets them. In this step `{app}` is `{slug}-app3` and the run is `app3`. `{tag}` is the release's tag of `{slug}-app1`.

## Identity

| Item | Value |
|---|---|
| Step | 47, Client App (App 3) |
| Phase | G, Platform and Launch |
| Carried out by | Claude Code, with the skills below; David uses the Anvil editor |
| Runs for | The run `app3`, once per product |
| Previous step | 11 of the run `app3` |
| Next step | 48 |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |
| Conditional | No. A later release changes App 3 at Step 42 |

It starts only when Step 41 of the product's `app1` run is complete (Step 1 Configuration, The wait).

## Inputs

| Input | Where |
|---|---|
| The release tag | The receipt of App 1's latest finished Step 41, `{slug}-project-library\pdlf-outputs\f41\{slug}-f41-{its run}-receipt.md`, line `Release tag:`; normally the run `app1` |
| App 1 at the tag | `C:\dev\dev-{slug}\{slug}-app1` |
| App 3, with its sign-in settings and its dependency on App 2 | `C:\dev\dev-{slug}\{slug}-app3`, from Step 11 |
| App 2 | `C:\dev\dev-{slug}\{slug}-app2`, from Step 11; only its `package_name` is read |
| The product's App 3 contents | `{slug}-project-library\docs-local\{slug}-architecture-reference.md`, section "App 3 and `{slug}-deploy`" |
| The method | [[[default:specifications-global/spec-client-app-and-deploy\|Client App and Deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md), sections 2 and 6 |

## What App 3 holds

| Part | Value |
|---|---|
| `anvil.yaml`, App 3's own keys | `name`, `package_name`, `dependencies`, `renamed` |
| `anvil.yaml`, written by this step | `startup`, `startup_form`, `scheduled_tasks` |
| `anvil.yaml`, every other top-level key | Equal to App 1's at the tag, table definitions (`db_schema`) and sign-in settings (`services`) included |
| `client_code` | `Startup.py` and nothing else |
| `server_code` | `requirements.txt` and nothing else |
| `theme` | Not maintained: the release image takes App 2's theme ([[[pdlf:app-factory/phase-g-platform-and-launch/g48-config\|Step 48 Configuration]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g48-config.md)) |
| `README.md` | The text below |
| Data | None |

App 2 is empty until Step 42, so the Anvil editor shows the startup form as missing. That is expected. The proof that App 3 works is the trial image of Step 48.

## Startup module

`client_code\Startup.py`, with `{app2_package}` and the startup form filled in. The startup form is the one the architecture reference names, and it equals `startup` in App 1's `anvil.yaml` at the tag. For the form `auth.LoginForm`:

```python
from {app2_package}.auth.LoginForm import LoginForm
from anvil import open_form

open_form(LoginForm())
```

Where App 1's `startup` is a module rather than a form, the file holds one line: `from {app2_package} import {Module}`.

In `anvil.yaml`: `startup: {module: Startup, type: module}` and `startup_form: null`.

## Scheduled tasks

Every row of the tables in the method's section 6 and in the architecture reference gives one entry. `task_name` and `job_id` are the name of the background task in App 1's server code at the tag. Times are UTC.

| Schedule in the table | `time_spec` |
|---|---|
| Every 5 minutes | `{every: minute, n: 5}` |
| Every 15 minutes | `{every: minute, n: 15}` |
| Hourly | `{every: hour, at: {minute: 0}}` |
| Daily at `HH:MM`; Nightly or Daily with no time | `{every: day, at: {hour: HH, minute: MM}}`; with no time, 02:00 |
| 1st of the month at `HH:MM` | `{every: month, at: {day: 1, hour: HH, minute: MM}}` |

## README

`README.md`, with `{slug}` filled in:

```markdown
# {slug}-app3 — intentionally empty

**Add no form and no server module here.** This app holds the table definitions, one
startup module and the scheduled tasks, and nothing else.

It depends on `master_template` (App 2) for every screen and all server code. A form or
module added here overrides App 2's copy for every client, and later fixes stop reaching
them, with no error.

Make a change in `{slug}-app1`. A release carries it to App 2, and every client gets it.
The release image build stops if this app holds a form or a server module.
```

## Outputs

| Output | Where | Read by |
|---|---|---|
| App 3, committed | `{slug}-app3` | 48, 42 |
| `{app2_package}` in the startup module | `{slug}-app3\client_code\Startup.py` | 48, 42 |
| The `app2_app_id` line, committed | `{slug}-app1\tests\ts-config.yaml` | The scanner |
| Results | `pdlf-outputs\g47\{slug}-g47-{run}-results.md` | David |
| Test results | `pdlf-outputs\g47\{slug}-g47-{run}-checks.xml`, with `{slug}-g47-{run}-scan.xml`, `-validate.json` and `-gitleaks.json` | David |
| Ledger | the Step 47 `steps` row; its BFT record | 48 |
| Step Receipt | `pdlf-outputs\g47\{slug}-g47-{run}-receipt.md` | David |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `47` |
| `sort_order` | 47 |
| `phase` | `G` |
| `step_type` | `skill` |
| `skill_family` | `claude-code` |
| `run` | From the entry record (`app3`) |
| `ticket` | Empty |
| `app_number` | From the entry record |
| `status` | `complete` when David has confirmed the Resolve step shows no fault |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\g47\{slug}-g47-{run}-results.md` |
| `inputs_used` | Step 11 of `app3`; Step 41 of `app1` |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (client app and deploy); `adr-global\` (client instance architecture, the client instance README); `test-suite\` |
| The project | `docs-local\{slug}-architecture-reference.md`; `pdlf-outputs\f41\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `anvil-yaml` | Writing `startup` and `scheduled_tasks`, and `anvil --json validate` |
| `client-modules` | Writing the startup module |
| `wizard` | David's numbered list for the commit and the Anvil editor |

## Links

- **Governs:** [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) (App 3); [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) (App 3's place); [[[default:adr-global/adr-client-instance-architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) (client instances); [[[default:adr-global/adr-client-instance-readme-five-app-system]]](C:/dev/project-library-global/adr-global/adr-client-instance-readme-five-app-system.md) (App 3's readme); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-b-discover-and-define/b11-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-config.md) (App 3 and its sign-in settings); [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-config.md) (the release tag); [[[pdlf:app-factory/phase-g-platform-and-launch/g48-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g48-config.md) (the trial image); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/deployment/dependencies]]](C:/dev/project-library-global/anvil-docs/deployment/dependencies.md) (dependency on App 2); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (scheduled tasks); [[[default:anvil-docs/data-tables/_index]]](C:/dev/project-library-global/anvil-docs/data-tables/_index.md) (data tables); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-g-platform-and-launch/g47-test-spec]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g47-test-spec.md).
- **Topics:** PDLF; hosting; database.
