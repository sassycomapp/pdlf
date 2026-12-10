---
title: "handover-2026-11-25-currency-shop-clause-builder"
updated: "2026-12-10"
doc-id: "mb-95d434b9"
---
# Handover — Currency, Shop and Clause Builder

**For:** Claude in the PDLF session.
**Source session:** https://claude.ai/code/session_01SHsGsHyMjmVSqkCKqpNsgC (read it for detail where this report is not enough).
**Rule for the reader:** every decision below is final and approved by David. Apply each one exactly. Confirm every file state with a read-only check before changing anything.


---

## 1. Currency (all Mybizz applications)

### 1.1 The rule (final)

1. **System currency:** the tax currency of the country in which the client operates. The client nominates that country at onboarding; its tax currency becomes the system currency. It is fixed once confirmed. It is the currency of the books, reports and tax returns.
2. **Prices:** the client prices every product or service in the system currency.
3. **Storefront currency:** the client selects one of three settings: sell only in the system currency; sell in one nominated currency; or sell in the currency of the customer's region. The settings are in the Storefront Currency settings of the dashboard and are governed by role-based access control (Owner and Manager).
4. **Stripe-approved currencies:** every currency offered to a customer is a currency that Stripe supports.
5. **Books:** each sale is recorded at the system-currency amount Stripe pays out to the client.
6. **Refunds:** paid in the currency the customer paid in.

The term is **display currency**. Local-currency tables and per-market price tables do not exist.

### 1.2 Data design (common part)

- `system_amount` on payments and invoices: the system-currency amount from Stripe's balance transaction.
- `currency` on bookings, orders and quotes: the currency the customer paid in.
- `exchange_rates`: the daily official rate used to convert system prices into the displayed currency.

### 1.3 Where the rule is recorded

- `project-library-global/adr-global/adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md`: the authoritative statement of the rule.
- `adr-onboarding-finality`, `adr-onboarding-vs-settings-boundary`, `pol-common-aspects-for-mybizz-anvil-applications`, `spec-integration`, `spec-nomenclature`, `spec-onboarding-implementation-plan`, `spec-accounting-implementation`, the test suite and the global document standards.
- Every application project library: schema, feature list, glossary, design documents and screen requirements.
- Stripe's currency support: `docs-platform/stripe-operations.md`.

### 1.4 Schema migration

The mb-3-cs migration of 2026-12-08 (`schema-migration-log.md`) is recorded but not applied to `anvil.yaml`. David applies it through the `anvil-yaml` skill and Resolve.

---

## 2. Currency in the project template

The currency rule is part of the **common part** that every application takes from the master template. The `project-template` repository holds no currency material. When the common part is built, the master template carries the Storefront Currency settings and the columns of section 1.2.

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
- **Providers:** Stripe for payments; Stripe Tax for tax by default; Sendcloud (UK/EU) and Shippo (USA/Canada) for couriers.
- **Tax method:** Stripe Tax, or the shop's own tax tables. Choosing own tables opens an undismissable Material 3 dialog with **Accept** only, linking to the legal responsibility acknowledgement. Mybizz is not a merchant of record and not a payment gateway.
- **Legal:** at onboarding the client chooses who the shop sells to (private, business or both); the Terms are governed by the client's own country's law; private customers get at least their own country's consumer protections from Mybizz-supplied rule sets (`consumer_rule_sets`).
- **Features also in scope:** credit accounts with a credit application form and invoices on payment terms; gift cards; product feeds to Google, Facebook and TikTok; Stripe disputes with an evidence pack.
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
| `project-library-global/docs-platform/authoritative-schema.md`, sections 13 to 26 | 41 tables in 14 groups, including `returns_policy` and `delivery_policy` (section 14). |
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
