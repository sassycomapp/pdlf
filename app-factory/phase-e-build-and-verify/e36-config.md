---
title: "e36-config"
doc-id: "mb-67e8bd49"
updated: "2026-12-28"
type: step
tags: ["PDLF", "screens", "testing"]
aliases: ["mb-67e8bd49"]
---
# Step 36 — Design Review: Configuration

The fixed values of Step 36. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-e-build-and-verify/e36-reference|Step 36 Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e36-reference.md). What the step is and why: [[[pdlf:app-factory/phase-e-build-and-verify/e36-explainer|Step 36 Explainer]]](C:/pdlf/app-factory/phase-e-build-and-verify/e36-explainer.md). What it must prove: [[[pdlf:app-factory/phase-e-build-and-verify/e36-test-spec|Step 36 Test Specification]]](C:/pdlf/app-factory/phase-e-build-and-verify/e36-test-spec.md).

`{app}` (the app's folder), `{app-run}` (the app's own run), `{run}`, `{ticket}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

## Identity

| Item | Value |
|---|---|
| Step | 36, Design Review |
| Phase | E, Build and Verify |
| Carried out by | A helper, in the browser; Claude Code signs in, records and ends the step |
| Runs for | Every ticket of the run, once each, in build order |
| Previous step | 40B |
| Next step | 37 |
| Gate | None |
| BFT level | Full |
| Sentinel scrutiny | None |
| Conditional | No. `skipped` for a ticket outside the app |

## Start check

The app is committed and level with GitHub:

```text
git -C /mnt/c/dev/dev-{slug}/{app} status --porcelain --branch
```

Passes when it lists the branch line only, and that line shows neither "ahead" nor "behind". Otherwise save or pull the app with `pdlf-commit.sh`, as Step 1's configuration, Commands that run without a click, sets out, and check again.

## Views

| Which | Width | Mode | Pictures |
|---|---|---|---|
| Each form, in the role that sees the most of it by its screen requirement | 390 px and 1440 px | Light and dark | All four |
| Each form, in every other role the access matrix lets use it, and signed out where it is public | 1440 px | Light | One check that the role sees only what it may; a picture only where the screen differs or a finding needs it |

## What each form is checked for

| Subject | Check |
|---|---|
| Screen requirement | Every element present, with the theme component, role, text and empty state it gives, and nothing extra |
| Theme | No plainer component where the requirement names a better one; no colour, font or spacing that differs from the theme and `DESIGN.md` |
| Accessibility ([[[default:specifications-global/spec-ui-standards\|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) section 13) | Keyboard order; visible focus; names on icon buttons; error messages that say what to fix; no state shown by colour alone |
| Always-available controls | The tooltips switch, help videos and dashboard button work |
| Sensitive data | Nothing sensitive in a page address or in browser storage |

## Signing in

The step makes its own `TEST_` users, and removes them ([[[pdlf:pdlf-library/policy-local/pol-testing-and-quality|Policy: Testing and Quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md), "Signing in"). On hosted App 1, at the address in `ts-config.yaml`, `signin_addresses.hosted_app1`, the tool runs as `bash ts_local.sh APP_FOLDER run-hosted ts_signin.py ...` with `make ROLE...`, `login ROLE --url URL --state FILE`, `remove` and `check`; `login` prints the `browse` commands that load the session. A session ends after 30 idle minutes: run `login` again. Until the sign-in form exists, the forms are looked at signed out. The sign-in ticket checks the layouts for every role.

## For Mgmt

Mgmt (`app_number` 5) is not a client instance.

| Item | For Mgmt |
|---|---|
| Roles | Owner, Staff and signed out |
| Language | English screens only |
| Once `production-released` is passed for the run `mgmt` | The local runtime in place of hosted App 1, as `ts-method` section 3, "Mgmt after launch", sets out, with `run` in place of `run-hosted`. Run `remove` before any `ts_local.sh start` while hosted `TEST_` users exist |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `shared-features\` (the ticket's feature); `specifications-global\` (`spec-ui-standards`); `docs-platform\` (`mo-ui-production`); `test-suite\` |
| The project | `pdlf-tickets\{run}\`; `features\`; `docs-local\`; `pdlf-outputs\e35\` |
| `m3-custom-theme-project-library` | `docs\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `browse` | Each form, running. GStack's own browser, not Aside (`GSTACK_SKIP_ASIDE=1`). Actions on hosted App 1 with `TEST_` data are allowed. Signs in only with a session `ts_signin.py` saved; never types a password or code. Reports and pictures go to `pdlf-outputs\e36\`. No web search, no mock-ups, no second AI, no upgrade, no project `CLAUDE.md` rules ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover\|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8) |
| `ts_signin.py`, `ts_local.sh`, `ts_report.py` | As [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) sets out |
| `gitleaks` | The secret scan |

Not used: GStack's `/design-review`, because it commits each fix itself.

## Inputs

| Input | Where |
|---|---|
| Ticket | `{slug}-project-library\pdlf-tickets\{run}\{ticket}.md` |
| Feature folder | `scope.md`, `specification.md` and `tests.md` of the ticket's feature, with its adaptation: `project-library-global\shared-features\shared-f-nnn\` and `{slug}-project-library\features\{slug}-f-nnn\` and `-a\` |
| Screens | The `screens.md` of the ticket's feature and its adaptation: the sections of the ticket's forms |
| Design system | `{slug}-project-library\docs-local\DESIGN.md` |
| Theme inventory | `C:\dev\dev-{slug}\{app}\tests\component-inventory.yaml` |
| Theme components | `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\` |
| Access matrix | `{slug}-project-library\docs-local\design\{app-run}\access-matrix.yaml` |
| Spec sheets and phrase keys | `{app}\theme\assets\docs\app{n}\`, `{n}` being the app's own number; `{app}\client_code\shared\translations\en.py` |
| Method | [[[default:docs-platform/mo-ui-production\|UI Production Method]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md) |
| Hosted app | The address in `{app}\tests\ts-config.yaml` |

## Outputs

| Output | Where | Read by |
|---|---|---|
| Pictures | `pdlf-outputs\e36\{slug}-e36-{run}-{ticket}-{form}-{width}-{mode}-{role}.png` | 39 |
| Findings | `pdlf-outputs\e36\{slug}-e36-{run}-{ticket}-findings.md`: each finding with its form, evidence and severity, or the clean-pass statement; a section for each fix round | 39 |
| Ledger | the Step 36 `steps` row for the ticket; its BFT record; a `triage_findings` row for each finding | 37, 39 |
| Test results | `pdlf-outputs\e36\{slug}-e36-{run}-{ticket}-checks.xml` | 39 |
| Step Receipt | `pdlf-outputs\e36\{slug}-e36-{run}-{ticket}-receipt.md` | 39 |

All paths without a repository name are inside `{slug}-project-library\`.

## A ticket outside the app

A ticket of `mb-5-mgmt-deploy` has no screen: the step is `skipped`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `36` |
| `step_type` | `skill` |
| `skill_family` | `gstack` |
| `run` | From the entry record |
| `ticket` | The ticket's slug |
| `app_number` | From the entry record |
| `status` | `in_progress` from the start; `complete` when every form is reviewed; `skipped` for a ticket outside the app |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\e36\{slug}-e36-{run}-{ticket}-findings.md` |
| `inputs_used` | Steps 35 and 40B |

## Links

- **Governs:** [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (every form); [[[default:docs-platform/mo-ui-production]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md) (form method); [[[pdlf:pdlf-library/policy-local/pol-testing-and-quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md) (signing in for tests); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-b-discover-and-define/b15-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b15-config.md) (access matrix); [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (the ticket); [[[pdlf:app-factory/phase-c-design-and-plan/c20-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c20-config.md) (design system); [[[pdlf:app-factory/phase-c-design-and-plan/c22-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c22-config.md) (screen requirements); [[[pdlf:app-factory/phase-e-build-and-verify/e35-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-config.md) (the forms); [[[pdlf:app-factory/phase-e-build-and-verify/e40b-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40b-config.md) (the improved code); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-e-build-and-verify/e36-test-spec]]](C:/pdlf/app-factory/phase-e-build-and-verify/e36-test-spec.md).
- **Topics:** PDLF; screens; testing.
