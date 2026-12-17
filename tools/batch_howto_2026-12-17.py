# ExcelNova daily batch 2026-12-17 — viral plan: Computer Tips & Tricks 4 (PC fixes lead per video: "No Sound on Windows?
# 5 Fixes" 676 views), Excel 1 (date & time cluster, sequel of "Convert Hours to Minutes" 1198 views), rotating 1 (Office).
# The 4th Computer slot is the Wi-Fi Short v2 re-upload (hook title on every frame, rule 31).
# usage: python3 batch_howto_2026-12-17.py <work_root>   -> writes <work_root>/<slug>/config.json (+ details.md)
import json, os, sys
ROOT = sys.argv[1]; DATE = "2026-12-17"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); OFF = ("Microsoft Office tutorials", "PLcC74oyr1w_I"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
def hm(m): return f"{m // 60}:{m % 60:02d}"   # what TEXT(m/1440,"[h]:mm") shows
mins = [("Call 1", 90), ("Meeting", 135), ("Project", 200), ("Break", 45), ("Training", 310)]
mins_res = [hm(m) for _, m in mins]
names = ["ali khan", "SARA AHMED", "usman TARIQ", "hina malik", "bilal RAZA"]
proper = [n.title() for n in names]   # PROPER = first letter of each word upper, rest lower
V = []
F1 = '=TEXT(B2/1440,"[h]:mm")'
V.append(dict(kind="howto", slug="excel-minutes-to-hours", pl=EXL,
 title="Convert Minutes to Hours in Excel ⏱️ Easy Time Formula #shorts",
 accent=[0, 200, 255], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Task", w=230), dict(h="Minutes", w=230), dict(h="Hours", w=260)],
            rows=[[n, str(m), ""] for n, m in mins], result_col=2, cell="C2", formula=F1, results=mins_res),
 steps=[dict(cap="The Problem", sub="Turn minutes into hours : minutes"),
        dict(cap="Click C2 & Type", formula=F1, type=True, sel=0, sub="1440 = minutes in one day"),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub=f"{mins[0][1]} minutes = {mins_res[0]} hours"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="All tasks converted at once"),
        dict(cap="Decimal Hours", formula=F1, filled="all", sub=f"=B2/60 gives {mins[0][1] / 60:g} hours")],
 lines=["How to convert minutes to hours in Excel!",
        "Here are minutes. Let's show them as hours and minutes.",
        "In C2 type: equals TEXT, B2 divided by 1440, then h colon m m.",
        f"Press Enter. Ninety minutes is one hour thirty.",
        "Drag it down to convert every task.",
        "Need decimal hours? Just use B2 divided by 60.", END],
 thumb=dict(line1="MINUTES", line2="TO HOURS", badge="EXCEL FORMULA"),
 desc=['Convert minutes to hours in Excel with one formula: =TEXT(B2/1440,"[h]:mm").',
       "Shows minutes as hours:minutes — great for timesheets, calls, overtime and projects.", "",
       "1️⃣ Minutes in column B",
       '2️⃣ In C2 type =TEXT(B2/1440,"[h]:mm") (1440 = minutes in a day)',
       "3️⃣ Press Enter (90 minutes = 1:30)",
       "4️⃣ Drag the fill handle down",
       "5️⃣ Decimal hours instead: =B2/60 (90 minutes = 1.5)"],
 hashtags="#shorts #excel #exceltips #excelformula #timesheet #microsoftexcel #excelnova",
 tags=["convert minutes to hours excel", "minutes to hours formula", "excel time formula", "excel text formula", "timesheet excel", "excel tips", "microsoft excel", "excelnova"]))

F2 = "=PROPER(A2)"
V.append(dict(kind="howto", slug="excel-capitalize-names-proper", pl=OFF,
 title="Capitalize Names in Excel & Google Sheets 🔠 PROPER Formula #shorts",
 accent=[33, 214, 120], accent2=[0, 200, 255],
 sheet=dict(cols=[dict(h="Name", w=340), dict(h="Fixed Name", w=340)],
            rows=[[n, ""] for n in names], result_col=1, cell="B2", formula=F2, results=proper),
 steps=[dict(cap="The Problem", sub="Names typed in messy capitals"),
        dict(cap="Click B2 & Type", formula=F2, type=True, sel=0, sub="Works in Google Sheets too"),
        dict(cap="Press Enter", formula=F2, filled=1, sel=0, sub=f"{names[0]} → {proper[0]}"),
        dict(cap="Drag Down", formula=F2, filled="anim", sub="Every name fixed at once"),
        dict(cap="UPPER & LOWER", formula=F2, filled="all", sub="=UPPER(A2) or =LOWER(A2)")],
 lines=["How to fix messy names in Excel and Google Sheets!",
        "These names are typed in random capitals. Let's fix them.",
        "In B2 type: equals PROPER, A2.",
        "Press Enter. Every word now starts with a capital.",
        "Drag it down and every name is fixed.",
        "Want all capitals? Use UPPER. All small? Use LOWER.", END],
 thumb=dict(line1="FIX MESSY", line2="NAMES", badge="PROPER FORMULA"),
 desc=["Capitalize names in Excel and Google Sheets with =PROPER(A2) — first letter of each word upper case, the rest lower case.",
       "Clean up messy name lists, customer lists and contact sheets in one second.", "",
       "1️⃣ Messy names in column A",
       "2️⃣ In B2 type =PROPER(A2)",
       "3️⃣ Press Enter (ali khan → Ali Khan)",
       "4️⃣ Drag the fill handle down",
       "5️⃣ All capitals: =UPPER(A2) · all small letters: =LOWER(A2)"],
 hashtags="#shorts #excel #googlesheets #proper #exceltips #officetips #excelnova",
 tags=["capitalize names excel", "proper formula excel", "proper function google sheets", "change case excel", "upper lower proper excel", "excel text formula", "google sheets tips", "excelnova"]))

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags))

fix("fix-bluetooth-not-working", "Bluetooth Not Working on Windows? Try These 5 Fixes 🎧 #shorts",
 ["BLUETOOTH", "NOT WORKING?", "5 fixes"],
 [["Win + A", "Toggle Bluetooth", "Off and on in Quick Settings"], ["Airplane Mode", "Airplane Mode", "Turn it on, wait, turn it off"],
  ["Troubleshoot", "Troubleshooter", "Run the Bluetooth troubleshooter"], ["services.msc", "Restart the Service", "Bluetooth Support Service"],
  ["Device Manager", "Reinstall Driver", "Uninstall the adapter, restart"]],
 ["Bluetooth not working on Windows? Try these five fixes!",
  "One. Press Windows A and turn Bluetooth off and on.",
  "Two. Turn Airplane mode on, wait, then off.",
  "Three. Run the Bluetooth troubleshooter.",
  "Four. Open services dot msc and restart Bluetooth Support Service.",
  "Five. In Device Manager, uninstall the adapter and restart.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="BLUETOOTH", line2="NOT WORKING?", badge="5 FIXES", v_keys=["services.msc"]),
 ["Bluetooth not working on Windows 10 or Windows 11? Try these 5 quick fixes.", "",
  "1️⃣ Press Win + A and turn Bluetooth off and on in Quick Settings",
  "2️⃣ Turn Airplane mode on, wait 10 seconds, turn it off",
  "3️⃣ Run the Bluetooth troubleshooter (Settings → System → Troubleshoot)",
  "4️⃣ Win + R → services.msc → Bluetooth Support Service → Restart",
  "5️⃣ Device Manager → Bluetooth → right-click the adapter → Uninstall device → restart the PC"],
 "#shorts #bluetooth #windows11 #pcfix #windowstips #techtips #excelnova",
 ["bluetooth not working windows", "bluetooth not working windows 11", "fix bluetooth windows 10", "bluetooth troubleshooter", "bluetooth support service", "pc fix", "excelnova"],
 [0, 140, 255])

fix("fix-usb-not-recognized", "USB Device Not Recognized? Try These 5 Fixes 🔌 #shorts",
 ["USB NOT", "DETECTED?", "5 fixes"],
 [["Another Port", "Try Another Port", "Plug straight into the PC"], ["Restart", "Restart the PC", "Clears most glitches"],
  ["Scan", "Scan for Hardware", "Device Manager → Action"], ["Uninstall", "Reinstall the Device", "Uninstall, then plug it back in"],
  ["USB Suspend", "Turn Off USB Suspend", "Power Options → USB settings"]],
 ["USB device not recognized? Try these five fixes!",
  "One. Plug it into another port, straight into the PC.",
  "Two. Restart your computer.",
  "Three. In Device Manager, click Action, Scan for hardware changes.",
  "Four. Uninstall the device, then plug it back in.",
  "Five. Turn off USB selective suspend in Power Options.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="USB NOT", line2="DETECTED?", badge="5 FIXES", v_keys=["Scan for hardware changes"]),
 ["USB device not recognized on Windows 10 or Windows 11? Try these 5 quick fixes.", "",
  "1️⃣ Try another USB port — plug straight into the PC, not a hub",
  "2️⃣ Restart the computer",
  "3️⃣ Device Manager → Action → Scan for hardware changes",
  "4️⃣ Device Manager → right-click the device → Uninstall device, then unplug and plug it back in",
  "5️⃣ Control Panel → Power Options → Change plan settings → Change advanced power settings → USB settings → USB selective suspend → Disabled"],
 "#shorts #usb #windows11 #pcfix #windowstips #techtips #excelnova",
 ["usb device not recognized", "usb not detected windows 11", "usb not working windows 10", "fix usb port", "usb selective suspend", "pc fix", "excelnova"],
 [255, 160, 0])

fix("fix-laptop-keyboard-not-working", "Laptop Keyboard Not Working? Try These 5 Fixes ⌨️ #shorts",
 ["KEYBOARD", "NOT WORKING?", "5 fixes"],
 [["Restart", "Restart the Laptop", "Clears stuck keys and glitches"], ["Filter Keys", "Turn Off Filter Keys", "Settings → Accessibility → Keyboard"],
  ["On-Screen Keyboard", "On-Screen Keyboard", "Type with the mouse meanwhile"], ["Device Manager", "Reinstall Driver", "Keyboards → Uninstall → Restart"],
  ["USB Keyboard", "Test a USB Keyboard", "Works? The laptop keys need repair"]],
 ["Laptop keyboard not working? Try these five fixes!",
  "One. Restart the laptop.",
  "Two. Turn off Filter Keys in Accessibility settings.",
  "Three. Turn on the on-screen keyboard to type with your mouse.",
  "Four. In Device Manager, uninstall the keyboard and restart.",
  "Five. Test a USB keyboard. If it works, the keys need repair.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="KEYBOARD", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Filter Keys OFF"]),
 ["Laptop keyboard not working on Windows 10 or Windows 11? Try these 5 quick fixes.", "",
  "1️⃣ Restart the laptop",
  "2️⃣ Turn off Filter Keys: Settings → Accessibility → Keyboard",
  "3️⃣ Turn on the On-screen keyboard (same page) to type with the mouse meanwhile",
  "4️⃣ Device Manager → Keyboards → right-click your keyboard → Uninstall device → restart",
  "5️⃣ Plug in a USB keyboard — if it works, the laptop keyboard itself needs repair"],
 "#shorts #keyboard #laptop #windows11 #pcfix #windowstips #excelnova",
 ["laptop keyboard not working", "keyboard not working windows 11", "filter keys", "on screen keyboard", "fix laptop keyboard", "pc fix", "excelnova"],
 [170, 90, 255])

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
