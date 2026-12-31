---
title: "agency-learnings"
updated: "2027-01-01"
doc-id: "mb-54e27599"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-54e27599"]
---
# Agency: Learnings

What adds to the standard, and why. The skills of the agents hold what follows from each.

| ID | Learning | Why it holds | Source | Matters most to |
|---|---|---|---|---|
| L1 | Reading a rule does not mean the rule was followed. Every rule of a task has a check of the finished work | A session had every line of the UI standards, and its screens broke the rules on filled buttons and help videos | Step 22 of an application run, 2026-12-27 | QC |
| L2 | The outputs of a step are compared with each other, not only with the rules | A screen, its function and the access matrix each looked right alone and disagreed together | The same | QC |
| L3 | A receipt is a claim, not evidence | A receipt listed four documents as read of which the record held 0 to 20 of every 100 lines | The same | QC, Claude |
| L4 | A note that leaves something for later is a fault, also when it is true | The reason for the note was gone 21 minutes after the work was saved, and nobody came back to it | The same | All |
| L5 | A step cut into tasks for several agents costs more than the work itself. One Claude does a step whole | In the first days of the Agency one task of a step of 21 closed, while the steps before it had taken about an hour each. On one day 13 agents worked 75 minutes on papers and inspections and added nothing to the application | Step 23 of an application run, 2026-12-31 | Claude |
| L6 | Which agents an agent may start is held by a guard outside the agent, not by its list of tools | Claude Code applies the list `Agent(name)` only to the agent that is the session itself. For every other agent, `Agent` in its tools allows any agent. An agent without `Agent` in its tools can start none | https://code.claude.com/docs/en/sub-agents; the structure test, where a guard refused the QC | Claude |
| L7 | A guard before each tool call receives the name of the agent that acts, in `agent_type`, for every agent. For the session itself both `agent_type` and `agent_id` are empty | One guard refused each forbidden action by the agent's name, and allowed the same tool to the agent that may use it | Structure test, 2026-12-29 | Claude |
| L8 | The Librarian names a passage, and a program copies it | A passage that no agent types cannot be altered or shortened. In every trial extract, each passage equalled its source | Trials of the Librarian, 2026-12-29 | Librarian, QC |
| L9 | The time of an agent is mostly the waiting for the model's replies, so the number of its messages decides its speed. What it needs is fetched in one message, and a program answers in one call | In two slow trials, 276 of 340 and 436 of 505 seconds were waiting for replies; the tools took 64 and 69 | The same | All |
| L10 | What must never be forgotten is required by a program, not asked for in a skill | The Librarian twice left out a rule on languages that its reading list named, the second time although its skill asked for the check. When the program refused an extract without the check, the rule was found | Three trials on one ticket, 2026-12-29 and 2026-12-30 | All |

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md); [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md).
- **Topics:** PDLF; documents.
