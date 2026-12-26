---
title: "g47-reference"
updated: "2026-12-26"
doc-id: "mb-42ebc7d8"
---
# Step 47 — Client App (App 3): Reference

What the agent does at Step 47, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-g-platform-and-launch/g47-config|Step 47 Configuration]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g47-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, explain, stop, close-out), resuming a long step, and a failure from Step 41 on are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2).

1. Read the entry record and the ledger rows of Step 11 of this run and of Step 41 of the run `app1`. Check both are complete (test PR-01). If Step 41 is not: stop and report that the run waits for it.
2. Carry forward every input notice to this step's receipt, and read every input in the configuration. Check `{slug}-app1`, `{slug}-app2` and `{slug}-app3` are committed and level with GitHub, and that `git -C {slug}-app1 rev-parse {tag}` gives the commit on the `Release commit:` line of Step 41's receipt. Open the row.
3. Check App 3 as Step 11 left it: its only direct dependency is App 2, and App 2's `package_name` is `{app2_package}`. If `{slug}-app1\tests\ts-config.yaml` has no `app2_app_id`, write the `app_id` of that dependency there, with David's permission.
4. Bring App 3 level with App 1. Write the script of **The App 3 script** below to `$TMPDIR/app3_sync.py`. With David's permission, run `~/mybizz-test-tools/venv/bin/python $TMPDIR/app3_sync.py apply {App 1 folder} {App 3 folder} --tag {tag}`. It ends with `App 3 equals App 1 at {tag}` and exit code 0; anything else is a deviation. Record the output for test RL-03.
5. Compare the startup form the architecture reference names with App 1's `startup` at the tag. If they differ: stop and raise a deviation. Write `client_code\Startup.py` with `client-modules`, and set `startup` and `startup_form` with `anvil-yaml`, as the configuration sets out.
6. List every scheduled task of the method's section 6 and of the architecture reference. For each, find its background task in App 1: `git -C {slug}-app1 grep -n -A2 "anvil.server.background_task" {tag} -- server_code`. A task in either table with no background task of its own is a deviation: the release lacks it. With `anvil-yaml`, write `scheduled_tasks` with one entry each.
7. Write `README.md` from the configuration.
8. Check:
   1. `anvil --json validate .` in App 3; save the output (ST-01).
   2. `python3 /mnt/c/dev/project-library-global/test-suite/tools/ts_scan.py {App 3 folder} --role app3 --config {App 1 folder}/tests/ts-config.yaml --junit …-scan.xml` (ST-10, ST-12). Every finding about code held, dependencies, packages, `.gitignore`, the README and sign-in settings is put right here.
   3. `gitleaks detect --source {App 3 folder} --no-git --report-format json --report-path …-gitleaks.json`.
   4. Run `app3_sync.py check` again. Run `git -C {App 3 folder} status` and check no file is changed outside `anvil.yaml`, `client_code\Startup.py` and `README.md`.
9. **David**: the commit, as a numbered list written with `wizard`:
   `cd /mnt/c/dev/dev-{slug}/{slug}-app3 && git add anvil.yaml client_code/Startup.py README.md && git commit -m "app3: {tag} tables, startup, schedules" && git push`
   Where item 3 wrote `app2_app_id`, the list has App 1's commit too:
   `cd /mnt/c/dev/dev-{slug}/{slug}-app1 && git add tests/ts-config.yaml && git commit -m "tests: App 2 address" && git push`
   **Check:** `git status` of App 3, and of App 1, is clean and level with GitHub. Record the commits in the results file (PR-06).
10. **David**, in the Anvil editor of App 3 (read Anvil's current help page for the button names): pull the changes from GitHub → **Data Tables** → **Resolve** (apply the schema) → wait for it to finish → look at the app's error panel.
    **Check:** David reports that the tables match and the only warning is the missing startup form of `{app2_package}`. Any other fault: fix it from item 4 and repeat items 8 to 10.
11. Record every test in the checks file, naming its evidence, and write the results file: the tag, the startup form, the table of scheduled tasks and the commit.
12. Run the Light BFT. Complete the Step 47 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md). Never commit.
13. Explain what was done. Present the Step Receipt, stop, and ask David to run `/mb-close-out`.

## The App 3 script

`check` compares App 3's `anvil.yaml` with App 1's at a tag; `apply` first brings it level. It keeps the text of each block as Anvil wrote it. Step 42 uses it at every release.

```python
"""Bring App 3's anvil.yaml level with App 1's at a release tag, or check that it is.

Usage: python app3_sync.py check|apply APP1_FOLDER APP3_FOLDER --tag TAG
App 3 keeps its own keys (OWN); every other top-level key is App 1's at the tag.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

import yaml

OWN = ("name", "package_name", "dependencies", "renamed", "startup", "startup_form", "scheduled_tasks")
KEY = re.compile(r"^([A-Za-z_]\w*):")


def blocks(text):
    """The file cut into its top-level blocks, as written."""
    found, key = {}, None
    for line in text.splitlines(keepends=True):
        match = KEY.match(line)
        if match:
            key = match.group(1)
            found[key] = ""
        if key:
            found[key] += line if line.endswith("\n") else line + "\n"
    return found


def merged(app1_text, app3_text):
    app1, app3 = blocks(app1_text), blocks(app3_text)
    out = [app3[k] if k in OWN else app1[k] for k in app1 if k not in OWN or k in app3]
    out += [app3[k] for k in app3 if k in OWN and k not in app1]
    return "".join(out)


def differences(app1_text, app3_text):
    app1, app3 = yaml.safe_load(app1_text), yaml.safe_load(app3_text)
    return sorted(k for k in set(app1) | set(app3)
                  if k not in OWN and (k not in app1 or k not in app3 or app1[k] != app3[k]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["check", "apply"])
    ap.add_argument("app1")
    ap.add_argument("app3")
    ap.add_argument("--tag", required=True)
    args = ap.parse_args()
    app1_text = subprocess.run(["git", "-C", args.app1, "show", f"{args.tag}:anvil.yaml"],
                               check=True, capture_output=True).stdout.decode("utf-8")
    target = Path(args.app3) / "anvil.yaml"
    app3_text = target.read_bytes().decode("utf-8")
    if args.action == "apply":
        app3_text = merged(app1_text, app3_text)
        target.write_bytes(app3_text.encode("utf-8"))
    wrong = differences(app1_text, app3_text)
    for key in wrong:
        print(f"differs from App 1 at {args.tag}: {key}")
    if not wrong:
        print(f"App 3 equals App 1 at {args.tag}")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
```
