---
title: "g51-reference"
updated: "2026-12-26"
doc-id: "mb-7a6df917"
type: step
aliases: ["mb-7a6df917"]
---
# Step 51 — Test Client Instance: Reference

What the agent does at Step 51, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-g-platform-and-launch/g51-config|Step 51 Configuration]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g51-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report), resuming a long step, and a failure from Step 41 on are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2). Keys and passwords: [[[pdlf:pdlf-library/policy-local/pol-anvil-platform|Policy: Anvil Platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md), Keys, money and periodic checks.

**Every hand action.** Each item marked **David** is given as one numbered list, written with `wizard`, one list at a time, with the button names of the screen as the supplier's current help page or Mgmt's own screen shows them. Commands run in a terminal window of David's own, outside this app. After the list, do the item's **Check**; the next list is given only when it passes. **Only Mgmt creates, moves, rolls back or removes a client instance**; nothing on a server is touched by hand.

**Mgmt** is `https://mgmt.mybizz.live`, signed in as Owner. An action marked "second factor" asks David to confirm with it.

**A smoke test** is the one of the [[[pdlf:app-factory/phase-f-ship-and-monitor/f43-config|Step 43 Configuration]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f43-config.md), "What to test", run with `browse` on the session of `ts_signin.py login`.

**Releasing a version** to the test client is always: **David** → Mgmt → **Releases** → the product's release of that tag → **Release notes**: paste each language's notes and its `Action required` line from the release notes file (a rehearsal version takes its one line) → **Save** (`set_release_notes`) → **Start test release**, confirming that the whole suite passed (`start_test_release`, second factor). **Check:** David reads back the state `tested` and the digest the test client now runs; the digest equals the image record's for that tag (RL-04, RL-19).

1. Read the entry record and the ledger row of Step 42 for this run. Check Step 42 is complete and its image record names `{tag}` as reported to Mgmt (test PR-01). If not: stop and raise a deviation. Carry forward every input notice to this step's receipt, and read every input in the configuration.
2. **A first release** goes on at item 3. **A first release run again** after a correction starts at the first item not passed, and repeats a passed one only as the configuration, "When the rehearsal is repeated", sets out; item 14 is always done again. **A later release** goes to item 13.
3. Tell David the cost, as the configuration's Cost section sets out. **Stop** for his yes.
4. **The test domain and account.** Only where the client record of an earlier product does not already name them.
   1. **David**: open a free Cloudflare account for test clients with `admin@mybizz.live` and a second factor, add the payment method, switch **R2** on; buy one low-cost domain (Cloudflare → **Domain Registration**) in that account; **Email** → **Email Routing** → enable → add his mailbox as destination → **Catch-all** → send to it.
   2. **David**: in that account, **Members** → invite Mybizz's Cloudflare user with the roles **R2 Admin** and **DNS**; note the account id.
   3. **Check:** an email David sends to `test_check@{test domain}` arrives, and David reads back the invitation in **Members**.
5. **The test client.**
   1. **David**: Mgmt → **Clients** → **New test client** (`create_test_client`, second factor): the values of the configuration's fixed names, the Owner's email `test_owner_{product}@{test domain}`, the domain (not `mb-1-fda`) and the account id. Mgmt's **New client** work makes the database, bucket, keys, address and container from `v0.9.0`.
   2. **Check:** David reads back state `active` and the reference. Where the job stops, he reads back its failed step; a fault in Mgmt or the platform is handled as Spec: Execution Discipline, A Failure at Step 41 or Later, sets out.
   3. **David**: Mgmt → **Releases** → the product → **Test client** → the reference (`set_test_client`). **Check:** David reads back the name shown.
6. **Sign-ins.** Write the client's address into `signin_addresses.test_client` in `tests\ts-config.yaml` of `{app}`.
   1. **David**, in his terminal, pasting the set-password link from the welcome email when asked; it is not shown: `cd /mnt/c/dev/project-library-global/test-suite/tools && bash ts_local.sh /mnt/c/dev/dev-{slug}/{app} run ts_signin.py invite owner --url {address} --email test_owner_{product}@{test domain}`. The tool enrols the test Owner's second factor, so David registers no key of his own.
   2. Sign in as the Owner (`ts_signin.py login owner`) and, with `browse`, complete the onboarding wizard with `TEST_` values and the Owner's legal acknowledgement.
   3. For every other role of `access-matrix.yaml` that signs in: with `browse`, as the Owner, invite `test_{role}_{product}@{test domain}` through the app's own invitation. Then **David** runs the command of item 1 with that role and address, pasting that invitation's link.
   4. **Check:** `ts_signin.py login` succeeds for every role.
7. **The activation runbook.** Go through every line of it, in order, against the test client, and record each in the client record as pass or not applicable, with its evidence.
   - Not applicable to a test client: registration and payment, the Paddle ids, and live payment keys.
   - Proved at Step 52: the line "The six conditions of section 10 of Client Instance Hosting are met".
   - **David** does each line that needs Mgmt, Cloudflare, a supplier or a key, the Stripe test key (not `mb-1-fda`) included, which he types into the client's Vault himself.
   - The database lines (the three limits, RL-16): **David** → Ubicloud → `mybizz-db` → **Firewall** → add a rule for his own address; in his terminal `psql "host={host} port=5432 dbname=postgres user=postgres sslmode=require" -c "select rolname, rolconnlimit, rolconfig from pg_roles where rolcanlogin"` (the password is asked and not shown); then delete the rule. **Check:** the test client's user has connection limit 3, `statement_timeout` 60s and `idle_in_transaction_session_timeout` 120s, and `timeout 15 bash -c '</dev/tcp/{host}/5432'` from this computer fails (RL-17).
   - Locked backups (RL-18), after the first release of item 8 has written a pre-release copy: **David** → the test Cloudflare account → the client's bucket → **Settings**: read the lock rules; then try to delete one object under `backups/`. **Check:** the deletion is refused.
   - Behind Cloudflare: `curl -sI {address}` shows a `cf-ray` header.
   - A request with no token: `curl -s -o /dev/null -w "%{http_code}" -X POST {address}/_/api/management/health` answers 401.
8. **The release `v0.9.0`.** Release it to the test client; run the smoke test. **David**: Mgmt → the release → **Start rollout**, confirming the smoke test (`start_rollout`, second factor). **Check:** David reads back state `completed`. Then do the backup line of item 7.
9. **The rehearsal client** (`mb-1-fda` only; another product goes to item 10).
   1. **David** reads back that Mgmt → **Billing** → **Paddle** shows `sandbox`; if it shows `live`, stop with a flag. Then **David**: Mgmt → **Registration** → `mb-1-fda` → **rehearsal** (`set_registration_state`, second factor) → **New link** (`new_rehearsal_link`). The link works once and ends after 24 hours.
   2. **David**: open a second free Cloudflare account as the page asks, then register through the link with an address that reaches his mailbox, and pay in Paddle's sandbox checkout with Paddle's test card. Mgmt creates the instance by itself.
   3. **David**: set the password from the welcome email, sign in with his own passkey, and add one record named `TEST_ rehearsal`.
   4. **David**: Mgmt → **Registration** → `mb-1-fda` → **closed**.
   5. **Check:** David reads back the client's state `active`, its reference and that registration is `closed`.
10. Add one record named `TEST_ before rollback` on the test client with `browse`.
11. **Release `v0.9.1` and roll it back** (RL-07).
    1. Release `v0.9.1` to the test client; run the smoke test.
    2. **David**: **Start rollout**. **Check:** after the health check, 30 minutes after the last move, the state is `completed` and every instance of the product runs its digest.
    3. **David**: the release → **Roll back** (`roll_back`, second factor).
    4. **Check:** David reads back state `rolled_back` and that the test client and the rehearsal client run `v0.9.0`'s digest. The smoke test passes; the record of item 10 still reads, and **David** reads the record of item 9 in the rehearsal client.
12. **The front desk** (`mb-1-fda` only, first release; another product goes to item 14). **David** → Mgmt → **Clients** → **New test client** with kind `own` and the front desk's values of the configuration, then completes its wizard as its Owner and writes its replies. **Check:** David reads back state `active`, and `curl -sI https://mybizz.fda.mybizz.live` answers. Write `planned-work\front-desk-code-lines.md`: the web form and webchat code lines go onto `mybizz.live`; it waits for the product's release and is done before David opens registration. Then item 14.
13. **A later release.** Take the test client's reference and address from the earlier client record, and check `signin_addresses.test_client`. Every role's `ts_signin.py login` succeeds; for one that fails, make that user again as in item 6.
14. Release `{tag}` to the test client. Run the smoke test, and **David** reads back the test client's heartbeat: the release `{tag}` (RL-05). The release stays `tested`; Step 44 rolls it out.
15. **The demo app** (not `mb-1-fda`).
    - **A first release:** David's hand actions, in this order. What each resource may do and what the demo app is given are f-014 specification 1.5. David types every key; the agent sees none.
      1. **David**, only where SES does not yet show `demo.mybizz.live` as verified: AWS → **Amazon SES**, region `eu-west-1` → **Identities** → **Create identity** → that domain → add in Mybizz's Cloudflare every record SES shows, **DNS only** → **Configuration sets** → create `demo` → **Tenants** → create `demo` and add the identity and the configuration set.
      2. **David**: AWS → **IAM** → **Users** → create `mybizz-demo-{product}` with the one permission of 1.5 → **Security credentials** → **Create access key**.
      3. **David**: Cloudflare, Mybizz's account → **R2** → **Create bucket** `mybizz-demo-{product}` → its **Settings** → **CORS policy** → the rule of 1.5 → **Manage API tokens** → a token with **Object Read & Write** for that bucket only.
      4. **David**: Anvil editor → App 3 of the product → clone it as `{slug}-demo` → its dependency on App 2 → the version of tag `{tag}` → **Publish** at `demo-{product}.mybizz.live`, adding in Mybizz's Cloudflare the record Anvil shows, **DNS only**.
      5. **David**: in the demo app, give every value of 1.5 in its table's order, `demo_mode` last. The value of `encryption_key_value` comes from this command in a terminal; the demo token comes from Mgmt → **Health** → **Demo tokens** → the app (`set_demo_token`, second factor).

         ```bash
         openssl rand -base64 16
         ```
    - Before `demo_mode`, read the app's server code for every secret and `config` value it reads; one that is in neither f-014 specification 1.5 nor App 3 is a flag. The nightly reset loads the sample business. The client record names the demo's IAM user, bucket and address.
    - **A later release:** **David** → Anvil editor → the demo app → dependency on App 2 → the version of tag `{tag}` → **Publish**.
    - **Check:** `curl -sI https://demo-{product}.mybizz.live` answers, and David reads back the dependency's version. At a first release, on resuming after 00:30 UTC, David reads back that the sign-in page shows, signs in with the code sent to his own address and sees the sample business.
16. Record every test in the checks file, naming its evidence, and write the client record and the results file.
17. Run the Light BFT. Complete the Step 51 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md). Never commit.
18. Where `tests\ts-config.yaml` of `{app}` was changed, save it: `bash /mnt/c/mybizz/scripts/pdlf-commit.sh {slug} {app} "tests: test client address"`. **Check:** `{app}` is clean and level with GitHub.
19. Explain what was done. Close the step, then end the planned stop, as Closing a Step and At a Planned Stop of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) set out.

**Waiting points.** A supplier's approval, a rollout's health check, the nightly reset and the nightly copy are waits: record the last finished item in the row's `notes_for_next_session` and resume after it.
