---
title: "e35a-explainer"
doc-id: "mb-ca5481a1"
updated: "2026-12-26"
type: step
aliases: ["mb-ca5481a1"]
---
# Step 35A — Testing: Explainer

## What it is

Step 35A tests a ticket more widely than Step 35 did, and checks the tools and packages it brings in.

## How it works

The agent adds the harder tests the test plan asks for, then looks for tests that test little or repeat each other and puts them right. It checks the tools and packages for known risks. A failing test is corrected there and then. A risk in a package is noted and decided later, with the other findings.

## Why it works this way

- **Holds under pressure.** A ticket that works on the normal path can still fail at its edges or under attack.
- **Honest tests.** A weak test looks like protection and is not.
- **No stop for David.** The choices here are technical, and David sees them in one short list at the gate.

## What has to happen

- Nothing from David. He sees at the gate which tests were changed.
