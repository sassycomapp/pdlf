---
title: "g50-reference"
updated: "2026-12-26"
doc-id: "mb-7193302e"
type: step
aliases: ["mb-7193302e"]
---
# Step 50 — Platform of the Product: Reference

What the agent does at Step 50, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-g-platform-and-launch/g50-config|Step 50 Configuration]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g50-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report), resuming a long step, and a failure from Step 41 on are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2). Keys and passwords: [[[pdlf:pdlf-library/policy-local/pol-anvil-platform|Policy: Anvil Platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md), Keys, money and periodic checks.

**Every hand action** is one numbered list, written with `wizard`, one list at a time. Before giving a list for a supplier's website, read the supplier's current help page and use its button names. Commands run in a terminal window of David's own, outside this app. After the list, do the item's **Check**; the next list is given only when it passes. A value read back by David is a name, a date or a state, never a key.

1. Read the entry record, the ledger rows of Step 41 of this run, of Mgmt's Step 49 and of the product's Step 48. Check each is complete (test PR-01). If not: stop and report which the run waits for.
2. Carry forward every input notice to this step's receipt, and read every input in the configuration.
3. If the product platform record exists, this is a later run: go to item 8.
4. Tell David the cost, as the configuration's Cost section sets out, with the figure in pounds. **Stop** for his yes. Read Mgmt's server code for the firewall name Add server expects, and the build workflow of `{slug}-deploy` for the name of the report token's secret.
5. **The Hetzner project.**
   1. **David**: `https://console.hetzner.cloud` → sign in (first time: sign up with `admin@mybizz.live`, two-factor sign-in, payment method) → **New project** `{slug}` → **Firewalls** → **Create firewall**, with the name and the three rules of the configuration and nothing else (port 22 from the addresses Mgmt → **Servers** → **Platform settings** shows) → **Security** → **API tokens** → **Generate API token**, **Read & Write**.
   2. **David**: Mgmt → **Vault** → open it → `hetzner_api_key_{slug}` → paste the token → **Save**. Then **Keys** → that key → **Replaced** (`confirm_key_replaced`).
   3. **Check:** David reads back the key's due date, set only when Hetzner answered Mgmt, and the firewall's rules.
6. **The report token.**
   1. **David**: Mgmt → **Releases** → `{slug}` → **New report token** (`new_build_token`), which shows the token once. Then GitHub → `sassycomapp/{slug}-deploy` → **Settings** → **Secrets and variables** → **Actions** → **New repository secret**, with the name of item 4, and paste the token.
   2. **Check:** `gh secret list --repo sassycomapp/{slug}-deploy` shows the name, dated today.
7. **The first server.**
   1. **David**: Mgmt → **Servers** → **Add server** → `{slug}` → confirm with the second factor (`add_server`). Mgmt orders the server, installs it, joins it and adds its address to the database firewall.
   2. **Check:** once the **Servers** screen shows the server `ready` (`list_servers`), David reads back its name, address, places used, runner version and last call. A refusal (`settings_missing`, `firewall_mismatch`, `no_runner_version`): put right what it names, then press **Add server** again. A server shown `failed`: stop with a flag.
   3. **David**: Hetzner → the server: backups on and the firewall applied. Ubicloud → `mybizz-db` → **Firewall**: the server's address and no other added by hand.
   4. **David**, in his terminal, with the server's address and the database host from Mgmt's platform record: `ssh root@{server} "timeout 15 bash -c '</dev/tcp/{host}/5432' && echo open"`. It prints `open`.
   5. **Check:** David reads back items 3 and 4; from this computer, `timeout 15 bash -c '</dev/tcp/{host}/5432'` fails (RL-17).
   6. Go to item 9.
8. **A later run.** **David**: Mgmt → **Servers**, and reads back for each server of `{slug}` its state, last call, places used and runner version (`list_servers`).
   - Every server answered within the last 2 minutes and the project has at least 2 free places: the step has nothing to do.
   - Fewer than 2 free places: **David** presses **Add server**, checked as in item 7.
   - A server does not answer: it is a fault of the platform; stop, as Spec: Execution Discipline, A Failure at Step 41 or Later, sets out.
9. Write or bring up to date the product platform record, and copy it to the step folder.
10. Record every test in the checks file, naming its evidence, and write the results file.
11. Run the Light BFT. Complete the Step 50 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md). Never commit.
12. Explain what was done. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
