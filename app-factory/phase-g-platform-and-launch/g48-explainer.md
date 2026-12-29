---
title: "g48-explainer"
updated: "2026-12-26"
doc-id: "mb-b9db8178"
type: step
aliases: ["mb-b9db8178"]
---
# Step 48 — Release Image Definition: Explainer

## What it is

Step 48 writes the recipe that turns a release into the package every client runs, and proves the recipe on this computer.

## How it works

The recipe lives in its own repository, with no application code in it. When a release is tagged, GitHub builds the package from the released apps, signs it, scans it for known weaknesses and tells Mgmt. Once a week it scans again. Before any of that, this step builds a practice package on this computer from App 1's release and runs every test on it.

## Why it works this way

- **One package for every client.** What was tested is what each client runs.
- **Checks that stop the build.** Code in App 3, a removed table or a missing Python package would break clients, so the build refuses them.
- **Signed.** A server starts only a package that the product's own builder made.
- **Fixed versions.** Tools and dependencies change only when David decides. The operating system's security fixes are applied at each build, so an old weakness does not block a release.
- **Tried first at home.** Running App 3 over App 1's release shows that screens load from a dependency, before anything is published.

## What has to happen

- App 3 is ready (Step 47).
- David makes a read-only GitHub token only if a source repository is private.
- The token for Mgmt's report is entered at Step 50; the first real build is at Step 42.
