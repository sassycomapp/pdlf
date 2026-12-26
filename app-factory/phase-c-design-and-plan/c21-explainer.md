---
title: "c21-explainer"
doc-id: "mb-44aa7497"
updated: "2026-12-26"
---
# Step 21 — Concept Check: Explainer

## What it is

Step 21 checks the concept documents against each other for contradictions, shows David what has changed since the first concept, and asks him to lock the concept at the gate `concept-locked`.

## How it works

The concept is spread over several documents: the reviewed plan, the test plan, the access matrix, the threat model, the glossary, the decision records, the feature documents, the schema, the tickets and flows, and `DESIGN.md`. The agent compares them one feature at a time, then across the whole application, and runs a fixed list of checks. A long check may take several sessions and picks up at the first feature not yet finished.

The agent also compares the plan with the first concept, the version written before any review. Every difference in goals, users, features, what is left out or business rules must have a decision behind it. One that nobody decided is treated as a contradiction.

Each contradiction is shown to David with a recommended correction, and the document at fault is corrected. When none remains, David sees the gate summary and says yes or no. On his yes, he records the gate with `pdlf-gate.sh`.

## Why it works this way

- **Contradictions hide between documents.** Each document can be right on its own and still disagree with another.
- **Fixed at the source.** Correcting the document itself stops the contradiction coming back in a later step.
- **Nothing drifts unnoticed.** Many small changes can move a product away from what David first asked for; the comparison shows them together.
- **No new features after this.** Screens are designed next, each against the whole application.

## What has to happen

- David decides each contradiction's correction.
- David answers the gate, and on yes runs the `pdlf-gate.sh` command the agent gives him.
- Only David commits the project library, with `commit-all`, after `/mb-close-out`.
