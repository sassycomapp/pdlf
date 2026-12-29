---
title: "d31-reference"
doc-id: "mb-3689e5a4"
updated: "2026-12-26"
type: step
aliases: ["mb-3689e5a4"]
---
# Step 31 — Scaffold Plan: Reference

What the agent does at Step 31, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d31-config|Step 31 Configuration]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d31-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2).

## 1. Start

1. Read the entry record and Step 26's ledger row. Check Step 26 is complete and `screens-approved` is passed for this run (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice of Steps 17 to 26 to this step's receipt.
3. Read every input in the configuration.

## 2. Existing app

4. Where the app holds code beyond the files Anvil made: build the code graph of `client_code` and `server_code` with `graphify`. It is made again whenever it is needed and is never kept.

## 3. The structure

5. Run `codebase-design` on the reviewed plan's architecture to shape the modules: deep modules at clean seams, business logic in pure modules apart from Anvil code.
6. Apply `data-models` to decide where each table's behaviour lives. Apply `server-code` and `client-modules` to place and name every module.
7. Plan every function, with the fields in the configuration. Every server function a screen requirement names gets its planned function, under the same name. Plan the common aspects' modules in the one structure the common architecture ADR sets. Plan every shared custom component as its own module, before the forms that use it.
8. Mark each package common or trade, from the ticket's mark; a common package imports no trade package. Mark each entry "stub", "form, built at Step 35" or "outside the app".
9. Write `scaffold-spec.md`, section by section, as the configuration sets out. For a feature run, extend it; never rewrite it. A feature that adds no module: write "no new structure" in the receipt and list what the feature touches.
10. Write the disposition list. For code PDLF did not build, list every existing module, server function, form and theme file once, those Anvil made with the app included. A feature run lists only what it changes or removes. Each rework and removal names its ticket. Change no code.
11. Write the scanner settings from the structure.

## 4. Checks

12. Check every screen requirement's server functions and every ticket against the planned functions, every planned function for its access rule and test ID, and every package and entry for its mark. Record the results in the checks file (test DC-10). On a failure: correct and check again.

## 5. David's yes

13. Make the technical choices without asking. Ask David by name, in plain words, for each removal of something made before PDLF and each change in what the app does. On a no: change the plan and check again (item 12).

## 6. The end

14. In the order of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Execution Sequence, item 6: the document checks, David's yes where item 13 asked for it, the step-folder copies, then the secret scan of everything the step wrote.
15. Run the Full BFT. Complete the Step 31 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md).
16. Explain what was done. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
