---
name: mb-findings-report
description: Records the faults that the QC found in a PDLF step, each with its place, its rule and its correction. For the QC only.
---
# mb-findings-report

Before you record, read your faults once more:

- **Each stands on a rule or an approved requirement,** with its address. Without one it is an opinion: take it out.
- **Each says what is wrong now and what must be true after,** so that Claude needs no second question. Not how to do it, where several ways are right.
- **All faults of this look are in the list.** There is one more look, at the corrections only.

Record them, as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py verdict {slug} {run} {step} VERDICT`, for a ticket with the ticket before the verdict. A refusal names what the verdict lacks: complete it, and give the command again.

End with `FAULTS`, the address of the verdict and one line for each fault.
