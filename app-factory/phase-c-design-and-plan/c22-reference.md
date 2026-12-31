---
title: "c22-reference"
doc-id: "mb-56ecf085"
updated: "2027-01-01"
type: step
aliases: ["mb-56ecf085"]
---
# Step 22 — Screen Requirements: Reference

What the agent does at Step 22, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-c-design-and-plan/c22-config|Step 22 Configuration]]](C:/pdlf/app-factory/phase-c-design-and-plan/c22-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2).

## 1. Start

1. Read the entry record and Step 21's ledger row. Check Step 21 is complete and `concept-locked` is passed for this run (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice of Steps 19 to 21 to this step's receipt.
3. Read the tickets, the user flows, `DESIGN.md`, the access matrix, the glossary, the screens model, the theme's `usage-guide.md` and the inventory entries of the components in use, and the other rules in the configuration, as the Librarian supplies them. Read the rest of the inputs one feature at a time, at item 5.

## 2. The requirement index

4. List every form the tickets name, by module path, in the tickets' build order, with each form's state by the configuration's table Which forms are written. Look in the shared `screens.md` first. For an existing application, also list every existing form in `client_code` that no ticket names. Write the requirement index. When no ticket names a form, server function or settings tab, there is nothing to do ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Steps With Nothing to Do): go to item 9.

## 3. The screen requirements

Work one feature at a time, marking each finished form `Written` in the index ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Long Steps and Resuming). For each feature, first read its `scope.md`, `specification.md`, `tests.md` and `screens.md`, with its adaptation.

5. For each form with state `new` or `changed`, write its screen requirement from the model `docstd-screens-model`, as the form's section in the `screens.md` that holds it, with the file's `status: draft`:
   1. Section 1: module path, purpose, screen type and width from the UI standards section 7, layout form, route.
   2. Section 2: every element, with the component chosen by the component choice rule, the reason it serves better than the other candidates, its role, its `wrap_on` and its tooltip phrase key. Use only properties, events and values the theme's documentation gives.
   3. Section 3: the table and column each element shows.
   4. Section 4: every action, with its event handler, the server function its ticket names and the result.
   5. Section 5: the empty state's four parts.
   6. Section 6: the scope of every role of the access matrix.
   7. Section 7: every phrase key with its English text, in the tone `DESIGN.md` sets.
   8. Section 8: every process on the form and its help video.
   9. Section 9: every user flow the form takes part in.
6. Where the documents do not settle a point, ask David, with your recommended answer. Never guess a component, property, column or function.
7. Add to `access-matrix.yaml`, in the form the matrix already has, every entry it lacks: each form, reused ones included, keyed by module path, with the scopes of its section 6; each server function and each settings tab the tickets and their feature folders name, with the scopes and fields the specification gives.
8. In the index, give each form the names of its help videos.

## 4. Checks

9. Check every `new` and `changed` screen requirement against test DC-16, and every form, server function and settings tab against DC-05. Record the results in the checks file, naming the requirements that show them. On a failure: correct and check again.

## 5. The end

10. Finish in the order of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Execution Sequence, item 6: the step has no Sentinel review and no approval. Copy the requirement index into the step folder.
11. Run the Full BFT. Complete the Step 22 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md). The receipt lists every reused form, every existing form no ticket names, which `mb-form-builder` removes when its feature is built, and for a changed shared screen the applications already built.
12. Explain what was done. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
