---
name: mb-findings-report
description: Writes the QC's verdict on a PDLF task with findings, each with its place, its rule and its correction, and records it. For the QC only.
---
# mb-findings-report

Write `tasks/…task-{nn}-round-{r}-verdict.yaml` beside the job sheet, once and whole, with the cause of each finding from `mb-fault-tracing`. `{r}` is 1 for the first inspection with findings, and one more for each later one. Look which rounds are there first; a verdict of an earlier round is never written over.

```yaml
findings:
  - place: /mnt/c/.../mb-1-fda-c23-app1-design-review.md > f-004 Settings
    rule: /mnt/c/dev/project-library-global/specifications-global/spec-ui-standards.md > 12. Always-available controls
    correction: Add the finding that the settings form has no help-video menu
    cause: The rule was in the file of rules, and the subagent did not follow it
answers:
  - look: (the LOOK line, copied exactly)
    answer: ...
    source: /mnt/c/... > Heading
```

- **All findings of the task in one list.** Finish the inspection before you write.
- **Each stands on a rule or an approved intent,** with the address. Without one it is an opinion, and is left out.
- **Each says what is wrong now and what must be true after,** so that the subagent needs no second question. Not how to do it, where several ways are right.
- One finding for one fault. The same fault in ten places is one finding with ten places.
- A missing criterion: its place is the job sheet, and its correction is the criterion, with its source.

Record it, as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py pass {job sheet} {verdict}`. With findings it empties the pass and the task stays open.

End with `FINDINGS`, the address of the verdict, and the causes from `mb-fault-tracing`.
