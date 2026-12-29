---
title: "g49-explainer"
updated: "2026-12-26"
doc-id: "mb-180c1e9e"
type: step
aliases: ["mb-180c1e9e"]
---
# Step 49 — Platform of Mybizz: Explainer

## What it is

Step 49 sets up, once for all products, everything Mgmt needs to create and run client instances.

## How it works

David opens the supplier accounts and switches each one on, one numbered list at a time, and the agent checks each before the next. It covers the provisioning runner's first version, the database service, storage, web addresses, payments in trial form, email, AI and voice, the uptime check and the backup key. Keys go straight from the supplier into Mgmt's Vault, so the agent never sees one. A later Mgmt release comes back here only to move the servers to a changed runner.

## Why it works this way

- **Once, in Mgmt's run.** Every product shares this platform, so it is built where Mgmt is built.
- **After Mgmt is published.** The keys can only be typed into a running Mgmt.
- **The database lets nobody in.** It opens only to each server Mgmt adds.
- **The private backup key stays with David.** Mgmt can lock a copy of a client's settings and can never open it.

## What has to happen

- David says yes to the monthly cost, then carries out each list.
- Amazon's and Paddle's own approvals can take days; the step waits and resumes where it stopped.
- A product waits after its Step 41 until this step is complete.
