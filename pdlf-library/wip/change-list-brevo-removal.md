---
title: "change-list-brevo-removal"
updated: "2026-12-12"
doc-id: "mb-a4050c8d"
---
# Change List — Removing Brevo From the Documentation

## Purpose

Amazon SES replaced Brevo. Every document names Amazon SES only. The one file that holds Brevo code, `mb-3-cs-app1/server_code/server_marketing/brevo_campaigns_integration.py`, is deleted at ticket 29 of the CS build; the documents that order that deletion keep naming the file until it is gone.

## Rule applied

1. The ADR file `adr-brevo-email-and-crm.md` is renamed `adr-amazon-ses-email-and-crm.md`. Its `doc-id` (`mb-9399478f`) stays.
2. Every link and mention of `adr-brevo-email-and-crm` or `brevo-email-and-crm` becomes `adr-amazon-ses-email-and-crm` or `amazon-ses-email-and-crm`.
3. A sentence that names Brevo as a forbidden service says instead "no other email service or outside CRM".
4. A sentence that names the Brevo code file to delete keeps the file name.
5. Not changed: build records (`pdlf-outputs\`, `output\`), session notes (`mybizz-config-docs\sessions\`), working files (`wip\`) and `design-doc-first-concept.md`, which PDLF writes once and never overwrites.

## Changes

| # | File | Change |
|---|---|---|
| 1 | `project-library-global\adr-global\adr-brevo-email-and-crm.md` | Renamed `adr-amazon-ses-email-and-crm.md`; `title` becomes `adr-amazon-ses-email-and-crm`; the status line becomes "Status: Accepted"; decision 4 becomes "**No other email service or outside CRM is used.** Any reference to one in a document, rule or code is an error and is corrected." |
| 2 | `project-library-global\adr-global\adr-single-contacts-table.md` | Link renamed (rule 2) |
| 3 | `project-library-global\policy-global\pol-common-aspects-for-mybizz-anvil-applications.md` | Link renamed |
| 4 | `project-library-global\security-global\cloud\sec-email-service-trust-boundary.md` | Three links renamed |
| 5 | `project-library-global\security-global\cloud\sec-regulatory-compliance-cloud-processors.md` | Two links renamed |
| 6 | `project-library-global\specifications-global\spec-client-activation-runbook.md` | Link renamed |
| 7 | `project-library-global\specifications-global\spec-integration.md` | Link renamed |
| 8 | `project-library-global\specifications-global\spec-mastertemplate-notification-system.md` | Link renamed |
| 9 | `project-library-global\specifications-global\spec-nomenclature.md` | The ADR file example becomes `adr-amazon-ses-email-and-crm.md` |
| 10 | `project-library-global\specifications-global\spec-onboarding-implementation-plan.md` | Link renamed |
| 11 | `project-library-global\specifications-global\spec-vault-system.md` | Link renamed |
| 12 | `project-library-global\test-suite\ts-conformance-checks.md` | Row IN-09: "no Brevo or Zoho" becomes "no other email service or outside CRM"; link renamed |
| 13 | `mb-4-ecom-project-library\docs-local\mb-4-ecom-architecture-report.md` | Row "Notifications": "Anvil email and Brevo" becomes "Amazon SES; Anvil's system email through SES" |
| 14 | `mb-3-cs-project-library\docs-local\schema-migration-log.md` | Row of 2026-11-01: "the Brevo columns" becomes "the former sender columns" |
| 15 | `mb-3-cs-project-library\docs-local\design\app1\design-doc.md` | Every `brevo-email-and-crm` becomes `amazon-ses-email-and-crm`; "SES not Brevo" and "never Brevo" become "SES, no other email service"; "(no Brevo — ADR …)" becomes "(no outside email service — ADR `amazon-ses-email-and-crm`)"; the module file name `brevo_campaigns_integration.py` and decision C1 stay (rule 4) |
| 16 | `mb-3-cs-project-library\docs-local\design\app1\threat-model.md` | "never Brevo" becomes "no other email service"; "the document's Brevo wording is corrected after Step 15 and" is removed; ADR name renamed |
| 17 | `mb-3-cs-project-library\pdlf-tickets\app1\04-integration-seams.md` | B4: "never Brevo" becomes "no other email service"; the module deletion sentence stays |
| 18 | `mb-3-cs-project-library\pdlf-tickets\app1\29-f18-email-team-inbox.md` | ADR name renamed; "Brevo and Zoho are errors" becomes "no other email service or outside CRM"; B4 as row 17; the C1 deletion line stays |
| 19 | `mb-3-cs-app1\theme\assets\docs\app1\mb-3-cs-explainer.md` (code repository, committed by David with App 1) | ADR name renamed |

## Check after the change

`grep -rni brevo` over the same folders finds only: the code file itself, decision C1 and the deletion lines of tickets 04 and 29, `design-doc-first-concept.md`, build records and session notes.
