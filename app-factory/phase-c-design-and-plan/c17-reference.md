---
title: "c17-reference"
doc-id: "mb-0ecf17ed"
updated: "2026-12-28"
type: step
aliases: ["mb-0ecf17ed"]
---
# Step 17 — Create Anvil Data Tables: Reference

What the agent does at Step 17, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-c-design-and-plan/c17-config|Step 17 Configuration]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2). How a schema change reaches the tables: [[[default:anvil-docs/ai-agent/anvil-ai-agent|The Anvil AI Agent]]](C:/dev/project-library-global/anvil-docs/ai-agent/anvil-ai-agent.md).

## 1. Start

1. Read the entry record and Step 16's ledger row. Check Step 16 is complete for this run and the gate `domain-locked` is passed (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice of Step 16 to this step's receipt.
3. Read every input in the configuration, one feature at a time. Read from the ledger's `gates` rows whether `production-released` has passed for any run of the application.
4. Where `schema-migration-log.md` is missing, create it.

## 2. The application schema

5. For each feature the application uses whose tables are not yet written: write its `{folder}-schema.md` in its feature folder from the data design, the feature's `scope.md`, `specification.md` and `tests.md`, with `data-models`, applying the schema rules.
6. Check every table against the data design, table by table. On any disagreement: stop and raise a deviation.
7. Write `docs-local\application-schema.md` as the configuration sets out, its columns copied from the sources by script.
8. Check the Data Inventory: every kind of data has its table, and each retention period can be carried out from a date the table holds. Correct each failure in the `{folder}-schema.md` that holds the table, and write `application-schema.md` again.
9. Run `secure-software-engineering` on the schema against Step 15's threat model and trust boundaries. Correct each finding in the `{folder}-schema.md` that holds the table, and write `application-schema.md` again.

## 3. The difference list

10. Compare `application-schema.md` with `db_schema` in the app's `anvil.yaml`. Write every difference to the schema difference list, sorted by kind.
11. Take each rename from `schema-migration-log.md`. Where a column disappears and another appears in the same table with no log row, ask David whether it is a rename.
12. Apply the configuration's rules for before and after go-live. After go-live, anything but an addition stops the step.

## 4. Review and approval

13. Run `mb-sentinel-review` for Step 17 at High scrutiny on `application-schema.md` and the difference list. On Flag or Escalate: stop and present it to David. Check the review's `triage_findings` row exists (test PR-04).
14. Where the difference list is not empty or a `{folder}-schema.md` was written: present both to David and wait for his approval. Never continue without it.

## 5. Renames, by hand

15. If the list has renames: write David's numbered rename instructions with `wizard`, one rename per instruction, each naming the table, the old name and the new name, in the Data Tables view. Wait until David confirms every rename is done.
16. Pull the app with the command in the configuration. Check that `anvil.yaml` now shows every rename. If not: stop and raise a deviation.

## 6. The app

17. Make the app's `tests\component-inventory.yaml` equal to the theme inventory, and the keys `component_inventory`, `theme_app_id`, `theme_package` and `approved_components` of `tests\ts-config.yaml` equal to the template's. Set `application_schema` and `core_tables` as the configuration sets out. List every change for the receipt.
18. Write the whole of `application-schema.md` into `db_schema` in `anvil.yaml`, only through the `anvil-yaml` skill. Never change `dependencies`.
19. Run `anvil --json validate anvil.yaml` (test ST-01). On an error: correct it and run again.
20. Compare `db_schema` with `application-schema.md`, table by table and column by column. On any difference: correct `anvil.yaml` and compare again.
21. Run `ts_scan.py` on the app and save its report (tests ST-06, ST-07 and ST-15). On a failure: correct the `{folder}-schema.md` that holds the table with David, repeat from item 7, and run Sentinel and David's approval again.

## 7. Applying the schema

22. Secret scan: run `gitleaks` on everything the step wrote that will be committed, the app's changes included. Remove any secret found and scan again.
23. Where the app changed: save it with the command in the configuration. Where `db_schema` changed, write David's numbered instructions with `wizard`: open the app in the Anvil editor; click Resolve in the Data Tables view; apply each addition; check each removal and type change by name against the difference list before applying it. List every removal and type change by name in the instructions.
24. Where `db_schema` changed: wait until David confirms the Data Tables view no longer reports a schema mismatch. If he reports a difference the list does not hold: stop and raise a deviation.
25. Add one row per change to `schema-migration-log.md`, with its migration plan.
26. Read the app's saved commit (`git rev-parse origin/master`) for the receipt.

## 8. The end

27. Copy `application-schema.md` and the `db_schema` section into `pdlf-outputs\c17\` under the names in the configuration. Record every test result in the checks file, naming its evidence.
28. Run the secret scan again on what was written since item 22.
29. Run the Light BFT. Complete the Step 17 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), recording the app's commit. Where there was no table change, the receipt says so.
30. Explain what was done and why. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
