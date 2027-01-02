"""Proves, on a throwaway ledger, that a whole group of tickets can be locked and gated under one name, and that David's two
views, the step progress log and the devlog, show it rightly.

  python3 /mnt/c/pdlf/pdlf-library/claudes-workshop/test_group_lock.py              these tests, and those of test_lock.py
  python3 /mnt/c/pdlf/pdlf-library/claudes-workshop/test_group_lock.py Group         these tests only
  python3 /mnt/c/pdlf/pdlf-library/claudes-workshop/test_group_lock.py base.Lock     those of test_lock.py only

The programs tested are the installed ones, with those of the folder group-views put over them. It uses the throwaway
database, made-up project and made-up sessions of agency/tests/test_lock.py. It never reaches the PDLF ledger. Of the real
project it only reads the names of the tickets and the ticket list."""
import atexit, glob, importlib.util, os, re, shutil, sys, tempfile, unittest

sys.dont_write_bytecode = True
INSTALLED, CORRECTED = "/mnt/c/mybizz/scripts", os.path.join(os.path.dirname(os.path.abspath(__file__)), "group-views")
TRIAL = tempfile.mkdtemp(prefix="group-views-")
atexit.register(shutil.rmtree, TRIAL, True)
for path in [p for kind in ("py", "sh", "sql", "sources") for p in glob.glob(f"{INSTALLED}/*.{kind}")] + glob.glob(CORRECTED + "/pdlf-*.py"):
    shutil.copy(path, TRIAL)
os.environ["MB_SCRIPTS"] = TRIAL
sys.path.insert(0, "/mnt/c/pdlf/pdlf-library/agency/tests")
import test_lock as base

REAL = "/mnt/c/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1"
GATES = """
CREATE TABLE gates (id serial PRIMARY KEY, project_slug text, step_id integer NOT NULL REFERENCES steps(id) ON DELETE CASCADE,
  gate_name text, passed boolean, approved_at timestamptz, reopened_at timestamptz, reopen_reason text, notes text);
GRANT SELECT, INSERT, UPDATE ON gates TO pdlf_developer; GRANT USAGE ON SEQUENCE gates_id_seq TO pdlf_developer;
GRANT SELECT ON steps TO pdlf_developer;
"""
COUNTS = ("complete", "skipped", "in_progress", "blocked", "pending")


def program(folder):
    spec = importlib.util.spec_from_file_location("devlog", folder + "/pdlf-devlog.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Group(base.Lock):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.psql("postgres", GATES)

    def row(self, name):
        self.psql("pdlf_agent", f"INSERT INTO steps (project_slug, step_number, run, ticket, status) VALUES ('mb-1-fda','35','app1','{name}','in_progress')")

    def close(self, name):
        return self.agent(f"UPDATE steps SET status = 'complete' WHERE ticket = '{name}' AND step_number = '35'")

    def lock_group(self, name, qc, tickets):
        """A group of tickets, from start to lock, as one piece of work."""
        work, home = ("mb-1-fda", "app1", "35", name), self.library + "/pdlf-outputs/e35"
        self.row(name)
        self.good(self.run_as("one", "start", *work), "STARTED")
        self.assertIn("LOCK", self.close(name).stderr)                      # not closed before the QC
        made = []
        for t in tickets:
            rules = self.file(f"{home}/librarian/{t}/mb-1-fda-e35-app1-{t}-links-extract.md", self.extract)
            self.saw("one", rules)                                          # the Librarian's folder of each ticket
            made.append(self.wrote(f"{self.at}/dev-mb-1-fda/mb-1-fda-app1/server_{t.replace('-', '_')}.py",
                                   f"def result():\n    return 'the finished result of ticket {t}'\n"))
        made.append(self.wrote(f"{home}/mb-1-fda-e35-app1-{name}-receipt.md", f"# Receipt\n\nThe group {name} is finished.\n"))
        self.good(self.run_as("one", "finish", *work), "READY", f"{len(made)} file(s)", f"INSPECTION mb-1-fda app1 35 {name}")
        code, said = self.run_as(f"one/{qc}", "inspect", *work)
        self.good((code, said), *made)                                      # the QC is given the work of every ticket
        self.assertEqual(said.count("TEST     "), 1)                        # each test is asked once for the whole group
        self.saw(f"one/{qc}", *made[:-1])
        verdict = self.file(f"{home}/qc/mb-1-fda-e35-app1-{name}-verdict-1.yaml", {"checks": [
            {"test": "T-35", "place": made[0], "answer": "Every ticket of the group does what it says", "result": "met"}]})
        self.refused(self.run_as(f"one/{qc}", "verdict", *work, verdict), "not read by the QC")
        self.saw(f"one/{qc}", made[-1])
        self.good(self.run_as(f"one/{qc}", "verdict", *work, verdict), "LOCKED")
        self.assertEqual(self.close(name).returncode, 0)

    # ---- the lock and the gate
    def test_the_name_group_1_is_refused(self):
        self.row("group-1")
        self.refused(self.run_as("one", "start", "mb-1-fda", "app1", "35", "group-1"), "a ticket is named with Step 35")

    def test_two_groups_lock_one_after_the_other(self):
        self.lock_group("1-group", "q1", ["01-f-001-a", "02-f-001-b"])
        self.lock_group("2-group", "q2", ["07-f-002-a", "08-f-002-b"])

    def test_the_gate_of_a_group(self):
        """The statements of pdlf-gate.sh, as its user. The script itself is David's, and is not run here."""
        with open(INSTALLED + "/pdlf-gate.sh", encoding="utf-8") as f:
            self.assertIn('valid_name() { [[ "$1" =~ ^[a-z0-9-]+$ ]]', f.read())
        self.lock_group("1-group", "q1", ["01-f-001-a", "02-f-001-b"])
        found = self.psql("pdlf_developer", "SELECT id FROM steps WHERE project_slug = 'mb-1-fda' AND step_number = '35' AND run = 'app1' AND ticket = '1-group'").stdout.strip()
        self.assertRegex(found, r"^\d+$")
        self.psql("pdlf_developer", "INSERT INTO gates (project_slug, step_id, gate_name, passed, approved_at, notes) SELECT 'mb-1-fda', id, "
                                    f"'build-verified', true, now(), 'test' FROM steps WHERE id IN ({found})")
        self.assertEqual(self.psql("pdlf_developer", f"SELECT count(*) FROM gates WHERE step_id = {found} AND passed AND reopened_at IS NULL").stdout.strip(), "1")

    # ---- the step progress log
    def real_tickets(self):
        names = [os.path.basename(p)[:-3] for p in sorted(glob.glob(REAL + "/[0-9]*-f-*.md"))]
        self.assertEqual(len(names), 41)
        for name in names:
            self.file(f"{self.library}/pdlf-tickets/app1/{name}.md", "# Ticket\n")
        shutil.copy(REAL + "/ticket-list.md", f"{self.library}/pdlf-tickets/app1/ticket-list.md")
        return names

    def log(self):
        with open(self.library + "/step-progress-log.md", encoding="utf-8") as f:
            text = f.read()
        return text, re.findall(r"(?m)^\| (\d+) \| ([^|]+) \| ([^|]+) \|", text)

    def test_the_progress_log_shows_the_tickets_of_a_group(self):
        names = self.real_tickets()
        self.row("2-group")
        self.good(self.run_as("one", "start", "mb-1-fda", "app1", "35", "2-group"))
        text, lines = self.log()
        self.assertEqual([n for n, _t, s in lines if "Being done" in s], ["07", "08", "09", "10", "11"])
        self.assertIn("**Where we are:** 0 of 41", text)
        self.lock_group("1-group", "q1", names[:6])
        text, lines = self.log()
        self.assertEqual([f"{n}-{t}" for n, t, _s in lines], names)         # every ticket once, in build order
        self.assertEqual([n for n, _t, s in lines if "Done" in s], ["01", "02", "03", "04", "05", "06"])
        self.assertIn("**Where we are:** 6 of 41", text)

    # ---- the devlog
    def devlog(self, folder, state, waiting=()):
        """The devlog of made-up ledger data. state: {ticket or group: (status of Step 35, gate passed, ready)}."""
        count = {k: sum(s[0] == k for s in state.values()) for k in COUNTS}
        early = [{"run": "app1", "step_number": n, "rows": 1, **{k: int(k == "complete") for k in COUNTS}, "gates_passed": 1, "gates_reopened": 0, "issues": 0}
                 for n in "11 12 14 15 16 17 18 19 20 21 22 23 26 31 32 33 34".split()]
        data = {"project_name": "Test", "entries": [{"run": "app1", "step": "02", "app_number": 1, "record": {"route": "application"}}],
                "steps": early + [{"run": "app1", "step_number": "35", "rows": len(state), **count, "gates_passed": sum(s[1] for s in state.values()),
                                   "gates_reopened": 0, "issues": 0}],
                "tickets": [{"run": "app1", "ticket": t, "steps": {"35": s[0]}, "passed": s[1], "ready": s[2]} for t, s in state.items()],
                "waiting": list(waiting)}
        return program(folder).build(data, self.library)

    def test_the_devlog_of_groups_is_that_of_their_tickets(self):
        """A group under one name gives the devlog that the installed program gives for the same tickets one by one."""
        names = self.real_tickets()
        done, ready = ("complete", True, False), ("in_progress", False, True)
        spans = {1: (0, 6), 2: (6, 11), 3: (11, 16), 4: (16, 21), 5: (21, 28), 6: (28, 33), 7: (33, 41)}
        for groups in ({1: done}, {1: done, 2: ready}, {n: done for n in spans}):
            one_by_one = {t: s for g, s in groups.items() for t in names[slice(*spans[g])]}
            self.assertEqual(self.devlog(TRIAL, {f"{g}-group": s for g, s in groups.items()}), self.devlog(INSTALLED, one_by_one))
            self.assertEqual(self.devlog(TRIAL, one_by_one), self.devlog(INSTALLED, one_by_one))      # single tickets: as before
        self.assertIn("| 35 | Build Tickets (Gate) | Run Completed |", self.devlog(TRIAL, {f"{n}-group": done for n in spans}))

    def test_the_devlog_names_a_group_at_work(self):
        self.real_tickets()
        text = self.devlog(TRIAL, {"1-group": ("complete", True, False), "2-group": ("blocked", False, False)},
                           [{"run": "app1", "step": "35", "ticket": "2-group", "status": "blocked", "notes": "", "blockers": "A question"}])
        self.assertIn("**Now:** Step 35, Build Tickets, group 2 (blocked).\n", text)
        self.assertIn("**Waiting for David:** Step 35, group 2: A question.", text)
        self.assertIn("WIP (6 of 41 tickets, blocked)", text)


def load_tests(loader, _tests, _pattern):
    """Every test of the lock once, then the tests of the group."""
    return unittest.TestSuite([loader.loadTestsFromTestCase(base.Lock), loader.loadTestsFromName("Group", sys.modules[__name__])])


def own_only(loader, names=unittest.TestLoader.getTestCaseNames):
    """Group takes over the tools of Lock; the tests of Lock run once, under Lock."""
    return lambda case: [n for n in names(loader, case) if case is not Group or n in vars(Group)]


if __name__ == "__main__":
    unittest.defaultTestLoader.getTestCaseNames = own_only(unittest.defaultTestLoader)
    unittest.main(verbosity=2)
