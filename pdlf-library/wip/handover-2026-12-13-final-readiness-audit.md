---
title: "handover-2026-12-13-final-readiness-audit"
updated: "2026-12-13"
doc-id: "mb-0043870b"
---
# Handover — Final Readiness Audit Before the PDLF Build

Read this whole document before replying to David. It is the only briefing the next session gets. Then read the files of section 10, in the order given, before doing anything else.

---

## 1. Your task in one paragraph

Two sessions have redesigned and then audited the Mybizz suite of four projects. Your task is the **final, independent readiness audit** before development starts. Establish from the real files and systems, not from this handover, whether the four projects, `project-library-global`, the `project-template` repository, the project-context concept and the PDLF set-up are complete, consistent and sound enough to start building through PDLF. Treat everything in this document as a claim to verify, not a fact. You produce a findings list and a **remedial task list**, and after David approves the exact changes you **repair every issue**, so the system is sane and robust. You end with a clear **GO or NO-GO** for starting development. A finding not repaired counts against GO unless David accepts it in writing. You do **not** start the PDLF build and you do **not** design App 5 (`mb-5-mgmt`).

---

## 2. Who David is and how he works

1. David is the project manager of Mybizz (Mybizz-Live Ltd). He is not a programmer. Claude is the engineer, designer and architect, and decides technical questions itself; David decides intent.
2. His rules are in `/home/dev-p/.claude/CLAUDE.md` and they are absolute. The ones that matter most here:
   - **First reply:** restate the task in your own words and ask only the scope questions needed. Do not research, read deeply or write anything in that first reply.
   - **No writes without express permission.** List every file and the exact change in each; broad statements cannot be approved. One approval covers only the list approved.
   - **Reply style:** short numbered bullets under labelled headings, at most 5 bullets per section, plain words, no jargon, questions numbered with a recommended answer and its reason. Next action first. Never "it" or "they" without naming the thing.
   - **Commands:** one full command per `bash` block, starting with `cd`, each with a success test. WSL work goes to David. Claude never commits or pushes; David runs `commit-all.sh`. Keep a command tracker table (done / not run) in every reply while commands are outstanding: David asked for it.
   - **Money:** David has no budget. State plainly, before any step, if it could cost money or need a card. Money in GBP only.
   - "Project" (not "product" or "business") for the four. Never "we/us/our" in documents.
3. David dictates by speech-to-text; names may be garbled.
4. **Lessons from the last session:** check a tool's standing rules before giving David a command (a `gbrain delete` command was given that GBrain refuses by design); check the live state immediately before giving a git command (Anvil edits reached GitHub between checks); never claim a method works until tested (learning L7 was wrong once).

---

## 3. What Mybizz is building

1. Mybizz sells online business software as a subscription: "One platform. One price. Your customers. Your data." Each client gets its own copy of the application with its own database. Never multi-tenant.
2. **The four projects:**

| Slug        | Application                                    | Kind                 | Price                         |
| ----------- | ---------------------------------------------- | -------------------- | ----------------------------- |
| `mb-1-fda`  | Mybizz-FDA (Mybizz Front Desk Assistant)       | AI solution          | £45 a month, no annual plan   |
| `mb-2-subs` | Mybizz-Subs (subscription businesses)          | Platform application | £119 a month or £1,190 a year |
| `mb-3-cs`   | Mybizz-CS (consultants and service businesses) | Platform application | £119 a month or £1,190 a year |
| `mb-4-ecom` | Mybizz-Ecom (e-commerce)                       | Platform application | £119 a month or £1,190 a year |

   Enterprise (platform applications, for clients needing extra hosting): £299 a month or £2,990 a year. Clients pay through Paddle (merchant of record) at a fixed price in each market's currency; Mybizz's own figures (prices, costs, revenue, books) are stated in £ only.
3. **Why the design must be final now:** all four applications share one authoritative schema of 132 tables. After the first client goes live, the schema may only grow; nothing is removed, renamed or retyped. So every project is fully scoped before any build continues.
4. **David's intent:** "Do it once, do it right." No client is taken on until all four projects and App 5 are built and tested together live. Mybizz-FDA is the first project opened to clients, after all five apps pass live testing.
5. **After your GO:** the PDLF build starts, with Mybizz-CS resuming first (build order in `mybizz-suite-design.md` section 3 and 3.1).

---

## 4. The design as it now stands (claims to verify)

### 4.1 The apps

| App             | What it is                                                                                                                                                                        | Repository                                                                            | Where it runs                                                  |
| --------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| App 1           | Development workspace of a project                                                                                                                                                | `{slug}-app1` (Anvil app)                                                             | Mybizz's Anvil account                                         |
| App 2           | `master_template`: the released code of App 1; every client copy depends on it                                                                                                    | `{slug}-app2` (Anvil app)                                                             | Mybizz's Anvil account                                         |
| App 3           | `blank_client_template`: table definitions, dependency on App 2, a 3-line startup module, scheduled tasks, sign-in settings; no forms, no server modules, no data                  | `{slug}-app3` (Anvil app)                                                             | Built in Anvil; runs only inside the release image             |
| `{slug}-deploy` | Recipe for the project's release image: `Dockerfile`, `requirements.txt`, start script, release checks, build workflow, README. No application code, settings or keys             | `{slug}-deploy` (GitHub only, public)                                                 | —                                                              |
| App 4           | One running client copy: a container on a Mybizz Hetzner server, from the release image, with the client's own Ubicloud database and R2 storage                                  | **None.** Created by App 5 at sign-up                                                 | Hetzner + Ubicloud                                             |
| App 5           | `mb-5-mgmt`: one management app for every client of every project (registration, Paddle billing, provisioning, releases, health, AI gateway, support). Built after the four     | `mb-5-mgmt`, its own project `C:\dev\dev-mb-5-mgmt\`                                  | Mybizz's Anvil account                                         |

"App 5" is only the role name in the five-app model. There is no `app5` anywhere else: identifiers use `mgmt` (`mgmt_endpoint`, `mgmt_bearer_token`, ledger columns `mgmt_path` and `mgmt_address`, run name `mgmt`).

### 4.2 Folders and repositories

1. `C:\dev\dev-{slug}\` holds exactly five repositories: `{slug}-project-library`, `{slug}-app1`, `{slug}-app2`, `{slug}-app3`, `{slug}-deploy`. Anvil app repositories: branch `master`, created in Anvil, synced through GitHub. Others: branch `main`, GitHub only.
2. App 2 and App 3 hold **no forms**: David removed Anvil's starter forms from all eight on 2026-12-13. App 1 keeps its forms.
3. **The project-context concept is dropped** (decision of 2026-12-13): a project's context goes straight into its project library, and a new project starts in a Claude Code session. No `{slug}-project-context` folder exists locally. PDLF Step 11, the template READMEs and other PDLF documents still describe it; that redesign is recorded as task 4 item 5 in `pdlf-claude-code-migration.md` section 6.4.

### 4.3 Fixed facts

1. **Libraries hold build documentation only**; nothing in them is packaged with an application (`pol-documentation-and-decisions.md`).
2. **Master key** (`encryption_key`): created by App 5 at sign-up, held in the client's settings file on the Hetzner server, passed to the App Server as its one App Secret. App 5 also keeps an **age-encrypted copy of each client's whole settings file**, readable only with Mybizz's backup private key, held only in David's password manager; Rebuild server restores from it (`spec-client-instance-hosting.md` sections 3, 8, 9; `sec-master-encryption-key-protection.md`).
3. **Release images are public** at `ghcr.io/sassycomapp/{slug}:vX.Y.Z` (free; no settings, keys or data inside); last three kept (`spec-client-app-and-deploy.md` section 4).
4. **Schema changes:** Claude writes `anvil.yaml` with the `anvil-yaml` skill; David does only the Resolve step in Anvil.
5. **Email** is Amazon SES only; the CRM is built in. No Brevo, no Zoho.
6. **Words:** "provider" means only an outside service a client connects (Stripe, Easyship and the like); the person who delivers a service is a "practitioner" (`practitioner_id`, `is_practitioner`, `practitioner_performance`). One global glossary (`project-library-global/specifications-global/GLOSSARY.md`) holds common terms; each project glossary holds its trade terms only.
7. **Languages:** English, French, German, Spanish, Italian. No others, ever. The AI replies only in these five, and in English to any other language.
8. **Features:** `project-library-global/docs-platform/mybizz-feature-list.md` is the one cross-project feature list (✔ only; a partial feature is split into dotted rows such as G-03.1). Numbers: G-nn, FDA-nn, SUB-nn, CS-nn, ECOM-nn. It replaced the deleted features matrix.
9. **Table counts:** FDA 36 (recurring meetings added), Subs 105, CS 96, Ecom 99; schema total 132.
10. **Research before build:** all research, including Easyship, finishes before any build starts (suite decision 10). Mybizz never signs up to Easyship; clients connect their own accounts, so research uses Easyship's public documentation.
11. **Never upgrade** anything (GBrain included) because a newer version exists; upgrades are David's decision.

### 4.4 The suite decisions

`project-library-global/project-suite-scope/mybizz-suite-decisions.md` holds decisions 1 to 13. Added in the last session: 10 (research before any build, Mybizz-CS included), 11 (Subs concept approved), 12 (practitioner and provider), 13 (recurring meetings in Mybizz-FDA and Mybizz-CS).

---

## 5. What the two sessions did

### 5.1 Session 1 (2026-12-11 and 2026-12-12): the redesign

Scoped all four projects and the 132-table schema; made App 5 the shared project `mb-5-mgmt`; designed App 3 and `{slug}-deploy` (`spec-client-app-and-deploy.md`); corrected about 60 documents to the new structure; removed Brevo; reworked PDLF for the shared App 5 (change lists `change-list-brevo-removal.md`, `change-list-pdlf-shared-app5.md` in this folder). Its handover is `handover-2026-12-12-suite-redesign-audit.md` (historical now; its section 7 item 3 and 4 and section 8 are superseded by section 5.2 below).

### 5.2 Session 2 (2026-12-12 and 2026-12-13): the first audit and its repairs

All of the following is **implemented and committed** (David ran `commit-all.sh`; all documentation repositories were clean and pushed at 2026-12-13, except as section 7 states):

1. **Project template:** `(slug)-app4` became `(slug)-deploy` with its README; `(slug)-app5` deleted; READMEs, `AGENTS.md`, `opencode.json` and design READMEs updated (commit 8d67b69, **not yet pushed**, see section 8).
2. **No app5 anywhere:** `app5_*` settings, the run name and the ledger columns renamed to `mgmt_*` in 21 files and in the ledger (`mgmt_path`, `mgmt_address`; the CS row's App 5 fields emptied).
3. **Specifications corrected:** activation runbook (settings on the server; full prices; Step 13 "What the Client Sells, and Team Setup" per project; Step 14 legal pages per project); hosting (per Enterprise client, public images, settings backup); provisioning security; client app and deploy (numbered subsections, startup form `master_template.auth.LoginForm`); authoritative schema (stray lines, G-08, practitioner renames, `mgmt_endpoint`).
4. **Ecom library brought to the common set:** `mb-4-ecom-architecture-reference.md` (renamed from the report), new `mb-4-ecom-architecture-explainer.md`, `mb-4-ecom-feature-list.md` (renamed).
5. **Architecture references:** scheduled tasks completed for all four (booking reminders, G-19 sequences, G-21 automation, CS payment-pending release and package expiry, Ecom commerce changes).
6. **Wording sweeps:** "business" to "project" in the global specifications (not PDLF); "Mybizz-Shop" to "Mybizz-Ecom" and SHOP-nn to ECOM-nn (226 changes, 39 files); "Mybizz CS/FDA/Subs" hyphenated (580 changes, 110 files); provider to practitioner (232 lines); Mybizz's own figures converted to £ at planning rates $1 = £0.745, €1 = £0.834; revenue target corrected to £142,800 a year at 100 clients (£131,411 after hosting).
7. **New documents:** global `GLOSSARY.md`; `mybizz-feature-list.md` (92 features, 13 groups). Deleted: `mybizz-features-matrix.md`.
8. **App repositories:** CS App 1 merged GitHub's Routing v0.7.0 change and pushed (Routing v0.7.0 is intended on every app); every local App 1, 2 and 3 copy matches GitHub (checked 2026-12-13).
9. **GBrain:** Claude Code reaches GBrain through its MCP server at user scope, and semantic search spans every federated source. Direct `get_page` with a named `source_id` outside the default is refused; search is not. The stale skills-catalog v3 to v5 pages were removed (learning L7 records the two-round method). Learnings L7, L8 and two reference rules added in `mybizz-config-docs/gbrain/`.
10. **CLAUDE.md** section 8 products line updated (Mybizz-Ecom, Mybizz-Subs, Paddle sentence).

---

## 6. Authoritative versus historical

### 6.1 Authoritative (the design lives here)

1. `project-library-global/project-suite-scope/`: `mybizz-suite-design.md`, `mybizz-suite-decisions.md`, `mybizz-feature-register.md`, `mybizz-schema-impact.md`.
2. `project-library-global/docs-platform/`: `authoritative-schema.md`, `mybizz-feature-list.md`.
3. `project-library-global/specifications-global/`, `adr-global/`, `policy-global/`, `security-global/`, `GLOSSARY.md`.
4. Each project library's `docs-local/`: `{slug}-concept.md`, `{slug}-feature-list.md`, `{slug}-schema-scope.md`, `{slug}-architecture-reference.md`, `{slug}-architecture-explainer.md` (Ecom also `mb-4-ecom-commerce-lifecycles.md`; CS also `schema-migration-log.md`, `GLOSSARY.md`, `user-flows.md`, `design/`).
5. `C:\dev\project-template`; `C:\pdlf\app-factory` (build plan and step files); `C:\pdlf\pdlf-library\docs-local\pdlf-user-manual.md`; `C:\mybizz\mybizz-os-docs\os-reference-docs\repo-organization.md` and `mybizz-structure.md` (David's own map).

### 6.2 Historical (read for context; never "fix")

1. Everything in `wip\`, `pdlf-outputs\`, `output\`, `pdlf-tickets\` and `mybizz-config-docs\sessions\` folders, including both earlier handovers and the two change lists.
2. `mybizz-suite-redesign-brief.md` (the brief of session 1; its mention of the matrix is a record).
3. `design-doc-first-concept.md` (CS): PDLF writes it once and never overwrites it.
4. Rows in `schema-migration-log.md` describing past states.

---

## 7. Known open items (verify each; repair or have David accept)

| No. | Item | State |
| --- | --- | --- |
| 1 | `project-template` commit 8d67b69 is one commit ahead of GitHub | Outstanding: David pushes |
| 2 | Project-context concept still described in PDLF Step 11 (`b11-*`), `a01-config.md`, `a03-*`, `pdlf-build-plan.md`, `pdlf-user-manual.md`, `pdlf-todo.md`, the template's two READMEs and `repo-organization.md` | Outstanding: task 4 item 5 |
| 3 | "business" wording meaning a project, across PDLF | Outstanding: task 4 item 6 |
| 4 | PDLF Step 16 to write common terms to the global glossary | Outstanding: task 4 item 7 |
| 5 | `mb-project-docs.md` lacks Mybizz-FDA and Mybizz-Subs | Outstanding: task 4 item 8 |
| 6 | Easyship research from public documentation | Outstanding: before any build |
| 7 | Paddle: confirm price overrides per market currency and the page script that shows the visitor's local price | Outstanding: belongs to `mb-5-mgmt` design; no cost |
| 8 | CS schema migration: rows of 2026-12-08, 2026-12-11 and 2026-12-13 (practitioner rename) are NOT YET APPLIED; `mb-3-cs-app1/anvil.yaml` still holds `provider_id` | Outstanding: applied when the CS build resumes, before Step 23 |
| 9 | Leftover "shop" names: container suffix `[client-name]-shop` (`mb-4-ecom-architecture-reference.md` line 117 and possibly the hosting spec); folder `C:\data-mybizz-mgt\business\mybizz-shop`; Claude Code workspace `~/claude-workspace/Projects-Shop`; "Projects-Shop" in the migration record 6.4 item 4 | Outstanding: decide one rule (Claude recommends `-ecom` and `Projects-Ecom`) |
| 10 | Stray items: `C:\dev\dev-mb-3-cs\wip\` (blocked-command notes, Python files) and `C:\dev\dev-mb-4-ecom\mb4ecom-config.yaml`, outside the five-repository rule | Outstanding: investigate before any action |
| 11 | `mb-5-mgmt`: no local folder `C:\dev\dev-mb-5-mgmt\`; not in GBrain, commit-all or `repo-organization.md` | Accepted until App 5's own session; confirm the docs say so |
| 12 | Scheduled tasks and packages of each App 3 were derived by Claude; schedules not reviewed by David | Outstanding: present for David's review |
| 13 | Mybizz backup key pair (age) to be created before the first client | Deferred to `mb-5-mgmt`; no cost |
| 14 | `mb-close-out` installed skill differs from its source; docmap date mismatch; `stripe-config.md` misfiled in `docs-platform` | Outstanding (migration record 6.3 and 6.4) |
| 15 | Already-made videos show "Mybizz CS" without a hyphen | Accepted: not spoken |
| 16 | Developer duties 4 and 5: stale `ANTHROPIC_API_KEY` export; 904 GBrain lint warnings | Recorded in `developers-duties.md` |
| 17 | PDLF ledger: only `mb-3-cs` is registered; its state (Step 22 complete, Step 23 next, gates `domain-locked` and `concept-locked`) was not re-read in session 2 | Verify with `pdlf-sql.sh` |

---

## 8. Scope of your audit

1. **The four projects:** each library against section 4; internal agreement (prices, table counts, feature numbers, container names, startup form, languages, currency, glossary terms, provider/practitioner); each app repository's real state (forms, dependencies, Routing v0.7.0, branch, remote).
2. **`project-library-global`:** every specification, ADR, policy, security document and the platform documents; links resolve; one home per fact; no stale names (section 9.3 list).
3. **`project-template`:** matches the five-repository structure, the dropped project-context concept, `{slug}-deploy`, and is pushed.
4. **The project-context concept as it stands per project:** confirm no project has a context folder, no document still requires one, and what Step 11 must become.
5. **PDLF set-up:** can PDLF, run by Claude Code (not OpenCode), take each project from where it stands (CS from Step 23 after its schema migration; FDA from Step 3 per `mybizz-suite-design.md` 3.1 item 4; Ecom and Subs later) without meeting a step that assumes App 4 or App 5 inside a project, a project-context folder, OpenCode-only tooling, or the run name `app5`? Include the ledger, the gate scripts, `commit-all.sh`, GBrain sources and the Claude Code controls (`mybizz-config-docs/claude-code/`).

---

## 9. How to run the audit

### 9.1 First reply to David

Restate the task, confirm the scope of section 8, give a time estimate, and ask for go-ahead. Nothing else.

### 9.2 Method

1. Read the files of section 10 first.
2. Use GBrain (MCP `query` with `source_id: "__all__"`) for cross-repository sweeps; confirm every hit in the real file.
3. Label each item you report **verified** (checked live now), **partly done**, or **outstanding**. Never mark a thing done because a document or this handover says so.

### 9.3 What to check

1. **One design everywhere** (section 4).
2. **No stale names:** `{slug}-app4`, `{slug}-app5`, `app5_`, `mb-3-cs-app5`, `mb-4-ecom-app5`, `{Product}_management`, `Mybizz_management`, `project-context` (outside historical files and the task 4 list), `mb-1-edu`, `mb-5-hosp`, DigitalOcean, Brevo, Zoho, Mybizz-Shop, SHOP-nn, "Mybizz CS" without hyphen, `provider_id` in the person sense, Portuguese, prices in $ or € for Mybizz's own figures, `mybizz-features-matrix`.
3. **Links:** every `[[name]]` and converted link resolves (renamed files: `mb-4-ecom-architecture-reference.md`, `mb-4-ecom-feature-list.md`, `adr-amazon-ses-email-and-crm.md`).
4. **Front matter:** `title`, `doc-id`, `updated` on every documentation file.
5. **Every open item of section 7.**

### 9.4 What to hand back

1. **Findings:** one numbered list in dependency order; each item: file and line, what is wrong, why it matters, the exact fix, who does it (Claude or David), and its label.
2. **Remedial task list:** the same items as tasks, each with the files and exact changes, for one approval.
3. **Repair:** after approval, apply every change, then re-check each one live.
4. **GO / NO-GO:** a short verdict with its reasons; list any finding David has accepted unrepaired.

---

## 10. Files to read, in this order

1. `/home/dev-p/.claude/CLAUDE.md`
2. `C:\pdlf\pdlf-library\wip\pdlf-claude-code-migration.md` (section 6 in full)
3. `C:\dev\project-library-global\project-suite-scope\`: `mybizz-suite-design.md`, `mybizz-suite-decisions.md`, `mybizz-feature-register.md`, `mybizz-schema-impact.md`; then `docs-platform\mybizz-feature-list.md`
4. `C:\dev\project-library-global\specifications-global\`: `spec-five-app-architecture-model.md`, `spec-client-app-and-deploy.md`, `spec-client-instance-hosting.md`, `spec-deployment.md`, `spec-nomenclature.md`, `spec-client-activation-runbook.md`, `spec-client-billing.md`, `GLOSSARY.md`
5. `policy-global\pol-common-aspects-for-mybizz-anvil-applications.md`, `pol-documentation-and-decisions.md`; `adr-global\adr-client-instance-architecture.md`, `adr-mybizz-management-visibility.md`, `adr-amazon-ses-email-and-crm.md`; `security-global\secrets\sec-master-encryption-key-protection.md`, `security-global\cloud\sec-client-provisioning-security.md`
6. Each project library's `docs-local\` set (section 6.1 item 4)
7. `C:\dev\project-template` (both READMEs and the `dev-(SLUG)` tree)
8. `C:\mybizz\mybizz-os-docs\os-reference-docs\mybizz-structure.md` and `repo-organization.md`
9. PDLF: `C:\pdlf\app-factory\pdlf-build-plan.md`; steps 3, 7 to 12, 16, 23 and 42; `C:\pdlf\pdlf-library\docs-local\pdlf-user-manual.md` and `pdlf-todo.md`
10. `C:\mybizz\mybizz-config-docs\claude-code\` (explainer, config, reference, learnings) and `gbrain\gbrain-reference.md`, `gbrain-learnings.md`

---

## 11. Environment notes

1. Paths: Windows `C:\...` is `/mnt/c/...` in WSL. Start the session in `~/claude-workspace/Projects-Global`.
2. The sandbox blocks `~/.secrets`, `C:\data-mybizz-mgt\credentials`, `.env` files and `.pgpass`; never try to read them.
3. PDLF ledger: `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "SELECT ..."` (outside the sandbox). Tables: `projects`, `steps`, `gates`, `deviations`, `isc`, `bft_records`, `triage_findings`; read column names from `information_schema` first. `pdlf_agent` changes data only; table structure changes run as `postgres` (David).
4. GBrain: refuses page deletes and writes with `owner_unavailable` by design; never claim ownership. Ignore its upgrade notice. Weekly dream cycle by `/mb-memory-system-diagnostic`.
5. Never push `mb-3-cs-app1` to its `anvil` remote. Before any git command for David, re-check the live state: Anvil edits reach GitHub at any time.
6. While a sandboxed command runs, placeholders such as `.claude/` and `.mcp.json` appear in `git status`; they are not real changes and are never committed.
