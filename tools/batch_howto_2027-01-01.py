# ExcelNova daily batch 2027-01-01 — one fixed run at 16:20 Riyadh (owner 2026-12-31). Real capacity ≈ 5 uploads/day (Zapier 5/24 h, Buffer refuses).
# Backlog fix-mouse-cursor-disappeared already uploaded first (Zapier). 4 new: 2 PC fixes, 1 Excel (rotating: Office → Excel; find missing names = data tools + IF), 1 PowerPoint. All Kokoro.
# Music: lo-fi bed (rule 35). Thumbnails: safe area (rule 36). Video frames: safe area (rule 37).
# usage: python3 batch_howto_2026-12-26.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; DATE = "2027-01-01"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); WRD = ("Microsoft Word tutorials", "PLR8wZHwACII4"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE"); OFF = ("Microsoft Office tutorials", "PLcC74oyr1w_I")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
V = []

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, voice, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags, voice=voice))


# 1)
fix("fix-screen-keeps-turning-off", "Screen Keeps Turning Off? Try These 5 Fixes 🖥️ #shorts",
 ["SCREEN KEEPS", "TURNING OFF?", "5 fixes"],
 [["Power", "Change Screen Timeout", "Power → Screen and sleep"], ["Screen saver", "Turn Off the Screen Saver", "Lock screen → Screen saver"],
  ["Presence", "Turn Off Presence Sensing", "Privacy & security"], ["Driver", "Update the Display Driver", "Device Manager"],
  ["powercfg", "Reset the Power Plan", "powercfg -restoredefaultschemes"]],
 ["Screen keeps turning off? Try these five fixes!",
  "One. Set a longer screen timeout in power settings.",
  "Two. Turn off the screen saver.",
  "Three. Turn off presence sensing.",
  "Four. Update the display driver.",
  "Five. Reset the power plan in Terminal.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="SCREEN KEEPS", line2="TURNING OFF?", badge="5 FIXES", v_keys=["Change Screen Timeout"]),
 ["PC or laptop screen keeps turning off or going black after a few minutes on Windows 11 or Windows 10? Try these 5 fixes.", "",
  "1️⃣ Settings → System → Power & battery → Screen and sleep → set \"Turn off my screen after\" to a longer time (or Never)",
  "2️⃣ Settings → Personalization → Lock screen → Screen saver → None → OK",
  "3️⃣ Laptops with a presence sensor: Settings → Privacy & security → Presence sensing → turn off \"Turn off my screen when I leave\"",
  "4️⃣ Win + X → Device Manager → Display adapters → right-click → Update driver",
  "5️⃣ Right-click Start → Terminal (Admin) → powercfg -restoredefaultschemes → Enter (resets power plans to default)",
  "",
  "Screen goes black but the PC still runs? Check the monitor cable and the monitor's own power-saving setting."],
 "#shorts #screen #windows11 #pcfix #windowstips #techtips #excelnova",
 ["screen keeps turning off windows 11", "monitor turns off by itself", "screen timeout settings", "laptop screen goes black", "pc fix", "excelnova"],
 [0, 200, 255], "kokoro")

# 2) Excel (rotating) — find missing names between two lists
names = ["Ali", "Sara", "Usman", "Hina", "Bilal", "Zara"]
paid = ["Sara", "Ali", "Zara", "Hina", "", ""]
F1 = '=IF(COUNTIF(C:C,A2)=0,"Missing","Found")'
V.append(dict(kind="howto", slug="excel-find-missing-names-countif", pl=EXL,
 title="Find Missing Names in Excel 🔍 Compare Two Lists with COUNTIF #shorts",
 accent=[0, 200, 120], accent2=[255, 90, 90],
 sheet=dict(cols=[dict(h="All Names", w=250), dict(h="Status", w=250), dict(h="Paid List", w=250)],
            rows=[[n, "", p] for n, p in zip(names, paid)], result_col=1, cell="B2", formula=F1,
            results=["Found" if n in paid else "Missing" for n in names]),
 steps=[dict(cap="The Problem", sub="Who is missing from the Paid list?"),
        dict(cap="Click B2 & Type", formula=F1, type=True, sel=0, sub="Count A2 in column C"),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub="Ali is in the list → Found"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="Every name checked at once"),
        dict(cap="Missing Found!", formula=F1, filled="all", sub="Usman & Bilal haven't paid")],
 lines=["How to find missing names in Excel!",
        "Who is not on the paid list? Let's check.",
        "In B2 type: IF, COUNTIF C colon C, comma A2, equals zero, then Missing, else Found.",
        "Press Enter. Ali is found!",
        "Drag it down for every name.",
        "Done! Usman and Bilal are missing.", END],
 thumb=dict(line1="FIND MISSING", line2="NAMES", badge="EXCEL TRICK"),
 desc=["Compare two lists in Excel and find the missing names with one easy formula — COUNTIF looks for each name in the other list, IF labels it Missing or Found.", "",
       "1️⃣ All names in A2:A7, the second list (Paid List) in column C",
       "2️⃣ In B2 type: =IF(COUNTIF(C:C,A2)=0,\"Missing\",\"Found\")",
       "3️⃣ Press Enter (Ali is in the Paid List → Found)",
       "4️⃣ Drag the fill handle down to B7",
       "5️⃣ Done: Usman and Bilal are Missing — they are not in the Paid List",
       "",
       "Works for fees, attendance, stock codes or any two lists. Also works in Google Sheets."],
 hashtags="#shorts #excel #exceltips #countif #comparelists #excelformula #excelnova",
 tags=["find missing names in excel", "compare two lists in excel", "countif two lists", "excel missing values", "if countif excel", "microsoft excel", "excelnova"],
 voice="kokoro"))

# 3) PowerPoint
V.append(dict(kind="list", slug="powerpoint-compress-pictures", pl=PPT,
 title="Make PowerPoint File Smaller 📉 Compress Pictures in 5 Steps #shorts",
 accent=[255, 110, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["SMALLER", "PPT FILE", "in 5 steps"],
 tips=[["Click", "Click Any Picture", "On any slide"], ["Picture Format", "Open Picture Format", "Top ribbon"],
       ["Compress", "Click Compress Pictures", "Adjust group"], ["All pictures", "Untick \"Only This Picture\"", "Pick Web (150 ppi) → OK"],
       ["Ctrl+S", "Save the File", "Much smaller size"]],
 lines=["Make your PowerPoint file much smaller!",
        "One. Click any picture.",
        "Two. Open the picture format tab.",
        "Three. Click compress pictures.",
        "Four. Untick apply only to this picture. Pick web, then OK.",
        "Five. Save the file. It's much smaller!",
        "Try it today, and subscribe to Excel Nova!"],
 outro=["Try it", "today!"],
 thumb=dict(line1="SMALLER", line2="PPT FILE", badge="POWERPOINT", v_keys=["Click Compress Pictures"]),
 desc=["PowerPoint file too big to email or upload? Compress all the pictures at once and make the file much smaller.", "",
       "1️⃣ Click any picture in your presentation",
       "2️⃣ Open the Picture Format tab",
       "3️⃣ Click Compress Pictures (in the Adjust group)",
       "4️⃣ Untick \"Apply only to this picture\", tick \"Delete cropped areas of pictures\", choose Web (150 ppi) or E-mail (96 ppi) → OK",
       "5️⃣ Press Ctrl + S to save — the file size drops a lot",
       "",
       "Works in PowerPoint 2016, 2019, 2021 and Microsoft 365. Keep a copy first if you need full-quality pictures later."],
 hashtags="#shorts #powerpoint #powerpointtips #compresspictures #presentation #officetips #excelnova",
 tags=["reduce powerpoint file size", "compress pictures powerpoint", "make ppt file smaller", "powerpoint file too large", "microsoft powerpoint tutorial", "excelnova"],
 voice="kokoro"))

# 4)
fix("fix-usb-write-protected", "USB Write Protected? Try These 5 Fixes 🔒 #shorts",
 ["USB WRITE", "PROTECTED?", "5 fixes"],
 [["Lock switch", "Check the Lock Switch", "On the USB or SD card"], ["diskpart", "Clear Read-Only in Diskpart", "attributes disk clear readonly"],
  ["chkdsk", "Fix Errors with CHKDSK", "chkdsk E: /f"], ["Properties", "Check the Drive Permissions", "Properties → Security"],
  ["Format", "Format the Drive", "Last step — erases data"]],
 ["USB says write protected? Try these five fixes!",
  "One. Check for a lock switch on the drive.",
  "Two. Clear read only with disk part.",
  "Three. Run check disk to fix errors.",
  "Four. Check the drive permissions.",
  "Five. Last step, format the drive.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="USB WRITE", line2="PROTECTED?", badge="5 FIXES", v_keys=["Clear Read-Only in Diskpart"]),
 ["\"The disk is write-protected\" on a USB flash drive or SD card in Windows 11 or Windows 10? Try these 5 fixes.", "",
  "1️⃣ Look for a small lock switch on the USB drive or SD card (adapter) and slide it to unlocked",
  "2️⃣ Right-click Start → Terminal (Admin) → type diskpart → list disk → select disk 1 (the number of YOUR USB — check the size!) → attributes disk clear readonly → exit",
  "3️⃣ Terminal (Admin) → chkdsk E: /f (use your drive's letter)",
  "4️⃣ Right-click the drive → Properties → Security → Edit → give your user Full control",
  "5️⃣ Back up what you can, then right-click the drive → Format → exFAT → Start",
  "",
  "⚠️ In diskpart, choosing the wrong disk can damage your PC's drive — always match the disk size. If nothing works, the flash memory may be worn out."],
 "#shorts #usb #writeprotected #windows11 #pcfix #techtips #excelnova",
 ["usb write protected", "remove write protection usb", "disk is write protected", "diskpart clear readonly", "sd card write protected", "pc fix", "excelnova"],
 [255, 90, 90], "kokoro")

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
