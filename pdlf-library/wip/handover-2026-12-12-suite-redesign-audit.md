---
title: "handover-2026-12-12-suite-redesign-audit"
updated: "2026-12-13"
doc-id: "mb-b574f436"
---
# Handover — Mybizz Suite Redesign: Readiness Audit Before the PDLF Build

Read this whole document before replying to David. It is the only briefing the next session gets. Then read the files of section 9, in the order given, before doing anything else.

---

## 1. Your task in one paragraph

David has finished redesigning the Mybizz suite of four projects. Your task is a **read-only readiness audit**: prove, from the real files, that every document now states one consistent design, so the four projects can be built through PDLF without the design changing under them. You report every contradiction, stale name, broken link, missing fact or open question, each with its file and line, in one numbered list in dependency order. You change **nothing** until David approves an exact change list. You do **not** start the PDLF build, do **not** redo the redesign, do **not** design App 5, and do **not** "fix things while you are there".

---

## 2. Who David is and how he works

1. David is the project manager of Mybizz (Mybizz-Live Ltd). He is not a programmer. Claude is the engineer, designer and architect, and decides technical questions itself; David decides intent.
2. His rules are in `/home/dev-p/.claude/CLAUDE.md` and they are absolute. The ones that matter most here:
   - **First reply:** restate the task in your own words and ask only the scope questions needed. Do not research, read deeply or write anything in that first reply.
   - **No writes without express permission.** List every file and the exact change in each; broad statements cannot be approved.
   - **Reply style:** short numbered bullets under labelled headings, at most 5 bullets per section, plain words, no jargon, questions numbered with a recommended answer and its reason. Next action first.
   - **Commands:** one full command per `bash` block, starting with `cd`, each with a success test. WSL work goes to David. Claude never commits or pushes; David runs `commit-all.sh`.
   - Money in GBP. Never "we/us/our" in documents. "Project" (not "product") for the four.
3. David dictates by speech-to-text; names may be garbled.
4. **Why this handover exists:** an earlier session was started from a one-paragraph prompt, did not understand the work, and tried to start several wrong tasks from the beginning. Do not repeat that. If anything here is unclear, ask David one precise question rather than guessing.

---

## 3. What Mybizz is building and why the redesign happened

1. Mybizz sells online business software as a subscription: "One platform. One price. Your customers. Your data." Each client (a business subscribing to Mybizz) gets its own copy of the application, with its own database. Never multi-tenant.
2. **The four projects:**

| Slug        | Application                                    | Kind                 | Price                         |
| ----------- | ---------------------------------------------- | -------------------- | ----------------------------- |
| `mb-1-fda`  | Mybizz-FDA (Mybizz Front Desk Assistant)       | AI solution          | £45 a month, no annual plan   |
| `mb-2-subs` | Mybizz-Subs (subscription businesses)          | Platform application | £119 a month or £1,190 a year |
| `mb-3-cs`   | Mybizz-CS (consultants and service businesses) | Platform application | £119 a month or £1,190 a year |
| `mb-4-ecom` | Mybizz-Shop (e-commerce)                       | Platform application | £119 a month or £1,190 a year |

   Enterprise (platform applications only): £299 a month or £2,990 a year. Every project takes payments by Stripe only, on the client's own Stripe account (FDA takes no payments).
3. **Motive for the redesign:** all four applications share one authoritative schema of 132 tables (`project-library-global/docs-platform/authoritative-schema.md`). After the first client goes live, the schema may only grow (new tables and optional columns); nothing may be removed, renamed or retyped, because every client's server applies the schema to its own database on start. So every project had to be fully scoped, and the schema completed, **before** any build continues.
4. **David's intent:** "Do it once, do it right." He does not want to go back to the drawing board once clients are live. He therefore decided that no client is taken on until all four projects **and** App 5 are built and tested together in the live environment.
5. **Where this is heading:** after your audit passes, the next task is building the projects through PDLF (the app factory at `C:\pdlf`), starting with Mybizz-CS.

---

## 4. The design as it now stands (the audit checks every document against this)

### 4.1 The apps

| App             | What it is                                                                                                                                                                           | Repository                                                                            | Where it runs                                                  |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| App 1           | Development workspace of a project                                                                                                                                                   | `{slug}-app1` (Anvil app)                                                             | Mybizz's Anvil account                                         |
| App 2           | `master_template`: the released code of App 1; every client copy depends on it                                                                                                       | `{slug}-app2` (Anvil app)                                                             | Mybizz's Anvil account                                         |
| App 3           | `blank_client_template`: the client app (table definitions, dependency on App 2, a 3-line startup module, scheduled tasks, sign-in settings; no forms, no server modules, no data)   | `{slug}-app3` (Anvil app)                                                             | Built and checked in Anvil; runs only inside the release image |
| `{slug}-deploy` | The recipe for the project's release image: `Dockerfile`, `requirements.txt`, start script, release checks, build workflow, README. No application code, no client settings, no keys | `{slug}-deploy` (GitHub only, public)                                                 | —                                                              |
| App 4           | One running client copy: a container on a Mybizz Hetzner server, from the project's release image, with the client's own Ubicloud database and R2 storage                            | **None.** Created by App 5 at sign-up                                                 | Hetzner + Ubicloud                                             |
| App 5           | The Mybizz management app: one app for every client of every project (registration, Paddle billing, provisioning, releases, health, AI gateway, support)                             | `mb-5-mgmt`, its own project `C:\dev\dev-mb-5-mgmt\` with `mb-5-mgmt-project-library` | Mybizz's Anvil account                                         |

### 4.2 Every project folder

`C:\dev\dev-{slug}\` holds exactly five repositories: `{slug}-project-library`, `{slug}-app1`, `{slug}-app2`, `{slug}-app3`, `{slug}-deploy`. Anvil app repositories are created in Anvil, synced through GitHub, worked on locally, branch `master`. Every other repository lives on GitHub only, branch `main`.

### 4.3 Other fixed facts

1. **Libraries hold build documentation only.** Nothing in any project library or `project-library-global` is ever packaged with or loaded by an application (`pol-documentation-and-decisions.md`).
2. **Each client's master key** (`encryption_key`, which locks the client's Vault) is created by App 5 at sign-up, held in the client's settings file on the Hetzner server (readable only by the administrator account), and passed to the App Server as its one App Secret. The open-source Anvil App Server provides `anvil.secrets`; no client has an Anvil account.
3. **Release image:** built by `{slug}-deploy`'s workflow, signed, stored privately at `ghcr.io/sassycomapp/{slug}:vX.Y.Z`; last three kept. GitHub's container registry is free today, with one month's notice of any change.
4. **At release (Step 42):** David pushes App 1's tag into App 2; Claude writes the table changes into App 3's `anvil.yaml`; David does the Resolve step in Anvil.
5. **Email** is Amazon SES only; the CRM is built in. Brevo and Zoho do not belong anywhere. (One Brevo code file, `mb-3-cs-app1/server_code/server_marketing/brevo_campaigns_integration.py`, still exists; CS ticket 29 deletes it. The documents that order that deletion are correct to name it.)
6. **Build order** (`mybizz-suite-design.md` section 3 and 3.1): Mybizz-CS resumes first; Mybizz-FDA runs alongside (at most two builds at once); Mybizz-Shop starts when CS is complete; Mybizz-Subs when Shop is complete; App 5 after the four; launch only after all five are tested live.

---

## 5. What was done in the redesign session (2026-12-11 and 2026-12-12)

1. **Scoping of all four projects** (feature lists, schema scopes, architecture references and explainers) and the 132-table schema; committed. The Subs library (`mb-2-subs-project-library`) was written in full and registered with GBrain and commit-all.
2. **App 5 made one shared project.** David deleted `mb-3-cs-app5`, `mb-4-ecom-app5` and `mb-3-cs-project-context` on Anvil and GitHub, and created `mb-5-mgmt` (Anvil and GitHub) and `mb-5-mgmt-project-library` (GitHub). The local App 5 folders were deleted and unlinked from OpenCode and `/etc/fstab`.
3. **App 3 and `{slug}-deploy` designed.** New: `project-library-global/specifications-global/spec-client-app-and-deploy.md` (the common method and the four scheduled tasks every App 3 holds). Each project got its own "App 3 and `{slug}-deploy`" section: in the FDA, Subs and CS architecture references (section 2), and in Shop's `mb-4-ecom-architecture-report.md` section 11. The four `{slug}-deploy` repositories were created on GitHub and cloned locally (empty).
4. **About 60 documents corrected** to the new structure: `{slug}-app4` became `{slug}-deploy`; `{Product}_management`, `Mybizz_management` and `{slug}-app5` became App 5 (`mb-5-mgmt`); master key wording; DigitalOcean became Hetzner; `spec-five-app-architecture-model.md`, `spec-client-instance-hosting.md` section 2, `spec-deployment.md`, `spec-nomenclature.md` (a "Project" entry and the repository rows), `pol-common-aspects-for-mybizz-anvil-applications.md` aspect 1, `repo-organization.md` (deploy rows), Graphify and OpenCode config documents.
5. **Brevo removed:** the ADR was renamed `adr-amazon-ses-email-and-crm.md` (doc-id `mb-9399478f` kept) and every link updated. Change list: `C:\pdlf\pdlf-library\wip\change-list-brevo-removal.md`.
6. **PDLF reworked** for the shared App 5 and `{slug}-deploy`: `pdlf-build-plan.md` and Steps 7 to 12, 16 and 42, the PDLF explainers, user manual, step list and ledger spec. Change list with its 8 rules (R1 to R8): `C:\pdlf\pdlf-library\wip\change-list-pdlf-shared-app5.md`. Read both change lists: they say exactly what was meant to change.
7. **GBrain** is now permanently allowed to run outside the sandbox (`gbrain *` in `~/.claude/settings.json`), so it can be queried directly.

Everything above is committed and pushed (David ran `commit-all.sh` and committed the App 1 explainer).

---

## 6. Where things stand

| Item                        | State                                                                                                                                                                                       |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Mybizz-CS PDLF run (`app1`) | Ledger: Step 22 complete on 2026-11-18; Step 23 (Phase C) is next. It resumes after the CS schema migration (`schema-migration-log.md`, rows of 2026-12-08 and 2026-12-11)                  |
| Mybizz-Shop                 | `mb-4-ecom-app1/2/3` exist; no PDLF run in the ledger                                                                                                                                       |
| Mybizz-FDA, Mybizz-Subs     | `app1` repositories exist; `app2` and `app3` are scaffold folders, not yet repositories; no PDLF run                                                                                        |
| `{slug}-deploy` (all four)  | Cloned, empty, branch `main`; listed in `repo-organization.md`                                                                                                                              |
| `mb-5-mgmt`                 | GitHub repositories exist; no local folder `C:\dev\dev-mb-5-mgmt\` yet; not in GBrain, commit-all or `repo-organization.md`. App 5's own design is a **separate later session** — not yours |
| Graphify                    | Six app repositories: App 1 and App 3 of CS and Shop; App 1 of FDA and Subs                                                                                                                 |

---

## 7. Deliberately not changed (do not report these as faults)

1. Build records: everything in `pdlf-outputs\`, `output\`, `wip\` folders and `mybizz-config-docs\sessions\`.
2. `design-doc-first-concept.md` (CS): PDLF writes it once and never overwrites it, so its old text (one Anvil account per client, Brevo) stays.
3. The run name `app5`, the ledger columns `app5_*`, and the `server_management/` package names: still correct.
4. `app5_endpoint`, `app5_bearer_token` and similar config names: identifiers for "App 5", still correct.
5. `mybizz-os-docs/os-reference-docs/mybizz-structure.md` is David's own wording; "app4" there means the client instance, which is correct.

## 8. Known open items (report each one's state; do not fix)

1. Many documents still say "business" where "project" is now the rule (`spec-nomenclature.md` section 1.5). A wording sweep was not done.
2. Mybizz-Shop's library does not follow the set the other three follow: it has no architecture reference and no architecture explainer (its architecture is in `mb-4-ecom-architecture-report.md`), and its feature list is named `mb-4-ecom-commerce-feature-list.md`.
3. The per-project scheduled tasks and Python packages in each App 3 section were derived by Claude from each project's documents; their schedules were set by design and have not been reviewed by David.
4. App 5 questions parked for the App 5 session: an encrypted backup of each client's master key in App 5; GitHub registry charges.

---

## 9. How to run the audit

### 9.1 First reply to David

Restate the task (a read-only readiness audit against section 4), confirm the scope boundary (sections 7 and 8), state the time estimate, and ask for go-ahead. Nothing else.

### 9.2 Files to read, in this order

1. `/home/dev-p/.claude/CLAUDE.md`
2. `C:\dev\project-library-global\project-suite-scope\mybizz-suite-redesign-brief.md`, then `mybizz-suite-design.md`, `mybizz-suite-decisions.md`, `mybizz-feature-register.md`, `mybizz-features-matrix.md`
3. `C:\dev\project-library-global\specifications-global\`: `spec-five-app-architecture-model.md`, `spec-client-app-and-deploy.md`, `spec-client-instance-hosting.md`, `spec-deployment.md`, `spec-nomenclature.md`, `spec-client-activation-runbook.md`
4. `policy-global\pol-common-aspects-for-mybizz-anvil-applications.md`, `pol-documentation-and-decisions.md`; `adr-global\adr-client-instance-architecture.md`, `adr-client-instance-readme-five-app-system.md`, `adr-amazon-ses-email-and-crm.md`; `security-global\secrets\sec-master-encryption-key-protection.md`, `security-global\cloud\sec-client-provisioning-security.md`
5. Each project library's `docs-local\`: FDA, Subs and CS each hold `{slug}-concept.md`, `{slug}-feature-list.md`, `{slug}-schema-scope.md`, `{slug}-architecture-reference.md` and `{slug}-architecture-explainer.md` (CS also `schema-migration-log.md`, `GLOSSARY.md`, `user-flows.md`). Shop holds `mb-4-ecom-concept.md`, `mb-4-ecom-commerce-feature-list.md`, `mb-4-ecom-commerce-lifecycles.md`, `mb-4-ecom-schema-scope.md` and `mb-4-ecom-architecture-report.md`
6. `C:\mybizz\mybizz-os-docs\os-reference-docs\repo-organization.md`
7. PDLF: `C:\pdlf\app-factory\pdlf-build-plan.md`; Steps 7 to 12, 16 and 42 (`phase-a-init\a07*` to `a10*`, `phase-b-discover-and-define\b11*`, `b12*`, `b16*`, `phase-f-ship-and-monitor\f42*`); `C:\pdlf\pdlf-library\docs-local\pdlf-user-manual.md`
8. The two change lists of section 5

Use GBrain (`gbrain query "..."`) for one cross-repository sweep; treat its answers as pointers only, and confirm each in the real file.

### 9.3 What to check

1. **One design everywhere:** every document agrees with section 4: five repositories per project; App 4 has no repository; App 5 is `mb-5-mgmt`; `{slug}-deploy` holds the recipe; master key held in the settings file.
2. **No stale names:** `{slug}-app4`, `{slug}-app5`, `mb-3-cs-app5`, `mb-4-ecom-app5`, `{Product}_management`, `Mybizz_management`, `mb-3-cs-project-context`, `mb-1-edu`, `mb-5-hosp`, DigitalOcean, Brevo (except section 4.3 item 5).
3. **Links:** every `[[name]]` and converted link points to a file that exists (the ADR rename is the main risk).
4. **Internal agreement of the four projects:** table counts (FDA 35, Subs 105, CS 96, Shop 99) match each schema scope and the schema; feature numbers match the register and matrix; prices match section 3; container names (`-fda`, `-subs`, `-cs`, `-shop`); startup form `auth.LoginForm`.
5. **PDLF readiness:** PDLF can run each project from where it stands (CS from Step 23; FDA from Step 3, per `mybizz-suite-design.md` 3.1 item 4; Shop and Subs later) without meeting a step that assumes App 4 or App 5 inside a project.
6. **Front matter:** `title`, `doc-id`, `updated` on every documentation file changed.

### 9.4 What to hand back

One numbered list, in dependency order, each item: file and line, what is wrong, why it matters, the exact fix proposed, and who does it (Claude or David). Then one question: approval to apply. Nothing is applied before that.

---

## 10. Environment notes

1. Paths: Windows `C:\...` is `/mnt/c/...` in WSL.
2. The sandbox blocks `~/.secrets`, `C:\data-mybizz-mgt\credentials`, `.env` files and `.pgpass`; never try to read them.
3. The PDLF ledger is read with `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "SELECT ..."` (it needs to run outside the sandbox).
4. Never push `mb-3-cs-app1` to its `anvil` remote. Never upgrade anything (GBrain prints an upgrade notice: ignore it).
5. While a sandboxed command runs, placeholder files such as `.claude/` and `.mcp.json` may appear in `git status`; they are not real changes.
