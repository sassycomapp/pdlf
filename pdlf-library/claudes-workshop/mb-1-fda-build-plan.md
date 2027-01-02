---
title: "mb-1-fda-build-plan"
doc-id: "mb-867ac994"
updated: "2027-01-02"
type: system
tags: ["PDLF"]
aliases: ["mb-867ac994"]
---
# Mybizz-FDA: Build Plan

**Goal:** Mybizz-FDA App 1 built, tested and ready for release (the end of Step 41) by 18 January 2027. Building starts after the allowance resets on 4 January at 20:00 (SAST). The date is a target; group 1 shows whether it holds.

**Nothing is scoped again.** The specifications, the 41 tickets, the 55 tables, the access rules and the screen requirements stand as they are. A gap is put to David only when it is a question of intent.

**Launch is not part of this plan.** It waits for App 3 and for Mgmt.

**Agreed** by David on 1 January 2027. The consents in section 3 are still asked one by one.

## 1. The way of working

| Subject | How it is done |
|---|---|
| Unit of work | A group of tickets, not a ticket. Seven rounds of Step 35 in place of 41 |
| Before a group | The Librarian fills the `librarian` folders of all its tickets. Claude reads only those folders, and asks the Librarian for what is missing |
| Inside a group | Every ticket is built test-first, in build order: server code, form, wiring, its own tests |
| Once for each group | Code review, security review, one pass in the browser as every role, an accessibility check, each screen compared with its approved picture, corrections, the whole test suite, one report, one inspection and lock by the QC |
| The group report | Lists each test that Step 35 and the test plan name, as passed, failed or not applicable, with the reason, and shows how much of the code the tests reach. The tool `coverage` measures this; it is installed only after David's yes |
| Extra security look | Sign-in (05, 06), the Vault (09), data export (36) and data requests (37) each get their own security review as soon as they are built |
| Never dropped | Tests first, access rules on every server function, no secret in the code, the theme, five languages, the QC |
| Left out | Separate receipts, reports, locks and browser passes for each ticket |
| Leaving PDLF's path | Said to David in plain words, with the reason |

A group runs under one name: `1-group` to `7-group`. The lock takes only a name that starts with a digit, so `group-1` is refused. Proved on a throwaway ledger on 2 January 2027 with `test_group_lock.py`, in this folder: two groups were started, inspected and locked one after the other, and the database accepted the gate of a group. The gate command itself was not run, because only David runs it.

The step progress log and the devlog show a group through its tickets: each ticket of a locked group counts as done. `pdlf-task.py` and `pdlf-devlog.py` do this; David installed them on 2 January 2027.

## 2. The order of work

| Part | Work | Result |
|---|---|---|
| A | Correct the known faults of the theme that the design review found: names and touch size of icon buttons, the menu on narrow screens, the empty drawer, the top app bar | Every screen stands on a sound theme |
| B | Review the remaining 49 forms and 2 web pages in one pass, and correct them directly (Steps 23 and 26) | Screens ready to build |
| **Stop 1** | **David answers the questions of intent and approves the screens** | The structure may start |
| C | Plan the modules and create the empty structure, with one audit (Steps 31 to 34) | The app's skeleton. David runs one gate command, and building may start |
| D | Group 1, tickets 01 to 06: sign in, second factor, users, languages, tooltips, help videos | The first working app |
| **Stop 2** | **David tries group 1; the measured speed and allowance are shown** | The pace is decided |
| E | Groups 2 to 7, one after the other | The complete app |
| F | Release readiness (Step 41): every flow, security, speed, release notes | Ready for release |
| **Stop 3** | **David tries the whole app** | Mybizz-FDA waits for its launch |

PDLF lets a group start only when David has passed the gate of the group before it, and Step 41 only after the last gate. Going on from group 2 to Step 41 without these stops therefore needs David's consent at Stop 2; the gates are then run together at Stop 3. Without that consent David runs one gate command after each group.

After each of groups 2 to 7 David gets a note of a few lines. David may try the group; the work does not wait for that.

| Group | Tickets | What can be tried |
|---|---|---|
| 1 | 01 to 06 | Sign in, invite a team member, change language, tooltips, audit trail |
| 2 | 07 to 11 | Business profile, colours, the Vault |
| 3 | 12 to 16 | Contacts, leads, import, services, availability, policies |
| 4 | 17 to 21 | Public booking, emails, calendar, reminders |
| 5 | 22 to 28 | Enquiry, drafted reply, approval, booking from the reply, follow-up |
| 6 | 29 to 33 | Email, webchat, voice, WhatsApp, SMS |
| 7 | 34 to 41 | Dashboard, help, export, erasing a person, plan, setup wizard |

## 3. What David does

| When | What |
|---|---|
| Before 4 January | The offline backup |
| Before the theme, the empty structure, group 1, and groups 2 to 7 | Give or refuse consent. No application is altered without it |
| Stop 1 | Look at the list of screens, answer questions of intent, run one gate command; a second one follows when the structure is ready |
| Stop 2 | Make an own account, try group 1, run one gate command, decide the pace, and decide whether the other gates may wait to the end |
| Stop 3 | Try the whole app, run the last gate commands |
| In between | Questions of intent in the Projects-Global session; rare clicks in the Anvil editor, each given step by step |

Permission cards cannot be ruled out. The cause of each one is removed as it appears.

## 4. Outside services

Every service is first built against a simulated one, so no account holds up the build.

| Service | Used for | Needed for the build | Start |
|---|---|---|---|
| Meta (WhatsApp) | WhatsApp, ticket 32 | No: built in full and switched off | After Mybizz-Live Ltd is registered, as the business plan sets out |
| Google | Calendar, ticket 21 | No | After Mgmt is published: Google asks for a video of the working calendar connection. In the sheet `mgmt-Planner` |
| Amazon SES, S3, SNS, SQS | Email, tickets 17 and 29 | For a real test of email | Ready: Amazon granted access for real sending on 2 January 2027. No monthly fee; email is paid for by the number sent |
| Cloudflare R2 | Storage and backups, ticket 11 | For a real test of storage | During group 2 |
| OpenRouter | AI replies, tickets 22 to 24 | For a real test of replies; any cost is stated in pounds first | During group 4 |
| SMSGate | SMS, ticket 33 | For a real test; needs an Android phone | During group 5 |
| Mgmt | Voice, WhatsApp relay, Google sign-in, plan and billing | Simulated, because Mgmt is not built | Not now |

Which of these accounts David already has is checked with David before Stop 1. What Mgmt supplies can only be proved for real once Mgmt exists.

## 5. Measuring group 1

Before and after group 1 these are noted: hours worked, the share of the weekly allowance used, faults found by the reviews, and permission cards.

| Result | Decision |
|---|---|
| The other 35 tickets fit the allowance left to 18 January | Go on as planned |
| They do not fit | David chooses: a later date, or a larger Claude plan. The price in pounds is looked up then |
| The reviews find many faults | The way of building is corrected before group 2 |

## 6. Risks

| Risk | Answer |
|---|---|
| The allowance runs out | The work is saved after every ticket and resumes from there |
| A fault in an early group spreads | The whole test suite runs after every group |
| David sees groups 2 to 7 late | The note after each group says what to try, so David can look at any time |
| PDLF, the lock or Cupcake refuses the group way | Proved on a test ledger first; a program that must change is given to David to install |
| The computer is off or the app is closed | The work pauses and resumes; nothing is lost |

## Links

- **Uses:** [[[pdlf:app-factory/phase-e-build-and-verify/e35-reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-reference.md) (the activities of a ticket); [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (the order of steps and gates).
- **Topics:** PDLF.
