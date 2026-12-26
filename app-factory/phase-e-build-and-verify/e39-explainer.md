---
title: "e39-explainer"
doc-id: "mb-b60e120f"
updated: "2026-12-26"
---
# Step 39 — Triage: Explainer

## What it is

Step 39 decides every finding made for the ticket, fixes what is to be fixed, and asks David to sign the work off at the gate `build-verified`. The next ticket starts only after that.

## How it works

Matt Pocock's `triage` labels every finding. All fixes are made together in one fix round: each gets a test that fails first, David commits once, and the reviews and tests look again at what changed. A round that leaves something wrong is followed by a second; what survives that goes to David. When nothing is open, the whole test suite runs and the receipts are checked against their evidence.

David then sees one block: what was fixed and what was declined, functions added, tests changed, technical choices made, the forms, and what to try in the browser and as which role. When the sign-in ticket reaches this gate, he also gets the list for making his own accounts. On his yes he runs one command, and the ticket is closed, its old-code items are marked cleared and the app's commit is recorded. On his no the ticket stays open.

## Why it works this way

- **Nothing left open.** Every finding is fixed or declined with a reason.
- **One round, not one for each finding.** David commits once, and Anvil's agent wires only once.
- **Closed only after the yes.** A ticket that did not pass is never marked done.
- **He tries it himself.** A sign-off rests on what David has seen and used.

## What has to happen

- David decides what is put to him, and runs the commit command of each fix round.
- David opens in Anvil any form the block marks "see again", tries the work in the browser and answers yes or no.
- On yes, David runs the `pdlf-gate.sh` command the agent gives him.
- After the step, David runs `/mb-close-out`; only David commits the project library, with `commit-all`.
