---
title: "g48-reference"
updated: "2026-12-26"
doc-id: "mb-0542ed70"
type: step
aliases: ["mb-0542ed70"]
---
# Step 48 — Release Image Definition: Reference

What the agent does at Step 48, in order. Agent-facing. Fixed values and every file: [[[pdlf:app-factory/phase-g-platform-and-launch/g48-config|Step 48 Configuration]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g48-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report), resuming a long step, and a failure from Step 41 on are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2). Keys: [[[pdlf:pdlf-library/policy-local/pol-anvil-platform|Policy: Anvil Platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md), Keys, money and periodic checks.

`{deploy}` is `C:\dev\dev-{slug}\{slug}-deploy`; `{out}` is `{slug}-project-library\pdlf-outputs\g48\`; `{work}` is `$TMPDIR/g48`. Commands that use Docker or the network run outside the sandbox, with David's approval of each.

1. Read the entry record and the ledger row of Step 47. Check it is complete (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice to this step's receipt, and read every input in the configuration. Check `{slug}-app1`, `{slug}-app3` and `{deploy}` are committed and level with GitHub, and that `git -C {slug}-app1 diff --stat {tag} -- anvil.yaml client_code server_code theme` prints nothing. If it prints anything: stop and raise a deviation. Open the row.
3. Run `gh repo view sassycomapp/{name} --json visibility` for `{slug}-app2`, `{slug}-app3` and `m3-custom-theme`. If one is private, **David** makes a read-only token, as one numbered list written with `wizard`:
   GitHub → **Settings** → **Developer settings** → **Fine-grained tokens** → **Generate new token** → the private repositories of this item only → permission **Contents: Read-only** → an expiry date. Then `sassycomapp/{slug}-deploy` → **Settings** → **Secrets and variables** → **Actions** → **New repository secret**, name `SOURCE_READ_TOKEN`, paste the token.
   **Check:** `gh secret list --repo sassycomapp/{slug}-deploy` shows the name. Record the expiry date in the results file. The agent never sees the token.
4. Write the files of `{deploy}` from the configuration, with every placeholder filled in, and `requirements.txt`, with David's permission. Check no placeholder is left: `grep -rnE "__[A-Z0-9_]+__|\{slug\}" {deploy}` finds nothing.
5. In `{deploy}`, run `~/mybizz-test-tools/venv/bin/python -m pytest -q -p no:cacheprovider checks/tests --junitxml={out}…-releasechecks.xml`. Every test passes: each release check stops its bad example. A failure here is a fault of the written file: compare it with the configuration.
6. Review both workflows with `secure-software-engineering`: every `uses:` names a commit of 40 characters; each permission is one the workflow uses; no secret is printed. Run `gitleaks detect --source {deploy} --no-git --report-format json --report-path {out}…-gitleaks.json`.
7. Prepare the trial in `{work}`:
   1. `mkdir -p {work}/app1 && git -C {slug}-app1 archive {tag} | tar -x -C {work}/app1`
   2. Clone each dependency of `release-pins.yaml` into `{work}/dep/{name}` and check out its commit.
   3. `python3 checks/release_checks.py --app3 {App 3 folder} --app2 {work}/app1 --dep {work}/dep/{name} … --requirements requirements.txt --tag {tag}`, with one `--dep` for each dependency. It reports `release checks passed`, and `table changes: first release` where App 3 has no earlier release tag.
   4. `~/mybizz-test-tools/venv/bin/python build_context.py --app3 {App 3 folder} --app2 {work}/app1 --dep {name}={work}/dep/{name} … --out {work}/context --as-package {app2_package}`
8. `docker build --provenance=false -t {slug}-trial {work}/context`. The build proves App 1's packages install on the image's Python 3.11 and its code compiles there; a failure is a fault of the release (item 14). Read the ID: `docker image inspect {slug}-trial --format '{{.Id}}'`.
9. Scan the trial image: `~/mybizz-test-tools/bin/trivy image --scanners vuln --ignore-unfixed --format json --output {out}…-trivy.json {ID}`. Read the Python and Java versions of the image as `scan.sh` does, then `~/mybizz-test-tools/venv/bin/python release_tools.py eol --trivy {out}…-trivy.json --python {v} --java {v} --out {out}…-eol.json`. End-of-life software: stop with a flag. List each High or Critical finding in the trial record.
10. `bash /mnt/c/dev/project-library-global/test-suite/tools/ts_local.sh {App 1 folder} image-start {ID}`. Then:
    1. `… run pytest tests --junitxml={out}…-suite.xml`, then `… run pytest tests/browser --browser firefox --browser webkit --base-url http://localhost:3030 --junitxml={out}…-browsers.xml` where the folder holds tests (test PR-08).
    2. List every route of App 1's Routing classes and every `open_form("` string in its code at the tag. With `… run ts_signin.py make` for each role, sign in and open each with `browse`, as a role allowed to see it.
    3. A route or form passes when it shows, `docker logs mybizz-ts-app` holds no traceback and the browser console holds no error. Record each in the trial record. `No module named` means a form is named without the package: a fault of the release (item 14).
11. `… run ts_signin.py remove`, then `… image-stop`, `docker image rm {slug}-trial`, and remove `{work}`. Write the trial record: the tag, the image ID, the scan's findings, the suite's results and the table of routes. The trial image is never published.
12. Run `mb-sentinel-review` for Step 48. A Flag or Escalate waits for David's decision (test PR-04).
13. Save the repository: `bash /mnt/c/mybizz/scripts/pdlf-commit.sh {slug} {slug}-deploy "release image definition"`.
    **Check:** `git -C {deploy} status` is clean and level with GitHub, and `gh workflow list --repo sassycomapp/{slug}-deploy` lists `build` and `scan` (PR-06). Record the commit.
14. A failure of the release found at items 8 to 10 is corrected in App 1, as Spec: Execution Discipline, A Failure at Step 41 or Later, sets out: this row is set `blocked`, naming the run `app1`. When its Step 41 is complete again, set the new `{tag}`, run `app3_sync.py apply` ([[[pdlf:app-factory/phase-g-platform-and-launch/g47-reference|Step 47 Reference]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g47-reference.md), The App 3 script) with David's permission and save App 3 where it changed, then repeat from item 7. A failure of a file of `{deploy}` is put right here.
15. Record every test in the checks file, naming its evidence, and write the results file.
16. Run the Light BFT. Complete the Step 48 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md).
17. Explain what was done: the trial is proved on this computer; signing and the report are proved at the first build, at Step 42. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
