# ExcelNova daily batch 2026-12-29 — viral plan: Computer Tips & Tricks 4, PowerPoint 1, rotating 1 (Excel: next after Office).
# No backlog: 6 new — 4 PC fixes, 1 PowerPoint how-to, 1 Excel how-to (find duplicates = "data tools" top hot cluster + IF/logic).
# Voice: the owner-voice A/B test ended 2026-12-28 → all Kokoro until the verdict on 2027-01-05 (rule 34).
# Music: lo-fi bed (rule 35). Thumbnails: safe area (rule 36). Video frames: safe area (rule 37).
# usage: python3 batch_howto_2026-12-26.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; DATE = "2026-12-29"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
V = []

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, voice, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags, voice=voice))


# 1)
fix("fix-ethernet-not-working", "Ethernet Not Working on Windows? Try These 5 Fixes 🔌 #shorts",
 ["ETHERNET", "NOT WORKING?", "5 fixes"],
 [["Cable", "Check the Cable & Port", "Try another cable or port"], ["Restart", "Restart Router & PC", "Unplug for 30 seconds"],
  ["Enable", "Enable the Ethernet Adapter", "Advanced network settings"], ["Driver", "Update the Network Driver", "Device Manager → Network adapters"],
  ["Network reset", "Reset Network Settings", "Advanced network settings"]],
 ["Ethernet not working on Windows? Try these five fixes!",
  "One. Check the cable, and try another port.",
  "Two. Restart your router and your PC.",
  "Three. Make sure the Ethernet adapter is enabled.",
  "Four. Update the network driver.",
  "Five. Use network reset in settings.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="ETHERNET", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Enable the Ethernet Adapter"]),
 ["Ethernet (LAN cable) not working or \"Unidentified network\" on Windows 11 or Windows 10? Try these 5 fixes.", "",
  "1️⃣ Check the cable clicks in, try another cable and another port on the router",
  "2️⃣ Turn off the router for 30 seconds, turn it back on, then restart the PC",
  "3️⃣ Settings → Network & internet → Advanced network settings → find Ethernet → Enable",
  "4️⃣ Win + X → Device Manager → Network adapters → right-click your Ethernet adapter → Update driver (or Uninstall device → restart)",
  "5️⃣ Settings → Network & internet → Advanced network settings → Network reset → Reset now"],
 "#shorts #ethernet #nointernet #windows11 #pcfix #techtips #excelnova",
 ["ethernet not working windows 11", "lan cable not working", "unidentified network ethernet", "ethernet driver", "no internet fix", "pc fix", "excelnova"],
 [0, 190, 255], "kokoro")

# 2) Excel (rotating) — find duplicates with COUNTIF + IF
names = ["Ali", "Sara", "Ali", "Usman", "Sara", "Hina"]
F1 = '=IF(COUNTIF(A:A,A2)=1,"Unique","Duplicate")'
V.append(dict(kind="howto", slug="excel-find-duplicates-countif", pl=EXL,
 title="Find Duplicates in Excel 🔍 COUNTIF + IF Formula (Easy) #shorts",
 accent=[0, 200, 120], accent2=[255, 90, 90],
 sheet=dict(cols=[dict(h="Name", w=300), dict(h="Status", w=420)],
            rows=[[n, ""] for n in names], result_col=1, cell="B2", formula=F1,
            results=["Duplicate" if names.count(n) > 1 else "Unique" for n in names]),
 steps=[dict(cap="The Problem", sub="Which names are entered twice?"),
        dict(cap="Click B2 & Type", formula=F1, type=True, sel=0, sub="Count each name in the list"),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub="Ali appears 2 times → Duplicate"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="Every row checked at once"),
        dict(cap="Duplicates Found!", formula=F1, filled="all", sub="Ali & Sara are duplicates")],
 lines=["How to find duplicates in Excel with one formula!",
        "Some names are entered twice. Let's find them.",
        "In B2 type: IF, COUNTIF A colon A, comma A2, equals one, then Unique, else Duplicate.",
        "Press Enter. Ali is a duplicate!",
        "Drag it down for every row.",
        "Done! Ali and Sara are duplicates.", END],
 thumb=dict(line1="FIND", line2="DUPLICATES", badge="EXCEL TRICK"),
 desc=["Find duplicates in Excel with one easy formula — COUNTIF counts each value in the list, and IF labels it Duplicate or Unique.", "",
       "1️⃣ Your list in A2:A7",
       "2️⃣ In B2 type: =IF(COUNTIF(A:A,A2)=1,\"Unique\",\"Duplicate\")",
       "3️⃣ Press Enter (Ali appears 2 times → Duplicate)",
       "4️⃣ Drag the fill handle down to B7",
       "5️⃣ Done: Ali and Sara are duplicates, Usman and Hina are unique",
       "",
       "A:A checks the whole column, so new names are checked too. Only want your list? Use $A$2:$A$7 instead. Quick highlight instead: Home → Conditional Formatting → Highlight Cells Rules → Duplicate Values."],
 hashtags="#shorts #excel #exceltips #duplicates #countif #excelformula #excelnova",
 tags=["find duplicates in excel", "excel duplicate formula", "countif duplicates", "if countif excel", "highlight duplicates excel", "microsoft excel", "excelnova"],
 voice="kokoro"))

# 3)
fix("fix-pc-wont-shut-down", "PC Won't Shut Down? Try These 5 Fixes ⏻ #shorts",
 ["PC WON'T", "SHUT DOWN?", "5 fixes"],
 [["Task Manager", "Close Stuck Apps", "End task on frozen apps"], ["shutdown /s /f", "Force Shut Down Command", "shutdown /s /f /t 0"],
  ["Fast startup", "Turn Off Fast Startup", "Power Options"], ["Update", "Install Windows Updates", "Settings → Windows Update"],
  ["sfc /scannow", "Repair System Files", "Terminal (Admin)"]],
 ["PC won't shut down? Try these five fixes!",
  "One. In Task Manager, close any stuck apps.",
  "Two. Run shutdown, slash S, slash F, slash T zero.",
  "Three. Turn off fast startup in power options.",
  "Four. Install the latest Windows updates.",
  "Five. Run S F C scan now as admin.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="PC WON'T", line2="SHUT DOWN?", badge="5 FIXES", v_keys=["Turn Off Fast Startup"]),
 ["Windows 11 or Windows 10 PC won't shut down, or gets stuck on \"Shutting down\"? Try these 5 fixes.", "",
  "1️⃣ Ctrl + Shift + Esc → Task Manager → right-click any frozen app → End task",
  "2️⃣ Right-click Start → Terminal → type shutdown /s /f /t 0 → Enter (forces apps to close and shuts down)",
  "3️⃣ Control Panel → Power Options → Choose what the power buttons do → Change settings that are currently unavailable → untick \"Turn on fast startup\" → Save changes",
  "4️⃣ Settings → Windows Update → Check for updates → install and restart",
  "5️⃣ Right-click Start → Terminal (Admin) → sfc /scannow → restart",
  "",
  "Totally frozen? Hold the power button for 10 seconds — but save your work first when you can."],
 "#shorts #shutdown #windows11 #pcfix #windowstips #techtips #excelnova",
 ["pc won't shut down", "windows 11 not shutting down", "stuck on shutting down", "shutdown command", "fast startup", "pc fix", "excelnova"],
 [255, 90, 90], "kokoro")

# 4)
fix("fix-sd-card-not-showing", "SD Card Not Showing Up? Try These 5 Fixes 💾 #shorts",
 ["SD CARD", "NOT SHOWING?", "5 fixes"],
 [["Reinsert", "Reinsert & Try Another Reader", "Clean the gold contacts"], ["Win + X", "Add a Drive Letter", "Disk Management"],
  ["Driver", "Update the Card Reader Driver", "Device Manager"], ["chkdsk", "Fix Errors with CHKDSK", "chkdsk E: /f"],
  ["Phone", "Test It on Another Device", "Is the card still alive?"]],
 ["SD card not showing up? Try these five fixes!",
  "One. Reinsert the card, and try another reader.",
  "Two. In Disk Management, add a drive letter.",
  "Three. Update the card reader driver.",
  "Four. Run check disk to fix errors.",
  "Five. Test the card on another device.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="SD CARD", line2="NOT SHOWING?", badge="5 FIXES", v_keys=["Add a Drive Letter"]),
 ["SD card or memory card not showing up in File Explorer on Windows 11 or Windows 10? Try these 5 fixes.", "",
  "1️⃣ Take the card out, clean the gold contacts, put it back — or try another card reader or USB adapter",
  "2️⃣ Win + X → Disk Management → right-click the card → Change Drive Letter and Paths → Add → pick a letter → OK",
  "3️⃣ Win + X → Device Manager → find your card reader (Disk drives or Memory technology devices) → Update driver, or Uninstall → reinsert",
  "4️⃣ Card shows but won't open? Right-click Start → Terminal (Admin) → chkdsk E: /f (use your card's letter)",
  "5️⃣ Try the card in a phone or camera — if nothing reads it, the card may be damaged",
  "",
  "⚠️ Don't format the card if your photos are on it — formatting erases everything."],
 "#shorts #sdcard #memorycard #windows11 #pcfix #techtips #excelnova",
 ["sd card not showing up", "sd card not detected windows 11", "memory card not showing", "chkdsk sd card", "pc fix", "excelnova"],
 [255, 200, 0], "kokoro")

# 5) PowerPoint
V.append(dict(kind="list", slug="powerpoint-loop-slideshow", pl=PPT,
 title="Loop a PowerPoint Slideshow 🔁 Play Automatically in 5 Steps #shorts",
 accent=[255, 110, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["LOOP", "SLIDESHOW", "in PowerPoint"],
 tips=[["Slide Show", "Open the Slide Show Tab", "Top ribbon"], ["Set Up", "Set Up Slide Show", "Opens the settings"],
       ["Loop", "Loop Until Esc", "Tick the box → OK"], ["Transitions", "After: 00:05", "Then Apply To All"],
       ["F5", "Press F5 to Start", "It plays forever"]],
 lines=["Make your PowerPoint loop by itself!",
        "One. Open the slide show tab.",
        "Two. Click set up slide show.",
        "Three. Tick loop continuously until escape.",
        "Four. In transitions, set after five seconds, and apply to all.",
        "Five. Press F5. It plays forever!",
        "Try it for your next display, and subscribe to Excel Nova!"],
 outro=["Try it for", "your next display!"],
 thumb=dict(line1="LOOP", line2="SLIDESHOW", badge="POWERPOINT", v_keys=["Loop Until Esc"]),
 desc=["Make a PowerPoint slideshow loop and play automatically — perfect for shop screens, events and kiosks.", "",
       "1️⃣ Open the Slide Show tab",
       "2️⃣ Click Set Up Slide Show",
       "3️⃣ Tick \"Loop continuously until 'Esc'\" → OK",
       "4️⃣ Transitions tab → tick After → set 00:05 (5 seconds) → Apply To All",
       "5️⃣ Press F5 — the slideshow plays and loops until you press Esc",
       "",
       "Works in PowerPoint 2016, 2019, 2021 and Microsoft 365."],
 hashtags="#shorts #powerpoint #powerpointtips #slideshow #presentation #officetips #excelnova",
 tags=["loop powerpoint slideshow", "powerpoint play automatically", "powerpoint loop until esc", "auto advance slides", "microsoft powerpoint tutorial", "excelnova"],
 voice="kokoro"))

# 6)
fix("fix-print-screen-not-working", "Print Screen Not Working? Try These 5 Fixes 📸 #shorts",
 ["PRINT SCREEN", "NOT WORKING?", "5 fixes"],
 [["Win+Shift+S", "Use Win + Shift + S", "Snipping Tool shortcut"], ["Accessibility", "Print Screen Key Setting", "Settings → Accessibility → Keyboard"],
  ["Fn + PrtSc", "Press Fn + PrtSc", "On many laptops"], ["OneDrive", "Check OneDrive & Other Apps", "They can take over PrtSc"],
  ["Store", "Update Snipping Tool", "Microsoft Store → Library"]],
 ["Print screen not working? Try these five fixes!",
  "One. Use windows, shift, S instead.",
  "Two. Check the print screen key setting in accessibility.",
  "Three. On laptops, press F N and print screen.",
  "Four. Check if OneDrive or another app took over the key.",
  "Five. Update the snipping tool in the Microsoft Store.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="PRINT SCREEN", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Use Win + Shift + S"]),
 ["Print Screen (PrtSc) key not working on Windows 11 or Windows 10? Take screenshots again with these 5 fixes.", "",
  "1️⃣ Press Win + Shift + S to open the Snipping Tool and take a screenshot",
  "2️⃣ Settings → Accessibility → Keyboard → \"Use the Print screen key to open screen capture\" — turn it on (or off, to copy the full screen instead)",
  "3️⃣ On many laptops press Fn + PrtSc (or turn off Fn Lock)",
  "4️⃣ OneDrive, Dropbox or another screenshot app can take over the key — check their screenshot settings",
  "5️⃣ Microsoft Store → Library → Get updates (updates the Snipping Tool)",
  "",
  "Full-screen screenshot saved straight to Pictures → Screenshots: Win + PrtSc."],
 "#shorts #printscreen #screenshot #windows11 #pcfix #techtips #excelnova",
 ["print screen not working", "prtsc not working windows 11", "screenshot not working", "win shift s", "snipping tool", "pc fix", "excelnova"],
 [120, 120, 255], "kokoro")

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
