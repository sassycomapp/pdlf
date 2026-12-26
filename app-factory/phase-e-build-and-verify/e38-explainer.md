---
title: "e38-explainer"
doc-id: "mb-92dfa9e1"
updated: "2026-12-26"
---
# Step 38 — Quality Testing: Explainer

## What it is

Step 38 tests the ticket's work the way users will use it, checks that the features it touches still work, and measures how fast its pages are.

## How it works

A helper with an empty memory carries out every action listed in the spec sheets of the ticket's forms, as each kind of user and signed out, using test users only. It runs the flows of every feature the ticket changes or depends on, and the critical flows of the test plan, and measures the speed of the ticket's pages. Problems are recorded, not fixed. Sentinel reviews the findings. The step runs without stopping and goes on to Step 38A.

## Why it works this way

- **The spec sheet is the promise.** Each action it lists must work as stated.
- **Old features stay working.** What the ticket touches is tested in the browser at each ticket; the whole test suite runs at Step 39, and every flow runs once more at Step 41.
- **A fresh pair of eyes.** The one that wrote the code does not test it in the browser.
- **The live Mgmt is never a test place.** Once Mgmt is live, it is tested on this computer only.

## What has to happen

- David approves the commands that run outside the sandbox. He does nothing else at this step.
