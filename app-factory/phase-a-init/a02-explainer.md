---
title: "a02-explainer"
doc-id: "mb-1f23d447"
updated: "2026-12-26"
type: step
aliases: ["mb-1f23d447"]
---
# Step 2 — New application, no context: Explainer

## What it is

Step 2 is the entry point `new-app-no-context`. Its job: a new Mybizz project, with no earlier material, entered into PDLF: its project row and its entry record written, so that Step 11 can check the project's folders and set the project up.

## How it works

David creates the project folder with its standard folders and an empty App 1 repository and the project's workspace, starts a Claude Code session there and runs `/pdlf-init`. He chooses this entry and gives the project's name. The orchestrator writes the project's row and the entry record, and the run continues at Step 11, which checks that no standard folder is missing and asks for the domain.

## Why it works this way

- **Empty folders only.** Material in App 1 or in the project library is context, and context is entry 03's to read; taking entry 02 there would set it aside unread.
- **It only records.** An entry point asks and writes the entry record; every change to the project is made by the steps it joins, where it is checked.

## What has to happen

- David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`.
- David answers the entry's questions.
- After the entry the run goes on by itself, step by step, to its first planned stop.
