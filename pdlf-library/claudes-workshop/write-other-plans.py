#!/usr/bin/env python3
"""Writes the build plans of Mybizz-Subs, Mybizz-CS, Mybizz-Ecom and Mgmt into their planner sheets, in the form of fda-Planner.
Features come from the feature register. Only empty sheets are filled. No option: a trial copy. --write: the planner, when closed in Excel."""
import copy, datetime, glob, math, os, re, sys
import openpyxl
from openpyxl.formatting.formatting import ConditionalFormattingList
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter as letter
from openpyxl.worksheet.cell_range import MultiCellRange
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import TableColumn

SHOP = "/mnt/c/pdlf/pdlf-library/claudes-workshop"
BOOK, TRIAL = f"{SHOP}/pdlf-planner.xlsx", "/mnt/c/temp/planner/trial.xlsx"
GLOBAL = "/mnt/c/dev/project-library-global"
C, D, Q, N = "Claude", "David", "QC", "-"
DAYS = 14                                      # David, 1 January 2027: "focus on a max of 2 weeks per app"; the pace is a target, not a measurement
HEAVY = {22: 2, 23: 3}                         # the two features with many parts
NO_FORMS = {11, 12, 14}
SECURITY = {1: "Sign-in", 2: "Vault", 8: "Data export", 9: "Data requests", 25: "Customer portal", 32: "Payments", 41: "Downloads",
            51: "Recurring billing", 52: "Member access", 61: "Checkout", 63: "Refunds", 67: "Gift cards", 71: "Client lifecycle", 72: "Releases",
            74: "Servers and keys", 76: "Paddle billing", 79: "AI and voice gateway"}
SHORT = {1: "Accounts, roles and sign-in", 2: "The Vault", 3: "Registration and setup wizard", 6: "Tooltips, help videos, language", 8: "Data, backups and history", 10: "Design system and layouts",
         11: "Hosting plans", 12: "Link with Mgmt", 16: "Contacts and leads", 17: "Pipeline, companies, quotes", 18: "Email on Amazon SES", 19: "Marketing email",
         21: "Tasks and follow-up", 22: "AI layer and assists", 26: "Policies and consent records", 27: "Public website", 29: "Visual and media presentation", 31: "Booking and scheduling",
         32: "Invoicing and payments", 33: "Tax by Stripe", 35: "Accounts and exports", 37: "Consumer protection rules", 38: "Product catalogue", 42: "Shipping by Easyship",
         48: "Enquiry handling", 51: "Recurring billing by Stripe", 53: "Website layouts, memberships", 58: "Website layouts, services", 63: "Returns and refunds", 66: "Product feeds",
         68: "Returns and delivery clauses", 70: "Client registry", 71: "Client lifecycle", 73: "Health monitoring", 74: "Servers and access keys", 76: "Paddle billing and referrals",
         77: "Notifications to instances", 80: "Audit, incidents, messages"}

# ---- the features of each app, from the register
used, name = {}, {}
for line in open(f"{GLOBAL}/docs-platform/project-suite-scope/mybizz-feature-register.md", encoding="utf-8"):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    m = re.fullmatch(r"f-(\d{3})(\.\d+)?( ◆)?", cells[0])
    if not m:
        continue
    assert len(cells) == 8 and not m.group(3), cells
    n = int(m.group(1))
    if not m.group(2):
        name[n] = SHORT.get(n, cells[1])
    for app, mark in zip(("fda", "subs", "cs", "ecom", "mgmt"), cells[3:]):
        if mark:
            used.setdefault(app, set()).add(n)
ready = {n for n in range(1, 50) if os.path.exists(f"{GLOBAL}/shared-features/shared-f-{n:03}/screens.md")}   # screens already written

START = [("Sign in", [10, 6, 1, 9])]
SETUP = ("Setup and policies", [4, 2, 26, 22])
PEOPLE = ("Customers and email", [16, 17, 18, 20])
SITE = ("Website", [27, 29, 28, 30])
MONEY = ("Money", [34, 33, 32, 35, 36, 37])
DESK = ("Front desk", [43, 48, 49, 44, 45, 46, 47])
LATER = ("Portal, marketing and voice", [25, 24, 19, 23])
END = ("Overview, account and demo", [5, 7, 8, 13, 12, 11, 15, 14, 3])
GROUPS = {
    "subs": START + [SETUP, PEOPLE, MONEY, ("Booking and tasks", [31, 21]), ("Memberships", [50, 51, 52]), ("Selling and shipping", [38, 39, 40, 41, 42]),
                     (SITE[0], SITE[1] + [53]), DESK, LATER, END],
    "cs": START + [SETUP, PEOPLE, MONEY, ("Services, booking and tasks", [54, 31, 21]), ("Packages, orders and time", [56, 55, 57]), ("Selling", [38, 39, 40, 41]),
                   (SITE[0], SITE[1] + [58]), DESK, LATER, END],
    "ecom": START + [SETUP, PEOPLE, MONEY, ("Products and prices", [38, 39, 59, 64]), ("Storefront and checkout", [62, 60, 61, 40, 41]),
                     ("Delivery and returns", [65, 42, 68, 63]), ("Gift cards, feeds and tasks", [67, 66, 21]), (SITE[0], SITE[1] + [69]), DESK, LATER, END],
    "mgmt": [("Sign in", [10, 6, 1, 9, 2]), ("Clients and servers", [70, 74, 71, 73]), ("Email, billing and limits", [18, 3, 76, 75, 77]),
             ("Releases, support and gateway", [72, 78, 79, 80, 81])],
}
for app, groups in GROUPS.items():
    listed = [n for _, ns in groups for n in ns]
    assert len(listed) == len(set(listed)) and set(listed) == used[app], (app, set(listed) ^ used[app])
APP = {"subs": ("Mybizz-Subs", "Mybizz-FDA"), "cs": ("Mybizz-CS", "Mybizz-Subs"), "ecom": ("Mybizz-Ecom", "Mybizz-CS"), "mgmt": ("Mgmt", "Mybizz-Ecom")}


def build(app, today):
    """The rows of one app, from the day `today`; gives the rows and the last day."""
    plan, steps, mgmt = [], [], app == "mgmt"
    begin = today
    product, before = APP[app]
    groups = GROUPS[app]
    lang = "Forms in English" if mgmt else "Forms in five languages"
    where = "Mgmt" if mgmt else "App 1"
    plus = lambda d, n: d + datetime.timedelta(n)

    def step(title, *rows):
        steps.append(title)
        for i, r in enumerate(rows, 1):
            ticket, text, who, a, b = r[:5]
            plan.append((f"{len(steps):02} {title}", ticket, f"{i:02} {text}", who, "Todo", r[5] if len(r) > 5 else "", a, b))

    if mgmt:
        step("Standards audit of the four products",
             ("", f"{before} has reached Step 41", N, today, today, "Waits for that"),
             ("", "Check every product against the designs", C, today, plus(today, 1)),
             ("", "Check the four products with each other", C, today, plus(today, 1)),
             ("", "List the findings, adjust Mgmt's scope", C, plus(today, 1), plus(today, 1)),
             ("", "CONSENT: may Claude correct the products?", D, plus(today, 1), plus(today, 1), "If faults are found"),
             ("", "Correct the products, run their tests", C, plus(today, 1), plus(today, 1), "If faults are found"))
        today = plus(today, 1)
    t = today
    first = [] if mgmt else [("", f"{before} has reached Step 41", N, t, t, "Waits for that")]
    first += [("", f"CONSENT: may Claude start {product}?", D, t, t)]
    if app == "cs":
        first += [("", "CONSENT: retire the first CS run?", D, t, t, "Decision 15"), ("", "Decide which extra skills to install", D, t, t, "List in planned-work")]
    if app == "ecom":
        first += [("", "Open the Easyship test account", D, t, t, "If not yet there")]
    if app == "subs":
        first += [("", "Open the Stripe test account", D, t, t, "If not yet there"), ("", "Open the Easyship test account", D, t, t, "If not yet there")]
    if mgmt:
        first += [("", "Open Paddle, start its approval", D, t, plus(t, 2), "Approval takes time"), ("", "Create the empty mb-5-mgmt-deploy", D, t, t, "Steps given")]
    step("Preparation", *first, ("", "Note the allowance before the start", C, t, t))
    step(f"Enter and design ({'08' if mgmt else '03'}, 11 to 16)",
         ("", f"Enter the run, read the concept ({'08' if mgmt else '03'})", C, t, t),
         ("", "Line up the project library (11)", C, t, t),
         ("", "Write the design (12)", C, t, t),
         ("", "Review it as a business (14)", C, t, t),
         ("", "Review it as an engineer (15)", C, plus(t, 1), plus(t, 1)),
         ("", "Settle the terms and the data (16)", C, plus(t, 1), plus(t, 1)),
         ("", "Questions of intent, in one list", C, plus(t, 1), plus(t, 1)),
         ("", "Answer the questions of intent", D, plus(t, 1), plus(t, 1)),
         ("", "Inspect and lock these steps", Q, plus(t, 1), plus(t, 1)),
         ("", "Approve, run the gate command (16)", D, plus(t, 1), plus(t, 1)))
    t = plus(t, 1)
    extra = [("", "Move the documents out of App 1's theme", C, t, t)] if app == "cs" else []
    step("Tables and tickets (17 to 21)",
         ("", f"CONSENT: tables and structure in {where}?", D, t, t), *extra,
         ("", "Write the tables (17)", C, t, t),
         ("", "Click Resolve in the Anvil editor", D, t, t, "Steps given"),
         ("", "Bring the tables to the computer (18)", C, t, t),
         ("", "Write the tickets and their order (19)", C, t, t),
         ("", "Put the real tickets into this sheet", C, t, t),
         ("", "Settle the design system (20)", C, plus(t, 1), plus(t, 1)),
         ("", "Check all against the concept (21)", C, plus(t, 1), plus(t, 1)),
         ("", "Inspect and lock Steps 17 to 21", Q, plus(t, 1), plus(t, 1)),
         ("", "Approve, run the gate command (21)", D, plus(t, 1), plus(t, 1)))
    t = plus(t, 1)
    rows = []                                  # two days for the screens, shared out over the groups
    on = lambda i: plus(t, min(int(i / len(groups) * 2), 1))
    for i, (title, ns) in enumerate(groups, 1):
        new = [n for n in ns if n not in ready and n not in NO_FORMS]
        a, b = on(i - 1), on(i - 0.01)
        g = f"Group {i}: {title}"
        if new:
            rows.append((g, "Write the missing screens: " + str(len(new)), C, a, b))
        if len(new) < len(ns):
            rows.append((g, "Check the screens that exist already", C, a, a))
        rows.append((g, "Review and correct all its screens", C, b, b))
    t = plus(t, 1)
    step("Screens (22, 23, 26)", *rows,
         ("", "Access rules against every screen", C, t, t), ("", "Questions of intent, in one list", C, t, t))
    step("STOP 1: the screens",
         ("", "Show the screens and the questions", C, t, t), ("", "Answer the questions of intent", D, t, t), ("", "Apply the answers", C, t, t),
         ("", "Inspect and lock Steps 22, 23 and 26", Q, t, t), ("", "Approve, run the gate command (26)", D, t, t))
    t = plus(t, 1)
    step("Structure of the app (31 to 34)",
         ("", "Plan every module and function", C, t, t), ("", "Create the empty modules", C, t, t),
         ("", "Checks, secret scan, save to GitHub", C, t, t), ("", "Audit the structure", C, t, t),
         ("", "Security review of the structure", Q, t, t), ("", "Inspect and lock Steps 31 to 34", Q, t, t),
         ("", "Run the gate command (34)", D, t, t), ("", "CONSENT: may Claude build group 1?", D, t, t))
    t = plus(t, 1)                             # one day for group 1; the other groups share the days up to the release readiness
    total, ready_on = len(groups), plus(begin, DAYS - (4 if mgmt else 2))
    rest = sum(HEAVY.get(n, 1) for _, ns in groups[1:] for n in ns)
    span, gone = (ready_on - t).days - 1, 0
    when = lambda x: plus(t, 1 + min(int(x / rest * span), span - 1))
    for i, (title, ns) in enumerate(groups, 1):
        rows = []
        for n in ns:
            a = b = t
            if i > 1:
                a = when(gone)
                gone += HEAVY.get(n, 1)
                b = when(gone - 0.01)
            f = f"f-{n:03} {name[n]}"
            rows.append((f, "Server code, tests first", C, a, b))
            if n not in NO_FORMS:
                rows += [(f, lang, C, a, b), (f, "Connect the forms to the server", C, a, b)]
            rows.append((f, "Security and edge tests, then save", C, b, b))
            if n in SECURITY:
                rows.append((f, f"Extra security review: {SECURITY[n]}", C, b, b))
        g, last = f"Group {i}: whole group", b
        rows += [(g, text, who, last, last) for text, who in (
            ("Tidy the code, run the whole suite", C), ("Check changed packages", C), ("Code review", C), ("Security review", C), ("Sentinel security review", Q),
            ("Correct the findings, save", C), ("Look at every screen, phone and desktop", C), ("Use every feature, as every role", C), ("Measure the speed", C),
            ("Remove the test users", C), ("Correct the findings, run all tests", C), ("Report of the group", C), ("Inspect and lock the group", Q),
            ("Tell David what can be tried", C))]
        if i > 1:
            rows.append((g, "Try the group, if you wish", D, last, last, "Work goes on"))
        step(f"Group {i}: {title} (35)", *rows)
        if i == 1:
            step("STOP 2: the first working app",
                 ("", "Show the speed and allowance used", C, t, t), ("", "Make your own account in the app", D, t, t), ("", "Try group 1 in the browser", D, t, t),
                 ("", "Say what is wrong, or approve", D, t, t), ("", "Run the gate command of group 1", D, t, t), ("", "Decide the pace", D, t, t),
                 ("", f"CONSENT: may Claude build groups 2 to {total}?", D, t, t), ("", f"CONSENT: gates of groups 2 to {total} at the end?", D, t, t))
    t = ready_on
    u = t if mgmt else plus(t, 1)
    step("Release readiness (41)",
         ("", "Make the test users", C, t, t), ("", "Download the tables (before)", D, t, t, "Steps given"), ("", "Run the whole test suite", C, t, t),
         ("", "Every flow in the browser, every role", C, t, t), ("", "Download the tables (after)", D, t, t, "Steps given"), ("", "Full security assessment", C, t, t),
         ("", "Scan the running app", C, t, t), ("", "Measure the speed", C, t, t), ("", "Correct what is found, test again", C, u, u),
         ("", "Release notes" + ("" if mgmt else " in five languages"), C, u, u), ("", "List of help videos", C, u, u), ("", "Check the legal texts", C, u, u),
         ("", "Remove the test users", C, u, u), ("", "Readiness report", C, u, u), ("", "Inspect and lock Step 41", Q, u, u))
    t = u
    step("STOP 3: the finished app",
         ("", "Show what to try, screen by screen", C, t, t), ("", "Try the whole app", D, t, t), ("", "Say what is wrong, or approve", D, t, t),
         ("", f"Run the gate commands, groups 2 to {total}", D, t, t), ("", "Run the release tag command", D, t, t), ("", "Run commit-all", D, t, t))
    if mgmt:
        t, u, v = plus(t, 1), plus(t, 2), plus(t, 3)
        step("Publish Mgmt and its platform (44, 49)",
             ("", "CONSENT: may Claude publish Mgmt?", D, t, t), ("", "Publish Mgmt (44)", C, t, t), ("", "Run the gate command (44)", D, t, t),
             ("", "Sign in as Owner, set up the Vault", D, t, t, "Steps given"), ("", "State every monthly cost in pounds", C, t, t),
             ("", "Agree to the costs", D, t, t), ("", "Database service and server runner", C, t, u),
             ("", "Mybizz's R2 bucket and addresses", C, u, u), ("", "Agree the dollar and euro prices", D, u, u), ("", "Paddle sandbox: products and test sale", C, u, u),
             ("", "Amazon SES for Mgmt", C, u, u), ("", "Open the Groq account, set its limit", D, u, u, "Costs money"), ("", "Groq and Amazon Polly in the Vault", C, u, u),
             ("", "Watching and backup keys", C, u, u), ("", "Check what shows the next day", C, v, v), ("", "Inspect and lock Steps 44 and 49", Q, v, v))
        step("Production check and lessons (45, 46)",
             ("", "Check Mgmt as it runs (45)", C, v, v), ("", "Record the lessons (46)", C, v, v), ("", "Inspect and lock Steps 45 and 46", Q, v, v),
             ("", "Run the gate command (46)", D, v, v), ("", "The products can now be released", N, v, v, "Own plan"))
        t = v
    ready.update(used[app])                    # an approved shared screen is reused by the next product
    assert (t - begin).days == DAYS - 1, (app, begin, t)
    return plan, t


def write(ws, plan):
    deep = 1540
    wide = max(c for c in range(1, ws.max_column + 1) if ws.cell(1, c).value is not None)
    table = next(iter(ws.tables.values()))
    assert [ws.cell(1, c).value for c in (1, 2, 3, 4)] == ["Step", "Ticket", "Activity", "Status"], ws.title
    assert not any(c.value is not None for r in ws.iter_rows(min_row=3) for c in r), f"{ws.title} is not empty"
    start, reason, columns = ws["F1"].value, ws["E1"].value, len(table.tableColumns)
    style = {(r, c): copy.copy(ws.cell(r, c)._style) for r in (1, 2, 3) for c in range(1, wide + 1)}
    heads = [ws.cell(2, c).value for c in range(1, wide + 1)]
    for c in range(wide, 3, -1):
        for r in (1, 2):
            ws.cell(r, c + 1)._style = copy.copy(style[r, c])
        ws.cell(2, c + 1).value = heads[c - 1]
    for c, v in ((4, "Who"), (5, "Status"), (6, reason), (7, start)):
        ws.cell(1, c).value = v
    ws["D1"]._style, ws["D2"]._style, ws["D2"].value = copy.copy(style[1, 3]), copy.copy(style[2, 3]), "Who"
    for c in range(8, wide + 2):
        ws.cell(1, c).value = f"={letter(c - 1)}1+1"
    table.tableColumns.insert(3, TableColumn(id=max(c.id for c in table.tableColumns) + 1, name="Who", dataDxfId=table.tableColumns[2].dataDxfId))
    table.ref = f"A2:{letter(columns + 1)}{deep}"
    if table.autoFilter:
        table.autoFilter.ref = table.ref
    for r in range(3, deep + 1):
        ws.row_dimensions[r].height = None
        for c, like in ((1, 1), (2, 2), (3, 3), (4, 3), (5, 4), (6, 5)):
            ws.cell(r, c)._style = copy.copy(style[3, like])
    base = {k: copy.copy(v._style) for k, v in ws.column_dimensions.items()}
    ws.column_dimensions.clear()
    for a, b, width, like in ((1, 1, 42, "A"), (2, 2, 38, "A"), (3, 3, 43, "A"), (4, 4, 8, "A"), (5, 5, 9, "D"), (6, 6, 20, "E"), (7, 16384, 3.7109375, "F")):
        d = ws.column_dimensions[letter(a)]
        d.min, d.max, d.width = a, b, width
        d._style = copy.copy(base[like])
    ws.freeze_panes = "G2"
    for s in ws.sheet_view.selection:
        s.activeCell, s.sqref = "A3", "A3"
    for n, (a, b, c, who, status, why, first, last) in enumerate(plan, 3):
        for k, v in enumerate((a, b, c, who, status, why), 1):
            ws.cell(n, k).value = v or None
            if "CONSENT" in c or a[3:].startswith("STOP"):
                f = ws.cell(n, k).font
                ws.cell(n, k).font = Font(name=f.name, sz=f.sz, b=True, color=copy.copy(f.color))
        for x in range((first - start.date()).days, (last - start.date()).days + 1):
            cell = ws.cell(n, 7 + x)
            cell.value, cell.alignment = {C: "C", D: "D", Q: "Q", N: "R"}[who], Alignment(horizontal="center")
    ws.conditional_formatting = ConditionalFormattingList()
    edge = letter(wide + 1)
    fill = lambda colour: PatternFill(start_color=colour, end_color=colour, fill_type="solid")
    for mark, colour in (("C", "FF0200BD"), ("D", "FFE46C0A"), ("Q", "FF00863D"), ("R", "FF7F7F7F")):
        ws.conditional_formatting.add(f"G3:{edge}{deep}", FormulaRule(formula=[f'G3="{mark}"'], stopIfTrue=True, font=Font(color=colour), fill=fill(colour)))
    ws.conditional_formatting.add(f"A3:F{deep}", FormulaRule(formula=['$D3="David"'], stopIfTrue=True, fill=fill("FFFCE4D0")))
    ws.conditional_formatting.add(f"A3:{edge}{deep}", FormulaRule(formula=["MOD(ROW(),2)=1"], fill=fill("FFF2F2F2")))
    ws.data_validations.dataValidation = []
    for formula, area in (("Lists!$B$2:$B$7", f"E3:E{deep}"), ('"Claude,David,QC,-"', f"D3:D{deep}")):
        v = DataValidation(type="list", formula1=formula, allow_blank=True, showErrorMessage=True, showInputMessage=True, error="Select an option")
        v.sqref = MultiCellRange(area)
        ws.data_validations.append(v)


def main():
    real = "--write" in sys.argv
    if real and glob.glob(f"{SHOP}/~$*"):
        sys.exit("STOP: the planner is open in Excel. Nothing was written.")
    wb = openpyxl.load_workbook(BOOK)
    day = datetime.date(2027, 1, 19)           # the day after the last day of fda-Planner
    for app in ("subs", "cs", "ecom", "mgmt"):
        before = day
        plan, last = build(app, day)
        assert all(a[6] <= a[7] for a in plan)
        write(wb[f"{app}-Planner"], plan)
        print(f"{APP[app][0]}: {len(plan)} lines, David {sum(r[3] == D for r in plan)}, {len(used[app])} features, {len(GROUPS[app])} groups, {before} to {last};",
              "longest texts:", *(max((r[k] for r in plan), key=len) for k in (0, 1, 2, 5)), sep=" | ")
        day = last + datetime.timedelta(1)
    wb.save(BOOK if real else TRIAL)
    print("written to", BOOK if real else TRIAL)


if __name__ == "__main__":
    main()
