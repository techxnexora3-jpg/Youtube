# ExcelNova daily batch 2026-12-28 — viral plan: Computer Tips & Tricks 4, PowerPoint 1, rotating 1 (Office: next after Word).
# No backlog: 6 new — 4 PC fixes, 1 PowerPoint how-to, 1 Google Sheets how-to (attendance % = salary/attendance + percentage hot clusters).
# Voice A/B test (rule 34, LAST test day, even date → owner voice on upload positions 1,3,5): upload order = order of V below.
# Music: lo-fi bed (rule 35). Thumbnails: safe area (rule 36). Video frames: safe area (rule 37).
# usage: python3 batch_howto_2026-12-26.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; DATE = "2026-12-28"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE"); OFF = ("Microsoft Office tutorials", "PLcC74oyr1w_I")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
V = []

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, voice, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags, voice=voice))


# 1) owner voice
fix("fix-pc-restarting-randomly", "PC Restarting Randomly? Try These 5 Fixes 🔁 #shorts",
 ["PC KEEPS", "RESTARTING?", "5 fixes"],
 [["sysdm.cpl", "Turn Off Auto Restart", "Startup and Recovery"], ["Event Viewer", "Find the Cause", "Windows Logs → System"],
  ["Fans", "Stop Overheating", "Clean fans & vents"], ["Update", "Update Windows & Drivers", "Settings → Windows Update"],
  ["sfc /scannow", "Repair System Files", "Terminal (Admin)"]],
 ["PC restarting randomly? Try these five fixes!",
  "One. Turn off automatic restart, so you can see the error.",
  "Two. Check Event Viewer to find the cause.",
  "Three. Clean the fans, so it doesn't overheat.",
  "Four. Update Windows and your drivers.",
  "Five. Run S F C scan now as admin.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="PC KEEPS", line2="RESTARTING?", badge="5 FIXES", v_keys=["Turn Off Auto Restart"]),
 ["Windows 11 or Windows 10 PC restarting randomly or rebooting by itself? Try these 5 fixes.", "",
  "1️⃣ Win + R → sysdm.cpl → Advanced → Startup and Recovery → Settings → untick \"Automatically restart\" (now you see the error instead)",
  "2️⃣ Win + X → Event Viewer → Windows Logs → System → look for Critical or Error events at the restart time",
  "3️⃣ Overheating? Clean the fans and vents, and keep the laptop on a hard, flat surface",
  "4️⃣ Settings → Windows Update → Check for updates (also update graphics and chipset drivers)",
  "5️⃣ Right-click Start → Terminal (Admin) → sfc /scannow → restart"],
 "#shorts #pcrestarting #windows11 #pcfix #windowstips #techtips #excelnova",
 ["pc restarting randomly", "computer restarts by itself", "windows 11 random restart", "turn off automatic restart", "pc fix", "excelnova"],
 [255, 120, 0], "owner")

# 2) kokoro
fix("fix-dns-server-not-responding", "DNS Server Not Responding? Try These 5 Fixes 🌐 #shorts",
 ["DNS SERVER", "NOT RESPONDING?", "5 fixes"],
 [["Restart", "Restart Router & PC", "Unplug for 30 seconds"], ["flushdns", "Flush the DNS Cache", "ipconfig /flushdns"],
  ["8.8.8.8", "Change Your DNS Server", "Use 8.8.8.8 or 1.1.1.1"], ["winsock", "Reset Winsock", "netsh winsock reset"],
  ["Network reset", "Reset Network Settings", "Advanced network settings"]],
 ["DNS server not responding? Try these five fixes!",
  "One. Restart your router and your PC.",
  "Two. Flush the DNS cache with I P config flush D N S.",
  "Three. Change your DNS to eight, eight, eight, eight.",
  "Four. Run net S H winsock reset, and restart.",
  "Five. Use network reset in settings.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="DNS SERVER", line2="NOT RESPONDING?", badge="5 FIXES", v_keys=["Change Your DNS Server"]),
 ["\"DNS server isn't responding\" on Windows 11 or Windows 10? Get your internet back with these 5 fixes.", "",
  "1️⃣ Turn off the router for 30 seconds, turn it back on, then restart the PC",
  "2️⃣ Right-click Start → Terminal (Admin) → ipconfig /flushdns",
  "3️⃣ Settings → Network & internet → Wi-Fi (or Ethernet) → Hardware properties → DNS server assignment → Edit → Manual → IPv4 on → 8.8.8.8 and 8.8.4.4 (or 1.1.1.1 and 1.0.0.1) → Save",
  "4️⃣ Same Terminal (Admin) → netsh winsock reset → restart",
  "5️⃣ Settings → Network & internet → Advanced network settings → Network reset → Reset now"],
 "#shorts #dns #nointernet #windows11 #pcfix #techtips #excelnova",
 ["dns server not responding", "dns server isn't responding windows 11", "flush dns", "change dns 8.8.8.8", "no internet fix", "pc fix", "excelnova"],
 [0, 190, 255], "kokoro")

# 3) owner voice
fix("fix-wrong-time-windows", "Wrong Time on Windows? Try These 5 Fixes 🕒 #shorts",
 ["WRONG", "TIME?", "5 fixes"],
 [["Auto time", "Set Time Automatically", "Settings → Time & language"], ["Time zone", "Pick the Right Time Zone", "Or set it automatically"],
  ["Sync now", "Sync the Clock", "Date & time → Sync now"], ["services.msc", "Restart Windows Time", "Startup type: Automatic"],
  ["CMOS", "Replace the CMOS Battery", "If time resets at shutdown"]],
 ["Wrong time on Windows? Try these five fixes!",
  "One. Turn on set time automatically.",
  "Two. Pick the right time zone.",
  "Three. Click sync now.",
  "Four. In services, restart Windows Time.",
  "Five. If it resets after shutdown, replace the C MOS battery.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="WRONG", line2="TIME?", badge="5 FIXES", v_keys=["Set Time Automatically"]),
 ["Clock showing the wrong time or date on Windows 11 or Windows 10? Fix it with these 5 tips.", "",
  "1️⃣ Settings → Time & language → Date & time → turn on \"Set time automatically\"",
  "2️⃣ Same page → turn on \"Set time zone automatically\", or pick your time zone from the list",
  "3️⃣ Same page → Additional settings → Sync now",
  "4️⃣ Win + R → services.msc → Windows Time → Startup type: Automatic → Start (or Restart)",
  "5️⃣ Time resets every time you shut down? The CMOS battery on the motherboard is probably dead — replace it (CR2032)"],
 "#shorts #windowstime #windows11 #pcfix #windowstips #techtips #excelnova",
 ["wrong time windows 11", "windows clock wrong", "sync time windows", "set time automatically", "cmos battery", "pc fix", "excelnova"],
 [180, 120, 255], "owner")

# 4) kokoro
fix("fix-high-cpu-usage", "High CPU Usage on Windows? Try These 5 Fixes 🔥 #shorts",
 ["HIGH CPU", "USAGE?", "5 fixes"],
 [["Task Manager", "End the Heavy App", "Sort by CPU → End task"], ["Startup apps", "Disable Startup Apps", "Task Manager → Startup apps"],
  ["Browser", "Close Extra Tabs", "And unused extensions"], ["Virus scan", "Run a Quick Scan", "Windows Security"],
  ["Update", "Update Windows & Drivers", "Settings → Windows Update"]],
 ["High CPU usage on Windows? Try these five fixes!",
  "One. In Task Manager, sort by CPU, and end the heavy app.",
  "Two. Disable startup apps you don't need.",
  "Three. Close extra browser tabs and extensions.",
  "Four. Run a quick virus scan.",
  "Five. Update Windows and your drivers.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="HIGH CPU", line2="USAGE?", badge="5 FIXES", v_keys=["End the Heavy App"]),
 ["CPU usage at 100% or very high on Windows 11 or Windows 10? Make your PC fast again with these 5 fixes.", "",
  "1️⃣ Ctrl + Shift + Esc → Task Manager → click the CPU column → right-click the top app → End task",
  "2️⃣ Task Manager → Startup apps → right-click apps you don't need → Disable",
  "3️⃣ Close extra browser tabs, and turn off extensions you don't use",
  "4️⃣ Windows Security → Virus & threat protection → Quick scan",
  "5️⃣ Settings → Windows Update → Check for updates (also update your drivers)",
  "",
  "⚠️ Don't end Windows processes you don't recognise — only apps you know."],
 "#shorts #cpu #highcpu #windows11 #pcfix #techtips #excelnova",
 ["high cpu usage windows 11", "100 cpu usage fix", "cpu usage high", "task manager end task", "speed up pc", "pc fix", "excelnova"],
 [255, 70, 70], "kokoro")

# 5) owner voice — PowerPoint
V.append(dict(kind="list", slug="powerpoint-change-slide-size", pl=PPT,
 title="Change Slide Size in PowerPoint 📐 16:9, 4:3 or A4 in 5 Steps #shorts",
 accent=[255, 110, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["CHANGE", "SLIDE SIZE", "in PowerPoint"],
 tips=[["Design", "Open the Design Tab", "Top ribbon"], ["Slide Size", "Click Slide Size", "Far right of Design"],
       ["16:9", "Widescreen or Standard", "16:9 or 4:3"], ["Custom", "Custom Slide Size", "A4, Letter, Portrait"],
       ["Ensure Fit", "Ensure Fit or Maximize", "Keep your content safe"]],
 lines=["Change the slide size in PowerPoint!",
        "One. Open the design tab.",
        "Two. Click slide size, on the far right.",
        "Three. Pick widescreen, or standard.",
        "Four. Or use custom slide size, for A4 or portrait.",
        "Five. Choose ensure fit, to keep everything on the slide.",
        "Try it in your next presentation, and subscribe to Excel Nova!"],
 outro=["Try it in", "your next slides!"],
 thumb=dict(line1="SLIDE", line2="SIZE", badge="POWERPOINT", v_keys=["Custom Slide Size"]),
 desc=["Change the slide size in PowerPoint — widescreen 16:9, standard 4:3, A4, Letter or portrait — in 5 easy steps.", "",
       "1️⃣ Open the Design tab",
       "2️⃣ Click Slide Size (far right)",
       "3️⃣ Pick Widescreen (16:9) or Standard (4:3)",
       "4️⃣ Or Custom Slide Size → choose A4 Paper, Letter, or Portrait orientation → OK",
       "5️⃣ Choose Ensure Fit (shrinks content to fit) or Maximize",
       "",
       "Works in PowerPoint 2016, 2019, 2021 and Microsoft 365."],
 hashtags="#shorts #powerpoint #powerpointtips #slidesize #presentation #officetips #excelnova",
 tags=["change slide size powerpoint", "powerpoint 16:9", "powerpoint a4 size", "powerpoint portrait slide", "microsoft powerpoint tutorial", "excelnova"],
 voice="owner"))

# 6) kokoro — Office (rotating): Google Sheets attendance percentage
rows = [["Ali", "P", "P", "A", "P", "P"], ["Sara", "P", "P", "P", "P", "P"], ["Usman", "A", "P", "A", "P", "P"], ["Hina", "P", "A", "P", "P", "A"], ["Bilal", "P", "P", "P", "A", "P"]]
F1 = '=COUNTIF(B2:F2,"P")/5'
V.append(dict(kind="howto", slug="google-sheets-attendance-percentage", pl=OFF,
 title="Attendance Percentage in Google Sheets ✅ Easy COUNTIF Formula #shorts",
 accent=[0, 170, 90], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Name", w=170), dict(h="Mon", w=105), dict(h="Tue", w=105), dict(h="Wed", w=105), dict(h="Thu", w=105), dict(h="Fri", w=105), dict(h="Att %", w=170)],
            rows=[r + [""] for r in rows], result_col=6, cell="G2", formula=F1,
            results=[f"{r[1:].count('P') / 5:.0%}" for r in rows]),
 steps=[dict(cap="The Problem", sub="What % of days was each person present?"),
        dict(cap="Click G2 & Type", formula=F1, type=True, sel=0, sub="Count the P's, divide by 5 days"),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub="4 ÷ 5 = 80%"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="Every employee at once"),
        dict(cap="Format as %", formula=F1, filled="all", sub="Click the % button in the toolbar")],
 lines=["How to find attendance percentage in Google Sheets!",
        "P means present. What percent of days was each person here?",
        "In G2 type: equals COUNTIF, B2 to F2, P in quotes, divided by 5.",
        "Press Enter. Ali was present eighty percent!",
        "Drag it down for every employee.",
        "Click the percent button to show percent.", END],
 thumb=dict(line1="ATTENDANCE %", line2="IN SHEETS", badge="GOOGLE SHEETS"),
 desc=["Find attendance percentage in Google Sheets with one easy formula — count the present days with COUNTIF, then divide by the number of days.", "Works the same way in Microsoft Excel.", "",
       "1️⃣ Mark P (present) or A (absent) for each day in B2:F2",
       "2️⃣ In G2 type: =COUNTIF(B2:F2,\"P\")/5",
       "3️⃣ Press Enter (4 present days ÷ 5 = 0.8)",
       "4️⃣ Drag the fill handle down to G6",
       "5️⃣ Click the % button in the toolbar (Format as percent): 80%, 100%, 60%, 60%, 80%",
       "",
       "Different number of days each month? Use =COUNTIF(B2:F2,\"P\")/COUNTA(B2:F2)"],
 hashtags="#shorts #googlesheets #attendance #countif #spreadsheet #officetips #excelnova",
 tags=["attendance percentage google sheets", "attendance sheet formula", "countif google sheets", "attendance percentage excel", "google sheets formula", "excelnova"],
 voice="kokoro"))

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
