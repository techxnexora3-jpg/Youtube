# ExcelNova daily batch 2026-12-18 — viral plan: Computer Tips & Tricks 4, Excel 1, rotating 1 (Word).
# Backlog counts: the long video (Excel) and the "5 Windows Shortcuts" ExcelNova remake (Computer) upload first,
# so 4 new: 2 PC fixes, 1 Excel date formula (date & time = top cluster), 1 Word how-to.
# usage: python3 batch_howto_2026-12-18.py <work_root>
import json, os, sys
from datetime import date, timedelta
ROOT = sys.argv[1]; DATE = "2026-12-18"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); WRD = ("Microsoft Word tutorials", "PLR8wZHwACII4"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
def dd(x): return x.strftime("%d-%b-%Y")
inv = [("INV-101", date(2026, 12, 1), 30), ("INV-102", date(2026, 12, 5), 15), ("INV-103", date(2026, 12, 10), 45),
       ("INV-104", date(2026, 12, 15), 7), ("INV-105", date(2026, 12, 20), 60)]
due = [a + timedelta(days=n) for _, a, n in inv]
V = []
F1 = "=B2+C2"
V.append(dict(kind="howto", slug="excel-due-date-add-days", pl=EXL,
 title="Calculate Due Date in Excel 📅 Add Days to a Date (Easy) #shorts",
 accent=[0, 200, 255], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Invoice", w=200), dict(h="Date", w=270), dict(h="Days", w=150), dict(h="Due Date", w=280)],
            rows=[[n, dd(a), str(k), ""] for n, a, k in inv], result_col=3, cell="D2", formula=F1, results=[dd(x) for x in due]),
 steps=[dict(cap="The Problem", sub="When is each invoice due?"),
        dict(cap="Click D2 & Type", formula=F1, type=True, sel=0, sub="Date + number of days"),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub=f"{dd(inv[0][1])} + {inv[0][2]} = {dd(due[0])}"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="Every due date at once"),
        dict(cap="Skip Weekends", formula=F1, filled="all", sub="=WORKDAY(B2,C2) counts work days only")],
 lines=["How to calculate a due date in Excel!",
        "Here are invoice dates and payment days. When is each one due?",
        "In D2 type: equals B2 plus C2.",
        "Press Enter. December first plus thirty days is December thirty first!",
        "Drag it down to get every due date.",
        "To skip weekends, use WORKDAY, B2, C2.", END],
 thumb=dict(line1="DUE DATE", line2="IN 1 SECOND", badge="EXCEL TRICK"),
 desc=["Calculate a due date in Excel by adding days to a date: =B2+C2.",
       "Perfect for invoices, payment terms, deadlines and expiry dates.", "",
       "1️⃣ Start date in column B, number of days in column C",
       "2️⃣ In D2 type =B2+C2",
       "3️⃣ Press Enter (1-Dec-2026 + 30 days = 31-Dec-2026)",
       "4️⃣ Drag the fill handle down (format column D as a Date if you see a number)",
       "5️⃣ Skip weekends: =WORKDAY(B2,C2)"],
 hashtags="#shorts #excel #exceltips #duedate #exceldates #microsoftexcel #excelnova",
 tags=["due date excel", "add days to date excel", "excel date formula", "workday excel", "invoice due date excel", "excel tips", "microsoft excel", "excelnova"]))

def word(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent):
    V.append(dict(kind="list", slug=slug, pl=WRD, title=title, accent=accent, accent2=[255, 200, 0], thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Try it in", "your next document!"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags))

word("word-table-of-contents", "Table of Contents in Word 📑 Automatic in 5 Steps #shorts",
 ["TABLE OF", "CONTENTS", "in Word"],
 [["Heading 1", "Use Heading Styles", "Home → Styles → Heading 1, 2"], ["Click", "Place the Cursor", "Where the contents should go"],
  ["References", "Table of Contents", "References → Automatic Table"], ["Update Table", "Update It Anytime", "References → Update Table"],
  ["Ctrl + Click", "Jump to Any Page", "Ctrl + Click a heading"]],
 ["Make an automatic table of contents in Word!",
  "One. Give your titles Heading 1 and Heading 2 styles.",
  "Two. Click where the contents should go.",
  "Three. Go to References, Table of Contents, Automatic.",
  "Four. Changed the document? Click Update Table.",
  "Five. Control click any heading to jump to that page.",
  "Try it in your next document, and subscribe to Excel Nova!"],
 dict(line1="TABLE OF", line2="CONTENTS", badge="WORD TRICK", v_keys=["Update Table"]),
 ["Make an automatic table of contents in Microsoft Word in 5 easy steps — page numbers update by themselves.", "",
  "1️⃣ Give your titles Heading 1 / Heading 2 styles (Home → Styles)",
  "2️⃣ Click where the table of contents should go",
  "3️⃣ References → Table of Contents → Automatic Table 1",
  "4️⃣ After changes: References → Update Table",
  "5️⃣ Ctrl + Click a heading in the table to jump to that page"],
 "#shorts #word #msword #wordtips #tableofcontents #officetips #excelnova",
 ["table of contents word", "automatic table of contents", "word heading styles", "ms word tips", "microsoft word tutorial", "update table word", "excelnova"],
 [40, 120, 255])

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags))


fix("fix-laptop-battery-draining", "Laptop Battery Draining Fast? Try These 5 Fixes 🔋 #shorts",
 ["BATTERY", "DRAINING FAST?", "5 fixes"],
 [["Battery Saver", "Turn On Battery Saver", "Settings → System → Power & battery"], ["Brightness", "Lower the Brightness", "The screen uses the most power"],
  ["Battery usage", "Find Power-Hungry Apps", "Power & battery → Battery usage"], ["Ctrl + Shift + Esc", "Disable Startup Apps", "Task Manager → Startup apps"],
  ["Power Mode", "Best Power Efficiency", "Power & battery → Power mode"]],
 ["Laptop battery draining fast? Try these five fixes!",
  "One. Turn on battery saver in Power and battery settings.",
  "Two. Lower your screen brightness.",
  "Three. Check battery usage to find power hungry apps.",
  "Four. In Task Manager, disable apps you don't need at startup.",
  "Five. Set power mode to best power efficiency.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="BATTERY", line2="DRAINING FAST?", badge="5 FIXES", v_keys=["Battery Saver ON"]),
 ["Laptop battery draining fast on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Turn on Battery saver (Energy saver): Settings → System → Power & battery",
  "2️⃣ Lower the screen brightness — the screen uses the most power",
  "3️⃣ Find power-hungry apps: Settings → System → Power & battery → Battery usage",
  "4️⃣ Ctrl + Shift + Esc → Task Manager → Startup apps → Disable apps you don't need",
  "5️⃣ Settings → System → Power & battery → Power mode → Best power efficiency"],
 "#shorts #laptop #battery #windows11 #pcfix #windowstips #excelnova",
 ["laptop battery draining fast", "battery saver windows 11", "improve laptop battery life", "windows 11 battery tips", "power mode windows 11", "pc fix", "excelnova"],
 [33, 214, 120])

fix("fix-printer-not-printing", "Printer Not Printing? Try These 5 Fixes 🖨️ #shorts",
 ["PRINTER", "NOT PRINTING?", "5 fixes"],
 [["Restart", "Restart Both", "Turn the printer and PC off and on"], ["Default", "Check Default Printer", "Settings → Printers & scanners"],
  ["Cancel all", "Clear the Print Queue", "Open print queue → Cancel all"], ["services.msc", "Restart Print Spooler", "Print Spooler → Restart"],
  ["Add device", "Reinstall the Printer", "Remove it, then Add device"]],
 ["Printer not printing? Try these five fixes!",
  "One. Restart the printer and the computer.",
  "Two. Make sure the right printer is set as default.",
  "Three. Open the print queue and cancel all stuck jobs.",
  "Four. Open services dot msc and restart Print Spooler.",
  "Five. Remove the printer, then add it again.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="PRINTER", line2="NOT PRINTING?", badge="5 FIXES", v_keys=["Print Spooler"]),
 ["Printer not printing on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Turn the printer and the PC off and on again",
  "2️⃣ Check the default printer: Settings → Bluetooth & devices → Printers & scanners",
  "3️⃣ Clear stuck jobs: open the printer → Open print queue → Cancel all",
  "4️⃣ Win + R → services.msc → Print Spooler → Restart",
  "5️⃣ Reinstall: Printers & scanners → your printer → Remove, then Add device"],
 "#shorts #printer #windows11 #pcfix #windowstips #techtips #excelnova",
 ["printer not printing", "printer not working windows 11", "print spooler restart", "clear print queue", "printer offline fix", "pc fix", "excelnova"],
 [255, 120, 60])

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
