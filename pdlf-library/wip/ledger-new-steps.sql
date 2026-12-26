-- Lets the ledger's triage_findings accept findings from Steps 40B, 42 and 47 to 52.
-- Run once by David; the command is in wip\for-david.md, part 2. It removes no row.
BEGIN;
ALTER TABLE public.triage_findings DROP CONSTRAINT triage_findings_source_step_check;
ALTER TABLE public.triage_findings ADD CONSTRAINT triage_findings_source_step_check CHECK (source_step IN (
  '11','12','14','15','16','17','19','20','21','34','35','35A','36','37','38','38A','39','40','40B',
  '41','42','42A','43','44','45','46','47','48','49','50','51','52'));
COMMIT;
\echo LEDGER UPDATED
