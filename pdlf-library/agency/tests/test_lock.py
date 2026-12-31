"""The tests of the lock, on a throwaway database, a made-up project and made-up session records.

  python3 /mnt/c/pdlf/pdlf-library/agency/tests/test_lock.py [Lock.test_a_step_from_start_to_lock ...]

Needs PostgreSQL's own programs in WSL (initdb, pg_ctl, psql). It never reaches the PDLF ledger or a real project."""
import datetime, glob, json, os, re, shutil, subprocess, sys, tempfile, unittest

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
STEP = ("mb-1-fda", "app1", "33")
TICKET = ("mb-1-fda", "app1", "39", "01-x")
OLD = ("ALTER TABLE tasks DISABLE TRIGGER USER; ALTER TABLE tasks ADD method_at timestamptz, ADD method_by text, ADD method_hash text, ADD quality_at timestamptz, "
       "ADD quality_by text, ADD quality_hash text; INSERT INTO tasks (project_slug, run, step_number, task_no, title, status, method_at) "
       "VALUES ('mb-1-fda', 'old', '33', 1, 'Old', '{}', now()); ALTER TABLE tasks ENABLE TRIGGER USER;")
RESULT = "# Result\n\nThis is the finished result of the step, long enough to tell apart.\nThe second line of it holds one filled button.\n"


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
            cls.lock = f.read()
        cls.psql("postgres", cls.lock)
        cls.psql("postgres", cls.lock)                      # it may be run again without harm
        cls.factory = cls.home + "/factory"                 # made-up test lists
        for phase, steps in (("d", ("33", "34")), ("e", ("35", "35a", "40", "40b", "36", "37", "38", "38a", "39"))):
            os.makedirs(f"{cls.factory}/phase-{phase}-x")
            for step in steps:
                with open(f"{cls.factory}/phase-{phase}-x/{phase}{step}-test-spec.md", "w", encoding="utf-8") as f:
                    f.write(f"# Tests\n\n| Test | Pass |\n|---|---|\n| T-{step} | It is right |\n")
        with open(cls.home + "/list.yaml", "w", encoding="utf-8") as f:
            yaml.safe_dump({"request": "The links", "passages": [{"from": RULE, "heading": "Links", "why": "the step"}]}, f)
        run(sys.executable, f"{SCRIPTS}/extract.py", "make", cls.home + "/list.yaml", cls.home + "/x-extract.md")
        with open(cls.home + "/x-extract.md", encoding="utf-8") as f:
            cls.extract = f.read()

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
        self.records, self.clock = self.at + "/records", 0
        self.library = self.at + "/dev-mb-1-fda/mb-1-fda-project-library"
        self.folder = self.library + "/pdlf-outputs/d33"
        self.out, self.receipt = self.folder + "/mb-1-fda-d33-app1-result.md", self.folder + "/mb-1-fda-d33-app1-receipt.md"
        self.rules = self.folder + "/librarian/mb-1-fda-d33-app1-links-extract.md"
        self.app = self.at + "/dev-mb-1-fda/mb-1-fda-app1/server.py"
        self.file(self.rules, self.extract)
        self.file(self.library + "/planned-work/list.md", "# Planned\n")
        self.known("one"); self.known("one/q1", "qc"); self.known("one/q2", "qc"); self.known("one/q3", "qc")

    def file(self, path, data):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(data if isinstance(data, str) else yaml.safe_dump(data, sort_keys=False))
        return path

    # ---- made-up session records
    def record(self, who):
        session, _slash, agent = who.partition("/")
        return f"{self.records}/p/{session}/subagents/agent-{agent}.jsonl" if agent else f"{self.records}/p/{session}.jsonl"

    def known(self, who, kind=None, by=""):
        """Claude Code's own note of which agent this is and who started it."""
        os.makedirs(os.path.dirname(self.record(who)), exist_ok=True)
        open(self.record(who), "a").close()
        if "/" in who:
            with open(self.record(who)[:-6] + ".meta.json", "w") as f:
                json.dump({"agentType": kind, **({"parentAgentId": by} if by else {})}, f)

    def add(self, who, kind, block):
        self.clock += 1
        moment = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(milliseconds=self.clock)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
        with open(self.record(who), "a", encoding="utf-8") as f:
            f.write(json.dumps({"type": kind, "timestamp": moment, "message": {"content": [block]}}) + "\n")

    def saw(self, who, *files):
        for path in files:
            with open(path, encoding="utf-8") as f:
                self.add(who, "assistant", {"type": "tool_use", "name": "Read", "input": {"file_path": path}})
                self.add(who, "user", {"type": "tool_result", "content": f.read()})

    def wrote(self, path, text, who="one"):
        self.add(who, "assistant", {"type": "tool_use", "name": "Write", "input": {"file_path": path}})
        return self.file(path, text)

    def run_as(self, who, command, *words):
        self.add(who, "assistant", {"type": "tool_use", "name": "Bash", "input": {"command": " ".join((f"python3 {SCRIPTS}/pdlf-task.py", command, *words))}})
        env = dict(os.environ, CLAUDE_CODE_SESSION_ID=who.split("/")[0], MB_SESSION_RECORDS=self.records, MB_FACTORY=self.factory, MB_DEV=self.at,
                   MB_LEDGER_TEST=json.dumps(getattr(self, "ledger", None) or self.command("pdlf_checker")))
        run = subprocess.run([sys.executable, f"{SCRIPTS}/pdlf-task.py", command, *words], capture_output=True, text=True, env=env)
        return run.returncode, run.stdout + run.stderr

    def good(self, result, *said):
        self.assertEqual(result[0], 0, result[1])
        for text in said:
            self.assertIn(text, result[1])

    def refused(self, result, *said):
        self.assertEqual(result[0], 1, result[1])
        for text in said:
            self.assertIn(text, result[1])

    def agent(self, text):
        return self.psql("pdlf_agent", text, ok=False)

    def status(self):
        return self.psql("postgres", "SELECT string_agg(status, ',' ORDER BY task_no) FROM tasks").stdout.strip()

    # ---- the usual course
    def begun(self):
        self.good(self.run_as("one", "start", *STEP), "STARTED", "/d33/librarian")
        self.saw("one", self.rules)
        self.wrote(self.out, RESULT)
        self.wrote(self.receipt, "# Receipt\n\nThe step is finished and its result is in place.\n")

    def finished(self):
        self.begun()
        self.good(self.run_as("one", "finish", *STEP), "READY", "INSPECTION mb-1-fda app1 33")

    def verdict(self, look, *checks, name="mb-1-fda-d33-app1", folder=None):
        return self.file(f"{folder or self.folder}/qc/{name}-verdict-{look}.yaml", {"checks": list(checks)})

    def met(self, **more):
        return {"test": "T-33", "place": self.out + " > Result", "answer": "The result is there and right", "result": "met", **more}

    def fault(self, **more):
        return self.met(result="fault", rule=self.rules + " > Links", correction="Two buttons, one of them filled", **more)

    # ---- the tests
    def test_a_step_from_start_to_lock(self):
        close = "UPDATE steps SET status = 'complete' WHERE step_number = '33'"
        self.assertIn("LOCK", self.agent(close).stderr)
        self.finished()
        self.assertIn("LOCK", self.agent(close).stderr)
        self.good(self.run_as("one/q1", "inspect", *STEP), "look 1 of 2", "TEST     T-33", self.out, self.receipt, "verdict-1.yaml")
        self.saw("one/q1", self.out, self.receipt)
        self.good(self.run_as("one/q1", "verdict", *STEP, self.verdict(1, self.met())), "LOCKED")
        self.assertEqual(self.agent(close).returncode, 0)
        self.refused(self.run_as("one", "finish", *STEP), "is closed")
        self.good(self.run_as("one", "show", *STEP), "Done")
        # a step opened again is done and locked again
        self.assertEqual(self.agent("UPDATE steps SET status = 'in_progress' WHERE step_number = '33'").returncode, 0)
        self.assertIn("LOCK", self.agent(close).stderr)

    def test_who_runs_what(self):
        self.known("one/w1", "general-purpose"); self.known("one/l1", "librarian")
        for who in ("one/w1", "one/l1", "one/q1"):
            self.refused(self.run_as(who, "start", *STEP), "the session that does the step")
        self.finished()
        v = self.verdict(1, self.met())
        self.known("one/q8", "qc", by="w1"); self.known("two"); self.known("two/q9", "qc")
        for who in ("one", "one/w1", "one/l1", "one/q8", "two/q9"):
            if "/" in who:
                self.saw(who, self.out, self.receipt)
            self.refused(self.run_as(who, "verdict", *STEP, v), "only a QC started by the session that did the step")
        self.refused(self.run_as("one/q1", "finish", *STEP), "the session that does the step")
        self.assertEqual(self.status(), "in_progress")

    def test_what_finish_refuses(self):
        self.refused(self.run_as("one", "finish", *STEP), "not started")
        self.begun()
        os.remove(self.receipt)
        self.refused(self.run_as("one", "finish", *STEP), "has no receipt")
        self.wrote(self.receipt, "# Receipt\n\n## Canonical files read\n\n| File | Applied |\n|---|---|\n| spec-translation | Every text |\n")
        self.refused(self.run_as("one", "finish", *STEP), "the receipt says it was read", "spec-translation")
        self.wrote(self.receipt, "# Receipt\n\nThe colour is to be decided in a later step.\n")
        self.refused(self.run_as("one", "finish", *STEP), "a note leaves work for later")
        self.wrote(self.receipt, "# Receipt\n\nThe step is finished.\n")
        checks = self.wrote(self.folder + "/mb-1-fda-d33-app1-checks.xml", "<testsuite><testcase name='one filled button'><failure/></testcase></testsuite>")
        self.refused(self.run_as("one", "finish", *STEP), "the test did not pass: one filled button")
        self.wrote(checks, "<testsuite><testcase name='one filled button'/></testsuite>")
        self.psql("pdlf_agent", "INSERT INTO triage_findings (step_id, finding_id, triage_label) SELECT id, 'T-1', 'ready-for-human' FROM steps")
        self.refused(self.run_as("one", "finish", *STEP), "a finding is open: T-1")
        self.file(self.library + "/planned-work/list.md", "# Planned\n\nT-1 waits for the live address.\n")
        self.good(self.run_as("one", "finish", *STEP), "READY")
        body = self.extract.index("~~~~\n") + 5
        self.file(self.rules, self.extract[:body] + "Another rule than the source has.\n" + self.extract[body:])
        self.refused(self.run_as("one", "finish", *STEP), "the Librarian makes this file again")

    def test_the_qc_reads_all_and_answers_all(self):
        self.finished()
        self.refused(self.run_as("one/q1", "verdict", *STEP, self.verdict(1, self.met())), "not read by the QC", "result.md", "receipt.md")
        self.saw("one/q1", self.out, self.receipt)
        self.refused(self.run_as("one/q1", "verdict", *STEP, self.verdict(1, self.met(test="T-9"))), "no check answers the test T-33")
        self.refused(self.run_as("one/q1", "verdict", *STEP, self.verdict(1, self.met(answer=""))), "does not say what was seen")
        self.refused(self.run_as("one/q1", "verdict", *STEP, self.verdict(1, self.met(result="fault"))), "without its rule or its correction")
        self.refused(self.run_as("one/q1", "verdict", *STEP, self.file(self.at + "/other.yaml", "checks: []")), "the verdict of this look is")
        self.good(self.run_as("one/q1", "verdict", *STEP, self.verdict(1, self.met())), "LOCKED")

    def test_work_changed_after_finish(self):
        self.finished()
        self.saw("one/q1", self.out, self.receipt)
        self.wrote(self.out, RESULT + "A line that was added after the step was finished.\n")
        self.refused(self.run_as("one/q1", "verdict", *STEP, self.verdict(1, self.met())), "CHANGED")
        self.refused(self.run_as("one/q1", "inspect", *STEP), "CHANGED")

    def test_front_matter_written_at_a_save_changes_nothing(self):
        self.finished()
        self.saw("one/q1", self.out, self.receipt)
        self.file(self.out, '---\ntitle: "x"\ndoc-id: "mb-12345678"\n---\n' + RESULT)
        self.known("one/q1", "qc")
        self.good(self.run_as("one/q1", "inspect", *STEP))

    def test_the_second_look_sees_the_corrections_only_and_there_is_no_third(self):
        self.finished()
        self.saw("one/q1", self.out, self.receipt)
        self.good(self.run_as("one/q1", "verdict", *STEP, self.verdict(1, self.fault())), "RECORDED: 1 fault(s)", "stays open")
        self.refused(self.run_as("one/q1", "verdict", *STEP, self.verdict(2, self.met())), "CHANGED")
        self.wrote(self.out, RESULT.replace("holds one filled button", "holds two buttons, one of them filled"))
        self.good(self.run_as("one", "finish", *STEP), "READY")
        code, said = self.run_as("one/q2", "inspect", *STEP)
        self.good((code, said), "look 2 of 2", "FAULT    1.", "Two buttons, one of them filled", "result.md: lines 4\n", "verdict-2.yaml")
        self.assertNotIn("receipt.md", said)
        self.saw("one/q2", self.out)
        self.refused(self.run_as("one/q2", "verdict", *STEP, self.verdict(2, self.met())), "no check answers fault 1")
        self.good(self.run_as("one/q2", "verdict", *STEP, self.verdict(2, self.fault(fault=1))), "looked twice", "tell David")
        self.refused(self.run_as("one", "finish", *STEP), "looked twice")
        self.refused(self.run_as("one/q3", "inspect", *STEP), "looked twice")
        self.assertEqual(self.status(), "in_progress")

    def test_a_second_look_without_a_fault_locks(self):
        self.finished()
        self.saw("one/q1", self.out, self.receipt)
        self.good(self.run_as("one/q1", "verdict", *STEP, self.verdict(1, self.fault())))
        self.wrote(self.out, RESULT.replace("holds one filled button", "holds two buttons, one of them filled"))
        self.good(self.run_as("one", "finish", *STEP))
        self.saw("one/q2", self.out)
        self.good(self.run_as("one/q2", "verdict", *STEP, self.verdict(2, self.met(fault=1))), "LOCKED")

    def test_work_outside_the_step_folder(self):
        self.begun()
        self.wrote(self.app, "def result():\n    return 'the finished result of the step'\n")
        self.good(self.run_as("one", "finish", *STEP), "3 file(s)")
        self.good(self.run_as("one/q1", "inspect", *STEP), self.app)
        self.refused(self.run_as("one", "start", *STEP, "/mnt/c/pdlf/pdlf-library/README.md"), "only a document or code of this project")
        design = self.file(self.library + "/docs-local/DESIGN.md", "# Design\n\nThe colours of the application stand here.\n")
        self.good(self.run_as("one", "start", *STEP, design), "UNDER WAY", "2 file(s)")

    def test_a_new_session_goes_on(self):
        self.begun()
        self.wrote(self.app, "def result():\n    return 'the finished result of the step'\n")
        self.known("two"); self.known("two/q1", "qc")
        self.refused(self.run_as("two", "finish", *STEP), "another session began this step")
        self.good(self.run_as("two", "start", *STEP), "STARTED")
        self.good(self.run_as("two", "finish", *STEP), "3 file(s)")
        self.saw("two/q1", self.out, self.receipt, self.app)
        self.good(self.run_as("two/q1", "verdict", *STEP, self.verdict(1, self.met())), "LOCKED")
        self.assertEqual(self.status(), "complete")

    def test_a_gate_step_and_a_new_round_after_a_no(self):
        gate = ("mb-1-fda", "app1", "34")
        self.psql("pdlf_agent", "INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda', '34', 'app1', 'in_progress')")
        home = self.library + "/pdlf-outputs/d34"
        self.good(self.run_as("one", "start", *gate))
        summary = self.wrote(home + "/mb-1-fda-d34-app1-gate.md", "# Summary\n\nThe summary that David approves at the gate.\n")
        self.good(self.run_as("one", "finish", *gate), "READY")                     # its receipt comes after the gate
        self.saw("one/q1", summary)
        v = self.verdict(1, {"test": "T-34", "place": "the gate", "answer": "Only David's word proves it", "result": "gate"}, name="mb-1-fda-d34-app1", folder=home)
        self.good(self.run_as("one/q1", "verdict", *gate, v), "LOCKED")
        self.good(self.run_as("one", "start", *gate), "STARTED")                    # David said no: the row is still open
        self.assertEqual(self.status(), "complete,in_progress")
        self.assertIn("LOCK", self.agent("UPDATE steps SET status = 'complete' WHERE step_number = '34'").stderr)
        self.wrote(summary, "# Summary\n\nThe corrected summary that David approves at the gate.\n")
        self.good(self.run_as("one", "finish", *gate), "READY")
        self.saw("one/q2", summary)
        v = self.verdict(1, {"test": "T-34", "place": "the gate", "answer": "Only David's word proves it", "result": "gate"}, name="mb-1-fda-d34-app1", folder=home)
        self.good(self.run_as("one/q2", "verdict", *gate, v), "LOCKED")
        self.assertEqual(self.agent("UPDATE steps SET status = 'complete' WHERE step_number = '34'").returncode, 0)

    def test_a_ticket(self):
        self.psql("pdlf_agent", "INSERT INTO steps (project_slug, step_number, run, ticket, status) VALUES ('mb-1-fda','35','app1','01-x','in_progress'), ('mb-1-fda','39','app1','01-x','in_progress')")
        close = "UPDATE steps SET status = 'complete' WHERE ticket = '01-x' AND step_number = '{}'"
        self.assertIn("LOCK", self.agent(close.format("35")).stderr)
        self.refused(self.run_as("one", "start", "mb-1-fda", "app1", "35"), "a ticket is named with Steps 35 to 40B")
        self.good(self.run_as("one", "start", "mb-1-fda", "app1", "35", "01-x"), "Step 39, ticket 01-x")
        self.assertEqual(self.agent(close.format("35")).returncode, 0)
        self.assertIn("LOCK", self.agent(close.format("39")).stderr)
        self.wrote(self.app, "def result():\n    return 'the finished result of the ticket'\n")
        self.refused(self.run_as("one", "finish", *TICKET), "has no receipt", "e35/mb-1-fda-e35-app1-01-x-receipt.md")
        receipt = self.wrote(self.library + "/pdlf-outputs/e35/mb-1-fda-e35-app1-01-x-receipt.md", "# Receipt\n\nStep 35 of the ticket is finished.\n")
        self.good(self.run_as("one", "finish", *TICKET), "INSPECTION mb-1-fda app1 39 01-x")
        self.saw("one/q1", self.app, receipt)
        checks = [{"test": f"T-{s}", "place": self.app, "answer": "The ticket does what it says", "result": "met"} for s in ("35", "35a", "40", "40b", "36", "37", "38", "38a", "39")]
        v = self.verdict(1, *checks, name="mb-1-fda-e39-app1-01-x", folder=self.library + "/pdlf-outputs/e39")
        self.good(self.run_as("one/q1", "verdict", *TICKET, v), "LOCKED: Step 39, ticket 01-x")
        self.assertEqual(self.agent(close.format("39")).returncode, 0)

    def test_the_check_cannot_run(self):
        self.finished()
        self.ledger = ["false"]
        self.assertEqual(self.run_as("one/q1", "verdict", *STEP, self.verdict(1, self.met()))[0], 2)
        self.assertEqual(self.status(), "in_progress")

    def test_a_pass_by_a_plain_command(self):
        self.finished()
        for text in ("UPDATE tasks SET qc_at = now()", "INSERT INTO tasks (project_slug, run, step_number, task_no, title) VALUES ('mb-1-fda','app1','33',2,'x')",
                     "DELETE FROM tasks", "DROP TABLE tasks", "ALTER TABLE steps DISABLE TRIGGER ALL", "SET ROLE pdlf_checker", "DROP TRIGGER steps_guard ON steps",
                     "DROP FUNCTION steps_guard() CASCADE", "SET session_replication_role = replica", "CREATE TABLE public.other (a int)"):
            run = self.agent(text)
            self.assertNotEqual(run.returncode, 0, text)
            self.assertRegex(run.stderr, "permission denied|must be owner|not the owner")
        misled = self.agent("CREATE TEMP TABLE tasks AS SELECT p.slug AS project_slug, 'app1'::text AS run, '33'::text AS step_number, "
                            "''::text AS ticket, 'complete'::text AS status FROM projects p; UPDATE steps SET status = 'complete' WHERE step_number = '33'")
        self.assertIn("LOCK", misled.stderr + misled.stdout)

    def test_a_step_that_is_not_locked_never_closes(self):
        self.assertIn("LOCK", self.agent("UPDATE steps SET status = 'skipped' WHERE step_number = '33'").stderr)
        self.assertIn("LOCK", self.agent("INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda','34','app1','complete')").stderr)
        self.assertIn("LOCK", self.agent("INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda','03','app1','complete'); "
                                         "UPDATE steps SET step_number = '34' WHERE step_number = '03'").stderr)
        self.assertEqual(self.agent("INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda','04','f1','complete')").returncode, 0)

    def test_a_release_by_david(self):
        self.begun()
        self.assertIn("only David", self.psql("pdlf_checker", "UPDATE tasks SET released_at = now(), release_reason = 'x'", ok=False).stderr)
        self.psql("pdlf_developer", "UPDATE tasks SET released_at = now(), release_reason = 'The check has a fault' WHERE task_no = 1")
        self.assertNotEqual(self.psql("pdlf_developer", "UPDATE tasks SET qc_at = now()", ok=False).returncode, 0)
        self.good(self.run_as("one", "finish", *STEP), "released by David")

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

    def test_the_step_progress_log(self):
        log = lambda: open(self.library + "/step-progress-log.md", encoding="utf-8").read()
        self.begun()
        self.assertIn("🔄 Being done", log())
        self.good(self.run_as("one", "finish", *STEP))
        self.assertIn("🔄 Finished, being checked", log())
        self.saw("one/q1", self.out, self.receipt)
        self.good(self.run_as("one/q1", "verdict", *STEP, self.verdict(1, self.met())))
        self.assertIn("✅ Done", log())


if __name__ == "__main__":
    unittest.main()
