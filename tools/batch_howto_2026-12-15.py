# ExcelNova daily batch 2026-12-15 — viral plan: Excel 4 (hot clusters), Office 1, rotating 1 (Computer Tips & Tricks).
# Single-task "How to ..." Shorts. Spreadsheet ones use make_howto.py, the Windows one make_short.py (thumb_first).
# usage: python3 batch_howto_2026-12-15.py <work_root>   -> writes <work_root>/<slug>/config.json (+ details.md)
import json, os, sys
from datetime import date
ROOT = sys.argv[1]; DATE = "2026-12-15"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); OFF = ("Microsoft Office tutorials", "PLcC74oyr1w_I"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]

# ---- values computed here so the video shows only correct results ----
pc = [("Rent", 500, 650), ("Fuel", 120, 90), ("Rice", 40, 50), ("Phone", 1000, 1150), ("Milk", 80, 88)]
pc_raw = [round((n - o) / o, 4) for _, o, n in pc]
def gen(v): return ("%g" % v)
TODAY = date(2026, 12, 15)
dob = [("Ali", date(1995, 3, 14)), ("Sara", date(2000, 12, 20)), ("Usman", date(1988, 1, 1)), ("Hina", date(2010, 9, 9)), ("Bilal", date(2003, 6, 30))]
def datedif_y(b, t): return t.year - b.year - ((t.month, t.day) < (b.month, b.day))
ages = [datedif_y(b, TODAY) for _, b in dob]
marks = [("Ali", 75, 62), ("Sara", 38, 90), ("Usman", 55, 41), ("Hina", 40, 40), ("Bilal", 82, 35)]
pf = ["Pass" if m >= 40 and e >= 40 else "Fail" for _, m, e in marks]
ot = [("Ali", (9, 0), (19, 0)), ("Sara", (8, 30), (17, 30)), ("Usman", (9, 0), (16, 0)), ("Hina", (7, 0), (18, 30)), ("Bilal", (10, 0), (20, 0))]
def hm(t): h, m = t; return f"{(h - 1) % 12 + 1}:{m:02d} {'AM' if h < 12 else 'PM'}"
ot_h = [max(0, (b[0] + b[1] / 60) - (a[0] + a[1] / 60) - 8) for _, a, b in ot]
cities = ["Lahore", "Dubai", "Lahore", "Riyadh", "Dubai", "Karachi", "Riyadh"]
uniq = list(dict.fromkeys(cities))

V = []
V.append(dict(kind="howto", slug="excel-percentage-increase", pl=EXL,
 title="Calculate Percentage Increase in Excel 📈 Easy % Change Formula #shorts",
 accent=[33, 214, 120], accent2=[0, 200, 255],
 sheet=dict(cols=[dict(h="Item", w=220), dict(h="Old Price", w=240), dict(h="New Price", w=240), dict(h="% Change", w=250)],
            rows=[[i, str(o), str(n), ""] for i, o, n in pc], result_col=3, cell="D2", formula="=(C2-B2)/B2",
            results=[gen(v) for v in pc_raw], results_fmt=[f"{round(v * 100):g}%" for v in pc_raw]),
 steps=[dict(cap="The Problem", sub="Old vs new price: what is the % change?"),
        dict(cap="Click D2 & Type", formula="=(C2-B2)/B2", type=True, sel=0, sub="(New − Old) ÷ Old"),
        dict(cap="Press Enter", formula="=(C2-B2)/B2", filled=1, sel=0, sub="0.3 = 30% increase"),
        dict(cap="Drag Down", formula="=(C2-B2)/B2", filled="anim", sub="Fill handle copies the formula"),
        dict(cap="Percent Style", formula="=(C2-B2)/B2", filled="all", fmt=True, sub="Ctrl + Shift + %   (minus = decrease)")],
 lines=["How to calculate percentage increase in Excel. Watch this!",
        "Here are old and new prices. What is the percent change?",
        "Click D2 and type: equals, bracket, C2 minus B2, bracket, divided by B2.",
        "Press Enter. Zero point three means thirty percent up.",
        "Drag the fill handle down to copy it to every row.",
        "Press Control Shift Percent. A minus means a decrease.", END],
 thumb=dict(line1="% INCREASE", line2="IN 1 FORMULA", badge="EXCEL TRICK"),
 desc=["Calculate percentage increase (percent change) in Excel with one easy formula: =(C2-B2)/B2.",
       "Works for price increase, salary increase, sales growth and any % change.", "",
       "1️⃣ Put the old value in B and the new value in C",
       "2️⃣ In D2 type =(C2-B2)/B2",
       "3️⃣ Press Enter (0.3 = 30%)",
       "4️⃣ Drag the fill handle down",
       "5️⃣ Press Ctrl + Shift + % for Percent Style (a minus value = decrease)"],
 hashtags="#shorts #excel #exceltips #percentage #excelformula #microsoftexcel #excelnova",
 tags=["percentage increase excel", "percent change formula excel", "calculate percentage in excel", "excel percentage formula", "excel formula", "excel tips", "microsoft excel", "excelnova"]))

V.append(dict(kind="howto", slug="excel-age-from-date-of-birth", pl=EXL,
 title="Calculate Age from Date of Birth in Excel 🎂 DATEDIF Formula #shorts",
 accent=[255, 120, 60], accent2=[33, 214, 120],
 sheet=dict(cols=[dict(h="Name", w=230), dict(h="Date of Birth", w=400), dict(h="Age", w=250)],
            rows=[[n, b.strftime("%d-%b-%Y"), ""] for n, b in dob], result_col=2, cell="C2", formula='=DATEDIF(B2,TODAY(),"Y")',
            results=[str(a) for a in ages]),
 steps=[dict(cap="The Problem", sub="Find each person's age from the birth date"),
        dict(cap="Click C2 & Type", formula='=DATEDIF(B2,TODAY(),"Y")', type=True, sel=0, sub='"Y" = complete years'),
        dict(cap="Press Enter", formula='=DATEDIF(B2,TODAY(),"Y")', filled=1, sel=0, sub=f"Ali is {ages[0]} years old"),
        dict(cap="Drag Down", formula='=DATEDIF(B2,TODAY(),"Y")', filled="anim", sub="Every age in one second"),
        dict(cap="Auto Updates", formula='=DATEDIF(B2,TODAY(),"Y")', filled="all", sub="TODAY() keeps ages up to date")],
 lines=["How to calculate age from date of birth in Excel. So easy!",
        "Here are dates of birth. Let's find each person's age.",
        "In C2 type: equals DATEDIF, B2, TODAY, and Y in quotes.",
        f"Press Enter. Ali is {ages[0]} years old!",
        "Drag it down to get every age.",
        "TODAY makes the ages update by themselves every day.", END],
 thumb=dict(line1="AGE FROM", line2="BIRTH DATE", badge="DATEDIF FORMULA"),
 desc=['Calculate age from date of birth in Excel with DATEDIF: =DATEDIF(B2,TODAY(),"Y").',
       "Get the age in complete years, and it updates by itself every day.", "",
       "1️⃣ Put dates of birth in column B",
       '2️⃣ In C2 type =DATEDIF(B2,TODAY(),"Y")',
       "3️⃣ Press Enter",
       "4️⃣ Drag the fill handle down",
       "5️⃣ TODAY() keeps every age up to date (ages shown as of 15 Dec 2026)"],
 hashtags="#shorts #excel #exceltips #datedif #excelformula #microsoftexcel #excelnova",
 tags=["calculate age in excel", "age from date of birth excel", "datedif excel", "excel date formula", "excel formula", "excel tips", "microsoft excel", "excelnova"]))

V.append(dict(kind="howto", slug="excel-pass-fail-if-and", pl=EXL,
 title="Pass or Fail in Excel ✅ IF AND Formula Made Easy #shorts",
 accent=[60, 140, 255], accent2=[33, 214, 120],
 sheet=dict(cols=[dict(h="Student", w=240), dict(h="Maths", w=200), dict(h="English", w=220), dict(h="Result", w=260)],
            rows=[[n, str(m), str(e), ""] for n, m, e in marks], result_col=3, cell="D2",
            formula='=IF(AND(B2>=40,C2>=40),"Pass","Fail")', results=pf, color_map={"Pass": [16, 150, 70], "Fail": [220, 40, 50]}),
 steps=[dict(cap="The Problem", sub="Pass only if BOTH marks are 40 or more"),
        dict(cap="Click D2 & Type", formula='=IF(AND(B2>=40,C2>=40),"Pass","Fail")', type=True, sel=0, sub="AND = every condition must be true"),
        dict(cap="Press Enter", formula='=IF(AND(B2>=40,C2>=40),"Pass","Fail")', filled=1, sel=0, sub="Ali passed both subjects"),
        dict(cap="Drag Down", formula='=IF(AND(B2>=40,C2>=40),"Pass","Fail")', filled="anim", sub="Sara: 38 in Maths → Fail"),
        dict(cap="Your Pass Mark", formula='=IF(AND(B2>=40,C2>=40),"Pass","Fail")', filled="all", sub="Change 40 to any pass mark")],
 lines=["Pass or fail in Excel with one IF formula. Watch!",
        "A student passes only if both marks are forty or more.",
        "Type: equals IF, AND, B2 at least forty, C2 at least forty, Pass, else Fail.",
        "Press Enter. Ali passed!",
        "Drag down. Sara failed with thirty eight in maths.",
        "AND checks every condition. Change forty to your pass mark.", END],
 thumb=dict(line1="PASS OR", line2="FAIL?", badge="IF + AND FORMULA", formula='=IF(AND(B2>=40,C2>=40),"Pass","Fail")'),
 desc=["Pass or Fail in Excel with IF and AND: a student passes only when every mark reaches the pass mark.",
       "One formula for result sheets, marks sheets and grade sheets.", "",
       "1️⃣ Marks in columns B and C",
       "2️⃣ In D2 type the IF + AND formula shown in the video (B2 and C2 greater than or equal to 40 → \"Pass\", else \"Fail\")",
       "3️⃣ Press Enter",
       "4️⃣ Drag the fill handle down",
       "5️⃣ Change 40 to your own pass mark"],
 hashtags="#shorts #excel #exceltips #iffunction #excelformula #microsoftexcel #excelnova",
 tags=["pass or fail in excel", "if and formula excel", "if function excel", "excel result sheet", "excel formula", "excel tips", "microsoft excel", "excelnova"]))

V.append(dict(kind="howto", slug="excel-overtime-hours", pl=EXL,
 title="Calculate Overtime Hours in Excel ⏰ Attendance Sheet Formula #shorts",
 accent=[255, 200, 0], accent2=[255, 120, 60],
 sheet=dict(cols=[dict(h="Name", w=200), dict(h="Time In", w=240), dict(h="Time Out", w=250), dict(h="Overtime", w=250)],
            rows=[[n, hm(a), hm(b), ""] for n, a, b in ot], result_col=3, cell="D2", formula="=MAX(0,(C2-B2)*24-8)",
            results=[gen(h) for h in ot_h]),
 steps=[dict(cap="The Problem", sub="Overtime = hours worked after 8 hours"),
        dict(cap="Click D2 & Type", formula="=MAX(0,(C2-B2)*24-8)", type=True, sel=0, sub="×24 turns time into hours"),
        dict(cap="Press Enter", formula="=MAX(0,(C2-B2)*24-8)", filled=1, sel=0, sub=f"Ali: {gen(ot_h[0])} hours overtime"),
        dict(cap="Drag Down", formula="=MAX(0,(C2-B2)*24-8)", filled="anim", sub="MAX(0, …) = no negative hours"),
        dict(cap="Overtime Pay", formula="=MAX(0,(C2-B2)*24-8)", filled="all", sub="Multiply by the hourly rate")],
 lines=["How to calculate overtime hours in Excel. Super easy!",
        "Here are time in and time out. Overtime starts after eight hours.",
        "Type: equals MAX, zero, comma, C2 minus B2, times twenty four, minus eight.",
        f"Press Enter. Ali worked {gen(ot_h[0])} hours overtime.",
        "Drag down. MAX with zero stops negative hours.",
        "Multiply overtime by the hourly rate to get overtime pay.", END],
 thumb=dict(line1="OVERTIME", line2="HOURS", badge="AUTO FORMULA"),
 desc=["Calculate overtime hours in Excel from time in and time out: =MAX(0,(C2-B2)*24-8).",
       "Perfect for attendance sheets and salary sheets (8-hour work day).", "",
       "1️⃣ Time In in column B, Time Out in column C",
       "2️⃣ In D2 type =MAX(0,(C2-B2)*24-8)",
       "3️⃣ Press Enter (×24 turns time into hours, −8 removes the normal day)",
       "4️⃣ Drag down — MAX(0, …) shows 0 instead of negative hours",
       "5️⃣ Multiply by the hourly rate for overtime pay"],
 hashtags="#shorts #excel #exceltips #overtime #attendancesheet #microsoftexcel #excelnova",
 tags=["overtime calculation in excel", "calculate overtime hours excel", "attendance sheet excel", "excel time formula", "salary sheet excel", "excel tips", "microsoft excel", "excelnova"]))

V.append(dict(kind="howto", slug="google-sheets-remove-duplicates-unique", pl=OFF,
 title="Remove Duplicates in Google Sheets 🧹 UNIQUE Formula Trick #shorts",
 accent=[52, 168, 83], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="City", w=430), dict(h="Unique List", w=430)],
            rows=[[c, ""] for c in cities], result_col=1, cell="B2", formula="=UNIQUE(A2:A8)",
            results=uniq + [""] * (len(cities) - len(uniq))),
 steps=[dict(cap="The Problem", sub="This list has repeated cities"),
        dict(cap="Click B2 & Type", formula="=UNIQUE(A2:A8)", type=True, sel=0, sub="A2:A8 = the list with repeats"),
        dict(cap="Press Enter", formula="=UNIQUE(A2:A8)", filled="all", sel=0, sub="The list spills down by itself"),
        dict(cap="No Dragging!", formula="=UNIQUE(A2:A8)", filled="all", sub="Each city shows only once"),
        dict(cap="Excel Too", formula="=UNIQUE(A2:A8)", filled="all", sub="Same formula in Excel 365")],
 lines=["How to remove duplicates in Google Sheets with one formula!",
        "This list of cities has repeats. Let's get each city once.",
        "Click B2 and type: equals UNIQUE, A2 colon A8.",
        "Press Enter. The unique list spills down by itself.",
        "No dragging needed. Every city shows only once.",
        "The same UNIQUE formula also works in Excel 365.", END],
 thumb=dict(line1="REMOVE", line2="DUPLICATES", badge="GOOGLE SHEETS"),
 desc=["Remove duplicates in Google Sheets with the UNIQUE formula: =UNIQUE(A2:A8).",
       "Get a clean list where every value shows only once — no menus, no dragging.", "",
       "1️⃣ Your list with repeats is in A2:A8",
       "2️⃣ In B2 type =UNIQUE(A2:A8)",
       "3️⃣ Press Enter — the unique list spills down",
       "4️⃣ Change the list and the result updates by itself",
       "5️⃣ The same formula works in Excel 365 / Excel 2021"],
 hashtags="#shorts #googlesheets #spreadsheet #uniqueformula #exceltips #excelnova",
 tags=["remove duplicates google sheets", "unique formula google sheets", "google sheets tips", "unique function", "google sheets formula", "spreadsheet tips", "excelnova"]))

V.append(dict(kind="list", slug="windows-screenshot-part-of-screen", pl=CTT,
 title="How to Screenshot Part of Your Screen on Windows ✂️ Win + Shift + S #shorts",
 accent=[0, 200, 255], accent2=[170, 90, 255], thumb_first=True,
 intro=["SCREENSHOT", "ANY AREA", "Windows trick"],
 tips=[["Win + Shift + S", "Open Snip", "The snipping bar appears"], ["Drag", "Select an Area", "Rectangle mode, drag over it"],
       ["Ctrl + V", "Paste Anywhere", "It's copied to the clipboard"], ["Click", "Edit the Snip", "Click the pop-up to mark it up"],
       ["Ctrl + S", "Save as File", "Save it as a PNG picture"]],
 lines=["How to screenshot part of your screen on Windows!",
        "Press Windows Shift S. The snipping bar appears.",
        "Choose rectangle, then drag over the area you want.",
        "It's copied. Press Control V to paste it anywhere.",
        "Click the pop up to draw on it or crop it.",
        "Press Control S to save it as a picture.", "Save this, and subscribe to Excel Nova!"],
 outro=["Save this", "for later!"],
 thumb=dict(line1="SCREENSHOT", line2="ANY AREA", badge="WINDOWS TRICK", v_keys=["Win + Shift + S"]),
 desc=["How to screenshot part of your screen on Windows 10 and Windows 11 with Win + Shift + S (Snipping Tool).", "",
       "1️⃣ Press Win + Shift + S",
       "2️⃣ Choose Rectangle and drag over the area",
       "3️⃣ It's copied — press Ctrl + V to paste it anywhere",
       "4️⃣ Click the pop-up to draw on it or crop it",
       "5️⃣ Press Ctrl + S to save it as a picture"],
 hashtags="#shorts #windows11 #screenshot #snippingtool #pctips #windowstips #excelnova",
 tags=["screenshot windows", "win shift s", "snipping tool", "screenshot part of screen", "windows 11 tips", "pc tips", "excelnova"]))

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
