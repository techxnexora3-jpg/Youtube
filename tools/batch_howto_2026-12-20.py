# ExcelNova daily batch 2026-12-20 (Sunday) — viral plan: Excel 4, Computer Tips & Tricks 1, rotating 1 (Office: longest wait).
# Sunday: the long video (Excel, date & time theme) takes one Excel slot, so 5 new Shorts:
# 3 Excel date formulas (date & time = top cluster; they also become chapters of the long video), 1 Office (Google Sheets dropdown = data tools cluster), 1 PC fix.
# usage: python3 batch_howto_2026-12-20.py <work_root>
import json, os, sys
from datetime import date, timedelta
import calendar
ROOT = sys.argv[1]; DATE = "2026-12-20"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); OFF = ("Microsoft Office tutorials", "PLcC74oyr1w_I"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
def dd(x): return x.strftime("%d-%b-%Y")
def edate(d, m):
    y = d.year + (d.month - 1 + m) // 12; mo = (d.month - 1 + m) % 12 + 1
    return date(y, mo, min(d.day, calendar.monthrange(y, mo)[1]))
V = []

# 1) Day name from a date
dn = [("Order 1", date(2026, 1, 15)), ("Order 2", date(2026, 3, 8)), ("Order 3", date(2026, 7, 4)), ("Order 4", date(2026, 11, 2)), ("Order 5", date(2026, 12, 25))]
F1 = '=TEXT(B2,"dddd")'
V.append(dict(kind="howto", slug="excel-day-name-from-date", pl=EXL,
 title="Get Day Name from Date in Excel 📅 TEXT Formula (Monday, Tuesday) #shorts",
 accent=[0, 200, 255], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Order", w=210), dict(h="Date", w=280), dict(h="Day", w=280)],
            rows=[[n, dd(d), ""] for n, d in dn], result_col=2, cell="C2", formula=F1, results=[d.strftime("%A") for _, d in dn]),
 steps=[dict(cap="The Problem", sub="Which day of the week is each date?"),
        dict(cap="Click C2 & Type", formula=F1, type=True, sel=0, sub='"dddd" = full day name'),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub=f"{dd(dn[0][1])} is a {dn[0][1].strftime('%A')}"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="Every day name at once"),
        dict(cap="Short Name?", formula=F1, filled="all", sub='Use "ddd" for Mon, Tue, Wed')],
 lines=["How to get the day name from a date in Excel!",
        "Here are order dates. Which day of the week is each one?",
        "In C2 type: equals TEXT, B2, comma, four d's in quotes.",
        "Press Enter. January fifteenth is a Thursday!",
        "Drag it down for every date.",
        "Want a short name like Mon? Use three d's.", END],
 thumb=dict(line1="DAY NAME", line2="FROM DATE", badge="EXCEL TRICK"),
 desc=['Get the day name from a date in Excel with the TEXT formula: =TEXT(B2,"dddd").',
       "Great for attendance sheets, schedules, orders and reports.", "",
       "1️⃣ Dates in column B",
       '2️⃣ In C2 type =TEXT(B2,"dddd")',
       "3️⃣ Press Enter (15-Jan-2026 = Thursday)",
       "4️⃣ Drag the fill handle down",
       '5️⃣ Short day name (Mon, Tue): =TEXT(B2,"ddd")'],
 hashtags="#shorts #excel #exceltips #exceldates #textformula #microsoftexcel #excelnova",
 tags=["day name from date excel", "excel text formula", "weekday name excel", "excel date formula", "dddd excel", "excel tips", "microsoft excel", "excelnova"]))

# 2) Days between two dates
pr = [("Project A", date(2026, 1, 5), date(2026, 3, 20)), ("Project B", date(2026, 2, 1), date(2026, 2, 28)), ("Project C", date(2026, 4, 10), date(2026, 6, 30)),
      ("Project D", date(2026, 5, 15), date(2026, 12, 31)), ("Project E", date(2026, 8, 1), date(2026, 8, 15))]
F2 = "=C2-B2"
V.append(dict(kind="howto", slug="excel-days-between-two-dates", pl=EXL,
 title="Days Between Two Dates in Excel 📆 Easy Formula (No Function Needed) #shorts",
 accent=[255, 140, 0], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Project", w=210), dict(h="Start", w=250), dict(h="End", w=250), dict(h="Days", w=160)],
            rows=[[n, dd(a), dd(b), ""] for n, a, b in pr], result_col=3, cell="D2", formula=F2, results=[str((b - a).days) for _, a, b in pr]),
 steps=[dict(cap="The Problem", sub="How many days does each project take?"),
        dict(cap="Click D2 & Type", formula=F2, type=True, sel=0, sub="End date minus start date"),
        dict(cap="Press Enter", formula=F2, filled=1, sel=0, sub=f"{dd(pr[0][1])} to {dd(pr[0][2])} = {(pr[0][2] - pr[0][1]).days} days"),
        dict(cap="Drag Down", formula=F2, filled="anim", sub="Format column D as Number"),
        dict(cap="Count Both Days", formula=F2, filled="all", sub="=C2-B2+1 includes the start day")],
 lines=["How to count days between two dates in Excel!",
        "Here are start and end dates. How many days is each project?",
        "In D2 type: equals C2 minus B2.",
        "Press Enter. January fifth to March twentieth is seventy four days!",
        "Drag it down for every project.",
        "To count the start day too, add plus one.", END],
 thumb=dict(line1="DAYS BETWEEN", line2="TWO DATES", badge="EXCEL TRICK"),
 desc=["Count the days between two dates in Excel: =C2-B2 (end date minus start date).",
       "Works for projects, leave, rent, deadlines and age in days.", "",
       "1️⃣ Start date in column B, end date in column C",
       "2️⃣ In D2 type =C2-B2",
       "3️⃣ Press Enter (05-Jan-2026 to 20-Mar-2026 = 74 days)",
       "4️⃣ Drag the fill handle down (format column D as Number if you see a date)",
       "5️⃣ Include the start day: =C2-B2+1  |  Same result: =DAYS(C2,B2)"],
 hashtags="#shorts #excel #exceltips #exceldates #excelformulas #microsoftexcel #excelnova",
 tags=["days between two dates excel", "count days in excel", "excel date difference", "days formula excel", "excel date formula", "excel tips", "microsoft excel", "excelnova"]))

# 3) Expiry date: add months with EDATE
ed = [("Membership", date(2026, 1, 10), 12), ("Warranty", date(2026, 3, 31), 6), ("Trial", date(2026, 5, 20), 3), ("Contract", date(2026, 8, 15), 24), ("Plan", date(2026, 11, 30), 3)]
F3 = "=EDATE(B2,C2)"
V.append(dict(kind="howto", slug="excel-expiry-date-edate", pl=EXL,
 title="Calculate Expiry Date in Excel ⏳ Add Months with EDATE #shorts",
 accent=[255, 70, 110], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Item", w=230), dict(h="Start", w=250), dict(h="Months", w=170), dict(h="Expiry", w=250)],
            rows=[[n, dd(a), str(m), ""] for n, a, m in ed], result_col=3, cell="D2", formula=F3, results=[dd(edate(a, m)) for _, a, m in ed]),
 steps=[dict(cap="The Problem", sub="When does each one expire?"),
        dict(cap="Click D2 & Type", formula=F3, type=True, sel=0, sub="EDATE adds whole months"),
        dict(cap="Press Enter", formula=F3, filled=1, sel=0, sub=f"{dd(ed[0][1])} + 12 months = {dd(edate(ed[0][1], 12))}"),
        dict(cap="Drag Down", formula=F3, filled="anim", sub="Format column D as Date"),
        dict(cap="Month End Safe", formula=F3, filled="all", sub="30-Nov + 3 months = 28-Feb, not 30-Feb")],
 lines=["How to calculate an expiry date in Excel!",
        "Here are start dates and months. When does each one expire?",
        "In D2 type: equals EDATE, B2, comma, C2.",
        "Press Enter. January tenth plus twelve months is January tenth next year!",
        "Drag it down and format the column as a date.",
        "EDATE even handles month ends, like February.", END],
 thumb=dict(line1="EXPIRY DATE", line2="IN 1 FORMULA", badge="EXCEL TRICK"),
 desc=["Calculate an expiry date in Excel by adding months to a date with EDATE: =EDATE(B2,C2).",
       "Perfect for warranties, memberships, contracts, subscriptions and trials.", "",
       "1️⃣ Start date in column B, number of months in column C",
       "2️⃣ In D2 type =EDATE(B2,C2)",
       "3️⃣ Press Enter (10-Jan-2026 + 12 months = 10-Jan-2027)",
       "4️⃣ Drag the fill handle down and format column D as a Date",
       "5️⃣ Month ends are handled: 30-Nov-2026 + 3 months = 28-Feb-2027"],
 hashtags="#shorts #excel #exceltips #edate #exceldates #microsoftexcel #excelnova",
 tags=["expiry date excel", "edate excel", "add months to date excel", "excel date formula", "warranty expiry excel", "excel tips", "microsoft excel", "excelnova"]))

# 4) Office: dropdown list in Google Sheets (data tools cluster)
V.append(dict(kind="list", slug="google-sheets-dropdown-list", pl=OFF,
 title="Drop-Down List in Google Sheets ⬇️ Easy in 5 Steps #shorts",
 accent=[30, 180, 90], accent2=[255, 200, 0], thumb_first=True,
 intro=["DROP-DOWN", "LIST", "in Google Sheets"],
 tips=[["Select", "Select the Cells", "Where the list should go"], ["Insert", "Insert → Dropdown", "Or right-click → Dropdown"],
       ["Options", "Type Your Options", "Add item for each choice"], ["Colors", "Pick a Color", "Each option gets its own color"],
       ["Done", "Click Done", "Click a cell to choose"]],
 lines=["Make a drop down list in Google Sheets!",
        "One. Select the cells for your list.",
        "Two. Go to Insert, then Dropdown.",
        "Three. Type each option, like Paid or Pending.",
        "Four. Pick a color for each option.",
        "Five. Click Done, then pick from the list.",
        "Try it in your next sheet, and subscribe to Excel Nova!"],
 outro=["Try it in", "your next sheet!"],
 thumb=dict(line1="DROP-DOWN", line2="LIST", badge="GOOGLE SHEETS", v_keys=["Insert → Dropdown"]),
 desc=["Make a drop-down list in Google Sheets in 5 easy steps — great for status, attendance and order sheets.", "",
       "1️⃣ Select the cells where the list should go",
       "2️⃣ Insert → Dropdown (or right-click → Dropdown)",
       "3️⃣ Type each option (e.g. Paid, Pending) — Add another item for more",
       "4️⃣ Pick a color for each option",
       "5️⃣ Click Done, then click a cell and choose from the list",
       "",
       "In Excel: Data → Data Validation → Allow: List"],
 hashtags="#shorts #googlesheets #dropdown #spreadsheet #officetips #productivity #excelnova",
 tags=["dropdown list google sheets", "google sheets drop down", "data validation google sheets", "google sheets tips", "spreadsheet tips", "excelnova"]))

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags))


fix("fix-windows-update-stuck", "Windows Update Stuck? Try These 5 Fixes 🔄 #shorts",
 ["WINDOWS UPDATE", "STUCK?", "5 fixes"],
 [["Restart", "Wait, Then Restart", "Give it time, then restart"], ["Troubleshoot", "Run the Troubleshooter", "Troubleshoot → Windows Update"],
  ["Free space", "Free Up Disk Space", "Storage → Temporary files"], ["Unplug USB", "Unplug Extra Devices", "USB drives, printers, phones"],
  ["Pause updates", "Pause, Then Resume", "Settings → Windows Update"]],
 ["Windows update stuck? Try these five fixes!",
  "One. Wait a while, then restart your PC.",
  "Two. Run the Windows Update troubleshooter.",
  "Three. Free up disk space by deleting temporary files.",
  "Four. Unplug USB drives and other extra devices.",
  "Five. Pause updates, then resume them.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="WINDOWS UPDATE", line2="STUCK?", badge="5 FIXES", v_keys=["Troubleshoot"]),
 ["Windows Update stuck or not installing on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Wait a while (big updates can take time), then restart the PC",
  "2️⃣ Settings → System → Troubleshoot → Other troubleshooters → Windows Update → Run",
  "3️⃣ Free up space: Settings → System → Storage → Temporary files → Remove files",
  "4️⃣ Unplug USB drives, printers and other extra devices",
  "5️⃣ Settings → Windows Update → Pause updates, then Resume updates"],
 "#shorts #windowsupdate #windows11 #pcfix #windowstips #techtips #excelnova",
 ["windows update stuck", "windows update not working", "windows update troubleshooter", "windows 11 update stuck", "fix windows update", "pc fix", "excelnova"],
 [0, 120, 255], [255, 200, 0])

for v in V:
    d = os.path.join(ROOT, v["slug"]); os.makedirs(d + "/vo", exist_ok=True)
    v.setdefault("outro", OUTRO)
    v.update(work_dir=d, vo_dir=d + "/vo", out=f"{d}/{v['slug']}.mp4", thumb_v_out=f"{d}/{v['slug']}_thumbnail.jpg")
    name, pid = v["pl"]
    desc = "\n".join(v["desc"]) + "\n\n💬 Did this help? Tell me in the comments!\n🔔 Subscribe to ExcelNova for daily Excel, Office & PC tips!\n" \
           + f"▶ More {name}: https://www.youtube.com/playlist?list={pid}\n\n" + v["hashtags"]
    assert "<" not in desc and ">" not in desc, v["slug"]
    v["description"] = desc; v["playlist"] = pid
    assert len(v["title"]) <= 100
    json.dump(v, open(d + "/config.json", "w"), ensure_ascii=False, indent=1)
    open(d + "/details.md", "w").write(f"# {v['title']}\n\nPlaylist: {pid}\n\n{desc}\n\nTags: {', '.join(v['tags'])}\n")
    print(v["slug"], v["kind"], v["sheet"]["results"] if "sheet" in v else "")
