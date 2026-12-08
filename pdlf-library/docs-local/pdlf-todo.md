---
title: "pdlf-todo"
doc-id: "mb-13a3fbc9"
updated: "2026-12-08"
---
# Active PDLF To-Do List

Action items only. Completed and closed items are not tracked here.

---

## A. Building the steps

### A1. Rebuild Steps 17–46, one at a time

Steps 17–46 are audited and rebuilt one at a time as each phase is reached, with the same rigour as Steps 11/12/14/15/16. Each step is rebuilt with the build rules in section B and ends with `/mb-close-out`. Each rebuilt step writes the project's documents into the folders of the project template (`C:\dev\project-template\dev-(SLUG)\`), as each folder's `README.md` names them. Each phase is built, proven on `mb-3-cs` and finished in the order the [[[pdlf:pdlf-library/docs-local/app-factory-docs-update-method|App Factory Docs Update Method]]](C:/pdlf/pdlf-library/docs-local/app-factory-docs-update-method.md) sets out.

### A2. Prove Phases A and B on `mb-3-cs`

Phases A and B are built. They are proven by running `mb-3-cs` through them by entry point 03, in this order:

1. David installs the `pdlf-init` skill with the command in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).
2. Cupcake's rule `no_agent_gate_approval` is compiled with `/mb-compile-rules` and tested by David, block case and allow case.
3. David proves with `cupcake eval` that, with OpenCode opened in `projects/mb-3-cs-app1`, a write to `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-project-library` is allowed and a write to `/mnt/c/pdlf` is blocked.
4. David runs `bash /mnt/c/mybizz/scripts/pdlf-gate.sh --check`, which must print `ledger answers`.
5. David backs up `C:\dev\dev-mb-3-cs\`.
6. David opens `projects/mb-3-cs-app1` in OpenCode, runs `/pdlf-init` and takes entry point 03. The project context `mb-3-cs-project-context` is already moved, so Step 11 checks it and makes the new `mb-3-cs-project-library` from the template.

Whatever fails or is missing is corrected in PDLF, and the run continues from the step corrected.

### A3. Finish PDLF: review, backup, modules

Once `mb-3-cs` has run through every phase, PDLF is reviewed as a whole; David backs up `C:\pdlf\` in full; then every step's module is written from its proven suite, and each step's build plan is deleted when its module is written ([[[pdlf:pdlf-library/docs-local/app-factory-docs-update-method|App Factory Docs Update Method]]](C:/pdlf/pdlf-library/docs-local/app-factory-docs-update-method.md)). Before the modules are written, the design of a module is settled with David, together with the change that has `pdlf-init` load a step's module.


### A4. Phase E streamlining: for discussion with David, not agreed

Phase E runs once for every feature ticket, about 37 times for `mb-3-cs`, so its cost in time and money matters. After the first three features run in the normal step-by-step way, these points are discussed with David, and only those he agrees are designed into PDLF:

1. **One run per feature:** the agent runs Steps 35 to 38A without stopping after each section, and stops only for a test that still fails after one fix attempt, for the hand actions in the Anvil editor (the Anvil agent's wiring and Resolve), and for the `build-verified` gate at Step 39, where every finding is shown at once.
2. **One commit per feature:** one `gcp` per feature, not one per step.
3. **Model split:** a low-cost model writes the code and runs the tests; a stronger model does the code review (Step 37), the triage (Step 39) and any failure the low-cost model cannot fix in one attempt.
4. **The safety net stays:** the tests and the gate decide that a feature is done, never the agent's own report.

### A5. Trial: no stop after each clean section

From Step 19 of the `mb-3-cs` run, the agent runs a step's sections without stopping, and stops only for a failure, a deviation, a decision for David, a hand action or a gate ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), item 5a). The trial is judged at the end of Phase C:

1. **If it does not work** (a problem slips through that a section stop would have caught, or the agent runs on past a stop point): item 5a returns to one section at a time, with a stop after each section.
2. **If it works:** every step suite already run (Phases A and B, Steps 17 and 18) is checked so that none of its files still calls for a stop after each section, and each one carries the same rule.

### A6. Financial realignment: Settings form and dashboard after Step 22

After Step 22, the Settings form and the Client dashboard change to carry the financial model in the Financial-ADRs. This covers the storefront currency display mode, commercial rounding and margin settings, offline payment and awaiting-conversion settlement forms, and credit note viewers. Scope follows impact analysis §4 (F-05) and §5 (c22 screen requirements). These changes are carried out after Step 22 and before Step 23.

The screen requirement files and tickets in `mb-3-cs-project-library` carry the financial model. Run inside PDLF before Step 23:

1. Apply the pending schema change to App 1: `anvil.yaml` through the `anvil-yaml` skill, then David's Resolve. The change is the entry marked NOT YET APPLIED in `mb-3-cs-project-library\docs-local\schema-migration-log.md`.
2. Refresh the Step 19 ticket list and the flow diagrams for onboarding, settings, booking payment and cancellation, invoicing and credit notes, Stripe checkout and webhooks, and accounts export.
3. Re-run `DC-05`, `DC-10`, `DC-16` and `PR-01`, produce a new Step 22 receipt and record the ledger delta note for `docs-local\b16-financial-realignment.md`.

---

## B. Rules for building every step

### B1. Canonical folders in every rebuilt step

The canonical-sources rules are set by [[[pdlf:pdlf-library/policy-local/pol-memory-and-knowledge]]](C:/pdlf/pdlf-library/policy-local/pol-memory-and-knowledge.md) (Canonical sources) and [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (substep 1). Steps 12, 14, 15 and 16 carry their Canonical folders table. Each of Steps 17–46 gets its own table as it is rebuilt under A1.

### B2. Skills fit in every rebuilt step

The skills catalogue (`C:\mybizz\mybizz-os-docs\os-reference-docs\skills-catalog.md`) is a starting point, not a limit. As each step is rebuilt under A1, Claude checks every need of the step against the catalogue. For each need no catalogued skill covers well, Claude searches outside it: Anvil's agent references first, then trusted skill collections on GitHub, then the wider web. Each skill found is checked against [[[pdlf:pdlf-library/adr-local/skill-use-principle]]](C:/pdlf/pdlf-library/adr-local/skill-use-principle.md): it works on Anvil, it is maintained, and its source is trusted. David approves or rejects it; an approved skill is added to the catalogue with its PDLF steps. During a run, an agent that meets a need no skill covers raises a flag, and the gap is closed in PDLF.

The `mb-3-cs` design's needs, checked:

| Need | Skill | Status |
|---|---|---|
| Amazon SES: sending, tenants, identities, events | `aws-ses` (AWS, `amazon-ses/skills`) | To install |
| Cloudflare: R2 storage and DNS records | `cloudflare` and `cf-cli` (Cloudflare, `cloudflare/skills`) | To install |
| The app in five languages | A MyBizz skill written by Claude from `spec-translation.md` | To write, then install |
| Amazon SES receiving | SES's receiving documentation | No skill needed |
| Accounting export formats | Each vendor's import template, read at Step 15 | No skill needed |
| Voice and AI through Groq | Groq's API documentation | No skill needed |
| Help videos | David's video tools; designed at E5 | No skill needed |

The skills marked "To install" are installed together once David settles the install list.

### B4. End-to-end proof of the governed memory pipeline

The governed memory pipeline is proven end to end, once, on the first real step run on `mb-3-cs`.

---

## C. Testing

### C3. Secret scan at every commit

`commit-all.sh` runs `gitleaks` on each repository before it commits, and stops that repository's commit when a secret is found, so a key can never reach a public repository again. Built once Phase B is proven.

### C2. Prove the test suite on `mb-3-cs`

When `mb-3-cs` first runs through Phase B, Step 11 runs PR-09 to prove the local runtime, both Uplink connections, the `TEST_` users with second factors and the mail catcher; each later step then runs its test specification. The local runtime is started with `ts_local.sh`; an app that uses dependency apps (the Material 3 theme, routing) also needs them served to the App Server, which is settled on this first run. Correct any test, template or tool that does not work as written before another application relies on it.

---

## E. Skills and documentation

### E1. Verify the security skills and GBrain results against the steps

For each phase, before it is proven: compare the two Magnus919 security skill files installed in `~/.config/opencode/skills/`, and the GBrain results the steps were scoped from, with the steps that use them. Correct any step that does not match.

### E2. Anvil's `$app-testing` skill

Anvil's `data-models` and `server-code` skills call `$app-testing`, and `anvil-yaml` calls `anvil db apply-schema --force`, to test against the agent's temporary database. `$app-testing` is not yet published in `anvil-agent-references`. When Anvil publishes it, it is assessed as a complement to the local runtime of the test suite, and examined whenever `anvil-agent-references` is updated.

### E5. Help and video documentation

Design the user help documentation and the video documentation, as one design job, before Phase E is built.

---

## F. Applications

### F1. Make `mb-4-ecom` in a copy of the project template

`mb-4-ecom` enters PDLF by entry point 03 after `mb-3-cs`. Step 11 makes it in a copy of the project template, as for `mb-3-cs` (A2), with its existing repositories as the context it brings, and moves its Medusa material from the project library's `wip\` into `reference-platform-local\` (`source\`, `reference\`, `notes\`) with David's permission. Until then, nothing in `mb-4-ecom` is moved. Before its run, each of its app folders' `opencode.json` allows the Build agent's shell commands (`bash` `"*": "allow"`, with the Plan agent's `bash` `"*": "ask"`), as in `mb-3-cs-app1`, so OpenCode does not ask before every command.

### F2. Make the project template general after each business

When a business is finished, every item its design marked `common` that is not yet in the project template is made general and placed there (adr-common-and-trade-modules), so the next business starts from it. Done first when `mb-3-cs` is finished.

---

## G. `mb-3-cs` before its PDLF run

The `mb-3-cs` project context (`docs-local\`, `docs-standard-local\`, `policy-local\`, `adr-local\`) holds the complete, consistent design of every feature in `mb-3-cs-feature-list.md`.

### G1. Before the first step that uses SES or R2

Document Amazon SES and Cloudflare with `mb-sysdoc-creator` (both are registered Deferred in the skills catalog).

### G3. David, once

1. Open Mybizz's AWS account and request SES production access.
2. Set up Mybizz's Cloudflare user, which clients invite with the roles Cloudflare R2 Admin and DNS.
3. Switch on Zero Data Retention in the Groq console (Settings → Data Controls) for Mybizz's Groq organisation (SR-53a).
4. In the Anvil editor, App 1's Users service: "Require 2-factor authentication" is on; switch on "Allow 2-factor reset by email".
5. Open Mybizz's Paddle account and complete Paddle's approval of the business; create the subscription product with its fixed monthly prices before tax, £119, $149, C$199, €139 and CHF 139, its annual prices at 10 times the monthly price, and assisted setup as a one-off price of one month's price, and limit the checkout to Mybizz's markets ([[[default:specifications-global/spec-client-billing|Client Billing]]](C:/dev/project-library-global/specifications-global/spec-client-billing.md)).
6. In Mybizz's Cloudflare account, create Mybizz's own R2 bucket for App 5, which holds Paddle's billing notifications.
7. Register Mybizz-Live Ltd for UK VAT at incorporation, as an intending trader; the accountant confirms how Paddle's reverse invoices are entered on the VAT return.
8. Register Mybizz-Live Ltd with the Information Commissioner's Office and pay its data protection fee, before launch.

### G4. After the C22 close-out

Two links in `mb-3-cs-project-library` point to the Mybizz-Live marketing plan, [[[data-mybizz-mgt:marketing/mybizz-live-marketing-plan]]](C:/data-mybizz-mgt/marketing/mybizz-live-marketing-plan.md). Claude makes these changes and pushes them once the C22 OpenCode session has closed out:

Done: 1. `docs-local/mb-3-cs-concept.md`, section 10: the go-to-market link points to the marketing plan.
Done: 2. `docs-local/brand-profile.md`, line 14 (the source line): the marketing-plan link points to the marketing plan, section 1.
Done: 3. `docs-local/brand-profile.md`, lines 23 and 319: the brand statement "One platform. One price. You own it." becomes "One platform. One price. Your customers. Your data.", the approved statement in [[[data-mybizz-mgt:marketing/brand-assets/profile-texts]]](C:/data-mybizz-mgt/marketing/brand-assets/profile-texts.md).
4. `docs-local/design/app1/access-matrix.yaml`, line 303 (in the `SettingsForm` tabs): `DisplayCurrency` becomes `LocalCurrencies`, with the same rights (Owner all, Manager all, every other role none). This is the one remaining change of the currency rule of System Currency and Local Currencies; every other file carries the rule already. The file was held back on 2026-11-24 because the paused C22 run holds uncommitted changes to the same file. Claude makes the change and pushes it after David has committed the C22 work, and checks first that no other `DisplayCurrency` remains anywhere.
