---
title: "pol-sequential-enforcement-and-deviation"
doc-id: "mb-bdadd132"
updated: "2026-12-28"
type: policy
tags: ["PDLF"]
aliases: ["mb-bdadd132"]
---
# PDLF Policy — Sequential Enforcement and Deviation

**Binding.** The agent must comply at every step. Nothing is skipped without a recorded decision.

---

## What

### Steps run in order

Every step follows the execution sequence in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md). The orchestrator does not start a step until the steps it depends on are complete in the ledger ([[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md)).

A step is complete when its expected output exists, its thinking checkpoint is answered (where its level asks for one), its ledger row is written, its Step Receipt is produced, no technical matter is open and its work is saved.

### What David approves

David's `/pdlf-init` is his approval for the run to work inside the project's own folders from one planned stop to the next, by PDLF's documents. David decides intent: what the application does, every gate, every deviation, every change to a shared document, and everything that costs money, needs a password or reaches a client. The agent decides and solves technical matters, and reports them. What it decides itself is in [[[pdlf:app-factory/pdlf-build-plan|PDLF Build Plan]]](C:/pdlf/app-factory/pdlf-build-plan.md) section 2.

### Gates

At each gate:

1. the full thinking checkpoint is answered, whatever the step's usual level;
2. the gate summary is presented in its distinct format;
3. the agent waits for David's explicit yes or no;
4. only after a yes does David record the gate as passed, and the leading session then closes out the stretch and ends.

The agent never passes a gate without David's yes. The ledger enforces this: `pdlf_agent` may only read the `gates` table. A passed gate is never silently undone; reopening it is a recorded decision. The procedure is in [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md).

### Deviations

If the agent cannot complete a step as written, it stops and presents a deviation request, in the form set in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md): what was prescribed, why it is blocked, and the options with what each costs.

The agent never chooses for David. Every deviation is recorded in the `deviations` table: what happened, the options presented, the decision and when.

A disagreement between what the agent finds in the files and what David says is true is raised at once and settled the same way.

---

## Why

Without enforced order, an agent can skip a step, deviate quietly, or do work a skill should do, and David would not see it. Ordered steps, explicit gates and recorded deviations make every decision visible and every skip deliberate.

---

## Where

Every step. Gate steps follow [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md).

## Links

- **Uses:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (the sequence); [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (gates); [[[pdlf:app-factory/pdlf-build-plan]]](C:/pdlf/app-factory/pdlf-build-plan.md) (the steps).
- **Topics:** PDLF.
