---
title: "b16-config"
doc-id: "mb-e2e6e760"
updated: "2026-12-28"
type: step
tags: ["PDLF", "documents"]
aliases: ["mb-e2e6e760"]
---
# Step 16 — Domain Modeling: Configuration

The fixed values of Step 16. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-b-discover-and-define/b16-reference|Step 16 Reference]]](C:/pdlf/app-factory/phase-b-discover-and-define/b16-reference.md). What the step is and why: [[[pdlf:app-factory/phase-b-discover-and-define/b16-explainer|Step 16 Explainer]]](C:/pdlf/app-factory/phase-b-discover-and-define/b16-explainer.md). What it must prove: [[[pdlf:app-factory/phase-b-discover-and-define/b16-test-spec|Step 16 Test Specification]]](C:/pdlf/app-factory/phase-b-discover-and-define/b16-test-spec.md).

## Identity

| Item | Value |
|---|---|
| Step | 16, Domain modeling |
| Phase | B, Discover and Define; the last step of the phase |
| Carried out by | Claude Code, with the skills below |
| Runs for | App 1 and App 5 as a whole application; every feature; never App 3 |
| Previous step | 15 |
| Next step | 17, the first step of Phase C |
| Gate | `domain-locked` ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure\|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md)) |
| BFT level | Full (gate) |
| Sentinel scrutiny | Low/Medium |
| Conditional | No; `graphify` runs for an existing application, `prototype` only for an uncertain entity |

## Canonical folders

Read as [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Reading Canonical Sources, sets out.

| Body | Folders |
|---|---|
| `project-library-global` | In `specifications-global\`, `spec-nomenclature.md` and `GLOSSARY.md` only |
| The project | `{slug}-project-library\`: `docs-local\`, `adr-local\`, `features\` (the folders of the features of this run) |

## Inputs

| Input | Where |
|---|---|
| Reviewed plan | `{slug}-project-library\docs-local\design\{run}\design-doc.md` |
| Test plan | `{slug}-project-library\docs-local\design\{run}\test-plan.md` |
| Access matrix and threat model | `{slug}-project-library\docs-local\design\{app-run}\` |
| Feature folders written or corrected in this run | As Step 15's receipt records them |
| For a feature: the app's documents | As [[[pdlf:app-factory/phase-a-init/a01-config\|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), The app's documents, defines them |
| First concept | `{slug}-project-library\docs-local\design\{run}\design-doc-first-concept.md`, handed over to Step 21 |
| Step 15 receipt | `{slug}-project-library\pdlf-outputs\b15\{slug}-b15-{run}-receipt.md` |
| Glossary and decisions, when they exist | `{slug}-project-library\docs-local\GLOSSARY.md`; `{slug}-project-library\adr-local\` |
| Domain-docs configuration | `{slug}-project-library\docs\agents\domain.md` |
| Existing application: prior glossary, decisions, code graph | Any file found, under any name; Graphify for the app folder `{app}` |
| Phase B receipts and evidence of the run | `{slug}-project-library\pdlf-outputs\b11\` to `b15\`, files `{slug}-{step}-{run}-*` |
| Shared names | [[[default:specifications-global/spec-nomenclature\|Spec: Nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md) |
| Common terms | [[[default:specifications-global/glossary\|Mybizz — Common Glossary]]](C:/dev/project-library-global/specifications-global/GLOSSARY.md): every term common to the Mybizz projects and `mb-5-mgmt` |
| Context pack | [[[pdlf:pdlf-library/specifications-local/spec-skill-context-pack\|Spec: Skill Context Pack]]](C:/pdlf/pdlf-library/specifications-local/spec-skill-context-pack.md) |

## Outputs

| Output | Where |
|---|---|
| Glossary | `{slug}-project-library\docs-local\GLOSSARY.md`, single context, the skill's `GLOSSARY-FORMAT.md` |
| ADRs | `{slug}-project-library\adr-local\adr-{kebab-case-name}.md`, the skill's `ADR-FORMAT.md` |
| Reviewed plan | `docs-local\design\{run}\design-doc.md`, its wording in agreement with the glossary throughout; GStack's report last |
| Test plan, access matrix, threat model, feature folders of this run | In their places, their wording in agreement with the glossary |
| Domain map | `pdlf-outputs\b16\{slug}-b16-{run}-domain-map.*`, written by `archify` |
| Entity prototypes, if any | `pdlf-outputs\b16\{slug}-b16-{run}-prototype-{entity}.html` |
| Phase B close-out check | `pdlf-outputs\b16\{slug}-b16-{run}-phase-b-close.md`, with each receipt's `ts_report.py --check` output |
| GStack copy of the design doc | `~/.gstack/projects/sassycomapp-{slug}-project-library/{user}-{branch}-design-pdlf-{run}.md`, a copy of `design-doc.md`, written at the end of the step and never edited ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover\|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.7) |
| Step-folder copies | `pdlf-outputs\b16\{slug}-b16-{run}-glossary.md`; `-adr-{kebab-case-name}.md` for each ADR written; as locked, `-reviewed-plan.md`, `-test-plan.md`, `-access-matrix.yaml`, `-threat-model.md` |
| Test results | `pdlf-outputs\b16\{slug}-b16-{run}-checks.xml` (JUnit XML, ts-method section 5); gitleaks report `{slug}-b16-{run}-gitleaks.json` |
| Step Receipt | `pdlf-outputs\b16\{slug}-b16-{run}-receipt.md` |
| Ledger | the Step 16 `steps` row; the `gates` row of `domain-locked`; its BFT record; its `triage_findings` row |

All paths are inside `{slug}-project-library\`, except a shared feature folder. `{app}` and `{app-run}` are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Names, defines them.

## Fixed answers for `grill-with-docs`

| Question or default in the skill | Answer |
|---|---|
| Working folder | The project library, `C:\dev\dev-{slug}\{slug}-project-library` |
| Glossary location and layout | `docs-local\GLOSSARY.md`; single context, no `GLOSSARY-MAP.md` |
| ADR location and name | `adr-local\adr-{kebab-case-name}.md`; never `docs/adr/` or numbered names |
| Facts from the environment | The agent looks them up itself in this session (the step keeps every finding in its own session); David is asked only for decisions |
| Existing files it reads | Prior material to check, never instructions or fact |
| Questions and terms | David decides; PDLF never limits or reshapes the questions |

## Vocabulary rules

| Rule | Source |
|---|---|
| Only this project's terms; no implementation detail | The skill's `GLOSSARY-FORMAT.md` |
| A term shared with another Mybizz application or system keeps its shared name | `spec-nomenclature` |
| A term common to the Mybizz projects keeps the common glossary's definition; a new common term is proposed to David for it | The common glossary |
| "Multi-tenant" is never used for the five-app model | `adr-dependency-based-not-multi-tenant` |
| A reference platform's domain terms are adopted or renamed | `pol-common-aspects-for-mybizz-anvil-applications`, aspect 14 |
| Every term and every ADR is marked `common` or `trade` | [[[default:adr-global/adr-common-and-trade-modules\|ADR: Common and Trade Modules]]](C:/dev/project-library-global/adr-global/adr-common-and-trade-modules.md) |
| An ADR only when hard to reverse, surprising without context and a real trade-off | The skill's `ADR-FORMAT.md` |

## Phase B close-out check

| Check | Pass when |
|---|---|
| Steps complete | The earlier Phase B steps of the run have their `steps` row `complete` (11, 12, 14 and 15 for a whole application; 12, 14 and 15 for a feature), and Step 16's row is `in_progress` |
| Receipts match evidence | `ts_report.py {step folder} --prefix {slug}-{step}-{run}- --check {receipt}` passes for b11 (whole application), b12, b14 and b15 |
| Tests passed | No failed, review or error case in any Phase B receipt's Tests table |
| Findings decided | Every `triage_findings` row of the run's Phase B steps is `clear` or has David's decision |
| Questions answered | The plan's Open Questions section is empty |
| Hand-over present | Every item of the hand-over below exists, except Step 16's receipt, which is written after the gate |
| Input notices carried | Every input notice of Steps 12 to 15 is in the close-out file, for this step's receipt |
| Documents aligned | Every locked document that held a replaced term or changed decision is changed; every other document outside the hand-over that still uses a replaced term is listed in the close-out file |

## Gate summary block

```
██████████████████████████████████████████████
█  GATE — domain-locked
█
█  Step: 16   Run: {run}   BFT: Full — all six passed
█  Phase B close-out: all checks passed
█  Locks: GLOSSARY.md, {n} ADRs, the reviewed plan and its
█         data design, the test plan, the access matrix,
█         the threat model, the feature folders, the domain map
█
█  A yes locks Phase B, and Phase C builds on it.
█  Pass this gate? (yes/no)
██████████████████████████████████████████████
```

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `grill-with-docs` (`grilling` with `domain-modeling`) | The interview, the glossary and the ADRs |
| `data-models` | The glossary and the data design checked against each other |
| `graphify` | Existing application: the documents checked against the code |
| `prototype` (logic branch) | An entity whose life is uncertain |
| `mb-archify-scope`, then `archify` | The domain map |
| `ts_report.py` | Test PR-05 on every Phase B receipt |
| `gitleaks` | Test PR-06 on the project library's working tree |
| `mb-sentinel-review` | Security review, Low/Medium scrutiny |

## Hand-over to Phase C

| Item | Where | First read at |
|---|---|---|
| Glossary | `docs-local\GLOSSARY.md` | Step 17 |
| ADRs | `adr-local\` | Step 17 |
| Reviewed plan, with the data design | `docs-local\design\{run}\design-doc.md` | Step 17 |
| Feature folders | Each feature's home | Step 17 |
| Access matrix | `docs-local\design\{app-run}\access-matrix.yaml` | Step 17 |
| Threat model | `docs-local\design\{app-run}\threat-model.md` | Step 17 |
| Domain map | `pdlf-outputs\b16\{slug}-b16-{run}-domain-map.*` | Step 17 |
| Test plan | `docs-local\design\{run}\test-plan.md` | Step 19 |
| First concept | `docs-local\design\{run}\design-doc-first-concept.md` | Step 21 |
| Step Receipt | `pdlf-outputs\b16\{slug}-b16-{run}-receipt.md` | Step 17 |
| GStack copy of the design doc | `~/.gstack/projects/sassycomapp-{slug}-project-library/{user}-{branch}-design-pdlf-{run}.md` | No PDLF step: only GStack's own reviews read it, and find it themselves |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `16` |
| `step_type` | `gate` |
| `skill_family` | `matt-skills` |
| `run` | `{run}`, from the entry record |
| `app_number` | From the entry record: 1 or 5 |
| `status` | `in_progress` when the gate is offered; `complete` after it passes; `blocked` when David says no |
| `synthesized` | `false` |
| `artifact_path` | `docs-local\GLOSSARY.md` |
| `inputs_used` | Step 15 |
| `gates` row | Written by David with `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} domain-locked {run}`: `gate_name = 'domain-locked'`, `step_id` = this step's row, `passed = true`, `approved_at` = the time he ran it; the agent only reads it |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-skill-context-pack]]](C:/pdlf/pdlf-library/specifications-local/spec-skill-context-pack.md) (context pack); [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (the domain-locked gate); [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md) (names); [[[default:adr-global/adr-common-and-trade-modules]]](C:/dev/project-library-global/adr-global/adr-common-and-trade-modules.md) (common and trade marks); [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) (common aspects); [[[default:adr-global/adr-dependency-based-not-multi-tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md) (wording of the five-app model); [[[pdlf:pdlf-library/policy-local/pol-skill-invocation]]](C:/pdlf/pdlf-library/policy-local/pol-skill-invocation.md) (running skills); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (the app's documents); [[[pdlf:app-factory/phase-b-discover-and-define/b15-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b15-config.md) (the plan and test plan); [[[default:specifications-global/glossary]]](C:/dev/project-library-global/specifications-global/GLOSSARY.md) (common terms); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-b-discover-and-define/b16-test-spec]]](C:/pdlf/app-factory/phase-b-discover-and-define/b16-test-spec.md).
- **Topics:** PDLF; documents.
