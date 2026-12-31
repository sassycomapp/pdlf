---
name: mb-task-release
description: Locks a PDLF step, or one ticket, in the ledger when the QC found no fault. For the QC only.
---
# mb-task-release

Only when every test has its answer and no fault is left.

`python3 /mnt/c/mybizz/scripts/pdlf-task.py verdict {slug} {run} {step} VERDICT`, for a ticket with the ticket before the verdict, as a command of its own. It answers `LOCKED`.

A refusal names its reason:

- Something was not read: read the lines it names, judge them, and give the command again.
- `CHANGED`: the work is not as it was when Claude finished it. End with `CHANGED`.
- Something of the evidence is missing: end with `FAULTS` and its message.
- The program cannot run: `CANNOT INSPECT`, with its message. The step stays open. Never look for another way to close it.

End with `LOCKED` and the step.
