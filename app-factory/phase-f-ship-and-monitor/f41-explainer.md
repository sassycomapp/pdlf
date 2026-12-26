---
title: "f41-explainer"
doc-id: "mb-9ab97a59"
updated: "2026-12-26"
---
# Step 41 — Release Readiness: Explainer

## What it is

Step 41 proves the whole app is ready to release, gives the release its number and describes it. It runs for the first build, for every later change, for a release on its own and for Mgmt.

## How it works

The agent checks every ticket passed its gate, then runs the whole test suite and compares it with the run made before anything was changed. It opens the app and runs every flow of every feature once, as each kind of user. It runs the planned security assessment, a full code scan and a passive scan of the running app, and records how fast the pages are. It writes the release notes in five languages, the plan for any table change and the list of help videos. When everything is clean, David tags the release with one command.

A fault is never fixed here. It goes into one correction ticket, through the build steps and their sign-off, and Step 41 runs again.

## Why it works this way

- **The last check of the whole.** A later change can break an earlier feature, so every flow runs once before release.
- **Evidence before release.** The release gate decides on proven facts.
- **One way back.** A fault found late is fixed in the same way as a fault found early.
- **A tag is never moved.** What was tested under a number is what carries that number.

## What has to happen

- David downloads the few tables the agent names, before and after the browser tests, on hosted App 1.
- David decides any finding the agent cannot decide, and answers if a legal text is missing.
- David tags and pushes the app with the command the agent gives him.
- After the step David runs `/mb-close-out`; only David commits the project library, with `commit-all`.
- A product then waits until Mgmt is built and its App 3 is ready.
