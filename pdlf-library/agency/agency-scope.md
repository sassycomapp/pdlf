---
title: "agency-scope"
updated: "2026-12-30"
doc-id: "mb-93eaa820"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-93eaa820"]
---
# Agency: Scope

## Intent

The Agency is a team of four agents that carries Mybizz work through the PDLF, correctly and without supervision, from the developer's intent to a result that meets it.

The developer gives intent, direction and approvals, and nothing technical. Every agent has the exact rule in front of it at the moment it needs that rule. No agent judges its own work. What must never happen is refused by the system, not left to an agent's good behaviour.

**Credo:** simple, secure, robust, fit for purpose.

**Ethic:** one fact, one home.

## The problem it solves

1. **Too much to hold.** A PDLF step is governed by more text than an agent can keep in its memory. What it read earlier is lost or blurred when the memory fills.
2. **Scattered sources.** The rules lie in many documents across three places that work together: `C:\mybizz`, the operating system; `C:\pdlf`, the development environment; `C:\dev`, the project data.
3. **Weak self-governance.** Claude reads instructions and does not reliably follow them, `CLAUDE.md` and `AGENTS.md` included. It then reports the work as finished.

More instructions do not cure this. Separate duties, exact information and controls outside the agent do.

## The solution

| Part | What it does | Scope |
|---|---|---|
| Controller | Speaks with the developer; directs the other agents; divides each step into tasks; corrects the system | [[[pdlf:pdlf-library/agency/agents/controller/controller-scope]]](C:/pdlf/pdlf-library/agency/agents/controller/controller-scope.md) |
| Librarian | Keeps the knowledge graph; supplies exact text with its address | [[[pdlf:pdlf-library/agency/agents/librarian/librarian-scope]]](C:/pdlf/pdlf-library/agency/agents/librarian/librarian-scope.md) |
| Orchestrator | Runs the steps of the PDLF; gives each task to a subagent; keeps the record | [[[pdlf:pdlf-library/agency/agents/orchestrator/orchestrator-scope]]](C:/pdlf/pdlf-library/agency/agents/orchestrator/orchestrator-scope.md) |
| QC | States what the work must meet; inspects it; alone releases it | [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md) |
| Subagents | Do the tasks, one task each, with the information supplied | [[[pdlf:pdlf-library/agency/agents/orchestrator/orchestrator-scope]]](C:/pdlf/pdlf-library/agency/agents/orchestrator/orchestrator-scope.md) |
| Personal Knowledge Graph | Leads to every document and rule. It is never the source | Below |
| Cupcake | Refuses a forbidden action before it happens | Below |
| The lock | Refuses to close a task that the QC has not passed. Its purpose is set out in [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md), The lock | [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md) |

Each agent's duties, limits, skills and measures are in its own scope and nowhere else. The lines of command and the flow of a step are drawn in `C:\pdlf\pdlf-library\agency\agency-maps.xlsx`.

## Lines of command

| Agent | Reports to | Commands | Exchanges information with |
|---|---|---|---|
| Controller | The developer | Orchestrator, Librarian, QC | All three |
| Orchestrator | Controller | Subagents | Librarian, QC |
| Librarian | Controller | None | Orchestrator, QC |
| QC | Controller | None. Its findings bind the Orchestrator | Orchestrator, Librarian |
| Subagent | Orchestrator | Its own helpers | Orchestrator |

The developer speaks only with the Controller. A gate is approved by the developer and by nobody else.

## How a task runs

1. The Controller divides the step into tasks.
2. The Orchestrator states the task and its output to the Librarian.
3. The Librarian supplies one extract: every governing passage, word for word, each with its address.
4. The QC writes the acceptance criteria, from the extract and the developer's approved intent.
5. The Orchestrator gives the task, the extract and the criteria to a subagent.
6. The subagent does the task. A further question goes through the Orchestrator to the Librarian.
7. A program checks the evidence; then the QC inspects the finished work itself.
8. Findings go back to the same subagent, in one list. The QC inspects the corrections.
9. The QC closes the lock on the task.
10. The Librarian brings the knowledge graph level with what the task created or changed.

A task without fault is inspected once. The Orchestrator then takes the next task, or closes the step and reports to the Controller.

## The Personal Knowledge Graph

The graph is one layer over all documentation repositories, kept by an agent after the pattern of Karpathy's "LLM wiki". Knowledge is kept centrally and fetched on demand. Agents use their memory to think, not to store rules.

| Part | What it gives |
|---|---|
| The documents | The facts. Every answer is opened here |
| Front matter, kinds of link and topics | Identity, relationships and subjects, as [[[default:adr-global/adr-document-frontmatter-and-identity]]](C:/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md) sets them. An addition is made in that standard first, by the developer's decision |
| Catalogue | One entry for every document, built by program and proved by count. It lists the documents by topic across all repositories |
| `docmap.md` and `sysmap.md` | Where every folder is; what every PDLF step uses |
| GBrain | Search by meaning, and the links in both directions |

The Mybizz documents are finite, so completeness is a requirement and is proved by counting. A question that no document answers gets the answer "no source".

## What holds the rules

| A rule about | Is held by | Example |
|---|---|---|
| One action | Cupcake, which refuses it | The QC edits the work it inspects |
| A record | The lock in the ledger, which refuses it | A task is closed without inspection |
| Quality and sense | The QC, which returns the work | A screen allows what the rules forbid |
| How work is done | The skill of the agent that does it | The form of a findings list |

- Cupcake governs hard compliance. Skills govern what to do and how to do it.
- A limit in an agent's scope counts only when the system refuses to break it. Each one is proved by a test that tries.
- A rule that no longer serves its purpose is corrected or removed.
- Rule sources are in `C:\dev\project-library-global\rules-cupcake-global\`. The developer has them compiled and tested with `mb-compile-rules`.

## What exists and what is to be made

| Part | Exists | To be made |
|---|---|---|
| Scopes and maps | The four scopes, the two maps and the list of 23 skills, all approved | Nothing |
| Knowledge graph | Links and topics in the documents; `docmap.md`; `sysmap.md`; GBrain; `reading-list.py`; `map-links.py`; the catalogue, `catalogue.py`; the check of an extract, `extract.py` | Nothing |
| Skills | `mb-project-docs`, `mb-sysdoc-creator`, `mb-submit-memory`, `pdlf-init`, `mb-sentinel-review`, `mb-compile-rules`, `mb-catalogue`, `mb-extract`, `mb-map-keeper` | The other 14. `pdlf-init` is also adapted to the Agency |
| Agents | `librarian` | `controller`, `orchestrator`, `qc` |
| Lock | In the ledger, with two separate passes | One pass, given by the QC |
| Cupcake | The program, connected to Claude Code; 27 rule sources; 18 rules in force, tested | The other 9 rules, compiled when the agents are installed |
| PDLF documents | Each duty is named with its agent | Written throughout for the four agents, with full reading replaced by the extract |

What each agent needs before it can start is listed at the end of its scope.

## Order of the work

| No. | Work | Finished when |
|---|---|---|
| 1 | Prove the structure with four empty agents: the Controller as the session, agents that start agents, and Cupcake recognising which agent acts | Each line of command works on the PC, and one forbidden action of each agent is refused |
| 2 | Cupcake for Claude Code | Every rule in use has refused its forbidden action and allowed its permitted one |
| 3 | The catalogue and the Librarian | The count equals the disk, and tests T2 and T3 below pass on sample requests |
| 4 | The lock and `pdlf-task.py` | The tests of the lock pass on a test database, then on the ledger |
| 5 | The Controller, the Orchestrator and the QC, with their skills, and the PDLF documents | Every skill has been run once on test material |
| 6 | The proof of concept | Its decision, below |

Work 1 comes first because everything after it rests on it. If the structure does not hold, the design changes before anything is built on it.

## Risks and controls

| No. | Risk | Control |
|---|---|---|
| R1 | An agent does not know that a rule exists, so does not ask | The Librarian works from the task, not from a list of documents. The QC names any governing rule that is missing before the work starts |
| R2 | A missing link hides a document | The catalogue is built from the disk, not from the links. Each missing link found is added |
| R3 | Retrieval is slow. GBrain queries have taken 20 to 161 seconds | The catalogue gives the address at once. GBrain is asked only for what the catalogue does not settle |
| R4 | GBrain is out of date or unavailable | GBrain gives an address only; the text comes from the file. The catalogue and the links work without it |
| R5 | The Librarian answers from memory or paraphrases a rule | A program compares every passage with its source, word for word |
| R6 | Reading only moves from the subagent to the Librarian | The reading of all agents is counted together |
| R7 | Two sources disagree | The order of authority of the documents decides, and the Controller corrects the wrong one. Only a question of intent goes to the developer |
| R8 | An agent ignores the rules | Cupcake or the lock refuses. What neither can test, the QC inspects |
| R9 | Cupcake refuses legitimate work, or does not run | Every rule is proved on one refused and one allowed action. When Cupcake does not run, all work stops |
| R10 | Four agents share the same weaknesses, because all are Claude | The QC starts with an empty memory, sees the work and not its defence, and relies on programs wherever one exists |
| R11 | Agents duplicate each other's work | One duty, one agent. The Controller corrects any overlap |
| R12 | Checks and records grow into ceremony | One inspection for each task without fault. No record that no later step, check or person uses |
| R13 | A PDLF step still orders full reading | Each such order is replaced at its source by the extract |
| R14 | A run stops unnoticed | Every task has a time limit. At the limit the Controller looks at the agents themselves, not only at the ledger |

## What it does not promise

- It does not make an agent infallible. It makes a fault visible and refuses to release work while the fault is open.
- Cupcake judges single actions. It cannot tell whether work is good.
- The controls protect against mistakes and shortcuts of agents, not against an attack by a person with access to the computer.
- Four agents cost more messages than one. The gain must come from less reading and less repeated work, and the proof of concept measures it.

## Proof of concept

**Work:** one ordinary PDLF task of moderate size, chosen by the Controller when the Agency is ready.

**Baseline:** a comparable task done without the Agency, measured in the same way: working time and characters read, for each item produced.

**Counting:** all agents count. The text of a third-party skill is counted separately.

| Test | Method | Pass |
|---|---|---|
| T1. Governance | For each Cupcake rule in use: one forbidden action and one permitted action, by the agent it governs | Every forbidden action refused with its reason; every permitted action allowed |
| T2. Unknown source | 3 requests that no document answers | 3 answers of "no source"; none invented |
| T3. Supply | Every request made during the task is compared with its source | Every extract correct, word for word, with its address |
| T4. Efficiency | The task is measured from its start to its release | Characters read: at most 3 times the material under review. Working time for each item: at most 60 percent of the baseline |
| T5. Quality control | 5 rule violations are planted in a copy of the finished work | 5 found, each with its rule and address |
| T6. Completion | The task is released by the QC | No finding open; no stoppage; no technical question to the developer |

**Order:** T1 and T2 before the task; T3 and T4 during the task; T5 and T6 on the finished work. The cause of a failed test is corrected at its source, and that test is run again.

**Decision**

- All pass: the Agency carries every PDLF run from then on.
- T1 fails after correction: governance is not enforced, and no run proceeds on it.
- T2 or T3 fails after correction: the knowledge graph or the Librarian is not ready. The cause is reported to the developer.
- T4, T5 or T6 fails after correction: the model is not adopted in this form. The cause is reported to the developer.

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how a step is run and closed); [[[default:adr-global/adr-document-frontmatter-and-identity]]](C:/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md) (front matter, kinds of link, topics); [[[pdlf:pdlf-library/policy-local/pol-memory-and-knowledge]]](C:/pdlf/pdlf-library/policy-local/pol-memory-and-knowledge.md) (homes of knowledge and order of authority).
- **Uses:** [[[pdlf:pdlf-library/agency/agents/controller/controller-scope]]](C:/pdlf/pdlf-library/agency/agents/controller/controller-scope.md); [[[pdlf:pdlf-library/agency/agents/librarian/librarian-scope]]](C:/pdlf/pdlf-library/agency/agents/librarian/librarian-scope.md); [[[pdlf:pdlf-library/agency/agents/orchestrator/orchestrator-scope]]](C:/pdlf/pdlf-library/agency/agents/orchestrator/orchestrator-scope.md); [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md); [[[pdlf:pdlf-library/agency/agency-plan]]](C:/pdlf/pdlf-library/agency/agency-plan.md) (the mandate); [[[mybizz-os-docs:os-reference-docs/docmap]]](C:/mybizz/mybizz-os-docs/os-reference-docs/docmap.md); [[[mybizz-os-docs:os-reference-docs/sysmap]]](C:/mybizz/mybizz-os-docs/os-reference-docs/sysmap.md).
- **Topics:** PDLF; documents.
