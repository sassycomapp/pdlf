---
title: "agency-plan"
updated: "2026-12-30"
doc-id: "mb-98f1270e"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-98f1270e"]
---
# Agency: Plan

**Build the Agency:** four agents, a complete knowledge graph and controls outside the agents, so that every PDLF task gets the exact information it needs from its source and closes only when an independent inspection has passed it.

- **Why it waits:** each work below rests on the one before it.
- **Released by:** the developer's go-ahead for each work.
- **Where each task stands:** [[[pdlf:pdlf-library/agency/agency-devlog]]](C:/pdlf/pdlf-library/agency/agency-devlog.md).

## The mandate

The developer's mandate, which every part of this plan serves:

> My vision is to establish an industrial-grade, fully integrated data management and data access system in which information is systematically organised, interconnected and made readily discoverable through comprehensive linking, mapping, indexing and metadata tagging. The objective is to enable any agent, whenever it requires a specification, policy, standard, procedure, reference document or any other form of information, to identify and retrieve the exact information it needs, directly from its authoritative source and at the point of need. This must be a live, on-demand data access model rather than one that depends on agents reading, retaining and attempting to recall information from their working memory. Memory-dependent access is inherently limited, inefficient and unreliable. The system must instead provide agents with a continuously accessible, structured and navigable knowledge environment in which the right information can be located and retrieved when required, without depending on what an agent happens to remember.

What the mandate requires of the system:

| Requirement | What it means here |
|---|---|
| One authoritative source | Each fact has one home. Everything else points to that home |
| Permanent identity | Every document is known by its `doc-id`, whatever its name or folder |
| Links that say what they mean | A link states its kind, so that an agent knows what a document is to the task |
| Topics from one fixed list | Every document on a subject carries the same word for it |
| Exact retrieval | An agent opens the section that holds the rule, not a whole library |
| At the point of need | The rule is opened at its source when the work that needs it begins |
| A rebuildable index | GBrain and every map are built by script from the files, and can be built again at any time |
| Known effect of a change | For any shared item, the map shows every project and document that uses it |

## Objective

Finished when all of these are true:

1. For any PDLF task, the Librarian supplies every rule that governs it, word for word, with its address.
2. Every task starts from a job sheet, and every step closes only when all its tasks have closed.
3. The evidence comes from the record and from tests of the finished work, never from an agent's own statement.
4. The QC alone releases a task, and the ledger refuses every other close.
5. Every limit of every agent has been tested by an attempt to break it, and the attempt was refused.
6. The developer is asked about intent, direction and approvals only.
7. The proof of concept has passed.

## The design

The intent, the parts, the lines of command and the risks are in [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md). How a task runs is in [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md). Each agent is described in its own scope.

## Rules of the design

- **Find, do not remember.** No task depends on what an agent read earlier. The source is opened when it is needed.
- **The hub comes first.** `project-library-global` and the shared resources are the canonical hub. A project starts from the hub and records only its variations. The hub never depends on a project.
- **Reach, not number.** The knowledge graph is complete when every document is counted and every task's governing documents can be reached. A link that leads no one to anything useful is not added.
- **Programs write what the files already state.** An agent judges only what the files do not state.
- **Reading and applying are proved separately.** The record proves what was opened, how much and when. Tests and the inspection of the QC prove that the work follows the rules.
- **The lock fails closed.** Where the check cannot run, the task stays open.
- **Correct the fault and its cause.** An error is corrected, and so is whatever let it through. Where a program can test for the error, that test becomes permanent.
- **A ruling reaches the system.** When the developer gives a ruling, the Controller finds every canonical document it touches and has it corrected.
- **Learnings have two homes.** A learning that would hold for a different product belongs to the PDLF step. A learning that holds for one product belongs to that project's library.
- **No record without a use.** A record is kept only where a later step, a check or a person uses it.
- **PDLF takes any project.** The steps, the agents and the maps name no product.
- **GBrain is the index, never the source.** GBrain itself is not changed or upgraded.

## What is built

| No. | Deliverable | Number | Work | Specified in |
|---|---|---|---|---|
| D1 | Agents: Controller, Librarian, Orchestrator, QC | 4 | 3, 5 | The scope of each agent |
| D2 | Skills of the agents: Controller 5, Librarian 6, Orchestrator 5, QC 6 | 22 | 3, 5 | [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md), The skills |
| D3 | The developer's skill `mb-compile-rules`, adapted to Claude Code | 1 | 2 | The skill itself |
| D4 | Cupcake connected to Claude Code | 1 | 2 | [[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md) |
| D5 | Cupcake rules for every session | 18 | 2 | [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md), The Cupcake rules |
| D6 | Cupcake rules for the agents of the Agency | 9 | 5 | [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md), The Cupcake rules |
| D7 | The knowledge graph: catalogue, links, topics, `docmap.md` and `sysmap.md` | 1 | 3 | [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md), The Personal Knowledge Graph |
| D8 | The lock in the ledger | 1 | 4 | [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md), The lock |
| D9 | The programs of the Agency | 12 | 3, 4, 5 | [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md), The programs |
| D10 | PDLF documents written for the four agents: Step 1, `pdlf-init`, execution, handover | Set | 5 | The documents themselves |
| D11 | The Agency's own documents: scope, plan, configuration, reference, explainer, learnings, devlog, maps, and the scope of each agent | 12 | 1 to 7 | The documents themselves |

## The works

Each work begins with the developer's approval. No work starts while the one before it has anything open. Work 1 comes first because everything after it rests on it.

| No. | Work | What it consists of | Finished when |
|---|---|---|---|
| 1 | Prove the structure | Four empty agents: the Controller as the session, agents that start and continue agents, the depth that reviews need, and Cupcake recognising which agent acts | Each line of command works on the PC, and one forbidden action of each agent is refused |
| 2 | Cupcake for Claude Code | `mb-compile-rules` adapted to Claude Code; Cupcake connected; the rules brought level with the four scopes, compiled and tested | Every rule in use has refused its forbidden action and allowed its permitted one |
| 3 | The Librarian | The program that builds and counts the catalogue; the check of an extract against its sources; the agent and its skills | The count equals the disk, and tests T2 and T3 of the proof of concept pass on sample requests |
| 4 | The lock | One pass by the QC; `pdlf-task.py`, `check-task.py` and `pdlf-lock.sql` for the four agents, with their tests | The tests of the lock pass on a test database, then on the ledger |
| 5 | The Controller, the Orchestrator and the QC | Their agent files and skills; the 9 Cupcake rules of the agents; Step 1, `pdlf-init` and the PDLF documents, with full reading replaced by the extract | Every skill has been run once on test material. `mb-planned-stop` and `mb-sentinel-review` are run in work 6, on real work |
| 6 | The proof of concept | Tests T1 to T6 of [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md) on one ordinary PDLF task, in a step that has a security review and ends at a planned stop | Its decision, in [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md), Proof of concept |
| 7 | The workspaces of the applications | The governance proof test of `claude-code-reference`, in a new session of the CS, Ecom, Subs and Mgmt workspaces | The test passes in each, before the first run there |

After any change of settings, the same governance proof test is run in a new session of each project workspace changed.

## Use of resources

1. No test that starts agents begins without the developer's word.
2. Before that word, Claude states how many agents will start, on which models, and the expected share of the usage limit.
3. A test uses one task, unless the test needs more.
4. An agent runs on the lightest model that does its work well.
5. All work on the Agency happens in one session at a time.

## If a work fails

The work stops there. The fault is found and corrected, and the work is proved again in full. If the structure of work 1 does not hold, the design is changed before anything is built on it, and the developer is told plainly.

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md); [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md); [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md); [[[mybizz-config-docs:claude-code/claude-code-config]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-config.md); [[[default:adr-global/adr-document-frontmatter-and-identity]]](C:/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md) (links and topics); [[[mybizz-os-docs:os-reference-docs/docmap]]](C:/mybizz/mybizz-os-docs/os-reference-docs/docmap.md); [[[mybizz-os-docs:os-reference-docs/sysmap]]](C:/mybizz/mybizz-os-docs/os-reference-docs/sysmap.md).
- **Topics:** PDLF; documents.
