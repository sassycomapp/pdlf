---
title: "pdlf-testing-explainer"
updated: "2027-01-01"
doc-id: "mb-2bb4ba8f"
type: system
tags: ["PDLF", "testing"]
aliases: ["mb-2bb4ba8f"]
---
# PDLF Testing — How It Works

This document explains how PDLF tests the applications it builds. The tests are defined in the test suite, `C:\dev\project-library-global\test-suite\`; how testing is done is in [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md). Where the two disagree, the test suite is right and this document is corrected.

## 1. What testing proves

Every Mybizz application must be secure, work fully, keep its data intact and obey Mybizz's rules. Testing proves this step by step, with saved evidence, never with an agent's word.

Every application is designed and reviewed against OWASP ASVS 5.0 Level 2 principles, meets every further Level 3 requirement that costs no money and does not make sign-in harder, and applies the sign-in checks on time, place and device (ASVS 8.1.3, 8.1.4, 8.2.4) to payment, administration, financial-record and high-value transaction paths. Each Level 3 requirement, where it applies and every exception are recorded in the test suite's Level 3 register. Mybizz never claims to be "ASVS certified", because ASVS has no certification. The Level 3 controls are: phishing-resistant sign-in for owners, a detailed audit trail of money and access changes, separation of customers, client staff and Mybizz administration, an independent penetration test once income covers it, then yearly, and secure development controls. The evidence answers a business customer's questions on SOC 2 Type II readiness, PCI DSS SAQ A and GDPR.

## 2. The parts

| Part | Where | What it does |
|---|---|---|
| The test suite | `project-library-global\test-suite\` | The method, the catalogue of application tests, the conformance checks, the rule soundness register, the tools and the templates. It serves every Mybizz application |
| PDLF's process tests | [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests\|Spec: PDLF Process Tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md) | The PR tests that prove PDLF ran each step correctly and its records are true |
| Each step's test specification | `{step}-test-spec.md` | Names the catalogue tests the step runs and what happens on failure |
| Each app's tests | `tests\` in each app's repository | The app's own logic, integration and security tests, built from the templates and its test plan |
| PDLF's testing policy | [[[pdlf:pdlf-library/policy-local/pol-testing-and-quality\|Policy: Testing and Quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md) | Binds the ticket: its order, sign-off and findings files |
| The evidence | `pdlf-outputs\{step}\` in the project library | The saved output of every test; receipts take their counts from it |

## 3. Where tests run

App 1 has one database, and Mybizz uses no test environment. Tests therefore run first on the Anvil App Server on the developer's computer, starting from an empty database each time, so nothing live is touched and attacks can be tried freely. Only what needs Anvil's hosted service (sign-up emails, real webhooks, scheduled tasks, headers) is tested on hosted App 1, with `TEST_` data that is removed afterwards. Access rules are always proven by signing in as each role through a client connection. The release image is tested on the developer's computer and on the test client instance. Once Mgmt is live, new versions of Mgmt are tested only on the developer's computer, so a test never touches real clients' records.

## 4. How each phase is tested

- **Phase A:** the orchestrator refuses unapproved gates and missing dependencies; each entry starts healthy.
- **Phase B:** the test environment works, and the plans are complete: measurable success, data and law settled, test plan, access matrix and threat model written.
- **Phase C:** the schema matches the design and obeys the data rules; tickets carry their tests; the design system is readable, and every screen requirement is complete and makes full use of the theme.
- **Phase D:** forms obey the UI rules; at Step 34 the skeleton passes every static check and implements the threat model before any code is written.
- **Phase E:** each ticket is built test-first and proven through logic, integration, access, attack and browser tests, reviewed, inspected by the QC, and signed off by the developer at the gate.
- **Phase F:** the release is proven, backed up and reversible; the test client instance is checked; health is watched; every escaped fault becomes a test.
- **Phase G:** the platform refuses what it should; the release image is signed; a client can be restored, rolled back and exported.

## 5. When a test fails

- At Step 35, a failure while building is corrected at once, with its cause found first.
- The findings of the reviews are corrected together before the browser is opened, and those of the browser before the last run of the whole suite. Each correction gets a test that fails first, and only what changed is looked at again.
- A failure at Step 41 or later is corrected through the build steps with a new correction ticket, never by changing a release.
- No gate passes while a finding is open. No test is made easier to pass.

## 6. What has to happen

1. The first product that enters PDLF proves the suite: each step proves its own tests as the run reaches it. No other application relies on the suite before then.
2. Any rule found contradictory, out of date or unsafe is entered in [[[default:test-suite/ts-rule-soundness-register]]](C:/dev/project-library-global/test-suite/ts-rule-soundness-register.md), corrected at its source with the developer's approval, and then removed from the register.

## Why it works this way

- **Level 2 with selected Level 3,** because the costliest failures (a stolen owner account, a forged payment, an unrecorded change to money) get extra protection and the rest gets the standard level.
- **Local first,** because App 1 has no test database and attacks must never hit a hosted service.
- **Saved evidence,** because a claimed pass proves nothing, and because evidence kept over time is what audits and customers ask for.
- **One catalogue,** because a test used at many steps must be the same test everywhere.

## Links

- **Uses:** [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (the test method); [[[default:test-suite/ts-rule-soundness-register]]](C:/dev/project-library-global/test-suite/ts-rule-soundness-register.md) (unsound rules); [[[pdlf:pdlf-library/policy-local/pol-testing-and-quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md) (the binding rule); [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md) (process tests).
- **Topics:** PDLF; testing.
