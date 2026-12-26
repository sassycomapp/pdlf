---
title: "c26-explainer"
doc-id: "mb-f48ddbe5"
updated: "2026-12-26"
---
# Step 26 — Screens Approved: Explainer

## What it is

Step 26 corrects the screen requirements with the findings of Step 23, has David approve the screens feature by feature, and asks him to lock them at the gate `screens-approved`. It closes Phase C.

## How it works

The agent corrects every high finding, including every place where a plainer component was chosen over a better one in `m3-custom-theme`; those findings cannot be declined. It decides the medium and low findings itself. A finding that changes what a screen does, or who may use it, is David's, and so is any change to the design system.

For each feature David then sees one short list in plain words: each screen, what it is for, who may use it, and what the design review changed. He says yes, or names the screens to change. The full requirement stays there to open. A shared screen already approved is not shown again.

When every screen is approved, the agent shows the gate summary. On David's yes he records the gate with `pdlf-gate.sh`.

From here, each form is built by `mb-form-builder`, feature by feature, after the feature's server code exists, exactly as its approved screen requirement says. David sees each real screen in Anvil while it is built, before he signs the feature off.

## Why it works this way

- **Approved before built.** The builder works only from approved screens, so the design David approves is the design that gets built.
- **Full use of the theme, enforced.** A better-fitting theme component always replaces a plainer one; no screen reaches the builder with a weaker choice.
- **A list David can judge.** One short plain list for a feature lets him decide what a screen is for and who may use it, without reading a technical document for every screen.

## What has to happen

- David approves each feature's list and answers the points that are his.
- David answers the gate. On yes, he runs the `pdlf-gate.sh` command the agent gives him.
- Only David commits the project library, with `commit-all`, after `/mb-close-out`.
