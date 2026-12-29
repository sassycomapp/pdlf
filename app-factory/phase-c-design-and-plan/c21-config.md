---
title: "c21-config"
doc-id: "mb-2cd6bb36"
updated: "2026-12-28"
type: step
tags: ["PDLF", "access and roles", "documents"]
aliases: ["mb-2cd6bb36"]
---
# Step 21 — Concept Check: Configuration

The fixed values of Step 21. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-c-design-and-plan/c21-reference|Step 21 Reference]]](C:/pdlf/app-factory/phase-c-design-and-plan/c21-reference.md). What the step is and why: [[[pdlf:app-factory/phase-c-design-and-plan/c21-explainer|Step 21 Explainer]]](C:/pdlf/app-factory/phase-c-design-and-plan/c21-explainer.md). What it must prove: [[[pdlf:app-factory/phase-c-design-and-plan/c21-test-spec|Step 21 Test Specification]]](C:/pdlf/app-factory/phase-c-design-and-plan/c21-test-spec.md).

## Identity

| Item | Value |
|---|---|
| Step | 21, Concept check |
| Phase | C, Design and Plan |
| Carried out by | Claude Code; David resolves contradictions and answers the gate |
| Runs for | Every run whose route holds the step: a whole application or a feature |
| Previous step | 20 |
| Next step | 22 |
| Gate | `concept-locked` ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure\|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md)) |
| BFT level | Full (gate) |
| Sentinel scrutiny | Medium |
| Conditional | No |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `shared-features\` (the application's features), `docs-platform\project-suite-scope\mybizz-feature-register.md`, `test-suite\` |
| The project | `docs-local\`, `adr-local\`, `features\`, `pdlf-tickets\{run}\`, `pdlf-outputs\c17\` to `c21\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `mb-sentinel-review` | Security review, Medium scrutiny, on the concept check report |
| `ts_report.py` | The receipts check |
| `gitleaks` | The secret scan |

No installed skill checks documents against each other, so the agent does it.

## Concept documents

| Document | Where |
|---|---|
| Reviewed plan | `docs-local\design\{run}\design-doc.md` |
| Test plan | `docs-local\design\{run}\test-plan.md` |
| Access matrix | `docs-local\design\{app-run}\access-matrix.yaml` |
| Threat model | `docs-local\design\{app-run}\threat-model.md` |
| Glossary | `docs-local\GLOSSARY.md` |
| ADRs | `adr-local\` |
| Feature documents | `scope.md`, `specification.md`, `tests.md` and `decisions\` of each feature and part of the run, with its adaptation: `project-library-global\shared-features\shared-f-nnn\` and `{slug}-project-library\features\{slug}-f-nnn\` and `-a\` |
| Feature register | `project-library-global\docs-platform\project-suite-scope\mybizz-feature-register.md` |
| Application schema | `docs-local\application-schema.md` |
| Tickets and ticket list | `pdlf-tickets\{run}\` |
| User flows and flow diagrams | `docs-local\user-flows.md`; `pdlf-outputs\c19\` |
| Design system | `docs-local\DESIGN.md` |

One further input is compared with the plan and locked by nothing: the first concept, `docs-local\design\{run}\design-doc-first-concept.md`.

Paths without a repository name are inside `{slug}-project-library\`. `{app-run}` is as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Names, defines it.

## Order of the check

One feature at a time, in the ticket list's order: the feature's documents, its tickets and flows, and its entries in the access matrix, application schema and threat model, against each other. Then the documents of the whole application against each other. The report marks each feature finished, and a stopped step resumes at the first unfinished one.

## Fixed checks

| Check | Pass when |
|---|---|
| Tables | Every table a ticket names is in `application-schema.md` |
| Access | Every server function, form and settings tab a ticket names is in the access matrix, or is listed for Step 22 to add |
| Terms | Every term in the tickets and `DESIGN.md` is the glossary's term |
| Tests | Every test ID a ticket names exists in the test plan or the feature's `tests.md` |
| Decisions | Every ADR is followed by the documents it governs |
| Scope held | For the whole-application run of an application entered at 03 or 08: the features are exactly those the feature register gives the application; one added or dropped is a contradiction |
| Changed since the first concept | See below |
| Receipts | `ts_report.py {step folder} --prefix {slug}-{step}-{run}- --check {receipt}` passes for c17, c18, c19 and c20 |

## Changed since the first concept

The reviewed plan is compared with the run's first concept, section by section, in five subjects: goals, users, features, what is left out, and business rules. For each difference the report names the step and the decision that made it, found in the plan's review report, an ADR or a Step Receipt. A difference with no recorded decision is a contradiction and goes to David. David is shown the differences as a short list in plain words.

## Corrections

| Where the fault is | How it is corrected |
|---|---|
| A table | In the feature's `{folder}-schema.md`, with David's yes; `application-schema.md` is never edited by hand, so Steps 17 and 18 run a second pass |
| A document in `project-library-global` | With David's permission |
| A document an earlier step produced and David approved | By this step, with David's decision, recorded on the Step Receipt; the earlier step's copies in `pdlf-outputs` stay as they were |

## After the gate

No feature is added after `concept-locked` without the gate being reopened by a deviation David authorises. Entries for forms and functions already on the tickets may still be added to the access matrix. Every other change follows [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md), A Change After a Gate.

## Outputs

| Output | Where |
|---|---|
| Corrected documents | In their places; read by Step 22 and later steps |
| Concept check report | `pdlf-outputs\c21\{slug}-c21-{run}-concept-check.md`: the features finished; each pair and what was compared; each contradiction and its correction; the changes since the first concept; the verdict |
| Test results | `pdlf-outputs\c21\{slug}-c21-{run}-checks.xml`; gitleaks report `{slug}-c21-{run}-gitleaks.json` |
| Step Receipt | `pdlf-outputs\c21\{slug}-c21-{run}-receipt.md` |
| Ledger | the Step 21 `steps` row; the `gates` row of `concept-locked`; its BFT record; its `triage_findings` row |

## Gate summary block

```
██████████████████████████████████████████████
█  GATE — concept-locked
█
█  Step: 21   Run: {run}   BFT: Full — all six passed
█  Concept check: {n} pairs checked, {n} contradictions resolved
█  Changed since the first concept: {n}, each decided by you
█  Locks: the plan, the tickets, the schema, DESIGN.md,
█         the access matrix, the threat model
█  Entries for forms and functions already on the tickets
█  may still be added to the access matrix.
█
█  Pass this gate? (yes/no)
██████████████████████████████████████████████
```

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `21` |
| `step_type` | `gate` |
| `skill_family` | `claude-code` |
| `run` | From the entry record |
| `app_number` | From the entry record |
| `status` | `in_progress` when the gate is offered; `complete` after it passes; `blocked` when David says no |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\c21\{slug}-c21-{run}-concept-check.md` |
| `inputs_used` | Steps 12 and 15 to 20 |
| `gates` row | Written by David with `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} concept-locked {run}`; the agent only reads it |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (the concept-locked gate); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names); [[[pdlf:app-factory/phase-b-discover-and-define/b12-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b12-config.md) (the first concept); [[[pdlf:app-factory/phase-b-discover-and-define/b15-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b15-config.md) (plan and access matrix); [[[pdlf:app-factory/phase-b-discover-and-define/b16-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b16-config.md) (glossary and ADRs); [[[pdlf:app-factory/phase-c-design-and-plan/c17-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-config.md) (application schema); [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (tickets and user flows); [[[pdlf:app-factory/phase-c-design-and-plan/c20-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c20-config.md) (design system); [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) (which product has which feature); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-c-design-and-plan/c21-test-spec]]](C:/pdlf/app-factory/phase-c-design-and-plan/c21-test-spec.md).
- **Topics:** PDLF; access and roles; documents.
