---
title: "f42-explainer"
doc-id: "mb-5e27c1ac"
updated: "2026-12-26"
---
# Step 42 — Release to App 2: Explainer

## What it is

Step 42 turns App 1's tagged release into the signed release image that client instances run.

## How it works

The agent copies the release over App 2, keeping App 2's own name, and brings App 3 and the deployment repository level with it. A script proves App 2 is the release. David commits and tags the three repositories and does the Resolve step in Anvil. The image workflow builds the image, scans it and signs it, and reports it to Mgmt. The agent checks the signature, scans the image and runs the whole test suite on it.

At a product's first release the same work also builds two rehearsal versions, `v0.9.1` and `v0.9.0`, so that a release and a rollback can be practised on the test clients before any real client exists.

Mgmt is not released this way: it is published in Anvil.

## Why it works this way

- **What was tested ships.** The image holds exactly the tagged code, and the suite runs on the image itself.
- **Nothing is moved here.** Only Mgmt puts an image on a client instance, and it backs up each one as it does.
- **Only signed images run.** A client instance runs only an image Mybizz built and signed.

## What has to happen

- David runs each commit and tag command the agent gives him, and does the Resolve step in the Anvil editor.
- David says when the workflow has finished, and checks Mgmt's release screen.
- The first time, David makes the image public on GitHub, with the steps the agent gives him.
- After the step David runs `/mb-close-out`; only David commits the project library, with `commit-all`.
