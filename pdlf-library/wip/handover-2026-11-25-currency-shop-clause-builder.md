---
title: "handover-2026-11-25-currency-shop-clause-builder"
updated: "2026-11-30"
doc-id: "mb-95d434b9"
---
# Handover — Session of 2026-11-24 and 2026-11-25

**For:** Claude in the PDLF session.
**Source session:** https://claude.ai/code/session_01SHsGsHyMjmVSqkCKqpNsgC (read it for detail where this report is not enough).
**Rule for the reader:** every decision below is final and approved by David. Apply each one exactly. Confirm every file state with a read-only check before changing anything.

---

## 1. Action Needed Before PDLF Step 23

The C22 run closed out on 2026-11-25 (commit `fd926a7` in `mb-3-cs-project-library`), after the currency rule of section 2 was applied. The C22 outputs still carry the old "display currency" design. These files are wrong and must be brought into line with section 2 before Step 23 (design review) passes:

| File (`mb-3-cs-project-library`) | What is wrong |
|---|---|
| `ui/settings/SettingsForm/CurrencyTab/CurrencyTab-requirement.md` | Holds a "Display Currency" tab with a business-wide display-currency selector, the `services.display_currency` column, and the `currency.display.*` text keys. Must become the **Local Currencies** tab of section 2.3. |
| `ui/settings/SettingsForm/SettingsForm-requirement.md` | Line 28 and the `settings.tab.display_currency` text key name the Display Currency tab. Must name the Local Currencies tab. |
| `ui/services/ServiceEditorForm/ServiceEditorForm-requirement.md` | Holds `dd_display_currency` and reads `display_currency`. Must instead hold the service's local prices (`service_local_prices`), one price per enabled local currency. |
| `ui/services/ServiceViewerForm/ServiceViewerForm-requirement.md` | Shows "display currency". Must show the local prices. |
| `ui/public_pages/ServicesPage/ServicesPage-requirement.md` | Reads `display_currency`. Must show the price in the customer's local currency where the client sells in that currency, else the system-currency price. |
| `ui/public_pages/ServiceDetailPage/ServiceDetailPage-requirement.md` | Same as ServicesPage. |
| `docs-local/design/app1/access-matrix.yaml` | Line 360 (was line 303): `DisplayCurrency` must become `LocalCurrencies`, same rights (Owner all, Manager all, every other role none). |
| `pdlf-library/docs-local/pdlf-todo.md` (repo `pdlf`), item G4.4 | States line 303 and states "every other file carries the rule already". Both are now wrong: the line is 360 and the six `ui/` files above also need the change. |

Not to be edited by hand: `mb-3-cs-app1/anvil.yaml` line 3335 and `pdlf-outputs/c17/mb-3-cs-c17-app1-anvil-db-schema.yaml` line 3334 still hold `display_currency`. These change only through the schema migration (section 2.5) applied by David through the `anvil-yaml` skill and Resolve. Claude never edits `anvil.yaml`.

---

## 2. Currency (all Mybizz applications)

### 2.1 The rule (final)

1. **System currency:** one system currency per client, set at onboarding, fixed once confirmed. It is the currency of the books, reports and tax returns.
2. **Prices:** the client prices every product or service in the system currency.
3. **Choice:** the client sells in the system currency, or in the customer's local currency.
4. **Local currency:** the client sets the local price. The site shows that price. Stripe or PayPal charges that price.
5. **Books:** each sale is recorded at the system-currency amount Stripe or PayPal pays out to the client.
6. **Refunds:** paid in the currency the customer paid in.
7. **Markets:** local currencies are switched on market by market (for example USD for the USA only, every other country in GBP). The switches are on the **Settings page of the dashboard** (the Local Currencies tab).

The terms "display currency" and "dual currency" are retired. The term is **local currency**.

### 2.2 Data design (common part)

- Common table `local_currencies`: `currency`, `country_codes`, `rate`, `rounding`, `enabled`.
- Pattern `{item}_local_prices`: one table per priced item holding the client's local price per currency.
- `system_amount` on payments and invoices: the system-currency amount from Stripe's balance transaction or PayPal's `seller_receivable_breakdown`.
- `currency` on bookings, orders and quotes: the currency the customer paid in.

### 2.3 Where the rule is recorded

**`project-library-global`** (commit `46790f3`):
- `adr-global/adr-system-currency-selection-and-immutability.md`: rewritten as "System Currency and Local Currencies"; the authoritative statement of the rule.
- `adr-global/adr-onboarding-finality.md`
- `policy-global/pol-common-aspects-for-mybizz-anvil-applications.md` (aspect 11)
- `specifications-global/spec-integration.md` (PayPal per market currency; accounting uses `system_amount`)
- `specifications-global/spec-nomenclature.md` (Local currency)
- `specifications-global/spec-onboarding-implementation-plan.md` (system currency fixed once confirmed; Local Currencies tab)
- `test-suite/ts-catalogue.md` (LG-04, DM-07), `test-suite/ts-conformance-checks.md`
- `docs-standard-global/docstd-business-requirements-document.md`, `docs-standard-global/docstd-product-requirements-document.md`

**`mb-3-cs-project-library`** (commit `c787e8c`, 30 files):
- `docs-standard-local/authoritative-schema.md`: now 74 tables. New: `local_currencies` (1.5a), `service_local_prices` (2.1a), `package_local_prices` (3.2a). Added: `currency` on bookings and orders; `system_amount` on invoice and payments; `tax_amount_system` on invoice. Removed: `services.display_currency`.
- `docs-local/schema-migration-log.md`: 2026-11-24 row for the above. **David still has to apply this migration** (section 1).
- F-16 is renamed **"F-16 System and local currencies"** everywhere (the ticket file name `22-f16-dual-currency.md` is unchanged).
- Also changed: `docs-local/GLOSSARY.md`, `DESIGN.md`, `mb-3-cs-concept.md`, `mb-3-cs-feature-list.md`, `mb-3-cs-architecture-reference.md`, `mb-3-cs-architecture-explainer.md`, `user-flows.md`, `design/app1/design-doc.md`, `design/app1/design-doc-first-concept.md`, `design/app1/test-plan.md`; `docs-standard-local/` BRD, PRD, SRS (SR-31), `integration-architecture.md`, `scaffold-spec.md`; `adr-local/adr-plan-summary-display-text.md`; `specifications-local/spec-test-specification.md` (4.21); tickets 18, 21 and 22 (22 rewritten); the locked outputs B12, B14, B15 and the C17 and C20 copies (the C17 copy keeps doc-id `mb-5a12f60b`).
- Left on purpose: `pdlf-outputs/c21/...concept-check.md` (a record of findings).

**`pdlf`** (commit `f84585e`): `pdlf-library/wip/pdlf-pass2-demand-map.md`.

**`mb-4-ecom-project-library`** (commit `a4fd2c8`): feature list, schema (`variant_local_prices` 2.4a; `currency` and `system_amount` on orders) and lifecycles.

### 2.4 Impact on the project template (App 2 / App 3)

`local_currencies`, the `{item}_local_prices` pattern and `system_amount` are part of the **common part** that every application takes from the master template. The `project-template` repository holds no currency material and was not changed. When the common part is built, the master template must carry the Local Currencies tab and these columns, per the ADR above.

### 2.5 Schema migration still outstanding

The mb-3-cs migration of 2026-11-24 (`schema-migration-log.md`) is recorded but not applied to `anvil.yaml`. David applies it through the `anvil-yaml` skill and Resolve.

---

## 3. Clause Builder (all Mybizz applications)

- **Decision:** the existing Clause Builder design stays. An application may **add policy documents** to it.
- **Rule** (`project-library-global/specifications-global/spec-legal-documents-and-consent.md`, commit `e65e9ed`): the three standard documents are `privacy_policy`, `t_and_c` and `cookie_policy`. An added document has its own table named after the document, with the same columns as `privacy_policy` (`category`, `title`, `clause`, `sort_order`, `is_seeded`, `is_active`, `created_at`, `updated_at`). The added document follows every rule for versions, kept copies (`legal/{document}/v{version}.html` in R2), publishing, the public page, the footer link, consent records (7-year retention) and go-live. Every document must be published before go-live. Each application states its added documents, seeds and acceptance points in its own design documents.
- **mb-3-cs:** unaffected; mb-3-cs keeps the three standard documents.
- **Mybizz Shop:** adds `returns_policy` and `delivery_policy` (section 4.3).

---

## 4. Mybizz Shop (`mb-4-ecom`)

### 4.1 Decisions

- **Name and price:** Mybizz Shop, £119 a month or £1,190 a year; assisted setup costs one month, once; no transaction fee, no add-ons.
- **Scope:** any goods except property; B2C and B2B. The shop is the shop; subscriptions belong to `mb-2-subs`, not to the shop.
- **Build:** a clone of mb-3-cs with the consulting and services part removed and the shop part added. The trade part may use the common part, never the reverse; no common table links to a trade table.
- **Medusa:** used only as a reference for the design; all Medusa material is removed from the repository.
- **Providers:** Stripe and PayPal for payments; Stripe Tax for tax by default; Sendcloud (UK/EU) and Shippo (USA/Canada) for couriers.
- **Tax method:** Stripe Tax, or the shop's own tax tables. Choosing own tables opens an undismissable Material 3 dialog with **Accept** only, linking to the legal responsibility acknowledgement. Mybizz is not a merchant of record and not a payment gateway.
- **Legal:** at onboarding the client chooses who the shop sells to (private, business or both); the Terms are governed by the client's own country's law; private customers get at least their own country's consumer protections from Mybizz-supplied rule sets (`consumer_rule_sets`).
- **Features also in scope:** credit accounts with a credit application form and invoices on payment terms; gift cards; product feeds to Google, Facebook and TikTok; Stripe and PayPal disputes with an evidence pack.
- **Parties terminology** in every document: Mybizz, Client, Team member, Customer (private or business), Provider. No pronouns.

### 4.2 Mybizz Shop Enterprise

- **Price:** £299 a month, fixed.
- **Includes:** a Hetzner `CCX33` server of the client's own (8 dedicated vCPU, 32 GB memory); an 8 GiB container with database connections sized to the shop; a private test copy of the shop on the same server (catalogue and settings, no customer data); every release on the same day as every other client, from the same release image.
- **Excludes:** custom features, ever.
- **Purpose:** a shop that is large all year. Not a remedy for a flash sale; App 5 raising container memory meets a short spike.
- **Cost and margin:** the server costs Mybizz about £139 a month with backups, leaving about £160 a month margin (a standard client leaves about £113).

### 4.3 Files (`mb-4-ecom-project-library`, latest commit `ea756b8`)

| File | Content |
|---|---|
| `docs-local/mb-4-ecom-concept.md` | New. Concept, price, market position, Enterprise with reasons and client pitch (section 7). |
| `docs-local/mb-4-ecom-architecture-report.md` | Moved here from `project-context/`; Hetzner hosting facts; Enterprise server set-up; flash-sale handling. |
| `docs-local/mb-4-ecom-commerce-feature-list.md` | F-S01 to F-S16; Parties table; what the shop uses from the common part. |
| `docs-local/mb-4-ecom-commerce-schema.md` | 41 tables in 14 groups, including `returns_policy` and `delivery_policy` (section 14). |
| `docs-local/mb-4-ecom-commerce-lifecycles.md` | Lifecycles 1 to 14. |
| `README.md`, `.gitignore` | Updated; `project-context/` Medusa material deleted. |

`project-library-global/specifications-global/spec-client-instance-hosting.md` (commit `c779e30`): the cost table has a row for the dedicated `CCX33` at €166.69 / £139.02 a month per Enterprise client.

---

## 5. PDLF State

- `mb-3-cs` app1: Steps 17 to 22 complete; next is Step 23 (design review). Section 1 must be done first.
- `pdlf-todo.md` section G4 (after the C22 close-out): items 1 to 3 (marketing-plan links and the brand statement in `mb-3-cs-concept.md` and `brand-profile.md`) and item 4 (corrected by section 1 of this report) are now due.

---

## 6. Outside the Repositories

- **Anthropic API key:** renewed on 2026-11-25. The key now lives only in `~/.secrets/env` (loaded by `~/.bashrc` line 133); the old `export` line in `~/.bashrc` was deleted. The new key was tested and accepted (HTTP 200, key ending `RAAA`). Clearing old-key lines from `~/.bash_history` and `~/backups/bashrc-2026-10-13` was given to David; the result was not reported back. Claude Code signs in with David's subscription and was not affected. `~/ai-influencer` is to be removed by David.
- **Auto mode:** David does not approve auto mode. Still to do: set every connector tool to ask for approval in claude.ai, and add `"permissions": {"disableAutoMode": "disable"}` to `~/.claude/settings.json` in WSL (read the current file first; send a complete replacement).

---

*End of handover*
