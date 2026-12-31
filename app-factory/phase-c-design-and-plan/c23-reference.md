---
title: "c23-reference"
doc-id: "mb-9de2903a"
updated: "2027-01-01"
type: step
aliases: ["mb-9de2903a"]
---
# Step 23 — Design Review: Reference

What the agent does at Step 23, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-c-design-and-plan/c23-config|Step 23 Configuration]]](C:/pdlf/app-factory/phase-c-design-and-plan/c23-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2).

## 1. Start

1. Read the entry record and Step 22's ledger row. Check Step 22 is complete for this run (test PR-01). If not: stop and raise a deviation.
2. Prove the write to `~/.gstack` ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8). Carry forward every input notice of Step 22 to this step's receipt.
3. Read the requirement index, `DESIGN.md`, the theme's `usage-guide.md`, and the other inputs in the configuration, as the Librarian supplies them. When the index has no `new` or `changed` form, there is nothing to do ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Steps With Nothing to Do): go to item 10.

## 2. The reviews

Review only the `new` and `changed` forms, one feature at a time; the design review shows which features are finished ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Long Steps and Resuming). For each feature, items 4 to 7:

4. Run `/plan-design-review` on the feature's screen requirements and `DESIGN.md`, with the fixed answers in the configuration. Write its ratings and each gap it finds into the design review as findings.
5. Compare every element with every component of the theme, which `usage-guide.md` names in its sections 6 and 7, each with what it is for. Where another component may fit better, compare the two by their entries in `base-inventory.md`, which the Librarian supplies. For each element a better-fitting theme component would serve, write a high finding naming that component and why it fits better.
6. Check every screen requirement against the UI standards sections 12 and 13, and write each gap as a finding.
7. Give every finding its requirement, element, proposed correction and severity, by the severity table in the configuration, and say whether the correction changes what the screen does or who may use it. Ask David to rate any finding the table does not settle.
8. Change no screen requirement.

## 3. Checks

9. Check that every `new` and `changed` screen requirement in the index has its review entry, and record the result in the checks file (test DC-16, theme usage).

## 4. The end

10. Finish in the order of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Execution Sequence, item 6: the step has no Sentinel review and no approval.
11. Run the Full BFT. Complete the Step 23 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), with the number of findings by severity.
12. Explain what was done. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
