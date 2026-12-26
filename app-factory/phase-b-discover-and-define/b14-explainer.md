---
title: "b14-explainer"
doc-id: "mb-0111675e"
updated: "2026-12-26"
---
# Step 14 — CEO Review: Explainer

## What it is

Step 14 settles how far the application, or the feature, goes. It challenges the concept David approved at Step 12. Around the scope it settles what follows from it: what data the application holds and how each kind is protected, which laws apply, what must be kept secure, how a client leaves with their data, and whether a typical client fits within the limits of its container and its share of Mybizz's database service. It also names what must be tested, and why. The result is the reviewed plan that Step 15 turns into an architecture.

## How it works

The step works in the same design doc Step 12 wrote. GStack's reviews are built to amend one plan file and keep their report at its end, so the concept and its reviews live in one document.

First, Magnus919's `secure-software-engineering` skill drafts new sections on data, law, security, client exit and fit within the plan's limits. Mgmt is Mybizz's own app and not a client's, so it answers some of these differently.

Then GStack's `/plan-ceo-review` reviews the whole plan, those sections included. For a new application or a feature, David chooses how far the scope goes: wider, selectively wider, held or cut. For an application whose features are already scoped and approved, the scope is held, and the review looks for gaps, conflicts, risks and legal points. Every finding goes to David one at a time.

While the review runs, the agent checks every addition David accepts against Anvil's own documentation, so the plan never promises something Anvil cannot do. A proposal that would break a global standard is named to David; the standard holds unless he approves a deviation, which is then written as a decision record.

After the review, the agent adds the goals and non-goals and the list of what must be tested. It checks the plan, Sentinel reviews it for security, David approves it, and a secret scan makes sure nothing secret is in it.

## Why it works this way

- **One plan, amended in place.** Two documents would drift apart, and later steps would not know which to trust.
- **Security, data and law come before the review.** A wider scope brings more data and more law, so the review weighs them with the scope.
- **An approved scope is held.** David has already decided it; what is left is to find what it misses.
- **Strategy here, implementation at Step 15.** Keeping this review at the level of strategy means David is never asked the same question twice.
- **Every choice is David's, one at a time.** A batch of findings is where a tired reviewer starts agreeing without reading.
- **No to-do file.** A deferred capability is written into the plan with its reason, and returns later as a feature when David wants it.
- **Global standards hold unless David decides.** A change for one application is a recorded decision, never a quiet drift.
- **Anvil is checked as the scope grows.** A promise Anvil cannot keep costs nothing to drop now and a great deal to discover during the build.

## What has to happen

- David chooses the scope mode, for a new application or a feature.
- David decides every finding, addition, cut and deferral the review raises.
- David decides every deviation from a global standard.
- David approves the reviewed plan before the step ends.
- Only David commits, with `commit-all`, after `/mb-close-out`.
