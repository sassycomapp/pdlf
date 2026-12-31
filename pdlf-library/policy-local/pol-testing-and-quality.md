---
title: "pol-testing-and-quality"
doc-id: "mb-6296454f"
updated: "2027-01-01"
type: policy
tags: ["PDLF", "testing"]
aliases: ["mb-6296454f"]
---
# PDLF Policy — Testing and Quality

**Binding.** The agent complies from Step 35 (the build loop) to Step 39 (triage) and the `build-verified` gate. No exceptions without a deviation the developer decides.

How every application is tested is set by the test suite, [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md), and by [[[default:policy-global/pol-testing-and-quality|Policy — Testing and Quality]]](C:/dev/project-library-global/policy-global/pol-testing-and-quality.md): the order of the levels, the local runtime, the two connections, the backups around hosted runs, sign-off and the findings files. This policy holds only what PDLF adds: the order in which the build loop runs its steps.

---

## What

### A ticket

A ticket is one feature, or a group of its parts: small enough to go from Step 35 to Step 38A in one session, and testable on its own. A feature with more than about eight forms is split along its parts.

### The loop for each ticket

| Step | What it does |
|---|---|
| 35 | Build the ticket test-first; Levels 0 to 2 of the test suite, then the browser check. |
| 35A | Broader test coverage and supply-chain checks. |
| 40 | Architecture scan: a read-only report, when the ticket added or changed a module. |
| 40B | The clear improvements inside the planned modules. |
| 36 | Design check against the approved screens. |
| 37 | Code review and security review. |
| 38 | Functional and regression testing (Level 3), report only. |
| 38A | Server-package check, when the packages changed. |
| 39 | Triage, the fix round, and the `build-verified` gate. |

How one ticket runs as one session, and how a group of tickets is reviewed, is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), The Ticket Run.

### Committed before it is reviewed or tested

Nothing is reviewed or tested on hosted App 1 before it is committed. The agent saves it with `pdlf-commit.sh`, the ticket's name as the message. Steps 36 to 38 begin by checking that the app is clean and level with GitHub.

### Reviews and corrections

A review runs with the skill the step names, the QC inspects the finished work, and a failure is corrected at once or in a fix round, as [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), The Reviews of a Ticket and Corrections and the Fix Round, sets out.

### Signing in

The agent signs in to hosted App 1 and to a test client instance only through `ts_signin.py`, which makes the `TEST_` users and saves each signed-in session. The agent never sees a password or a code. In each step that signs in, the agent makes and removes its own `TEST_` users, and never touches David's own accounts.

### Sign-off by group

Tickets are built one at a time. The next ticket of a group enters Step 35 when the one before it has passed every review and test and has no finding open. David signs off the features of a group together, at the gate in Step 39. The next group starts only after every ticket of this one has passed.

---

## Why

A fix that ships without a retest can break what the reviews had just passed. Running Steps 36 to 38 after Step 40B, retesting every fix round, and placing the gate after them means nothing reaches the gate unverified. One ticket at a time, each proven before the next, keeps a known-good baseline, so a later fault can be traced to what came after it. A group gives David something whole to try, and is small enough that a wrong direction is seen early.

---

## Where

Steps 35 to 40B and the `build-verified` gate. PDLF's own orchestration is tested with [[[pdlf:pdlf-library/templates-local/chk-pdlf-self-test|PDLF Self-Test Checklist]]](C:/pdlf/pdlf-library/templates-local/chk-pdlf-self-test.md).

## Links

- **Uses:** [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how testing is done); [[[default:policy-global/pol-testing-and-quality]]](C:/dev/project-library-global/policy-global/pol-testing-and-quality.md) (the global policy); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (step execution); [[[pdlf:pdlf-library/templates-local/chk-pdlf-self-test]]](C:/pdlf/pdlf-library/templates-local/chk-pdlf-self-test.md) (self test).
- **Topics:** PDLF; testing.
