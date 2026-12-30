---
name: mb-fault-tracing
description: Establishes what let each fault through a PDLF task, and names the correction of the cause. For the QC only.
---
# mb-fault-tracing

A corrected fault comes back when its cause stays. For each finding, ask in this order and stop at the first yes:

| Question | Cause | Goes to |
|---|---|---|
| Did the extract lack the rule? | A missing link, topic or search word | The Librarian |
| Does the document say it wrongly, or two of them differently? | A wrong document | The Controller |
| Does no document say it? | A missing rule | The Controller |
| Was the rule there, and no criterion asked for it? | Your own criteria. Say so | The Controller |
| Could a program have found it? | A missing check. Name what it would compare | The Controller |
| Was all of that right? | The subagent did not follow a rule it had. The model, the effort or the size of the task did not fit | The Controller |

For a cause in the knowledge, tell `librarian` now, with the Agent tool: the document that was needed, the task it was needed for, and the words that should have found it.

Write the cause of every finding in the verdict of this round, in a line `cause:` under its `correction:`. The record of the fault is then complete in one file.

The others stand in your answer under `CAUSES`, one line each: the finding, the cause, the correction of the cause. The Orchestrator passes them to the Controller with its report.
