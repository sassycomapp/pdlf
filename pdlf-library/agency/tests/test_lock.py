"""The tests of the lock and of the rules behind it, on a throwaway database and made-up session records.

  python3 /mnt/c/pdlf/pdlf-library/agency/tests/test_lock.py [Lock.test_01_start_without_a_job_sheet ...]

Needs PostgreSQL's own programs in WSL (initdb, pg_ctl, psql). It never reaches the PDLF ledger."""
import datetime, glob, importlib.util, json, os, re, shutil, subprocess, sys, tempfile, unittest

import yaml

SCRIPTS = os.environ.get("MB_SCRIPTS", "/mnt/c/mybizz/scripts")      # another folder, to test programs not yet in place
BIN = sorted(glob.glob("/usr/lib/postgresql/*/bin"))[-1]
sys.dont_write_bytecode = True
SCHEMA = """
CREATE TABLE projects (slug text PRIMARY KEY, project_name text);
CREATE TABLE steps (id serial PRIMARY KEY, project_slug text NOT NULL REFERENCES projects(slug), step_number text NOT NULL,
  run text NOT NULL, ticket text NOT NULL DEFAULT '', status text NOT NULL DEFAULT 'pending', notes_for_next_session text,
  UNIQUE (project_slug, step_number, run, ticket));
CREATE TABLE triage_findings (id serial PRIMARY KEY, step_id integer NOT NULL REFERENCES steps(id), finding_id text NOT NULL,
  triage_label text NOT NULL, resolved_at timestamptz);
ALTER TABLE projects OWNER TO pdlf_owner; ALTER TABLE steps OWNER TO pdlf_owner; ALTER TABLE triage_findings OWNER TO pdlf_owner;
GRANT SELECT, INSERT, UPDATE, DELETE ON projects, steps, triage_findings TO pdlf_agent;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO pdlf_agent;
INSERT INTO projects VALUES ('mb-1-fda', 'Test');
"""
RULE = "/mnt/c/dev/project-library-global/specifications-global/spec-ui-standards.md"
WHOLE = "/mnt/c/dev/project-library-global/specifications-global/spec-search-lexicon.md"
AGENTS = {"lead": "controller", "lead/o1": "orchestrator", "lead/w1": "general-purpose", "lead/q1": "qc", "lead/q2": "qc"}
OLD = ("ALTER TABLE tasks DISABLE TRIGGER USER; ALTER TABLE tasks ADD method_at timestamptz, ADD method_by text, ADD method_hash text, ADD quality_at timestamptz, "
       "ADD quality_by text, ADD quality_hash text; INSERT INTO tasks (project_slug, run, step_number, task_no, title, status, method_at) "
       "VALUES ('mb-1-fda', 'old', '33', 1, 'Old', '{}', now()); ALTER TABLE tasks ENABLE TRIGGER USER;")


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), f"{SCRIPTS}/{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Lock(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.home = tempfile.mkdtemp(prefix="lock-")
        cls.sock = tempfile.mkdtemp(prefix="pg", dir="/tmp" if os.access("/tmp", os.W_OK) else None)
        run = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True)
        run(f"{BIN}/initdb", "-D", cls.home + "/db", "-U", "postgres", "-A", "trust", "--no-sync")
        run(f"{BIN}/pg_ctl", "-D", cls.home + "/db", "-w", "-l", cls.home + "/log", "-o",
            f"-c listen_addresses='' -c unix_socket_directories='{cls.sock}' -c fsync=off", "start")
        cls.psql("postgres", "CREATE ROLE pdlf_owner NOLOGIN; CREATE ROLE pdlf_agent LOGIN; CREATE ROLE pdlf_developer LOGIN;", "postgres")
        cls.psql("postgres", "CREATE DATABASE pdlf OWNER pdlf_agent", "postgres")
        cls.psql("postgres", SCHEMA)
        with open(f"{SCRIPTS}/pdlf-lock.sql", encoding="utf-8") as f:
            lock = f.read()
        cls.psql("postgres", lock)
        cls.psql("postgres", lock)                          # it may be run again without harm
        cls.sheets = load("check-task")
        # the Librarian's files for all tests: the extract of the task, and beside it one file of rules that the item names.
        # Passage 1 of rule_text is the extract's, passage 2 the file of rules.
        def made(name, **listed):
            wanted = cls.home + "/list.yaml"
            with open(wanted, "w", encoding="utf-8") as f:
                yaml.safe_dump(listed, f)
            run(sys.executable, f"{SCRIPTS}/extract.py", "make", wanted, f"{cls.home}/{name}")
            with open(f"{cls.home}/{name}", encoding="utf-8") as f:
                return f.read()
        cls.subject = made("x-task-01-rules-search-extract.md", request="How to search",
                           passages=[{"from": WHOLE, "heading": "The method", "why": "the item"}])
        cls.extract = made("x-task-01-extract.md", request="A test of the lock", task="33 mb-1-fda app1",
                           passages=[{"from": RULE, "heading": "Links", "why": "the whole task"}])
        cls.lock = lock

    @classmethod
    def tearDownClass(cls):
        subprocess.run([f"{BIN}/pg_ctl", "-D", cls.home + "/db", "-m", "immediate", "stop"], capture_output=True)
        shutil.rmtree(cls.home, ignore_errors=True)
        shutil.rmtree(cls.sock, ignore_errors=True)

    @classmethod
    def command(cls, user, database="pdlf"):
        return ["psql", "-h", cls.sock, "-U", user, "-d", database, "-w", "-At", "-v", "ON_ERROR_STOP=1", "-f", "-"]

    @classmethod
    def psql(cls, user, text, database="pdlf", ok=True):
        run = subprocess.run(cls.command(user, database), input=text, capture_output=True, text=True)
        if ok and run.returncode:
            raise AssertionError(run.stderr)
        return run

    def setUp(self):
        self.psql("postgres", "ALTER TABLE tasks DISABLE TRIGGER USER; ALTER TABLE steps DISABLE TRIGGER USER; "
                              "DELETE FROM tasks; DELETE FROM triage_findings; DELETE FROM steps; "
                              "ALTER TABLE tasks ENABLE TRIGGER USER; ALTER TABLE steps ENABLE TRIGGER USER; "
                              "INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda', '33', 'app1', 'in_progress')")
        self.at = tempfile.mkdtemp(dir=self.home)
        self.records = self.at + "/records"
        os.makedirs(self.records + "/p/lead/subagents")
        self.out = self.at + "/result.md"
        self.started_by = {}
        self.map = self.file("x-map.yaml", {"project": "mb-1-fda", "run": "app1", "step": 33, "tasks": [
            {"task": 1, "title": "One", "output": "The result", "scope": "Only the result", "model": "sonnet", "effort": "low", "size": 9000,
             "minutes": 5, "needs": [], "writes": [self.out]}]})
        self.taken = self.file("x-task-01-extract.md", self.extract)
        self.rules = self.file("x-task-01-rules-search-extract.md", self.subject)
        self.write_criteria()
        self.sheet = self.write_sheet()
        self.clock = 0

    def file(self, name, data):
        path = f"{self.at}/{name}"
        with open(path, "w", encoding="utf-8") as f:
            f.write(data if isinstance(data, str) else yaml.safe_dump(data, sort_keys=False))
        return path

    def write_criteria(self, *more, **changes):
        self.judged = {"criteria": [{"must": "The result is clear to its reader", "sources": [1, "rules-search:1"], "read": "the whole result"}, *more], **changes}

    def write_sheet(self, name="x-task-01.yaml", **changes):
        data = {"project": "mb-1-fda", "run": "app1", "step": 33, "task": 1, "map": self.map, "extract": self.taken, **self.judged,
                "items": [{"do": "Write the result", "outputs": [self.out], "files": [self.rules]}]}
        data.update(changes)
        return self.file(name, data)

    # ---- made-up session records
    def add(self, who, *entries):
        path = f"{self.records}/p/{who}.jsonl" if "/" not in who else f"{self.records}/p/{who.split('/')[0]}/subagents/agent-{who.split('/')[1]}.jsonl"
        with open(path, "a", encoding="utf-8") as f:
            for entry in entries:
                self.clock += 1
                entry["timestamp"] = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(milliseconds=self.clock)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
                f.write(json.dumps(entry) + "\n")

    def saw(self, who, text):
        self.add(who, {"type": "user", "message": {"content": [{"type": "tool_result", "content": text}]}})

    def used(self, who, name, given):
        self.add(who, {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": name, "input": given}]}})

    def known(self, who, kind=None, by=None):
        """Claude Code's own note of which agent this is and who started it."""
        kind = kind or AGENTS[who]
        session, _slash, agent = who.partition("/")
        if not agent:
            if kind != "main" and who not in self.started_by:
                self.add(who, {"type": "agent-setting", "agentSetting": kind})
            self.started_by[who] = ""
            return
        os.makedirs(f"{self.records}/p/{session}/subagents", exist_ok=True)
        by = by if by is not None else "" if kind == "orchestrator" else "o1"
        with open(f"{self.records}/p/{session}/subagents/agent-{agent}.meta.json", "w") as f:
            json.dump({"agentType": kind, **({"parentAgentId": by} if by else {})}, f)
        if by == "o1" and session == "lead":
            self.known("lead/o1")

    def run_as(self, who, *words, kind=None, by=None):
        self.known(who, kind, by)
        self.used(who, "Bash", {"command": f"python3 {SCRIPTS}/pdlf-task.py " + " ".join(words)})
        env = dict(os.environ, CLAUDE_CODE_SESSION_ID=who.split("/")[0], MB_SESSION_RECORDS=self.records,
                   MB_LEDGER_TEST=json.dumps(getattr(self, "ledger", None) or self.command("pdlf_checker")))
        run = subprocess.run([sys.executable, f"{SCRIPTS}/pdlf-task.py", *words], capture_output=True, text=True, env=env)
        return run.returncode, run.stdout + run.stderr

    def good(self, result):
        self.assertEqual(result[0], 0, result[1])

    def refused(self, result, *said):
        self.assertEqual(result[0], 1, result[1])
        for text in said:
            self.assertIn(text, result[1])

    def rule_text(self, *numbers):
        """1 is the passage of the extract, 2 the file of rules."""
        given = {1: self.sheets.passages_of({"extract": self.taken})[0]["text"], 2: self.subject}
        return "\n".join(given[n] for n in numbers or (1, 2))

    def recorded(self, sheet=None):
        self.good(self.run_as("lead", "map", self.map))
        self.good(self.run_as("lead/o1", "sheet", sheet or self.sheet))

    def started(self, sheet=None):
        self.recorded(sheet)
        self.good(self.run_as("lead/w1", "start", sheet or self.sheet))

    def worked(self, text="# Result\n\nThis is the finished result of the test task, long enough to tell apart.\n", read=(1, 2)):
        if read:
            self.saw("lead/w1", self.rule_text(*read))
        self.used("lead/w1", "Write", {"file_path": self.out})
        with open(self.out, "w", encoding="utf-8") as f:
            f.write(text)

    def verdict(self, **changes):
        looks = self.sheets.check_work(self.sheets.read_sheet(self.sheet))[1]
        return self.file("x-task-01-verdict.yaml", {"findings": [], "answers": [
            {"look": l, "answer": "The result is clear and short", "source": self.out} for l in looks], **changes})

    def looked(self, who="lead/q1", *files):
        for path in files or (self.out, self.sheet, self.taken, self.rules):
            with open(path, encoding="utf-8") as f:
                self.saw(who, f.read())

    def passed(self):
        self.good(self.run_as("lead/w1", "check", self.sheet))
        self.looked()
        self.good(self.run_as("lead/q1", "pass", self.sheet, self.verdict()))

    def close(self, who="lead/q1", **how):
        return self.run_as(who, "close", self.sheet, **how)

    def agent(self, text):
        return self.psql("pdlf_agent", text, ok=False)

    # ---- a task closes only after the QC has passed it
    def test_01_start_without_a_job_sheet(self):
        self.good(self.run_as("lead", "map", self.map))
        self.refused(self.run_as("lead/w1", "start", self.sheet), "no recorded job sheet")
        run = self.psql("pdlf_checker", "UPDATE tasks SET status = 'in_progress', session = 'x', started_at = now()", ok=False)
        self.assertIn("has no job sheet and cannot start", run.stderr)

    def test_02_a_governing_rule_unopened(self):
        self.started(); self.worked(read=(1,))
        self.refused(self.run_as("lead/w1", "check", self.sheet), "item 1: not opened in full", "rules-search-extract.md")
        self.setUp()
        self.started(); self.worked(read=(2,))                       # a passage of the extract governs the whole task
        self.refused(self.close(), "the task: not opened in full", RULE.split("/")[-1])

    def test_03_a_report_that_claims_too_much(self):
        self.out = self.at + "/test-receipt.md"
        self.sheet = self.write_sheet()
        self.started()
        self.worked("# Receipt\n\n## Canonical files read\n\n| File | Applied |\n|---|---|\n| spec-translation | Every text of the result |\n")
        self.refused(self.run_as("lead/w1", "check", self.sheet), "the receipt says it was read", "spec-translation")

    def test_04_an_open_finding(self):
        self.started(); self.worked(); self.passed()
        self.psql("pdlf_agent", "INSERT INTO triage_findings (step_id, finding_id, triage_label) SELECT id, 'T-1', 'needs-triage' FROM steps")
        self.refused(self.close(), "a finding is open: T-1")
        run = self.psql("pdlf_checker", "UPDATE tasks SET status = 'complete'", ok=False)
        self.assertIn("1 open finding", run.stderr)

    def test_05_no_pass_of_the_qc(self):
        self.started(); self.worked(); self.good(self.run_as("lead/w1", "check", self.sheet))
        self.refused(self.close(), "no pass of the QC")

    def test_06_a_pass_by_a_plain_command(self):
        self.started()
        for text in ("UPDATE tasks SET qc_at = now()", "INSERT INTO tasks (project_slug, run, step_number, task_no, title) VALUES ('mb-1-fda','app1','33',2,'x')",
                     "DELETE FROM tasks", "ALTER TABLE steps DISABLE TRIGGER steps_guard", "SET ROLE pdlf_checker", "DROP TRIGGER steps_guard ON steps"):
            run = self.agent(text)
            self.assertNotEqual(run.returncode, 0, text)
            self.assertRegex(run.stderr, "permission denied|must be owner")

    def test_07_the_check_cannot_run(self):
        self.started(); self.worked()
        os.rename(self.records + "/p/lead/subagents/agent-w1.jsonl", self.at + "/away")
        code, said = self.run_as("lead/q1", "check", self.sheet)
        self.assertEqual(code, 2, said)
        self.ledger = ["false"]
        self.assertEqual(self.close()[0], 2)
        self.assertEqual(self.psql("postgres", "SELECT status, evidence_at IS NULL FROM tasks").stdout.strip(), "in_progress|t")

    def test_08_finished_work_that_breaks_a_rule(self):
        results = self.file("r.xml", "<testsuite><testcase name='one filled button'><failure/></testcase></testsuite>")
        self.write_criteria({"must": "A screen has one filled button", "sources": [1], "results": results})
        self.sheet = self.write_sheet()
        self.started(); self.worked()
        self.refused(self.run_as("lead/w1", "check", self.sheet), "one filled button", "spec-ui-standards.md > Links")

    def test_09_a_rule_opened_too_late_or_not_again(self):
        self.started(); self.worked(read=()); self.saw("lead/w1", self.rule_text())
        self.refused(self.run_as("lead/w1", "check", self.sheet), "opened only after the work it governs")
        self.setUp()
        self.started(); self.worked()
        self.add("lead/w1", {"type": "system", "subtype": "compact_boundary"})
        self.used("lead/w1", "Edit", {"file_path": self.out})
        self.refused(self.run_as("lead/w1", "check", self.sheet), "after its memory was cleared")

    def test_10_a_note_for_later(self):
        self.started(); self.worked("# Result\n\nThe colour is to be decided in a later step.\n")
        self.refused(self.run_as("lead/w1", "check", self.sheet), "a note leaves work for later")

    def test_11_a_step_with_a_task_open(self):
        close = "UPDATE steps SET status = 'complete' WHERE step_number = '33'"
        self.assertIn("has no task map and cannot close", self.agent(close).stderr)
        self.started()
        self.assertIn("1 task(s) that are not closed", self.agent(close).stderr)
        self.assertIn("LOCK", self.agent("UPDATE steps SET status = 'skipped' WHERE step_number = '33'").stderr)
        self.assertIn("LOCK", self.agent("INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda','34','app1','complete')").stderr)
        self.assertIn("LOCK", self.agent("INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda','03','app1','complete'); "
                                         "UPDATE steps SET step_number = '34' WHERE step_number = '03'").stderr)

    def test_12_a_task_that_meets_everything(self):
        self.started(); self.worked(); self.passed()
        self.good(self.close(who="lead/q2"))                         # another call of the QC may close what a QC has passed
        self.assertEqual(self.agent("UPDATE steps SET status = 'complete' WHERE step_number = '33'").returncode, 0)
        # a step opened again needs its tasks done again
        self.assertEqual(self.agent("UPDATE steps SET status = 'in_progress' WHERE step_number = '33'").returncode, 0)
        self.assertIn("no task map", self.agent("UPDATE steps SET status = 'complete' WHERE step_number = '33'").stderr)

    # ---- each agent records only what is its duty
    def test_who_records_what(self):
        self.refused(self.run_as("plain", "map", self.map, kind="main"), "only the Controller", "the caller is main")
        self.refused(self.run_as("lead/o1", "map", self.map), "only the Controller", "the caller is the Orchestrator")
        self.good(self.run_as("lead", "map", self.map))
        for who, kind in (("lead", None), ("lead/w1", None), ("lead/q1", None), ("lead/l1", "librarian")):
            self.refused(self.run_as(who, "sheet", self.sheet, kind=kind), "only the Orchestrator")
        self.good(self.run_as("lead/o1", "sheet", self.sheet))
        for who, kind in (("lead", None), ("lead/o1", None), ("lead/q1", None), ("lead/l1", "librarian"), ("plain", "main")):
            self.refused(self.run_as(who, "start", self.sheet, kind=kind), "started by the subagent that does it")
        self.good(self.run_as("lead/w1", "start", self.sheet))

    def test_who_may_pass_and_close(self):
        self.started(); self.worked(); self.good(self.run_as("lead/w1", "check", self.sheet))
        v = self.verdict()
        for who, kind in (("lead", None), ("lead/o1", None), ("lead/w1", None), ("lead/l1", "librarian"), ("lead/s1", "systems-manager"), ("plain", "main")):
            self.refused(self.run_as(who, "pass", self.sheet, v, kind=kind), "only the QC")
            self.refused(self.close(who, kind=kind), "only the QC")
        self.looked("lead/q9"); self.looked("lead/q8"); self.looked("plain/q7") if os.makedirs(self.records + "/p/plain/subagents", exist_ok=True) else None
        self.refused(self.run_as("lead/q9", "pass", self.sheet, v, kind="qc", by="w1"), "never by the agent that did the work")
        self.known("lead/h1", "general-purpose", by="w1")
        self.refused(self.run_as("lead/q8", "pass", self.sheet, v, kind="qc", by="h1"), "never by the agent that did the work")
        self.known("plain", "main")
        self.refused(self.run_as("plain/q7", "pass", self.sheet, v, kind="qc", by=""), "called by the Orchestrator or the Controller")
        self.assertEqual(self.psql("postgres", "SELECT qc_at IS NULL FROM tasks").stdout.strip(), "t")
        self.looked("lead/q6")
        self.good(self.run_as("lead/q6", "pass", self.sheet, v, kind="qc", by=""))      # called by the Controller

    def test_a_pass_needs_reading_and_answers(self):
        self.started(); self.worked()
        v = self.verdict()
        self.refused(self.run_as("lead/q1", "pass", self.sheet, v), "evidence check has not passed")
        self.good(self.run_as("lead/w1", "check", self.sheet))
        self.assertIn("session lead/w1 since 20", self.run_as("lead", "show", "mb-1-fda", "app1", "33")[1])
        for unread in (self.out, self.sheet, self.taken, self.rules):
            self.refused(self.run_as("lead/q1", "pass", self.sheet, v), "did not open this whole", os.path.basename(unread))
            self.looked("lead/q1", unread)
        self.refused(self.run_as("lead/q1", "pass", self.sheet, self.verdict(answers=[])), "no answer with its source",
                     "The criteria of the job sheet cover every rule")
        self.refused(self.run_as("lead/q1", "pass", self.sheet, self.file("v.yaml", {"answers": []})), "does not state its findings")
        self.good(self.run_as("lead/q1", "pass", self.sheet, self.verdict()))

    def test_findings_go_back_and_empty_the_pass(self):
        self.started(); self.worked(); self.passed()
        self.refused(self.run_as("lead/q1", "pass", self.sheet, self.verdict(findings=["It is wrong"])), "finding 1 does not state its rule")
        self.refused(self.close(), "no pass of the QC")
        found = [{"place": "result.md, line 1", "rule": "spec-ui-standards, Links", "correction": "Name the heading as the rule does"}]
        self.refused(self.run_as("lead/q1", "pass", self.sheet, self.verdict(findings=found)), "goes back", "Name the heading as the rule does", "spec-ui-standards, Links")
        self.refused(self.close(), "no pass of the QC")

    def test_work_in_a_folder_is_read_whole(self):
        folder = self.at + "/app"
        os.makedirs(folder)
        self.sheet = self.write_sheet(items=[{"do": "Write the module", "outputs": [folder], "files": [self.rules]}])
        self.started()
        self.out = folder + "/module.py"
        self.worked("def result():\n    return 'the finished result of the test task, long enough'\n")
        self.good(self.run_as("lead/w1", "check", self.sheet))
        self.looked("lead/q1", self.sheet, self.taken, self.rules)
        self.refused(self.run_as("lead/q1", "pass", self.sheet, self.verdict()), "did not open this whole", "module.py")
        self.looked("lead/q1", self.out)
        self.good(self.run_as("lead/q1", "pass", self.sheet, self.verdict()))
        self.good(self.close())

    def test_work_changed_after_the_pass(self):
        self.started(); self.worked(); self.passed()
        self.worked("# Result\n\nThis text was changed after the pass was recorded for it, by the same agent.\n")
        self.refused(self.close(), "changed after the pass")

    def test_a_changed_sheet_extract_or_file(self):
        for part in ("sheet", "taken", "rules"):
            self.setUp()
            self.started(); self.worked(); self.passed()
            with open(getattr(self, part), "a", encoding="utf-8") as f:
                f.write("\n# changed\n")
            self.refused(self.close(), "not the ones that were recorded")
            if part == "sheet":
                self.good(self.run_as("lead/o1", "sheet", self.sheet))
                self.refused(self.close(), "no pass of the QC")

    def test_a_later_inspection_reads_the_corrections_only(self):
        first = "# Result\n\nThe first line of the finished result, long enough to tell apart.\nThe second line, which holds the fault that is found.\n"
        second = first.replace("which holds the fault that is found", "which is now corrected as was asked")
        self.started(); self.worked(first); self.good(self.run_as("lead/w1", "check", self.sheet))
        self.looked("lead/q1")
        found = [{"place": "result.md, line 4", "rule": "spec-ui-standards, Links", "correction": "Say it as the rule does"}]
        self.refused(self.run_as("lead/q1", "pass", self.sheet, self.verdict(findings=found)), "goes back")
        self.worked(second); self.good(self.run_as("lead/w1", "check", self.sheet))
        listed = subprocess.run([sys.executable, f"{SCRIPTS}/check-task.py", "work", self.sheet, "lead/w1"], capture_output=True, text=True,
                                env=dict(os.environ, MB_SESSION_RECORDS=self.records)).stdout
        self.assertIn(f"NEW      {self.out}: lines 4\n", listed)
        self.assertNotIn(f"NEW      {self.taken}", listed)
        self.known("lead/q2", "qc", by="o1")
        self.refused(self.run_as("lead/q2", "pass", self.sheet, self.verdict()), "did not open this whole", "result.md (lines 4)")
        self.saw("lead/q2", "4\tThe second line, which is now corrected as was asked.")
        self.good(self.run_as("lead/q2", "pass", self.sheet, self.verdict()))
        self.good(self.close(who="lead/q2"))

    def test_what_a_qc_of_the_worker_saw_does_not_count(self):
        self.started(); self.worked(); self.good(self.run_as("lead/w1", "check", self.sheet))
        self.looked("lead/q9")
        self.refused(self.run_as("lead/q9", "pass", self.sheet, self.verdict(), kind="qc", by="w1"), "never by the agent that did the work")
        self.refused(self.run_as("lead/q1", "pass", self.sheet, self.verdict()), "did not open this whole")

    def test_every_file_of_rules_is_named(self):
        self.good(self.run_as("lead", "map", self.map))
        self.refused(self.run_as("lead/o1", "sheet", self.write_sheet(items=[{"do": "Write the result", "outputs": [self.out]}],
                                 criteria=[{"must": "The result is clear to its reader", "sources": [1], "read": "all"}])),
                     "a file of rules that no item names", "rules-search-extract.md")

    def test_a_task_that_must_open_too_much(self):
        self.good(self.run_as("lead", "map", self.map))
        large = self.file("large.md", "A line of an earlier result that the task is told to open in full.\n" * 2400)
        self.refused(self.run_as("lead/o1", "sheet", self.write_sheet(full=[large])), "the task must open", "more than 150,000")

    def test_front_matter_written_at_a_save_changes_nothing(self):
        self.started(); self.worked(); self.passed()
        self.file("x-task-01-extract.md", '---\ntitle: "x"\ndoc-id: "mb-12345678"\n---\n\n' + self.extract)
        self.good(self.close())

    # ---- what is recorded is complete
    def test_a_map_that_is_not_complete(self):
        full = yaml.safe_load(open(self.map, encoding="utf-8"))
        for key, said in (("scope", "does not state its scope"), ("model", "model is sonnet or opus"), ("effort", "effort is low, medium or high"),
                          ("size", "does not state its size"), ("minutes", "its time limit"), ("needs", "a list of earlier tasks"), ("writes", "its writes")):
            task = {k: v for k, v in full["tasks"][0].items() if k != key}
            self.refused(self.run_as("lead", "map", self.file("bad-map.yaml", {**full, "tasks": [task]})), said)
        for change, said in (({"needs": [1]}, "a list of earlier tasks"), ({"model": "fable"}, "model is sonnet or opus"), ({"size": 300001}, "divide it")):
            self.refused(self.run_as("lead", "map", self.file("bad-map.yaml", {**full, "tasks": [{**full["tasks"][0], **change}]})), said)

    def test_a_task_with_a_new_title(self):
        full = yaml.safe_load(open(self.map, encoding="utf-8"))
        def renamed(title):
            return self.file("new-map.yaml", {**full, "tasks": [{**full["tasks"][0], "title": title}, *full["tasks"][1:]]})
        title = lambda: self.agent("SELECT title FROM tasks WHERE step_number = '33' AND task_no = 1").stdout
        self.good(self.run_as("lead", "map", self.map))
        self.good(self.run_as("lead", "map", renamed("Sign-in | David's second title")))
        self.assertIn("Sign-in | David's second title", title())
        code, said = self.run_as("lead", "map", renamed("Sign-in | David's second title"))
        self.assertEqual(code, 0, said); self.assertIn("0 with a new title", said)
        self.good(self.run_as("lead", "map", self.map))
        self.good(self.run_as("lead/o1", "sheet", self.sheet)); self.good(self.run_as("lead/w1", "start", self.sheet))
        self.worked(); self.passed(); self.good(self.close())
        self.refused(self.run_as("lead", "map", renamed("Another title")), "the title of closed tasks: [1]")

    def test_a_job_sheet_that_is_not_complete(self):
        self.good(self.run_as("lead", "map", self.map))
        record = lambda **changes: self.run_as("lead/o1", "sheet", self.write_sheet(**changes))
        self.refused(record(criteria=[]), "there is no criterion")
        self.refused(record(extract=self.file("other.md", self.extract)), "the name of the extract ends with")
        self.refused(record(items=[{"do": "x", "outputs": [self.out], "files": [self.rules, self.at + "/no-extract.md"]}]), "one that the Librarian made")
        self.refused(record(step=34), "the map does not hold this task", "the extract was made for Step 33")
        source = self.rule_text(1).split("\n")[2]
        self.file("x-task-01-extract.md", self.extract.replace(source, source + " and more"))
        self.refused(record(), "the extract: passage 1", "something else")
        short = re.sub(r"(?m)^- `C:.*d33-config\.md.*\n", "", self.extract)
        self.assertNotEqual(short, self.extract)
        self.file("x-task-01-extract.md", short)
        self.refused(record(), "not accounted for in the extract", "d33-config.md")

    def test_criteria_that_are_not_complete(self):
        self.good(self.run_as("lead", "map", self.map))
        good = {"must": "The result is clear to its reader", "sources": [1, "rules-search:1"], "read": "all of it"}
        for change, said in (({"criteria": [{**good, "sources": [1]}]}, "passage rules-search:1 of the files of rules has no criterion"),
                             ({"criteria": [{**good, "sources": ["rules-search:1"]}]}, "passage 1 of the extract has no criterion"),
                             ({"criteria": [{**good, "sources": [1, "rules-search:9", "rules-search:1"]}]}, "have no passage rules-search:9"),
                             ({"criteria": [{**good, "read": ""}]}, "proved by one of"),
                             ({"criteria": [{**good, "sources": [1, "rules-search:1", RULE + " > Nowhere"]}]}, "no such heading"),
                             ({"criteria": [{**good, "sources": []}]}, "names no source"),
                             ({"criteria": [{**good, "read": "", "run": "../../evil.py; rm x"}]}, "not a check program"),
                             ({"criteria": [{**good, "sources": [1]}], "no_rule": [{"passage": "rules-search:1", "why": ""}]}, "no reason is given")):
            self.write_criteria(**change)
            self.refused(self.run_as("lead/o1", "sheet", self.write_sheet()), said)
        self.write_criteria(criteria=[{**good, "sources": [1, RULE + " > Links"]}], no_rule=[{"passage": "rules-search:1", "why": "It only explains how to search"}])
        self.good(self.run_as("lead/o1", "sheet", self.write_sheet()))
        run = subprocess.run([sys.executable, f"{SCRIPTS}/check-task.py", "sheet", self.write_sheet()], capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout)

    def test_a_release_by_david(self):
        self.started()
        self.assertIn("only David", self.psql("pdlf_checker", "UPDATE tasks SET released_at = now(), release_reason = 'x'", ok=False).stderr)
        self.psql("pdlf_developer", "UPDATE tasks SET released_at = now(), release_reason = 'The check has a fault' WHERE task_no = 1")
        self.good(self.close())
        self.assertNotEqual(self.psql("pdlf_developer", "UPDATE tasks SET qc_at = now()", ok=False).returncode, 0)

    def test_the_proof_of_the_installer(self):
        with open(f"{SCRIPTS}/install-pdlf-lock.sh", encoding="utf-8") as f:
            proof = re.search(r"proof\(\) \{ cat <<'SQL'\n(.*?)\nSQL\n", f.read(), re.S)[1]
        self.assertEqual(self.psql("pdlf_checker", proof).stdout.strip().split("\n")[-1], "proved 0")
        broken = self.lock.replace("IF NEW.qc_by = NEW.session THEN", "IF false THEN")
        self.assertNotEqual(broken, self.lock)
        self.addCleanup(self.psql, "postgres", self.lock)
        self.psql("postgres", broken)
        self.assertIn("PROOF FAILED: a pass by the one who did it", self.psql("pdlf_checker", proof, ok=False).stderr)

    def test_the_columns_of_another_pass_are_removed(self):
        columns = "SELECT count(*) FROM information_schema.columns WHERE table_name = 'tasks' AND column_name ~ '^(method|quality)_'"
        self.psql("postgres", OLD.format("in_progress"))
        run = self.psql("postgres", self.lock, ok=False)
        self.assertIn("nothing was changed", run.stderr)
        self.assertEqual(self.psql("postgres", columns).stdout.strip(), "6")
        self.psql("postgres", "ALTER TABLE tasks DISABLE TRIGGER USER; UPDATE tasks SET status = 'superseded'; ALTER TABLE tasks ENABLE TRIGGER USER")
        self.psql("postgres", self.lock)
        self.assertEqual(self.psql("postgres", columns).stdout.strip(), "0")

    def test_a_ticket(self):
        self.psql("pdlf_agent", "INSERT INTO steps (project_slug, step_number, run, ticket, status) VALUES ('mb-1-fda','35','app1','01-x','in_progress'), ('mb-1-fda','39','app1','01-x','in_progress')")
        close = "UPDATE steps SET status = 'complete' WHERE ticket = '01-x' AND step_number = '{}'"
        self.assertIn("no task map", self.agent(close.format("35")).stderr)
        self.psql("pdlf_checker", "INSERT INTO tasks (project_slug, run, step_number, ticket, task_no, title) VALUES ('mb-1-fda','app1','39','01-x',1,'Ticket'); "
                                  "UPDATE tasks SET sheet = 's', sheet_hash = 'h'; UPDATE tasks SET status = 'in_progress', session = 'w', started_at = now()")
        self.assertEqual(self.agent(close.format("35")).returncode, 0)
        self.assertIn("LOCK", self.agent(close.format("39")).stderr)

    def test_the_lock_cannot_be_removed_or_misled(self):
        for text in ("DROP TABLE tasks", "DROP TRIGGER steps_guard ON steps", "ALTER TABLE steps DISABLE TRIGGER ALL",
                     "DROP FUNCTION steps_guard() CASCADE", "SET session_replication_role = replica", "CREATE TABLE public.other (a int)"):
            self.assertNotEqual(self.agent(text).returncode, 0, text)
        misled = self.agent("CREATE TEMP TABLE tasks AS SELECT p.slug AS project_slug, 'app1'::text AS run, '33'::text AS step_number, "
                            "''::text AS ticket, 'complete'::text AS status FROM projects p; UPDATE steps SET status = 'complete' WHERE step_number = '33'")
        self.assertIn("LOCK", misled.stderr + misled.stdout)

    def test_work_sent_together_with_the_start(self):
        # Claude Code stamps every command of one message with one moment; and a memory cleared before the start does not matter
        self.recorded()
        self.saw("lead/w1", "earlier work"); self.add("lead/w1", {"type": "system", "subtype": "compact_boundary"})
        self.known("lead/w1")
        self.used("lead/w1", "Bash", {"command": f"python3 {SCRIPTS}/pdlf-task.py start {self.sheet}"})
        record = f"{self.records}/p/lead/subagents/agent-w1.jsonl"
        with open(record, encoding="utf-8") as f:
            moment = json.loads(f.readlines()[-1])["timestamp"]
        with open(record, "a", encoding="utf-8") as f:
            for kind, block in (("user", {"type": "tool_result", "content": self.rule_text()}),
                                ("assistant", {"type": "tool_use", "name": "Write", "input": {"file_path": self.out}})):
                f.write(json.dumps({"type": kind, "timestamp": moment, "message": {"content": [block]}}) + "\n")
        with open(self.out, "w", encoding="utf-8") as f:
            f.write("# Result\n\nThis is the finished result of the test task, long enough to tell apart.\n")
        env = dict(os.environ, CLAUDE_CODE_SESSION_ID="lead", MB_SESSION_RECORDS=self.records, MB_LEDGER_TEST=json.dumps(self.command("pdlf_checker")))
        run = subprocess.run([sys.executable, f"{SCRIPTS}/pdlf-task.py", "start", self.sheet], capture_output=True, text=True, env=env)
        self.assertEqual(run.returncode, 0, run.stdout)
        self.good(self.run_as("lead/w1", "check", self.sheet))

    def test_the_step_progress_log(self):
        os.environ["MB_PROGRESS_HOME"] = self.at
        self.addCleanup(os.environ.pop, "MB_PROGRESS_HOME", None)
        log = lambda: open(self.at + "/step-progress-log.md", encoding="utf-8").read()
        self.started()
        self.assertIn("🔄 Being done", log())
        self.assertIn("0 of 1 tasks done", log())
        self.worked()
        self.passed()
        self.assertIn("🔄 Checked, being closed", log())
        self.good(self.close())
        self.assertIn("✅ Done", log())
        self.assertIn("1 of 1 tasks done", log())
        self.psql("postgres", "INSERT INTO tasks (project_slug, run, step_number, task_no, title, created_at) "
                              "VALUES ('mb-1-fda', 'app1', '34', 1, 'The next step', now() + interval '1 minute')")
        self.good(self.run_as("lead", "progress", "mb-1-fda"))
        self.assertIn("The next step", log())
        self.assertNotIn("✅", log())                       # the list of the step before is cleared

    def test_steps_closed_before_the_lock_and_entries(self):
        self.psql("postgres", "ALTER TABLE steps DISABLE TRIGGER steps_guard; INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda','22','app1','complete'); ALTER TABLE steps ENABLE TRIGGER steps_guard")
        self.assertEqual(self.agent("UPDATE steps SET notes_for_next_session = 'x' WHERE step_number = '22'").returncode, 0)
        self.assertEqual(self.agent("INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda','04','f1','complete')").returncode, 0)


if __name__ == "__main__":
    unittest.main()
