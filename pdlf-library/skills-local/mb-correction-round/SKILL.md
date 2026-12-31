---
name: mb-correction-round
description: Has the finished work of a task inspected by the QC, returns all findings to the same subagent in one list, and repeats until the QC closes the task. For the Orchestrator only.
---
# mb-correction-round

At most three inspections for one task. When the third ends with `FINDINGS`, the subagent corrects them and you end with `STOPPED`: the task is too large, and the Controller divides it.

1. The subagent said `READY`. Start a fresh `qc`: `INSPECTION {slug} {run} {step} {ticket or -} {task}`. Nothing else, and nothing in defence of the work.
2. **`CLOSED`:** the task is closed. Check it in the ledger: `python3 /mnt/c/mybizz/scripts/pdlf-task.py show {slug} {run} {step}`.
3. **`FINDINGS`, with the address of the verdict:** a finding whose place is the job sheet is a missing criterion: add it, as the finding words it, and record the sheet again. Then continue the same subagent with SendMessage: "Findings on your task: `{verdict}`. Read them whole, and the criteria of your job sheet that are new. Correct each one and everything it affects: every place that names or calls what you change. Then hold the corrections against each other, and follow one real case from beginning to end through them. Then run the check again. End with `READY`." End your turn with the one word `WAITING`.
4. When it says `READY`, go to 1. The new QC reads only what was corrected.
5. **`CHANGED`:** the work changed after its check. Continue the subagent: "Run the check again. End with `READY`." Then 4.
6. **`CANNOT INSPECT`:** the check itself has a fault. The task stays open. Tell the Controller: `STOPPED`, with the QC's words.

- The tasks of a group: start their QCs in one message, one for each task, and return findings to each subagent for its own task.
- Findings go back whole, in one list, unchanged. You add no opinion and leave none out.
- The subagent disputes a finding: `QUESTION` to the Controller, with the finding, the subagent's reason and the document it names.
- The same kind of fault twice: give the rest to a new subagent with the next heavier effort, with the verdict in its message. A heavier model needs the Controller to change the map.
- **Security:** where the step's configuration has a Sentinel scrutiny, the inspection covers it. In a ticket, where a step from 35 to 38 has one, start `qc` with `SENTINEL {slug} {run} {step} {ticket}` when the subagent has finished that step, before you write the step's row.
