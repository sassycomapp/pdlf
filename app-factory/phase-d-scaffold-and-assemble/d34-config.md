---
title: "d34-config"
doc-id: "mb-192abeee"
updated: "2026-12-28"
type: step
tags: ["PDLF", "security", "database"]
aliases: ["mb-192abeee"]
---
# Step 34 — Architecture Audit: Configuration

The fixed values of Step 34. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d34-reference|Step 34 Reference]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d34-reference.md). What the step is and why: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d34-explainer|Step 34 Explainer]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d34-explainer.md). What it must prove: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d34-test-spec|Step 34 Test Specification]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d34-test-spec.md).

## Identity

| Item | Value |
|---|---|
| Step | 34, Architecture audit |
| Phase | D, Scaffold and Assemble; the last step of the phase |
| Carried out by | Claude Code, with the skills below; David decides findings and answers the gate |
| Runs for | Every run that reached Step 33 |
| Previous step | 33 |
| Next step | 35, the first step of Phase E |
| Gate | `architecture-verified` ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure\|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md)) |
| BFT level | Full (gate) |
| Sentinel scrutiny | Very High |
| Conditional | No. A run with no new module runs it in full and asks its gate. The rework list only for an existing app |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `docs-platform\` (authoritative schema), `shared-features\` (the application's features), `specifications-global\`, `adr-global\`, `policy-global\`, `test-suite\` |
| The project | `docs-local\`, `features\`, `docs-standard-local\`, `pdlf-tickets\{run}\`, `pdlf-outputs\b15\`, `pdlf-outputs\d31\` to `d34\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `graphify` | The app's code graph, made again whenever it is needed and never kept |
| `data-models` | Tables, model classes and client access |
| `secure-software-engineering` | The skeleton against each trust boundary |
| `security-audit-methodology` | The architecture part of Step 15's plan of security assessments |
| `/cso` | The security scan, part of ST-13. Fixed answers: no web search, no pictures, no second AI, no upgrade, no project `CLAUDE.md` rules; scan `{app}` only; report, change nothing ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover\|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8) |
| `mb-sentinel-review` | The review of the audit, at Very High |

## Inputs

`{app}` (the app's folder) and `{app-run}` (the app's own run) are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

| Input | Where |
|---|---|
| The app, as pulled | `C:\dev\dev-{slug}\{app}` |
| Scaffold specification | `{slug}-project-library\docs-standard-local\scaffold-spec.md` |
| Disposition list and stub list | `{slug}-project-library\docs-local\design\{run}\disposition.md`; `pdlf-outputs\d32\` |
| Tables of the application | `{slug}-project-library\docs-local\application-schema.md` |
| Global table rules | `project-library-global\docs-platform\authoritative-schema.md` |
| Reviewed plan, architecture and data-flow diagrams | `{slug}-project-library\docs-local\design\{run}\design-doc.md`; `pdlf-outputs\b15\{slug}-b15-{run}-architecture.*` and `-data-flow.*` |
| Test plan | `{slug}-project-library\docs-local\design\{run}\test-plan.md` |
| Access matrix and threat model | `{slug}-project-library\docs-local\design\{app-run}\` |
| Tickets | `{slug}-project-library\pdlf-tickets\{run}\` |
| Feature folders | `scope.md`, `specification.md` and `tests.md` of each feature the run builds |
| Approved screen requirements and index | the `screens.md` files the requirement index lists; `docs-local\design\{run}\requirement-index.md` |
| Receipts of Steps 31 to 33 | `{slug}-project-library\pdlf-outputs\d31\` to `d33\` |
| Standards | [[[default:specifications-global/spec-anvil-platform-standards\|Anvil Platform Standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md); [[[default:specifications-global/spec-five-app-architecture-model\|Five-App Architecture Model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md); [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications\|Common Aspects]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) |

## Checks

| Check | By | Pass when |
|---|---|---|
| Validate | `anvil --json validate .` | No error |
| Static checks | `ts_scan.py`; bandit, pip-audit, `/cso` | ST-02 to ST-13 pass, or each failure in existing code is on the rework list |
| Common and trade | `ts_scan.py` (ST-15) | No common package imports a trade package; no common table links to a trade table. It fails when `common_packages` and `trade_packages` are both empty in an app that has packages |
| Tables | `data-models` | Tables, model classes and client access equal `application-schema.md` and the data design |
| Structure | `graphify` | Every module and function traces to `scaffold-spec.md` and the architecture diagram; nothing unplanned |
| Screens | Claude Code | Every server function a screen requirement names exists, with its access rule |
| Trust boundaries | `secure-software-engineering` | Every boundary the threat model and the data-flow diagram show has its control in the skeleton (DC-06) |
| Security assessment | `security-audit-methodology` | The architecture part of Step 15's plan passes |
| Common aspects | Claude Code | Each common aspect is met or has its ADR; App 3 has no code beyond its startup module (DC-08) |
| Receipts | `ts_report.py --check` | The receipts of Steps 31 to 33 match their evidence (PR-05) |

## Fault handling

| Fault in | Handling |
|---|---|
| What PDLF built: tables, `scaffold-spec.md`, a stub | What the change needs is decided by [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure\|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md), A Change After a Gate; a repair is corrected at its step and that step's checks run again |
| Existing code, an existing form or an existing theme file of an existing app | On the rework list with its ticket, and marked rework or remove in the disposition list; otherwise it blocks the gate |

## For Mgmt

Mgmt (`app_number` 5) is not a client instance. Where a check applies a client-instance rule:

| Item | For Mgmt |
|---|---|
| App 3 needs no code | Not applicable |
| Heartbeat and management token | Checked on the receiving side |
| Exit export and data rights | Mgmt's own daily copy (f-070) and its own retention rules |
| Client isolation | Each instance's token reaches only its own record |
| Roles in the browser | Owner, Staff and signed out |
| Language | English screens only: `screens_english_only: true` |

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`: no stub is checked. The audit checks that the files `scaffold-spec.md` names, marked "outside the app", cover the design of f-074.

## Outputs

| Output | Where |
|---|---|
| Audit report | `pdlf-outputs\d34\{slug}-d34-{run}-architecture-audit.md`: each check, its evidence, each finding and its handling, the verdict |
| Rework list, existing app | `docs-local\design\{run}\rework.md`: each accepted fault, its file and its ticket; copied to `pdlf-outputs\d34\{slug}-d34-{run}-rework.md` |
| Test results | `pdlf-outputs\d34\{slug}-d34-{run}-checks.xml`; the scanner report `{slug}-d34-{run}-ts-scan.xml` |
| Step Receipt | `pdlf-outputs\d34\{slug}-d34-{run}-receipt.md` |
| Ledger | the Step 34 `steps` row; the `gates` row of `architecture-verified`; its BFT record; its `triage_findings` row |

All paths without a repository name are inside `{slug}-project-library\`.

## Gate summary block

```
██████████████████████████████████████████████
█  GATE — architecture-verified
█
█  Step: 34   Run: {run}   BFT: Full — all six passed
█  Audit: every check passed; {n} faults on the rework list
█  Sentinel: Very High, no open finding
█  Locks: the tables, the structure, access and trust boundaries
█  Choices Claude made: {short plain list}
█
█  Pass this gate? (yes/no)
██████████████████████████████████████████████
```

## Hand-over to Phase E

| Item | Where |
|---|---|
| The verified app | `{app}` |
| Scaffold specification | `docs-standard-local\scaffold-spec.md` |
| Tables of the application | `docs-local\application-schema.md` |
| Access matrix and threat model | `docs-local\design\{app-run}\` |
| Test plan | `docs-local\design\{run}\test-plan.md` |
| Rework and disposition lists | `docs-local\design\{run}\rework.md`, `disposition.md` |
| Approved screen requirements | the `screens.md` of each feature the run builds (`shared-features\shared-f-nnn\`, `features\{slug}-f-nnn\` and its adaptation `-a\` folder) |
| Feature folders | `scope.md`, `specification.md`, `tests.md` of the same features |
| User flows, where they exist | `docs-local\user-flows.md` |
| Tickets | `pdlf-tickets\{run}\` |
| Step Receipt | `pdlf-outputs\d34\{slug}-d34-{run}-receipt.md` |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `34` |
| `step_type` | `gate` |
| `skill_family` | `claude-code` |
| `run` | From the entry record |
| `app_number` | From the entry record |
| `status` | `in_progress` while the gate is offered; `complete` after it passes; `blocked` when David says no |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\d34\{slug}-d34-{run}-architecture-audit.md` |
| `inputs_used` | Steps 31 to 33 |
| `gates` row | Written by David with `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} architecture-verified {run}`; the agent only reads it |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (the architecture-verified gate); [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (structure and code); [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) (the apps); [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) (common aspects); [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (global table rules); [[[default:security-global/requirements/sec-requirements-architecture-review]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-architecture-review.md) (security of the design); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names); [[[pdlf:app-factory/phase-b-discover-and-define/b15-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b15-config.md) (plan, diagrams and threat model); [[[pdlf:app-factory/phase-c-design-and-plan/c17-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-config.md) (application schema); [[[pdlf:app-factory/phase-c-design-and-plan/c22-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c22-config.md) (screen requirements); [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d31-config]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d31-config.md) (scaffold specification); [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d32-config]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d32-config.md) (stubs); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (client access); [[[default:anvil-docs/data-tables/model-classes/_index]]](C:/dev/project-library-global/anvil-docs/data-tables/model-classes/_index.md) (model classes); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d34-test-spec]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d34-test-spec.md).
- **Topics:** PDLF; security; database.
