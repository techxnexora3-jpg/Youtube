# ExcelNova daily batch 2026-12-16 — viral plan: Excel 4 (hot clusters), Computer Tips & Tricks 1 (PC fixes are the new
# winner: "No Sound on Windows? 5 Fixes" 571 views in 7 days), rotating 1 (PowerPoint).
# Spreadsheet Shorts -> make_howto.py; fix/step Shorts -> make_short.py with thumb_first (first frame = thumbnail).
# usage: python3 batch_howto_2026-12-16.py <work_root>   -> writes <work_root>/<slug>/config.json (+ details.md)
import json, os, sys
from datetime import date, timedelta
import numpy as np
ROOT = sys.argv[1]; DATE = "2026-12-16"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
def gen(v): return "%g" % v
def money(v): return f"{v:,.0f}"

# ---- values computed here so the video shows only correct results ----
# NETWORKDAYS = Mon–Fri between start and end, both days counted (no holidays given)
nd = [("Task A", date(2026, 12, 1), date(2026, 12, 15)), ("Task B", date(2026, 12, 7), date(2026, 12, 31)),
      ("Task C", date(2026, 11, 2), date(2026, 11, 30)), ("Task D", date(2027, 1, 4), date(2027, 1, 8)),
      ("Task E", date(2026, 12, 14), date(2026, 12, 20))]
nd_res = [int(np.busday_count(a, b + timedelta(days=1))) for _, a, b in nd]
ds = [("Shoes", 2000, 0.20), ("Watch", 1500, 0.10), ("Bag", 900, 0.25), ("Phone", 50000, 0.05), ("Shirt", 1200, 0.15)]
ds_res = [round(p * (1 - r), 2) for _, p, r in ds]
vl = [("P101", "Pen", 20), ("P102", "Notebook", 120), ("P103", "Bag", 950), ("P104", "Mouse", 450), ("P105", "Charger", 600)]
FIND = "P104"; vl_res = {c: p for c, _, p in vl}[FIND]
att = [("Ali", "PPAPP"), ("Sara", "PPPPP"), ("Usman", "APAPP"), ("Hina", "PAPPA"), ("Bilal", "PPPAP")]
att_res = [s.count("P") for _, s in att]

V = []
F1 = "=NETWORKDAYS(B2,C2)"
V.append(dict(kind="howto", slug="excel-working-days-networkdays", pl=EXL,
 title="Count Working Days Between Two Dates in Excel 📅 NETWORKDAYS #shorts",
 accent=[0, 200, 255], accent2=[33, 214, 120],
 sheet=dict(cols=[dict(h="Task", w=180), dict(h="Start Date", w=280), dict(h="End Date", w=280), dict(h="Work Days", w=230)],
            rows=[[n, a.strftime("%d-%b-%Y"), b.strftime("%d-%b-%Y"), ""] for n, a, b in nd], result_col=3, cell="D2", formula=F1,
            results=[str(x) for x in nd_res]),
 steps=[dict(cap="The Problem", sub="How many working days, without weekends?"),
        dict(cap="Click D2 & Type", formula=F1, type=True, sel=0, sub="Start date, end date"),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub=f"{nd_res[0]} working days, weekends skipped"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="Saturday & Sunday are not counted"),
        dict(cap="Skip Holidays Too", formula=F1, filled="all", sub="Add a holiday list as the 3rd part")],
 lines=["How to count working days between two dates in Excel!",
        "Here are start and end dates. How many working days, without weekends?",
        "In D2 type: equals NETWORKDAYS, B2, comma, C2.",
        f"Press Enter. {nd_res[0]} working days!",
        "Drag it down. Saturdays and Sundays are skipped.",
        "Add a list of holidays as the third part to skip them too.", END],
 thumb=dict(line1="WORKING", line2="DAYS", badge="NETWORKDAYS"),
 desc=["Count working days between two dates in Excel with NETWORKDAYS: =NETWORKDAYS(B2,C2).",
       "Weekends (Saturday and Sunday) are skipped automatically — great for projects, leave and attendance.", "",
       "1️⃣ Start date in column B, end date in column C",
       "2️⃣ In D2 type =NETWORKDAYS(B2,C2)",
       "3️⃣ Press Enter (both the start and end day are counted)",
       "4️⃣ Drag the fill handle down",
       "5️⃣ Skip holidays too: =NETWORKDAYS(B2,C2,H2:H10) with your holiday dates in H2:H10"],
 hashtags="#shorts #excel #exceltips #networkdays #excelformula #microsoftexcel #excelnova",
 tags=["working days between two dates excel", "networkdays excel", "count working days excel", "excel date formula", "excel formula", "excel tips", "microsoft excel", "excelnova"]))

F2 = "=B2*(1-C2)"
V.append(dict(kind="howto", slug="excel-discount-price", pl=EXL,
 title="Calculate Discount Price in Excel 🏷️ Easy Percentage Formula #shorts",
 accent=[255, 80, 120], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Item", w=200), dict(h="Price", w=240), dict(h="Discount", w=230), dict(h="Final Price", w=280)],
            rows=[[n, money(p), f"{round(r * 100)}%", ""] for n, p, r in ds], result_col=3, cell="D2", formula=F2,
            results=[money(x) for x in ds_res]),
 steps=[dict(cap="The Problem", sub="What is the price after the discount?"),
        dict(cap="Click D2 & Type", formula=F2, type=True, sel=0, sub="Price × (1 − Discount)"),
        dict(cap="Press Enter", formula=F2, filled=1, sel=0, sub=f"{money(ds[0][1])} − 20% = {money(ds_res[0])}"),
        dict(cap="Drag Down", formula=F2, filled="anim", sub="Every final price in one second"),
        dict(cap="Amount Saved", formula=F2, filled="all", sub="=B2*C2 shows how much you save")],
 lines=["How to calculate discount price in Excel. Super easy!",
        "Here are prices and discounts. What is the final price?",
        "In D2 type: equals B2, times, bracket, one minus C2.",
        f"Press Enter. Two thousand minus twenty percent is {ds_res[0]:g}.",
        "Drag it down to get every final price.",
        "Want the amount saved? Just use B2 times C2.", END],
 thumb=dict(line1="DISCOUNT", line2="PRICE", badge="% FORMULA"),
 desc=["Calculate discount price in Excel with one easy percentage formula: =B2*(1-C2).",
       "Price after discount for sales, shops, invoices and price lists.", "",
       "1️⃣ Price in column B, discount % in column C",
       "2️⃣ In D2 type =B2*(1-C2)",
       "3️⃣ Press Enter (2,000 with 20% off = 1,600)",
       "4️⃣ Drag the fill handle down",
       "5️⃣ Amount saved: =B2*C2"],
 hashtags="#shorts #excel #exceltips #discount #percentage #microsoftexcel #excelnova",
 tags=["discount price excel", "calculate discount in excel", "excel percentage formula", "price after discount excel", "excel formula", "excel tips", "microsoft excel", "excelnova"]))

F3 = "=VLOOKUP(D2,A2:C6,3,FALSE)"
V.append(dict(kind="howto", slug="excel-vlookup-price-by-code", pl=EXL,
 title="VLOOKUP in Excel 🔍 Find Price by Product Code (Easy) #shorts",
 accent=[170, 90, 255], accent2=[0, 200, 255],
 sheet=dict(cols=[dict(h="Code", w=170), dict(h="Item", w=240), dict(h="Price", w=170), dict(h="Find", w=170), dict(h="Result", w=200)],
            rows=[[c, n, str(p), FIND if k == 0 else "", ""] for k, (c, n, p) in enumerate(vl)], result_col=4, cell="E2", formula=F3,
            results=[str(vl_res), "", "", "", ""]),
 steps=[dict(cap="The Problem", sub=f"Find the price of code {FIND}"),
        dict(cap="Click E2 & Type", formula=F3, type=True, sel=0, sub="3 = the 3rd column (Price)"),
        dict(cap="Press Enter", formula=F3, filled=1, sel=0, sub=f"{FIND} = Mouse = {vl_res}"),
        dict(cap="Exact Match", formula=F3, filled=1, sub="FALSE = exact match only"),
        dict(cap="Change the Code", formula=F3, filled=1, sub="Type a new code in D2 → new price")],
 lines=["VLOOKUP in Excel. Find any price by its code!",
        f"We have a product list. What is the price of code {FIND}?",
        "In E2 type: equals VLOOKUP, D2, A2 to C6, three, FALSE.",
        f"Press Enter. Code {FIND} is a mouse, price {vl_res}.",
        "Three means the third column. FALSE means exact match.",
        "Type any other code in D2, and the price changes by itself.", END],
 thumb=dict(line1="FIND PRICE", line2="BY CODE", badge="VLOOKUP"),
 desc=["VLOOKUP in Excel: find a price by product code with =VLOOKUP(D2,A2:C6,3,FALSE).",
       "Look up any value from a table — prices, names, salaries, marks.", "",
       "1️⃣ Product table in A2:C6 (Code, Item, Price)",
       "2️⃣ Code to find in D2",
       "3️⃣ In E2 type =VLOOKUP(D2,A2:C6,3,FALSE)",
       "4️⃣ 3 = 3rd column of the table, FALSE = exact match",
       "5️⃣ Type a new code in D2 and the price updates"],
 hashtags="#shorts #excel #exceltips #vlookup #excelformula #microsoftexcel #excelnova",
 tags=["vlookup in excel", "vlookup formula", "excel lookup formula", "find price by code excel", "excel formula", "excel tips", "microsoft excel", "excelnova"]))

F4 = '=COUNTIF(B2:F2,"P")'
V.append(dict(kind="howto", slug="excel-attendance-countif", pl=EXL,
 title="Count Present Days in Excel ✅ Attendance Sheet COUNTIF Formula #shorts",
 accent=[33, 214, 120], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Name", w=190)] + [dict(h=d, w=112) for d in ("Mon", "Tue", "Wed", "Thu", "Fri")] + [dict(h="Present", w=200)],
            rows=[[n] + list(s) + [""] for n, s in att], result_col=6, cell="G2", formula=F4,
            results=[str(x) for x in att_res]),
 steps=[dict(cap="The Problem", sub="P = present, A = absent. Count the P's"),
        dict(cap="Click G2 & Type", formula=F4, type=True, sel=0, sub='Range, then "P" in quotes'),
        dict(cap="Press Enter", formula=F4, filled=1, sel=0, sub=f"Ali was present {att_res[0]} days"),
        dict(cap="Drag Down", formula=F4, filled="anim", sub="Whole attendance sheet done"),
        dict(cap="Count Absents", formula=F4, filled="all", sub='Use "A" instead of "P"')],
 lines=["How to count present days in Excel. Perfect for attendance sheets!",
        "P means present and A means absent. Let's count the P's.",
        "In G2 type: equals COUNTIF, B2 to F2, comma, P in quotes.",
        f"Press Enter. Ali was present {att_res[0]} days.",
        "Drag it down for every employee.",
        "To count absent days, just change P to A.", END],
 thumb=dict(line1="COUNT", line2="PRESENT", badge="ATTENDANCE SHEET"),
 desc=['Count present days in an Excel attendance sheet with COUNTIF: =COUNTIF(B2:F2,"P").',
       "Works for attendance, leave and any yes/no tracker.", "",
       "1️⃣ Mark P (present) or A (absent) for each day",
       '2️⃣ In G2 type =COUNTIF(B2:F2,"P")',
       "3️⃣ Press Enter",
       "4️⃣ Drag the fill handle down",
       '5️⃣ Count absents with =COUNTIF(B2:F2,"A")'],
 hashtags="#shorts #excel #exceltips #countif #attendancesheet #microsoftexcel #excelnova",
 tags=["attendance sheet excel", "countif excel", "count present days excel", "excel attendance formula", "excel formula", "excel tips", "microsoft excel", "excelnova"]))

V.append(dict(kind="list", slug="fix-wifi-no-internet", pl=CTT,
 title="Wi-Fi Connected but No Internet? Try These 5 Fixes 🌐 #shorts",
 accent=[0, 200, 255], accent2=[255, 80, 80], thumb_first=True,
 intro=["NO INTERNET?", "5 QUICK", "fixes"],
 tips=[["Router", "Restart Router", "Unplug it for 30 seconds"], ["Forget", "Reconnect Wi-Fi", "Forget the network, join again"],
       ["Troubleshoot", "Troubleshooter", "Run the network troubleshooter"], ["ipconfig /flushdns", "Flush DNS", "Type it in Command Prompt"],
       ["Network Reset", "Network Reset", "Settings → Network → Advanced"]],
 lines=["Wi-Fi connected but no internet? Try these five fixes!",
        "One. Unplug your router for thirty seconds.",
        "Two. Forget the Wi-Fi network and join again.",
        "Three. Run the network troubleshooter.",
        "Four. In Command Prompt type: ipconfig slash flushdns.",
        "Five. Use Network reset in advanced network settings.",
        "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 outro=["Which fix", "worked for you?"],
 thumb=dict(line1="NO INTERNET?", line2="FIX IT NOW", badge="5 FIXES", v_keys=["ipconfig /flushdns"]),
 desc=["Wi-Fi connected but no internet on Windows 10 or Windows 11? Try these 5 quick fixes.", "",
       "1️⃣ Restart the router: unplug it for 30 seconds",
       "2️⃣ Forget the Wi-Fi network and connect again",
       "3️⃣ Run the network troubleshooter (Settings → System → Troubleshoot)",
       "4️⃣ Flush DNS: open Command Prompt and type ipconfig /flushdns",
       "5️⃣ Network reset: Settings → Network & internet → Advanced network settings → Network reset"],
 hashtags="#shorts #wifi #nointernet #pcfix #windows11 #windowstips #excelnova",
 tags=["wifi connected but no internet", "no internet access fix", "wifi not working windows", "flush dns", "network reset windows 11", "pc fix", "excelnova"]))

V.append(dict(kind="list", slug="powerpoint-remove-background", pl=PPT,
 title="Remove Background from a Picture in PowerPoint 🖼️ No App Needed #shorts",
 accent=[255, 120, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["REMOVE", "BACKGROUND", "in PowerPoint"],
 tips=[["Click", "Select the Picture", "Click the photo on your slide"], ["Remove Background", "Remove Background", "Picture Format tab"],
       ["Keep", "Mark Areas to Keep", "Draw on parts you want"], ["Remove", "Mark Areas to Remove", "Draw on parts to delete"],
       ["Keep Changes", "Keep Changes", "Done — clean cut-out!"]],
 lines=["Remove the background from any picture in PowerPoint. No app needed!",
        "One. Click the picture on your slide.",
        "Two. Go to Picture Format and click Remove Background.",
        "Three. Mark areas to keep if something is missing.",
        "Four. Mark areas to remove for extra bits.",
        "Five. Click Keep Changes. Done!",
        "Which slide will you use it on? Subscribe to Excel Nova!"],
 outro=["Try it on", "your next slide!"],
 thumb=dict(line1="REMOVE", line2="BACKGROUND", badge="POWERPOINT TRICK", v_keys=["Remove Background"]),
 desc=["Remove the background from a picture in PowerPoint — no Photoshop or extra app needed.", "",
       "1️⃣ Click the picture on your slide",
       "2️⃣ Picture Format tab → Remove Background",
       "3️⃣ Mark Areas to Keep (draw on parts that should stay)",
       "4️⃣ Mark Areas to Remove (draw on parts to delete)",
       "5️⃣ Click Keep Changes"],
 hashtags="#shorts #powerpoint #powerpointtips #removebackground #presentation #officetips #excelnova",
 tags=["remove background powerpoint", "powerpoint remove background", "powerpoint tips", "picture format powerpoint", "presentation tips", "microsoft powerpoint", "excelnova"]))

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
