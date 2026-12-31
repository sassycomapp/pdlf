---
name: mb-fault-tracing
description: Establishes what let each fault through a PDLF task, and names the correction of the cause. For the QC only.
---
# mb-fault-tracing

A corrected fault comes back when its cause stays. For each finding, ask in this order and stop at the first yes:

| Question | Cause |
|---|---|
| Did the extract lack the rule? | A missing link, topic or search word. Name the document that was needed and the words that should have found it |
| Does the document say it wrongly, or two of them differently? | A wrong document |
| Does no document say it? | A missing rule |
| Was the rule there, and no criterion asked for it? | The criteria of the job sheet |
| Could a program have found it? | A missing check. Name what it would compare |
| Was all of that right? | The subagent did not follow a rule it had. The model, the effort or the size of the task did not fit |

The cause of every finding stands in the verdict, in a line `cause:` under its `correction:`, and in your answer under `CAUSES`, one line each with the correction of the cause. The Orchestrator passes them to the Controller with its report. You start nobody for them, and no document is changed while the task is open: the work would then be measured against another text than the one it was made from.
