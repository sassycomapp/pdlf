---
title: "f44-explainer"
doc-id: "mb-d4765848"
updated: "2026-12-26"
type: step
aliases: ["mb-d4765848"]
---
# Step 44 — Release: Explainer

## What it is

Step 44 is where David decides to release, at the gate `production-released`, and the release is carried out.

## How it works

The gate is offered only on clean evidence. David sees one summary and says yes or no. For a product, he then starts the rollout in Mgmt, which moves clients to the new release in small stages and rolls a failing stage back by itself. For Mgmt, David sets its live environment to the released version in Anvil.

A released product may be sold. Registration is a separate switch that only David turns on.

## Why it works this way

- **David's decision.** No release reaches clients without his yes.
- **Small stages.** A problem shows up in a few clients before it can reach all of them.
- **One release for several waiting changes.** The newest was tested on top of the older ones.

## What has to happen

- David answers the gate, records it, and starts the release as the agent instructs.
