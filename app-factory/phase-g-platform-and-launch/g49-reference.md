---
title: "g49-reference"
updated: "2026-12-26"
doc-id: "mb-32289c5c"
---
# Step 49 — Platform of Mybizz: Reference

What the agent does at Step 49, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-g-platform-and-launch/g49-config|Step 49 Configuration]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g49-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report), resuming a long step, and a failure from Step 41 on are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2). Keys and passwords: [[[pdlf:pdlf-library/policy-local/pol-anvil-platform|Policy: Anvil Platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md), Keys, money and periodic checks.

**Every hand action.** Each item marked **David** is given as one numbered list, written with `wizard`, one list at a time. Before giving a list for a supplier's website, read the supplier's current help page and use its button names. Commands run in a terminal window of David's own, outside this app, so that nothing he types or sees there reaches the agent. After the list, do the item's **Check**; the next list is given only when it passes. A value read back by David is a name, a date or a state, never a key.

**Every setting** of the configuration is entered the same way: Mgmt → **Servers** → **Platform settings** → the setting's name → paste the value → **Save** → confirm with the second factor (`set_infrastructure_setting`).

**Every Vault entry** is typed the same way: Mgmt at `https://mb-5-mgmt.mybizz.live`, signed in as Owner → **Vault** → open it with the authenticator code → the entry's name → paste the value → **Save**.

1. Read the entry record and the ledger row of Step 44 for this run, and the gate `production-released`. Check Step 44 is complete and the gate passed (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice to this step's receipt, and read every input in the configuration.
3. If the platform record exists, this is a later run: go to item 18.
4. Read Mgmt's server code for every Vault name, App Secret and `config` setting that Add server, New client, the database stages, the records copy, billing, the gateway and the relay read, and every name of a Hetzner firewall or other supplier object they expect. Each is in the configuration's Vault table, settings table or fixed names, or is one the code writes itself. If one is not: stop with a flag; it is corrected in Mgmt.
5. Tell David the cost, as the configuration's Cost section sets out, with the figure in pounds. **Stop** for his yes.
6. **David** signs in to Mgmt as Owner and, if the Vault is not yet enrolled: **Vault** → **Start enrolment** → scan the code with his authenticator → type the six figures → **Confirm**.
   **Check:** David reports that the Vault opens and lists its entries.
7. **The runner's first version.**
   1. **David**, in his terminal: `cd /mnt/c/dev/dev-mb-5-mgmt/mb-5-mgmt-deploy && git pull && git tag v1.0.0 && git push origin v1.0.0`. Then GitHub → `sassycomapp/mb-5-mgmt-deploy` → **Actions** → the run for `v1.0.0` → wait for the green tick → note the version and digest on its result page.
   2. **David**: GitHub → his profile → **Packages** → `mb-5-mgmt-runner` → **Package settings** → **Change visibility** → **Public**. Tell him first that the signature writes the repository's name into a public log.
   3. **Check:** verify the signature, with `{workflow}` the file name under `.github/workflows/` in the runner repository and `{digest}` from the result page. It must succeed.
      `cosign verify ghcr.io/sassycomapp/mb-5-mgmt-runner@{digest} --certificate-oidc-issuer https://token.actions.githubusercontent.com --certificate-identity https://github.com/sassycomapp/mb-5-mgmt-deploy/.github/workflows/{workflow}@refs/tags/v1.0.0`
   4. **David**: Mgmt → **Servers** → **Name version** → paste the version and the digest → confirm with the second factor (`set_runner_version`).
   5. **Check:** David reads back the version the Servers screen names.
8. **The database service.**
   1. **David**: `https://console.ubicloud.com` → sign up with `admin@mybizz.live` → switch on two-factor sign-in → create the project `mybizz` → add the payment method → **PostgreSQL** → **Create**: name `mybizz-db`, the location in Germany, size `standard-2`, high availability with one standby, the latest PostgreSQL version offered. Then the service's **Maintenance window**: the window that starts Sunday 06:00 UK time.
   2. **David**: the service's **Firewall** → remove every rule. Then add one rule for his own address only, for item 3.
   3. **David**, in his terminal, with the host from the service's page; `psql` asks for each password without showing it: `psql "host={host} port=5432 dbname=postgres user=postgres sslmode=require"`, then `CREATE ROLE mybizz_provisioning LOGIN CREATEDB CREATEROLE;`, then `\password mybizz_provisioning` (a long password, saved in his password manager), then `\du mybizz_provisioning`, then `\q`.
   4. **David**: the **Firewall** → delete the rule of item 2, so that no rule is left.
   5. **Check:** David reads back the size, the standby, the maintenance window, the role's attributes (`Create role, Create DB`) and that the firewall holds no rule. From this computer, `timeout 15 bash -c '</dev/tcp/{host}/5432'` and the same for port 6432 both fail (RL-17).
9. **The key and the password, into the Vault.**
   1. **David**: Ubicloud → the project → **Tokens** → create a token named `mgmt`, allowed only to read and change `mybizz-db` and its firewall → paste it into the Vault entry `ubicloud_api_key`.
   2. **David**: Vault → `database_admin_address` (`{host}:5432`) and `database_provisioning_password`.
   3. **David**: Mgmt → **Keys** → the Ubicloud key → **Replaced** (`confirm_key_replaced`).
   4. **Check:** David reads back the key's due date, set only when Ubicloud answered Mgmt, and the stage on the **Database** screen (`get_database_status`).
10. **Mybizz's R2 bucket and Cloudflare user.**
    1. **David**: `https://dash.cloudflare.com`, Mybizz's account → **R2** → activate it if asked → **Create bucket** `mybizz-mgmt` → **Manage API tokens** → create a token with **Object Read and Write** on that bucket only → Vault: the two `mybizz_r2_…` keys; settings: `mybizz_r2_endpoint` and `mybizz_r2_bucket`.
    2. **David**: **My Profile** → **API Tokens** → **Create Token**, with exactly the permissions Mgmt's server code uses on a client's account and zones (list them for him from the code) → Vault: `cloudflare_api_token`.
    3. **David**, in his terminal, pasting the token at the empty line: `read -s T && curl -s -H "Authorization: Bearer $T" https://api.cloudflare.com/client/v4/user/tokens/verify; unset T`.
    4. **Check:** David reads back `"status":"active"`. The bucket is proved at item 17.
11. **The addresses.**
    1. **David**: Cloudflare → `mybizz.live` → **Rules** → **Redirect Rules** → **Create rule** `mgmt-registration`: when the hostname is `mybizz.live` or `www.mybizz.live` and the URI path starts with `/register/` or `/r/`; **Dynamic** redirect to `concat("https://mb-5-mgmt.mybizz.live", http.request.uri.path)`; status 302; **Preserve query string** on → **Deploy**.
    2. **David**: Anvil editor → `mb-5-mgmt` → **Publish** → add the custom domain `connect.mybizz.live` → in Cloudflare → **DNS**, add the record Anvil shows, **DNS only**.
    3. **David**: `https://console.cloud.google.com` → project `mybizz` → enable the Google Calendar API → the consent screen → **Credentials** → **Create OAuth client**, web application, redirect address `https://connect.mybizz.live/_/api/google/callback` → Vault: `google_client_id`, `google_client_secret`.
    4. **Check:** `curl -sI "https://mybizz.live/register/mb-1-fda?invite=x"` and `curl -sI https://mybizz.live/r/x` answer 302 with the matching `Location`; `curl -s https://connect.mybizz.live/_/api/status` answers `{"ok": true}`.
12. **Paddle's sandbox.** Read the Paddle note and Client Billing ([[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md), section 1.1). Show David the pound prices and ask him for the amounts in US dollars, Canadian dollars and euros. **Stop** for them.
    1. **David**: `https://sandbox-vendors.paddle.com` → create one product for each Mybizz product and its prices, exactly as the note sets them out, and its other settings; the notification address of the configuration; an API key and a client-side token; Mgmt → **Vault** → `paddle_api_key_sandbox` and `paddle_notification_secret_sandbox`.
    2. **David**: Mgmt → **Keys** → the Paddle key → **Replaced**; then **Billing** → **Paddle** → paste the client-side token (`set_paddle_client_token`) and, for `sandbox`, each product's and plan's price id (`set_paddle_prices`).
    3. **Check:** David reads back the Paddle key's due date and the sandbox price ids Mgmt shows.
13. **Amazon SES.** Carry out the Mgmt account set-up of [[[default:shared-features/shared-f-018/specification]]](C:/dev/project-library-global/shared-features/shared-f-018/specification.md), section 1.1.
    1. **David**: AWS console, Mybizz's account (opened with `admin@mybizz.live`, with a hardware or app second factor) → region `eu-west-1` → **SES** → request production access; verify the domain `mybizz.live` with the DNS records shown; create the receipt rule set; create the S3 bucket for received email with a rule that deletes objects after 7 days.
    2. **David**: **IAM** → a user for Mgmt with a policy that lists exactly the actions Mgmt's server code calls (write the policy for him from the code) → its access key → Vault: `aws_ses_access_key_id`, `aws_ses_secret_access_key`; **SES** → **SMTP settings** → create credentials → Vault: `ses_smtp_password`.
    3. **David**: **CloudWatch** → **Alarms** → two alarms on the SES reputation figures, bounce rate 0.04 and complaint rate 0.0008, each emailing `admin@mybizz.live` → confirm the subscription email.
    4. **Check:** David reads back that production access is granted and both alarms exist. While Amazon has not answered, record the waiting point in the row's `notes_for_next_session`, carry on with items 14 to 16, and finish this item when it answers.
14. **Groq and Amazon Polly.**
    1. **David**: set the Groq account exactly as the gateway note sets out → Vault: `groq_api_key`.
    2. **David**: AWS → **IAM** → a second user with only `polly:SynthesizeSpeech` → Vault: `aws_polly_access_key_id`, `aws_polly_secret_access_key`; in AWS Organizations, the AI services opt-out policy for all services.
    3. **David**: Mgmt → **Keys** → **Replaced** for the Groq key and the Polly keys.
    4. **Check:** David reads back both due dates, the spend limit and its three alerts.
15. **UptimeRobot.**
    1. **David**: `https://uptimerobot.com` → sign up with `admin@mybizz.live` → **New monitor**: HTTP(s), the address and interval of the configuration, alert to `admin@mybizz.live` → **My settings** → create a read-only API key → Vault: `uptimerobot_api_key`.
    2. **Check:** `curl -s https://mb-5-mgmt.mybizz.live/_/api/status` answers `{"ok": true}`, and David reads back that the monitor shows **Up**.
16. **The backup key pair and the server access.**
    1. **David**, in his terminal: `age-keygen` (where it is missing, first `sudo apt-get install age`). He saves the whole output in his password manager, copies only the public key (`age1…`) into the setting `backup_public_key`, and runs `clear`. The private key goes nowhere else.
    2. **David**: settings → `developer_ssh_public_key` (the output of `cat ~/.ssh/id_ed25519.pub`) and `developer_ip_addresses` (his current public addresses, separated by commas).
    3. **Check:** David reads back the settings the Servers screen shows (`get_infrastructure_settings`), all five filled, and that the private key is in his password manager.
17. **What shows the next day.** **Stop**; on resuming:
    1. **David**: Cloudflare → bucket `mybizz-mgmt` → the folder `records/`. **Check:** it holds a file dated today or yesterday.
    2. **David**: Mgmt → **Messages to me**. **Check:** the daily summary shows as sent (`list_developer_messages`), and David confirms the email arrived.
    Then go to item 19.
18. **A later run.** Compare the runner repository with the version in the platform record: `git -C /mnt/c/dev/dev-mb-5-mgmt/mb-5-mgmt-deploy fetch --tags origin`, then `git -C /mnt/c/dev/dev-mb-5-mgmt/mb-5-mgmt-deploy diff --quiet {version} origin/main -- . ':!*.md'`.
    - No difference: the step has nothing to do. Record that on the receipt and go to item 21.
    - A difference: publish the next version number as in item 7 (items 7.1, 7.3, 7.4 and 7.5). Then **David**: Mgmt → **Servers** → **Update runner** (`update_runners`). **Check:** David reads back every server's runner version from the **Servers** screen (`list_servers`); each is the new one. A server that fails: stop, as Spec: Execution Discipline, A Failure at Step 41 or Later, sets out.
19. Write or bring up to date the platform record, as the configuration sets out, and copy it to the step folder.
20. With `security-audit-methodology`, review what the platform record and David's read-backs show against the security documents of the canonical folders, and save the findings. A High or Critical finding about a setting is put right with David and checked again; one about Mgmt's or the runner's code is a correction of Mgmt.
21. Record every test in the checks file, naming its evidence, and write the results file.
22. Run `mb-sentinel-review` for Step 49.
23. Run the Full BFT. Complete the Step 49 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md). Never commit.
24. Explain what was done. Close the step, then end the planned stop, as Closing a Step and At a Planned Stop of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) set out.
