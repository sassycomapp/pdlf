---
title: "f42-reference"
doc-id: "mb-8ad89930"
updated: "2026-12-26"
type: step
aliases: ["mb-8ad89930"]
---
# Step 42 — Release to App 2: Reference

What the agent does at Step 42, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-f-ship-and-monitor/f42-config|Step 42 Configuration]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2).

On a second pass, the earlier pass's evidence first moves to `round-{n}\` (A Second Pass). The step resumes at the first unfinished item.

## 1. Start

1. Check the Step 50 row of the run is `complete` (PR-01). If not: stop and raise a deviation.
2. Read every input in the configuration. Check App 1, App 2, App 3 and `{slug}-deploy` are committed and level with GitHub, and the tag points at the release commit. Open the row.
3. Search every Python file of the tag for App 1's own package name: `git -C {app1 folder} grep -nw '{app1_package}' {tag} -- '*.py'`. A hit is a fault of App 1's code (A failure, in the configuration). Stop.

## 2. Prepare the three repositories

4. In App 2, note its `name` and `package_name` lines, then copy the tag over it as the configuration sets out.
5. Compare: `python3 ts_scan.py APP1_FOLDER --compare APP2_FOLDER --tag {tag} --junit …-compare.xml`. Any finding is corrected before going on (RL-04, ST-10).
6. In App 3, run the App 3 script with `apply`, then add any new scheduled task with `anvil-yaml`. Run the script with `check` (RL-03). Check the tables only add tables and nullable columns over the previous release, as the migration log records. Run `python3 ts_scan.py APP3_FOLDER --role app3 --config APP1_FOLDER/tests/ts-config.yaml --junit …-app3.xml` (ST-10, ST-12).
7. In `{slug}-deploy`, bring `requirements.txt` and the pins level.
8. Scan everything written for secrets, then save App 3 and `{slug}-deploy` where they changed.

## 3. Tag

9. With `wizard`, give David App 2's command and wait; then App 3's and wait.
10. Give David the steps in the Anvil editor of App 3: pull from GitHub, then **Resolve** the Data Tables, and wait.
11. Give David the `{slug}-deploy` command and wait. Check the three tags are on GitHub (`git ls-remote --tags origin {tag}` in each) (PR-06).

## 4. Prove the image

12. Wait for David to say the workflow has finished. Where the image package is still private, give David the steps of the configuration that make it public, and wait. Read the digest, verify the signature, run the scan and save its report (RL-19, RL-01).
13. Start the image by digest, run the whole suite, stop it (PR-08).
14. Ask David to confirm Mgmt's release screen shows the tag and digest, with no finding past its date.
15. At a first release, build `v0.9.1` and then `v0.9.0`, as the configuration sets out, with David's commands for each repository.

## 5. The end

16. Write the image record. Record every test in the checks file, naming its evidence. Run the Light BFT. Complete the Step 42 `steps` row, write the BFT record and the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md).
17. Explain what was done, name Step 51 as next. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
