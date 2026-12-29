---
title: "README"
doc-id: "mb-ab3dbf19"
updated: "2026-12-28"
type: step
aliases: ["mb-ab3dbf19"]
---
# App Factory

The app factory holds every step of PDLF, in the phase it belongs to. How PDLF works and why is in [[[pdlf:pdlf-library/pdlf-explainer-docs/pdlf-explainer|PDLF — How It Works]]](C:/pdlf/pdlf-library/pdlf-explainer-docs/pdlf-explainer.md).

## Phase folders

| Folder | Steps | What the phase does |
|---|---|---|
| `phase-a-init/` | 1 to 10 | Step 1 is the orchestrator, which resumes or starts a run and runs its steps. Steps 2 to 10 are the entry points |
| `phase-b-discover-and-define/` | 11 to 16 | Sets up the project and defines the application |
| `phase-c-design-and-plan/` | 17 to 28 | Designs and plans the application |
| `phase-d-scaffold-and-assemble/` | 29 to 34 | Builds the application's scaffold |
| `phase-e-build-and-verify/` | 35 to 40B | Builds the application ticket by ticket and verifies it |
| `phase-f-ship-and-monitor/` | 41 to 46 | Releases the application and learns from the run |
| `phase-g-platform-and-launch/` | 47 to 52 | The client app, the release image, the platform, the test client and the launch |

The order each run takes through the steps is in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

## How files are named

- Every step has five files, named with the phase letter and the step number. For Step 11:
  - `b11-config.md`: the step's fixed values (inputs, outputs, paths, skills, gate, BFT level);
  - `b11-reference.md`: what the agent does, in order, with a link at each action to the system or source it uses;
  - `b11-test-spec.md`: what the step must prove, and which tests it runs;
  - `b11-explainer.md`: what the step is, how it works and why;
  - `b11-decision-tree.html`: the picture of the reference.
- Step numbers are global, behind the phase letter. A number is the step's identity in the ledger, the gates, the receipts and every document, so steps are never renumbered.
- Inserted steps carry a lowercase letter after the number: `e35a`, `e38a`, `e40b`, `f42a`.
- Numbers 13, 24, 25, 27, 28, 29 and 30 are not used as steps. Each keeps one placeholder file (for example `c24-placeholder.md`), so the gap is visible.

## The build plan

[[[pdlf:app-factory/pdlf-build-plan|PDLF Build Plan]]](C:/pdlf/app-factory/pdlf-build-plan.md) is PDLF's one system document: what PDLF is, what it must be, and the rules every step follows.
