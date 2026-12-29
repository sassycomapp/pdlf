---
title: "f46-config"
doc-id: "mb-652cce5f"
updated: "2026-12-28"
type: step
tags: ["PDLF", "documents"]
aliases: ["mb-652cce5f"]
---
# Step 46 — Learning: Configuration

The fixed values of Step 46. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-f-ship-and-monitor/f46-reference|Step 46 Reference]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f46-reference.md). What the step is and why: [[[pdlf:app-factory/phase-f-ship-and-monitor/f46-explainer|Step 46 Explainer]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f46-explainer.md). What it must prove: [[[pdlf:app-factory/phase-f-ship-and-monitor/f46-test-spec|Step 46 Test Specification]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f46-test-spec.md).

`{app}`, `{app-run}` and `{run}` are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Names, sets them.

## Identity

| Item | Value |
|---|---|
| Step | 46, Learning |
| Phase | F, Ship and Monitor |
| Carried out by | Claude Code, with the skills below; David approves lessons and answers the gate |
| Runs for | Every release run of a product and of Mgmt |
| Previous step | 45 |
| Next step | None: the run is finished |
| Gate | `released` ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure\|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md)) |
| BFT level | Full (gate) |
| Sentinel scrutiny | None |
| Conditional | No |

A first release is a release of an app for which no earlier run passed the gate `production-released`.

## The opening list

Where this run's Step 52 carried out the opening list, Step 46 does not close until Paddle is live with one real payment made and refunded, and the registration switch is ready, or David has put a date on each open item in `mb-5-mgmt-project-library\planned-work\`.

## Inputs

| Input | Where |
|---|---|
| Ledger | The run's `steps`, `deviations`, `triage_findings` and `bft_records` rows |
| Receipts | `{slug}-project-library\pdlf-outputs\` |
| Production report | `pdlf-outputs\f45\{slug}-f45-{run}-production.md` |
| App 3 run, at a first release of a product | Its ledger rows (run `app3`) and receipts in `pdlf-outputs\g47\` and `g48\` |
| Opening list, where this run carried it out | The launch record of Step 52, `pdlf-outputs\g52\`; `mb-5-mgmt-project-library\planned-work\` |
| Repositories' history | The app and the project library |

## Where a lesson goes

| A lesson about | Goes into |
|---|---|
| The app: its features, data, screens, terms | Its project library |
| A PDLF step | That step's files in PDLF |
| A global standard, method or test | `project-library-global` |
| A skill | That skill's repository and its documentation |

Nothing about one app stays in PDLF.

## Gate summary block

```
██████████████████████████████████████████████
█  GATE — released
█
█  Step: 46   Run: {run}   BFT: Full — all six passed
█  Lessons: {n} written into their sources; {n} submitted to GBrain
█
█  A yes closes this run: its release and its lessons are finished.
█  Pass this gate? (yes/no)
██████████████████████████████████████████████
```

## Outputs

| Output | Where |
|---|---|
| Retrospective | `pdlf-outputs\f46\{slug}-f46-{run}-retro.md`: each lesson, where it was written and its GBrain submission |
| Ledger | the Step 46 `steps` row; the `gates` row of `released`; its BFT record |
| Test results | `pdlf-outputs\f46\{slug}-f46-{run}-checks.xml` |
| Step Receipt | `pdlf-outputs\f46\{slug}-f46-{run}-receipt.md` |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `46` |
| `step_type` | `gate` |
| `skill_family` | `gstack` |
| `run` | From the entry record |
| `ticket` | Empty |
| `app_number` | From the entry record |
| `status` | `in_progress` when the gate is offered; `complete` after it passes; `blocked` when David says no |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\f46\{slug}-f46-{run}-retro.md` |
| `inputs_used` | Step 45 |
| `gates` row | Written by David with `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} released {run}`; the agent only reads it |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | Only the document a lesson is written into |
| The project | `pdlf-outputs\`; the documents of the app a lesson is written into; `mb-5-mgmt-project-library\planned-work\` for the opening list |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| GStack `/retro` | What the build taught, from its history |
| GStack `/learn` | What GStack's skills learned |
| `mb-submit-memory` | Each written lesson to GBrain; the agent reads and follows it |
| `ts_report.py --check` | The receipts of Steps 44 and 45 |
| `gitleaks` | The secret scan of what the step wrote |
| `pdlf-gate.sh` | David's record of the gate; never run by the agent |

GStack's `/context-save` is not used; the ledger records where a build stands.

## Fixed answers for `/retro`

| Question in the skill | Answer |
|---|---|
| Window | The days since the run's entry row was written |
| `compare` or `global` | Neither |
| Where it runs | The app folder, then the project library |
| Search learnings of other projects | No |
| Web search, pictures, second AI, upgrade, routing rules | Declined ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover\|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8) |

## Fixed answers for `/learn`

| Question in the skill | Answer |
|---|---|
| Command | `/learn export` |
| Where the export goes | Into the retrospective only; never into a `CLAUDE.md` |
| Prune, add or change an entry | No |
| Web search, pictures, second AI, upgrade, routing rules | Declined ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover\|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8) |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (the last gate of a run); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-f-ship-and-monitor/f45-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f45-config.md) (the production report); [[[pdlf:app-factory/phase-g-platform-and-launch/g52-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g52-config.md) (the opening list); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-f-ship-and-monitor/f46-test-spec]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f46-test-spec.md).
- **Topics:** PDLF; documents.
