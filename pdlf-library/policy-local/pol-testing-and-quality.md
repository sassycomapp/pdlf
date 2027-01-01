---
title: "pol-testing-and-quality"
doc-id: "mb-6296454f"
updated: "2027-01-01"
type: policy
tags: ["PDLF", "testing"]
aliases: ["mb-6296454f"]
---
# PDLF Policy — Testing and Quality

**Binding.** The agent complies in Step 35 (Build Tickets), up to and including the `build-verified` gate. No exceptions without a deviation the developer decides.

How every application is tested is set by the test suite, [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md), and by [[[default:policy-global/pol-testing-and-quality|Policy — Testing and Quality]]](C:/dev/project-library-global/policy-global/pol-testing-and-quality.md): the order of the levels, the local runtime, the two connections, the backups around hosted runs, sign-off and the findings files. This policy holds only what PDLF adds: the order in which a ticket is built, reviewed and tried.

---

## What

### A ticket

A ticket is one feature, or a group of its parts: small enough to be built and proven in Step 35 in one session, and testable on its own. A feature with more than about eight forms is split along its parts.

### The order of a ticket

| Activities of Step 35 | What they do |
|---|---|
| 1 to 6 | Build the ticket test-first, at Levels 0 to 2 of the test suite. |
| 7 to 13 | Test more widely, tidy the code, run the whole suite, and check changed packages. |
| 14 to 17 | Review the code and its security, and correct what is found. |
| 18 to 22 | Level 3: the look, the use and the speed of the screens, in one pass in the browser. |
| 23 to 27 | Correct what is found, run the last checks, and lock the ticket. |
| 28 to 30 | The group review and the `build-verified` gate. |

The activities are in [[[pdlf:app-factory/phase-e-build-and-verify/e35-reference|Step 35 Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-reference.md). How a ticket runs is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), The Ticket Run.

### Committed before it is reviewed or tested

Nothing is reviewed or tested on hosted App 1 before it is committed. The agent saves it with `pdlf-commit.sh`, the ticket's name as the message. The reviews begin only after the save says that the app is level with GitHub.

### Reviews and corrections

A review runs with the skill the activity names, the QC inspects the finished work, and a finding is corrected inside the step, as [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), The Reviews of a Ticket and Corrections, sets out.

### Signing in

The agent signs in to hosted App 1 and to a test client instance only through `ts_signin.py`, which makes the `TEST_` users and saves each signed-in session. The agent never sees a password or a code. In each step that signs in, the agent makes and removes its own `TEST_` users, and never touches David's own accounts.

### Sign-off by group

Tickets are built one at a time. The next ticket of a group enters Step 35 when the one before it has passed every review and test and has no finding open. David signs off the features of a group together, at the gate in Step 35. The next group starts only after every ticket of this one has passed.

---

## Why

A fix that ships without a retest can break what the reviews had just passed. Reviewing the code after it is tidied, trying the screens after the code is corrected, looking again at everything a correction changed, and running the whole suite at the end means nothing reaches the gate unverified. One ticket at a time, each proven before the next, keeps a known-good baseline, so a later fault can be traced to what came after it. A group gives David something whole to try, and is small enough that a wrong direction is seen early.

---

## Where

Step 35 and the `build-verified` gate. PDLF's own orchestration is tested with [[[pdlf:pdlf-library/templates-local/chk-pdlf-self-test|PDLF Self-Test Checklist]]](C:/pdlf/pdlf-library/templates-local/chk-pdlf-self-test.md).

## Links

- **Uses:** [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how testing is done); [[[default:policy-global/pol-testing-and-quality]]](C:/dev/project-library-global/policy-global/pol-testing-and-quality.md) (the global policy); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (step execution); [[[pdlf:pdlf-library/templates-local/chk-pdlf-self-test]]](C:/pdlf/pdlf-library/templates-local/chk-pdlf-self-test.md) (self test).
- **Topics:** PDLF; testing.
