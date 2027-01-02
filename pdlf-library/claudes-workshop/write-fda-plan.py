#!/usr/bin/env python3
"""Writes the Mybizz-FDA build plan into the sheet fda-Planner: step, ticket, activity, who, status, reason pending, and the bars.
A bar is a letter in the grid: C Claude, D David, Q the QC. Typing or deleting a letter moves the bar. --write saves the planner."""
import copy, datetime, glob, os, re, sys
import openpyxl
from openpyxl.formatting.formatting import ConditionalFormattingList
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter as letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import TableColumn

BOOK = "/mnt/c/pdlf/pdlf-library/agency/pdlf-planner.xlsx"
KEPT = "/mnt/c/pdlf/pdlf-library/claudes-workshop/pdlf-planner-all-activities.xlsx"
TICKETS = "/mnt/c/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1"
C, D, Q = "Claude", "David", "QC"
day = lambda n: datetime.date(2027, 1, n)
plan = []                                      # step, ticket, activity, who, status, reason, first day, last day


def step(name, *rows):
    for n, r in enumerate(rows, 1):
        ticket, text, who, a, b = r[:5]
        status, reason = (list(r[5:]) + ["Todo", ""])[:2] if len(r) > 5 else ("Todo", "")
        if len(r) == 6:
            reason = ""
        plan.append((name, ticket, f"{n:02} {text}", who, status, reason, day(a), day(b)))


table = [[c.strip() for c in l.strip().strip("|").split("|")] for l in open(f"{TICKETS}/ticket-list.md", encoding="utf-8") if l.startswith("|")]
FORMS = {int(r[0]): r[3] != "none" for r in table if re.fullmatch(r"\d\d", r[0])}
GROUPS = [(r[0], *map(int, r[1].split(" to "))) for r in table if re.fullmatch(r"\d\d to \d\d", r[1])]
NAME = {}
for path in glob.glob(f"{TICKETS}/[0-4][0-9]-*.md"):
    n, words = re.fullmatch(r"(\d\d)-f-\d{3}(?:-\d)?-(.*)\.md", os.path.basename(path)).groups()
    words = words.replace("-", " ").replace("whatsapp", "WhatsApp").replace("sms", "SMS").replace("google", "Google").replace("mybizz", "Mybizz")
    NAME[int(n)] = f"{n} " + ("AI" + words[2:] if words.startswith("ai ") else words[0].upper() + words[1:])
assert len(FORMS) == len(NAME) == 41 and len(GROUPS) == 7

step("01 Preparation",
     ("", "Write the build plan", C, 1, 1, "Done"),
     ("", "Make the full offline backup", D, 1, 1),
     ("", "Agree to this plan", D, 1, 4),
     ("", "Tell Claude which accounts you have", D, 1, 4, "Todo", "See build plan"),
     ("", "Start the Meta (WhatsApp) registration", D, 2, 4, "Todo", "Can wait"),
     ("", "Start the Google Cloud verification", D, 2, 4, "Todo", "Can wait"),
     ("", "Ask Amazon for real email sending", D, 2, 4, "Todo", "Can wait"),
     ("", "Claude allowance resets at 18:00", "-", 4, 4),
     ("", "Open one new Projects-Global session", D, 4, 4),
     ("", "Prove group locking on a test ledger", C, 5, 5),
     ("", "Note the allowance before the start", C, 5, 5))
step("02 Correct the theme",
     ("", "CONSENT: may Claude change the theme?", D, 4, 4),
     ("", "List every theme fault of the review", C, 5, 5),
     ("", "Icon buttons: names for screen readers", C, 5, 5),
     ("", "Buttons: touch area of 48 px", C, 5, 5),
     ("", "Menu on narrow screens: keyboard, focus", C, 5, 5),
     ("", "Empty drawer: no longer shown", C, 5, 5),
     ("", "Top app bar: at every width", C, 5, 5),
     ("", "Menu labels: wrap in five languages", C, 5, 5),
     ("", "Try the theme in the browser", C, 5, 5),
     ("", "Save the theme, give David the clicks", C, 5, 5),
     ("", "Publish the theme in Anvil", D, 5, 5, "Todo", "If Anvil needs it"))
step("03 Finish the screens (23, 26)",
     ("", "Settle the open points of f-010, f-006", C, 5, 5),
     ("01 to 06", "Review and correct the sign-in screens", C, 5, 5),
     ("07 to 11", "Review and correct settings and Vault", C, 6, 6),
     ("12 to 16", "Review and correct contacts, services", C, 6, 6),
     ("17 to 21", "Review and correct the booking screens", C, 6, 6),
     ("22 to 28", "Review and correct inbox and approval", C, 6, 6),
     ("29 to 33", "Review and correct the channel screens", C, 7, 7),
     ("34 to 41", "Review and correct the other screens", C, 7, 7),
     ("", "Access rules against every screen", C, 7, 7),
     ("", "Questions of intent, in one list", C, 7, 7))
step("04 STOP 1: the screens",
     ("", "Show the screens and the questions", C, 7, 7),
     ("", "Answer the questions of intent", D, 7, 7),
     ("", "Apply the answers", C, 7, 7),
     ("", "Inspect and lock Steps 23 and 26", Q, 7, 7),
     ("", "Approve, run the gate command (26)", D, 7, 7),
     ("", "CONSENT: may Claude write to App 1?", D, 7, 7))
step("05 Structure of the app (31 to 34)",
     ("", "Plan every module and function", C, 7, 7),
     ("", "Create the empty modules", C, 7, 7),
     ("", "Checks, secret scan, save to GitHub", C, 7, 7),
     ("", "Audit the structure", C, 8, 8),
     ("", "Security review of the structure", Q, 8, 8),
     ("", "Inspect and lock Steps 31 to 34", Q, 8, 8),
     ("", "Run the gate command (34)", D, 8, 8),
     ("", "CONSENT: may Claude build group 1?", D, 8, 8))

SECURITY = {5: "Sign-in", 6: "Users", 9: "Vault", 36: "Data export", 37: "Data requests"}
WHEN = {1: (8, 9), 2: (10, 11), 3: (11, 12), 4: (12, 13), 5: (13, 14), 6: (15, 15), 7: (16, 17)}


def group(number, title, a, b):
    first, last = WHEN[number]
    rows, span = [], last - first
    for n in range(a, b + 1):
        on = first + (0 if not span else round((n - a) / max(b - a, 1) * span))
        t = NAME[n]
        rows.append((t, "Server code, tests first", C, on, on))
        if FORMS[n]:
            rows += [(t, "Forms in five languages", C, on, on), (t, "Connect the forms to the server", C, on, on)]
        rows.append((t, "Security and edge tests, then save", C, on, on))
        if n in SECURITY:
            rows.append((t, f"Extra security review: {SECURITY[n]}", C, on, on))
    g = f"Group {number}: {a:02} to {b:02}"
    rows += [(g, text, who, last, last) for text, who in (
        ("Tidy the code, run the whole suite", C), ("Check changed packages", C), ("Code review", C), ("Security review", C), ("Sentinel security review", Q),
        ("Correct the findings, save", C), ("Look at every screen, phone and desktop", C), ("Use every feature, as every role", C), ("Measure the speed", C),
        ("Remove the test users", C), ("Correct the findings, run all tests", C), ("Report of the group", C), ("Inspect and lock the group", Q),
        ("Tell David what can be tried", C))]
    return rows


step("06 Group 1: Sign in (35)", *group(1, *GROUPS[0]))
step("07 STOP 2: the first working app",
     ("", "Show the speed and allowance used", C, 10, 10),
     ("", "Make your own account in the app", D, 10, 10),
     ("", "Try group 1 in the browser", D, 10, 10),
     ("", "Say what is wrong, or approve", D, 10, 10),
     ("", "Run the gate command of group 1", D, 10, 10),
     ("", "Decide: this pace, later, or a larger plan", D, 10, 10),
     ("", "CONSENT: may Claude build groups 2 to 7?", D, 10, 10),
     ("", "CONSENT: gates of groups 2 to 7 at the end?", D, 10, 10))
for number in range(2, 8):
    title, a, b = GROUPS[number - 1]
    step(f"{number + 6:02} Group {number}: {title.split(' ', 1)[1]} (35)", *group(number, title, a, b),
         (f"Group {number}: {a:02} to {b:02}", "Try the group, if you wish", D, WHEN[number][1], min(WHEN[number][1] + 1, 18), "Todo", "Work goes on"))
step("14 Release readiness (41)",
     ("", "Make the test users", C, 17, 17),
     ("", "Download the tables (before)", D, 17, 17, "Todo", "Steps given"),
     ("", "Run the whole test suite", C, 17, 17),
     ("", "Every flow in the browser, every role", C, 17, 17),
     ("", "Download the tables (after)", D, 17, 17, "Todo", "Steps given"),
     ("", "Full security assessment", C, 17, 17),
     ("", "Scan the running app", C, 17, 17),
     ("", "Measure the speed", C, 17, 17),
     ("", "Correct what is found, test again", C, 18, 18),
     ("", "Release notes in five languages", C, 18, 18),
     ("", "List of help videos", C, 18, 18),
     ("", "Check the legal texts", C, 18, 18),
     ("", "Remove the test users", C, 18, 18),
     ("", "Readiness report", C, 18, 18),
     ("", "Inspect and lock Step 41", Q, 18, 18))
step("15 STOP 3: the finished app",
     ("", "Show what to try, screen by screen", C, 18, 18),
     ("", "Try the whole app", D, 18, 18),
     ("", "Say what is wrong, or approve", D, 18, 18),
     ("", "Run the gate commands, groups 2 to 7", D, 18, 18),
     ("", "Run the release tag command", D, 18, 18),
     ("", "Run commit-all", D, 18, 18))

print(len(plan), "rows;", {w: sum(r[3] == w for r in plan) for w in (C, D, Q, "-")}, "; longest activity:", max((r[2] for r in plan), key=len))
assert {r[1] for r in plan} >= set(NAME.values())
assert all(a[6] <= b[6] for a, b in zip(plan, plan[1:]) if a[0] == b[0] and a[1] == b[1] and a[3] == b[3] == C)
if "--write" not in sys.argv:
    sys.exit()
if glob.glob(os.path.dirname(BOOK) + "/~$*"):
    sys.exit("STOP: the planner is open in Excel.")
if not os.path.exists(KEPT):
    with open(BOOK, "rb") as f, open(KEPT, "wb") as g:
        g.write(f.read())
wb = openpyxl.load_workbook(KEPT)
ws = wb["fda-Planner"]
WIDE, DEEP = 373, 1540                         # the sheet before: A to NI, with the dates from F
look = lambda c: copy.copy(c._style)
styles = {(r, c): look(ws.cell(r, c)) for r in (1, 2, 3) for c in range(1, WIDE + 1)}
heads = [ws.cell(2, c).value for c in range(1, WIDE + 1)]
start, reason_head = ws["F1"].value, ws["E1"].value
for r in range(3, DEEP + 1):
    for c in range(1, 7):
        cell = ws.cell(r, c)
        cell.value = None
        cell._style = copy.copy(styles[3, {1: 1, 2: 1, 3: 1, 4: 1, 5: 4, 6: 5}[c]])
# ---- headings and dates, one column to the right from D on
for c in range(WIDE, 3, -1):
    for r in (1, 2):
        ws.cell(r, c + 1)._style = copy.copy(styles[r, c])
    ws.cell(2, c + 1).value = heads[c - 1]
for c, v in ((4, "Who"), (5, "Status"), (6, reason_head), (7, start)):
    ws.cell(1, c).value = v
ws["D1"]._style, ws["D2"]._style, ws["D2"].value = copy.copy(styles[1, 3]), copy.copy(styles[2, 3]), "Who"
for c in range(8, WIDE + 2):
    ws.cell(1, c).value = f"={letter(c - 1)}1+1"
t = ws.tables["Table73"]
t.tableColumns.insert(3, TableColumn(id=max(c.id for c in t.tableColumns) + 1, name="Who", dataDxfId=t.tableColumns[2].dataDxfId))
t.ref = f"A2:{letter(334)}{DEEP}"
# ---- widths
base = {k: copy.copy(v._style) for k, v in ws.column_dimensions.items()}
ws.column_dimensions.clear()
for first, last, width, like in ((1, 1, 42, "A"), (2, 2, 30, "A"), (3, 3, 41, "A"), (4, 4, 8, "A"), (5, 5, 9, "D"), (6, 6, 18, "E"), (7, 16384, 3.7109375, "F")):
    d = ws.column_dimensions[letter(first)]
    d.min, d.max, d.width = first, last, width
    d._style = copy.copy(base[like])
ws.freeze_panes = "G2"
for n in range(3, DEEP + 1):
    ws.row_dimensions[n].height = None
for s in ws.sheet_view.selection:
    s.activeCell, s.sqref = "A3", "A3"
# ---- the rows and the bars
for n, (a, b, c, who, status, reason, first, last) in enumerate(plan, 3):
    for k, v in enumerate((a, b, c, who, status, reason), 1):
        ws.cell(n, k).value = v or None
    if c[3:].startswith("CONSENT") or a[3:].startswith("STOP"):
        for k in range(1, 7):
            f = copy.copy(ws.cell(n, k).font)
            ws.cell(n, k).font = Font(name=f.name, sz=f.sz, b=True, color=f.color)
    for x in range((first - start.date()).days, (last - start.date()).days + 1):
        ws.cell(n, 7 + x).value = {C: "C", D: "D", Q: "Q", "-": "R"}[who]
        ws.cell(n, 7 + x).alignment = Alignment(horizontal="center")
# ---- colours and the lists
ws.conditional_formatting = ConditionalFormattingList()
grid = f"G3:{letter(WIDE + 1)}{DEEP}"
for mark, colour in (("C", "FF0200BD"), ("D", "FFE46C0A"), ("Q", "FF00863D"), ("R", "FF7F7F7F")):
    ws.conditional_formatting.add(grid, FormulaRule(formula=[f'G3="{mark}"'], stopIfTrue=True, font=Font(color=colour),
                                                    fill=PatternFill(start_color=colour, end_color=colour, fill_type="solid")))
ws.conditional_formatting.add(f"A3:F{DEEP}", FormulaRule(formula=['$D3="David"'], stopIfTrue=True, fill=PatternFill(start_color="FFFCE4D0", end_color="FFFCE4D0", fill_type="solid")))
ws.conditional_formatting.add(f"A3:{letter(WIDE + 1)}{DEEP}", FormulaRule(formula=["MOD(ROW(),2)=1"], fill=PatternFill(start_color="FFF2F2F2", end_color="FFF2F2F2", fill_type="solid")))
ws.data_validations.dataValidation = []
for formula, area in (("Lists!$B$2:$B$7", f"E2:E{DEEP}"), ('"Claude,David,QC,-"', f"D3:D{DEEP}")):
    v = DataValidation(type="list", formula1=formula, allow_blank=True, showErrorMessage=True, showInputMessage=True, error="Select an option")
    v.sqref = openpyxl.worksheet.cell_range.MultiCellRange(area)
    ws.data_validations.append(v)
wb.active = wb.sheetnames.index("fda-Planner")
for s in wb:
    s.sheet_view.tabSelected = s.title == "fda-Planner"
wb.save(BOOK)
print("written")
