---
title: "c19-reference"
doc-id: "mb-72bd1c28"
updated: "2026-12-28"
type: step
aliases: ["mb-72bd1c28"]
---
# Step 19 — Tickets: Reference

What the agent does at Step 19, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-c-design-and-plan/c19-config|Step 19 Configuration]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2).

## 1. Start

1. Read the entry record and Step 18's ledger row. Check Step 18 is complete for this run (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice of Steps 16 to 18 to this step's receipt.
3. Read the inputs in the configuration that serve the whole run: the plan, test plan, glossary, ADRs, access matrix, threat model, application schema and feature register. Feature folders are read one at a time, at item 5.

## 2. The tickets

4. Write `docs-local\user-flows.md` from the application's features, before any flow is drawn. In a feature run, add the feature's flows to it. Then write `ticket-list.md`: every ticket the run needs, in build order, from the feature register and the plan, each marked not finished.
5. Take the features one at a time, in build order. For each: read its `scope.md`, `specification.md` and `tests.md`, with the adaptation. Start `to-tickets` for it with the plan and test plan, the ticket format, the ticket names and size, the ticket contents and the build order in the configuration, telling it that David's approval is asked at item 11. Write its tickets to `pdlf-tickets\{run}\`. In a feature run, write only the feature's tickets and record the release's version on each.
6. On each of these tickets: name every form by module path, with its package from `spec-ui-standards` section 4; name every table as `application-schema.md` names it; name its acceptance tests; fill "From the plan". End each ticket with its Links section, as the configuration sets out.
7. Run `secure-software-engineering` on each of these tickets against Step 15's threat model, and write its security criteria into the ticket. Then add the feature's forms to `ticket-list.md` and mark its tickets finished. A resumed step starts again at the first ticket not finished.
8. When every ticket is finished, write the groups into `ticket-list.md`, as the configuration sets out. Then check: every feature of the plan has a ticket and every ticket a feature; no ticket has more than about eight forms; the order has no cycle; every ticket is in exactly one group, and the groups follow the build order; every shared component comes before the tickets that use it; every row of the plan's Data Inventory, Client Exit and Security Decisions sections has a ticket. Correct each failure. The step does not pass while a row has no ticket.

## 3. The flows

9. Run `mb-archify-scope` for the user flows and for each ticket that spans more than one form. Present the Scope Cards to David in one numbered list; stop on a single card only where it needs his decision. Run `archify` into `pdlf-outputs\c19\`.

## 4. Checks and approval

10. Check the tickets against test DC-10 and record the result in the checks file, naming the tickets that show it. Run `mb-sentinel-review` for Step 19 at Medium scrutiny on the tickets. On Flag or Escalate: stop and present it to David. Check the review's `triage_findings` row exists (test PR-04).
11. Present the ticket list to David, by group, with what he can try at the end of each. Correct each change he asks for in the tickets, run the checks of item 10 again, and present it again until he approves it.

## 5. The end

12. Copy `ticket-list.md` to `pdlf-outputs\c19\` under the name in the configuration.
13. Run `gitleaks` on everything the step wrote that will be committed. Remove any secret found and scan again.
14. Run the Full BFT. Complete the Step 19 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md).
15. Explain what was done. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
