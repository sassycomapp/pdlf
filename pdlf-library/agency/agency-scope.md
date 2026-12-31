---
title: "agency-scope"
updated: "2027-01-01"
doc-id: "mb-93eaa820"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-93eaa820"]
---
# Agency: Scope

## Intent

Mybizz work passes through the PDLF correctly, from the developer's intent to a result that meets it. Claude does the work, a whole step at a time. The Librarian puts the exact rule in front of it at the moment it is needed. The QC, which did not do the work, says whether the result is what was specified. What must never happen is refused by the system, not left to an agent's good behaviour.

The developer gives intent, direction and approvals, and nothing technical.

**Credo:** simple, secure, robust, fit for purpose.

**Ethic:** one fact, one home.

## The problem it solves

1. **Too much to hold.** A PDLF step is governed by more text than an agent can keep in its memory. What it read earlier is lost or blurred when the memory fills.
2. **Scattered sources.** The rules lie in many documents across three places that work together: `C:\mybizz`, the operating system; `C:\pdlf`, the development environment; `C:\dev`, the project data.
3. **Weak self-governance.** Claude reads instructions and does not reliably follow them, `CLAUDE.md` and `AGENTS.md` included. It then reports the work as finished.

More instructions do not cure this. Exact information, a look by someone else and controls outside the agent do.

## The solution

| Part | What it does | Described in |
|---|---|---|
| Claude | Does each step whole, records it, and speaks with the developer | [[[pdlf:pdlf-library/agency/agents/controller/controller-scope]]](C:/pdlf/pdlf-library/agency/agents/controller/controller-scope.md) |
| Librarian | Keeps the knowledge graph; supplies exact text with its address | [[[pdlf:pdlf-library/agency/agents/librarian/librarian-scope]]](C:/pdlf/pdlf-library/agency/agents/librarian/librarian-scope.md) |
| QC | Compares the finished step with what was specified; alone locks it | [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md) |
| Personal Knowledge Graph | Leads to every document and rule. It is never the source | Below |
| Cupcake | Refuses a forbidden action before it happens | What holds the rules, below; each rule in [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md) |
| The lock | Refuses to close a step that the QC has not passed | [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md), The lock |

The skills, the Cupcake rules and the settings as they are installed are in [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md). How a step runs is in [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md).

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
| A record | The lock in the ledger, which refuses it | A step is closed without inspection |
| Quality and sense | The QC, which returns the work | A screen allows what the rules forbid |
| How work is done | The skill of the agent that does it | The form of a findings list |

- Cupcake governs hard compliance. Skills govern what to do and how to do it.
- Cupcake judges every tool call of every session and of every agent. It knows which of them acts.
- Its rules are of two kinds: rules for every session, and rules for a project workspace, which hold who starts whom, the ownership of skills and folders, and the supply of knowledge.
- A refusal is final. No approval in the session unlocks it, and an agent does not look for a way round it.
- When Cupcake cannot judge a call, the call is refused.
- A limit in an agent's scope counts only when the system refuses to break it. Each one is proved by a test that tries.
- A rule that no longer serves its purpose is corrected or removed.
- Rule sources are in `C:\dev\project-library-global\rules-cupcake-global\`. The developer has them compiled and tested with `mb-compile-rules`.

## Risks and controls

| No. | Risk | Control |
|---|---|---|
| R1 | Claude does not know that a rule exists, so does not ask | The Librarian works from the step and its output, and thinks of the rules nobody named. The QC names a rule that is missing |
| R2 | A missing link hides a document | The catalogue is built from the disk, not from the links. Each missing link found is added |
| R3 | Retrieval is slow | What an earlier step fetched is copied. The catalogue gives an address at once; GBrain is asked last |
| R4 | GBrain is out of date or unavailable | GBrain gives an address only; the text comes from the file |
| R5 | The Librarian answers from memory or paraphrases a rule | A program copies every passage from its source and compares it, word for word |
| R6 | Two sources disagree | The order of authority of the documents decides, and Claude corrects the wrong one. Only a question of intent goes to the developer |
| R7 | Claude ignores a rule | Cupcake or the lock refuses. What neither can test, the QC inspects |
| R8 | Cupcake refuses legitimate work, or does not run | Every rule is proved on one refused and one allowed action. When Cupcake does not run, all work stops |
| R9 | The QC shares Claude's weaknesses | It starts with an empty memory, sees the work and not its defence, and uses a program wherever one exists |
| R10 | Claude loses its memory in a long step | The work is saved section by section, and the rules are read again from the folder |
| R11 | Checks and records grow into ceremony | Two looks at most. No record that no later step, check or person uses |

## What it does not promise

- It does not make an agent infallible. It makes a fault visible and refuses to close a step while the fault is open.
- Cupcake judges single actions. It cannot tell whether work is good.
- The controls protect against mistakes and shortcuts, not against an attack by a person with access to the computer.

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how a step is run and closed); [[[default:adr-global/adr-document-frontmatter-and-identity]]](C:/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md) (front matter, kinds of link, topics); [[[pdlf:pdlf-library/policy-local/pol-memory-and-knowledge]]](C:/pdlf/pdlf-library/policy-local/pol-memory-and-knowledge.md) (homes of knowledge and order of authority).
- **Uses:** [[[pdlf:pdlf-library/agency/agents/controller/controller-scope]]](C:/pdlf/pdlf-library/agency/agents/controller/controller-scope.md); [[[pdlf:pdlf-library/agency/agents/librarian/librarian-scope]]](C:/pdlf/pdlf-library/agency/agents/librarian/librarian-scope.md); [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md); [[[pdlf:pdlf-library/agency/agency-plan]]](C:/pdlf/pdlf-library/agency/agency-plan.md) (the mandate); [[[mybizz-os-docs:os-reference-docs/docmap]]](C:/mybizz/mybizz-os-docs/os-reference-docs/docmap.md); [[[mybizz-os-docs:os-reference-docs/sysmap]]](C:/mybizz/mybizz-os-docs/os-reference-docs/sysmap.md).
- **Topics:** PDLF; documents.
