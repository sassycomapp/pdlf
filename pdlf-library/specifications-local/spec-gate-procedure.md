---
title: "spec-gate-procedure"
doc-id: "mb-e1c94b00"
updated: "2026-12-28"
type: specification
tags: ["PDLF"]
aliases: ["mb-e1c94b00"]
---
# PDLF Gate Procedure

**Purpose:** This file is the single source of truth for the gate ceremony that gate steps
follow. A gate is a hard checkpoint — the developer must explicitly approve before the
pipeline continues past it. Non-gate steps do not reference this file.

**Use:** At a gate step, as part of the execution sequence in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), the agent
expands the step with the gate ceremony defined below. The agent does not proceed past
a gate without explicit developer approval. If approval is denied, the agent records
the blocker, corrects its cause and offers the gate again.

---

## Gate Ceremony

In addition to the standard execution sequence, at every gate:

The gate step's own ledger row is `in_progress` when its gate is offered, never `complete`: before the gate, the earlier steps the gate covers are `complete`, and every other output of the gate step is present. The row is completed after the gate passes.

### 1. Full BFT Override

Full BFT applies regardless of the step's assigned level in the BFT cheatsheet. Gates
always get Full — all six questions (BONES, MUSCLE, NERVES, FAT, SKIN, HEALTH) answered.
A gate is never a Light or None BFT occasion.

### 2. Gate Summary Block

Presented to the developer in this visually distinct format:

```
██████████████████████████████████████████████
█  GATE — {gate_name}
█
█  Step: {step_number}   BFT: Full — all six passed
█
█  Pass this gate? (yes/no)
██████████████████████████████████████████████
```

### 3. Developer Approval

The agent does not proceed past a gate without explicit approval:
- **Yes:** The leading session gives the developer the command that records the approval, `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} {gate} {run}` (for `build-verified`, one command for every ticket he approved: `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} build-verified {run} {ticket} {ticket} ...`), and waits until the developer confirms it ran. The agent then reads the `gates` row and checks it is passed for this run. Only then does the gate pass. The agent never writes the row: the ledger refuses it, because `pdlf_agent` may only read the `gates` table and `pdlf-gate.sh` asks David for the `pdlf_developer` password.
- **No:** Gate blocked. The agent records his words as the blocker, corrects what he names, and offers the gate again. Pipeline does not advance.

---

## The Seven Gates

| Gate | At step | What it locks |
|---|---|---|
| `domain-locked` | 16 | The domain model: the glossary, its decisions and the data design they agree with; and with them every output of Phase B, which Phase C builds on |
| `concept-locked` | 21 | The concept, after a cross-document coherence audit; no feature is added after it without the gate being reopened |
| `screens-approved` | 26 | Every screen requirement, approved by David feature by feature; Phase C |
| `architecture-verified` | 34 | The app's tables, structure, access and trust boundaries, verified against the locked decisions before any code is written |
| `build-verified` | 39, once for each ticket | The ticket's feature, after remediation and its retest, and David's sign-off of it; asked once for a whole group of tickets |
| `production-released` | 44 | The production release |
| `released` | 46 | The release in service |

Each gate's detail is recorded in its step's config (`{letter}{number}-config.md`).

A yes at `build-verified` is David's sign-off of the feature. He is asked once for each group of tickets, when every ticket of the group is built, reviewed, corrected and tested: he tries the finished features in the browser before he answers, and opens each of their screens there. He may approve some tickets of the group and not others. A ticket without screens has nothing to try.

Above the question the gate block says in one plain line what a yes does, then lists what the step's configuration names.

Why these gates: scope drift and architecture drift are the recurring failures. `concept-locked` stops features entering after design is settled, and `architecture-verified` stops the built Anvil app diverging from the agreed architecture before code is written.

---

## After a Gate

A passed gate is a hard checkpoint. After gate approval:
- The gate's row is in the `gates` table, written by the developer with its timestamp.
- The step's ledger row is written with `completed_at`.
- A Step Receipt is generated.
- The leading session closes the stretch, as At a Planned Stop of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out, and ends.

A gate that was passed cannot be silently unwound. Reopening a gate requires a formal
deviation request with developer authorization, or follows the failure rule of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), A Failure at Step 41 or Later. The developer reopens it with
`bash /mnt/c/mybizz/scripts/pdlf-gate.sh reopen {slug} {gate} {run} "{reason}"` (for `build-verified`, the ticket follows the run), which keeps the
row and records `reopened_at` and the reason. The steps behind it are then re-run by the
procedure in [[[pdlf:app-factory/phase-a-init/a01-reference|Step 1 Reference]]](C:/pdlf/app-factory/phase-a-init/a01-reference.md), section 6.

---

## A Change After a Gate

| Change | What happens |
|---|---|
| The app is brought into line with an approved document | A repair. No gate is reopened. That step's checks run again, and the receipt records it |
| A private helper function inside a planned module | Free |
| A new server function in a planned module, for this ticket | Added to `scaffold-spec.md` and the access matrix, with its test. Listed on the gate block |
| A new module, table or screen, or a change to an approved document | Stop. David decides. The gates behind it are reopened, and the steps behind them run again. In a correction it becomes a feature instead |

A step that changes a word or a decision changes it in every locked document that holds it. A change to an output that an earlier step produced and David approved is applied by the current step, on his authorisation, and recorded on its Step Receipt; the earlier step's copies in `pdlf-outputs` stay as they were.

## Links

- **Uses:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (step execution); [[[pdlf:app-factory/phase-a-init/a01-reference]]](C:/pdlf/app-factory/phase-a-init/a01-reference.md) (how the orchestrator runs).
- **Topics:** PDLF.
