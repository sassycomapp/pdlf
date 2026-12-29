---
title: "step-conditional-state-policy"
doc-id: "mb-5a62c5ff"
updated: "2026-12-28"
type: policy
tags: ["PDLF"]
aliases: ["mb-5a62c5ff"]
---
# PDLF Conditional Step State Policy

**Purpose:** This file is the single source of truth for how conditional steps
record their state in the ledger. It defines the states, which steps use which,
and how downstream steps are notified when an upstream step was synthesized or
skipped.

**Use:** When a step is run or skipped, or synthesizes its output, the orchestrator consults this file to determine the correct ledger
values and downstream propagation.

---

## The Three States

| State | `status` | `synthesized` | Meaning |
|---|---|---|---|
| Full run | `complete` | `false` | The step ran, or had nothing to do and says so on its receipt |
| Synthesized | `complete` | `true` | The agent produced the output from pre-existing inputs instead of running the step's skill (Step 12). An artifact exists |
| Skipped | `skipped` | `false` | The step was not run, because its configuration says when it is skipped (Steps 38A, 40 and 40B). No new artifact |

`synthesized` is not `skipped`: a synthesized step leaves an artifact, a skipped step leaves none. A step with nothing to do is neither: it completes. A step outside the run's route has no row at all.

---

## Step Eligibility

Which steps may be synthesized or skipped is in the table above; each one's configuration and reference say when.

---

## Downstream Propagation

A step whose input came from a synthesized or skipped step shows an INPUT NOTICE on its Step Receipt, so the shortcut stays visible at every later step. The mechanism and the notice wording are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Synthesized Flag Propagation.

## Links

- **Uses:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (step execution); [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (where state is recorded).
- **Topics:** PDLF.
