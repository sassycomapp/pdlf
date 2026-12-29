---
title: "c20-reference"
doc-id: "mb-64d59065"
updated: "2026-12-26"
type: step
aliases: ["mb-64d59065"]
---
# Step 20 — Design System: Reference

What the agent does at Step 20, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-c-design-and-plan/c20-config|Step 20 Configuration]]](C:/pdlf/app-factory/phase-c-design-and-plan/c20-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2).

## 1. Start

1. Read the entry record and Step 19's ledger row. Check Step 19 is complete for this run (test PR-01). If not: stop and raise a deviation.
2. Make the `~/.gstack` write check ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8). Carry forward every input notice of Step 19 to this step's receipt. Read every input in the configuration.
3. In a feature run, check whether the feature changes anything `DESIGN.md` records. If it changes nothing: say so on the receipt and go to item 10.

## 2. The design system

4. Start `/design-consultation` from the project library with the inputs and the fixed answers in the configuration. Hold it to the choices in the configuration.
5. Set the tone of text as "Tone of text on shared screens" in the configuration says.
6. Write `docs-local\DESIGN.md` with each choice and the fixed statements in the configuration. For an existing `DESIGN.md`: bring it to these rules and keep every choice David made that still meets them.

## 3. Checks and approval

7. Check the chosen palette against test DC-12 in light and dark mode, and record the result in the checks file. On a failure, choose again with David and check again.
8. Present `DESIGN.md` to David. Where the shared tone section is empty, say that his yes also settles the tone of every product's shared screens, and ask his permission to write it in `project-library-global`. Correct each change he asks for, run item 7 again, and present it until he approves it.
9. Where the shared tone section is empty: write the approved tone in it.
10. Copy `DESIGN.md`, when this run wrote it, into the step folder. Run `gitleaks` on the project library's working tree (test PR-06).

## 4. The end

11. Run the Full BFT. Complete the Step 20 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md).
12. Explain what was done. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
