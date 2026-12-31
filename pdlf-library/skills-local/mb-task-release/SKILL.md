---
name: mb-task-release
description: Records the QC's pass of a PDLF task without findings and closes it in the ledger. For the QC only.
---
# mb-task-release

Only when every criterion is met, every `LOOK` line has its answer, and no finding is open.

1. Write `tasks/…task-{nn}-verdict.yaml`. The verdicts of earlier rounds, `…-round-{r}-verdict.yaml`, stay as they are.

   ```yaml
   findings: []
   answers:
     - look: (the LOOK line, copied exactly)
       answer: ...
       source: /mnt/c/... > Heading
   ```

2. As a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py pass {job sheet} {verdict}`
3. As a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py close {job sheet}`

A refusal names its reason:

- Something was not opened: open the lines it names, judge them, and pass again.
- The work changed after the evidence check: end with `CHANGED`. The subagent runs its check again.
- An open finding in the ledger: it is resolved first, or it is a finding of this task.
- The program cannot run: `CANNOT INSPECT`, with its message. The task stays open. Never look for another way to close it.

End with `CLOSED` and the task.
