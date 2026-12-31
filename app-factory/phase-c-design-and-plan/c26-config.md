---
title: "c26-config"
doc-id: "mb-b69a9094"
updated: "2027-01-01"
type: step
tags: ["PDLF", "screens", "access and roles"]
aliases: ["mb-b69a9094"]
---
# Step 26 — Screens Approved: Configuration

The fixed values of Step 26. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-c-design-and-plan/c26-reference|Step 26 Reference]]](C:/pdlf/app-factory/phase-c-design-and-plan/c26-reference.md). What the step is and why: [[[pdlf:app-factory/phase-c-design-and-plan/c26-explainer|Step 26 Explainer]]](C:/pdlf/app-factory/phase-c-design-and-plan/c26-explainer.md). What it must prove: [[[pdlf:app-factory/phase-c-design-and-plan/c26-test-spec|Step 26 Test Specification]]](C:/pdlf/app-factory/phase-c-design-and-plan/c26-test-spec.md).

## Identity

| Item | Value |
|---|---|
| Step | 26, Screens approved |
| Phase | C, Design and Plan; the last step of the phase |
| Carried out by | Claude Code; David approves the screens feature by feature and answers the gate |
| Runs for | Every run whose route includes it; a run with no `new` or `changed` form shows no list, and its gate is still asked |
| Previous step | 23 (Steps 24 and 25 are not used) |
| Next step | 31, the first step of Phase D (Steps 27 to 30 are not used) |
| Gate | `screens-approved` ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure\|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md)) |
| BFT level | Full (gate) |
| Sentinel scrutiny | None; access is checked by DC-05, and the server code by Sentinel at Step 35 |
| Conditional | No |

`{app-run}` (the app's own run) is as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines it.

## Inputs

| Input | Where |
|---|---|
| Requirement index | `{slug}-project-library\docs-local\design\{run}\requirement-index.md` |
| Screen requirements | The sections of the forms the index marks `new` or `changed`, in the `screens.md` files it names |
| Design review | `{slug}-project-library\pdlf-outputs\c23\{slug}-c23-{run}-design-review.md` |
| Design system | `{slug}-project-library\docs-local\DESIGN.md` |
| Access matrix | `{slug}-project-library\docs-local\design\{app-run}\access-matrix.yaml` |
| Theme documentation | `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\`: sections 6 and 7 of `usage-guide.md`, which name every component; the entries in `base-inventory.md` of the components a correction names, and their own files in `components\` |
| Receipts of Steps 21 to 23 | `{slug}-project-library\pdlf-outputs\c21\` to `c23\` |

## Finding outcomes

| Finding | Who decides | Allowed outcomes |
|---|---|---|
| Theme usage | The agent | Corrected: the better-fitting component replaces the plainer one |
| Other high | The agent | Corrected |
| Medium or low | The agent | Corrected, or declined with its reason, and shown in the feature's list |
| Changes what a screen does, or who may use it | David, in the feature's list, on the agent's recommendation | Corrected as he says; a medium or low one may be declined with his reason |
| Changes `DESIGN.md` | David | Corrected with his yes, recorded on the receipt; a medium or low one may be declined |

## The list David approves

One table for each feature, in build order, with no technical word in it.

| Column | Holds |
|---|---|
| Screen | The screen's name as a user would say it |
| What it is for | One plain line |
| Who may use it | The roles, by name |
| What the design review changed | Each change and each point not taken, in plain words; "Nothing" where there is none. A point David decides stands here as a question with the recommended answer |

The full screen requirement stays in its `screens.md`, for David to open.

## Outputs

| Output | Where |
|---|---|
| Screen requirements | Each `screens.md` with a `new` or `changed` form, `status: approved` |
| Finding outcomes | `pdlf-outputs\c26\{slug}-c26-{run}-findings.md`: each finding of Step 23 with its outcome and, for a declined one, the reason and who decided |
| Approval lists | `pdlf-outputs\c26\{slug}-c26-{run}-approval-lists.md`: each feature's list with David's answers |
| Step-folder copies | `pdlf-outputs\c26\{slug}-c26-{run}-{feature-folder}-screens.md` for each `screens.md` approved at this step |
| Test results | `pdlf-outputs\c26\{slug}-c26-{run}-checks.xml` |
| Step Receipt | `pdlf-outputs\c26\{slug}-c26-{run}-receipt.md` |
| Ledger | the Step 26 `steps` row; the `gates` row of `screens-approved`; its BFT record |

All paths are inside `{slug}-project-library\`.

## Gate summary block

The ceremony, the question and the gate row are as [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) sets out. The block:

```
██████████████████████████████████████████████
█  GATE — screens-approved
█
█  Step: 26   Run: {run}   BFT: Full — all six passed
█
█  A yes locks every screen and closes Phase C.
█  Screens approved: {n}; reused as already approved: {n}
█  Design review points: {n} corrected, {n} not taken, 0 open
█  Design system changes: {list or none}
█
█  Pass this gate? (yes/no)
██████████████████████████████████████████████
```

After the gate, a screen requirement changes only as [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md), A Change After a Gate, sets out.

## Hand-over to Phase D

| Item | Where |
|---|---|
| Approved screen requirements | the `screens.md` of each feature the run builds (`shared-features\shared-f-nnn\`, `features\{slug}-f-nnn\` and its adaptation `-a\` folder) |
| Requirement index | `docs-local\design\{run}\requirement-index.md` |
| Access matrix | `docs-local\design\{app-run}\access-matrix.yaml` |
| Design system | `docs-local\DESIGN.md` |
| Tickets | `pdlf-tickets\{run}\` |
| Step Receipt | `pdlf-outputs\c26\{slug}-c26-{run}-receipt.md` |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `shared-features\shared-f-nnn\` whose `screens.md` holds a `new` or `changed` form; `specifications-global\spec-ui-standards.md` |
| The project | `features\` whose `screens.md` holds a `new` or `changed` form; `docs-local\`; `pdlf-outputs\c21\` to `c23\` |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `26` |
| `step_type` | `gate` |
| `skill_family` | `claude-code` |
| `run` | From the entry record |
| `app_number` | From the entry record |
| `status` | `in_progress` while the gate is offered; `complete` after it passes; `blocked` when David says no |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\c26\{slug}-c26-{run}-approval-lists.md` |
| `inputs_used` | Steps 22 and 23 |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (the screens-approved gate); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (every form); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-c-design-and-plan/c20-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c20-config.md) (design system); [[[pdlf:app-factory/phase-c-design-and-plan/c22-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c22-config.md) (screen requirements); [[[pdlf:app-factory/phase-c-design-and-plan/c23-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c23-config.md) (the design review); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-c-design-and-plan/c26-test-spec]]](C:/pdlf/app-factory/phase-c-design-and-plan/c26-test-spec.md).
- **Topics:** PDLF; screens; access and roles.
