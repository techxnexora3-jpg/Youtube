# ExcelNova daily batch 2026-12-25 — viral plan: Computer Tips & Tricks 4, PowerPoint 1, rotating 1 (Office: next after Word).
# No backlog: 6 new — 4 PC fixes, 1 PowerPoint how-to, 1 Google Sheets salary how-to (Office; salary sheets = hot cluster).
# Voice A/B test (rule 34, odd date → owner voice on upload positions 2,4,6): upload order = order of V below; "voice" key per video.
# The spreadsheet Short goes Kokoro (12-23's Excel Short was owner voice).
# Music: lo-fi bed (rule 35). Thumbnails: safe area (rule 36).
# usage: python3 batch_howto_2026-12-25.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; DATE = "2026-12-25"
OFF = ("Microsoft Office tutorials", "PLcC74oyr1w_I"); PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
V = []

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, voice, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags, voice=voice))

# 1) kokoro
fix("fix-c-drive-full", "C Drive Full on Windows? Try These 5 Fixes 💾 #shorts",
 ["C DRIVE", "FULL?", "5 fixes"],
 [["Storage Sense", "Turn On Storage Sense", "Settings → System → Storage"], ["Temp files", "Delete Temporary Files", "Storage → Temporary files"],
  ["Recycle Bin", "Empty the Recycle Bin", "Right-click → Empty"], ["Uninstall", "Remove Unused Apps", "Installed apps → Uninstall"],
  ["cleanmgr", "Disk Cleanup System Files", "Clean up system files"]],
 ["C drive full? Try these five fixes!",
  "One. Turn on Storage Sense in storage settings.",
  "Two. Delete your temporary files.",
  "Three. Empty the recycle bin.",
  "Four. Uninstall apps you don't use.",
  "Five. Run Disk Cleanup, and clean up system files.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="C DRIVE", line2="FULL?", badge="5 FIXES", v_keys=["Storage Sense"]),
 ["C drive full or low disk space on Windows 11 or Windows 10? Free up space with these 5 quick fixes.", "",
  "1️⃣ Settings → System → Storage → turn on Storage Sense",
  "2️⃣ Storage → Temporary files → tick the boxes → Remove files",
  "3️⃣ Right-click the Recycle Bin → Empty Recycle Bin",
  "4️⃣ Settings → Apps → Installed apps → ⋯ next to apps you don't use → Uninstall",
  "5️⃣ Win + R → cleanmgr → C: → Clean up system files → tick Windows Update Cleanup → OK"],
 "#shorts #cdrivefull #diskspace #windows11 #pcfix #techtips #excelnova",
 ["c drive full windows 11", "low disk space fix", "free up space on c drive", "disk cleanup windows 11", "storage sense", "pc fix", "excelnova"],
 [0, 170, 255], "kokoro")

# 2) owner voice
fix("fix-file-explorer-not-responding", "File Explorer Not Responding? Try These 5 Fixes 📁 #shorts",
 ["FILE EXPLORER", "NOT RESPONDING?", "5 fixes"],
 [["Task Manager", "Restart Explorer", "Windows Explorer → Restart"], ["Clear", "Clear Explorer History", "Folder Options → Clear"],
  ["This PC", "Open to This PC", "Folder Options → General"], ["Icons", "Turn Off Thumbnails", "Always show icons"],
  ["sfc /scannow", "Repair System Files", "Terminal (Admin)"]],
 ["File Explorer not responding? Try these five fixes!",
  "One. In Task Manager, restart Windows Explorer.",
  "Two. In folder options, clear File Explorer history.",
  "Three. Set File Explorer to open This PC.",
  "Four. Turn on always show icons, never thumbnails.",
  "Five. Run S F C scan now as admin.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="FILE EXPLORER", line2="NOT RESPONDING?", badge="5 FIXES", v_keys=["Restart Explorer"]),
 ["File Explorer not responding, slow or crashing on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Ctrl + Shift + Esc → Task Manager → right-click Windows Explorer → Restart",
  "2️⃣ File Explorer → ⋯ → Options → General → Privacy → Clear (File Explorer history)",
  "3️⃣ Same window → \"Open File Explorer to:\" → This PC → Apply",
  "4️⃣ Options → View → tick \"Always show icons, never thumbnails\" → Apply",
  "5️⃣ Right-click Start → Terminal (Admin) → sfc /scannow → restart"],
 "#shorts #fileexplorer #windows11 #pcfix #windowstips #techtips #excelnova",
 ["file explorer not responding", "file explorer slow windows 11", "file explorer keeps crashing", "restart windows explorer", "pc fix", "excelnova"],
 [255, 200, 0], "owner")

# 3) kokoro — Office: net salary in Google Sheets (salary sheets = hot cluster)
pay = [("Ali", 30000, 5000, 2000), ("Sara", 28000, 4000, 1500), ("Usman", 35000, 6000, 3000), ("Hina", 25000, 3000, 1000), ("Bilal", 32000, 5000, 2500)]
F1 = "=B2+C2-D2"
V.append(dict(kind="howto", slug="google-sheets-net-salary", pl=OFF,
 title="Net Salary in Google Sheets 💰 Easy Payroll Formula #shorts",
 accent=[0, 170, 90], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Name", w=150), dict(h="Basic", w=170), dict(h="Allowance", w=200), dict(h="Deduction", w=200), dict(h="Net Salary", w=200)],
            rows=[[n, f"{b:,}", f"{a:,}", f"{d:,}", ""] for n, b, a, d in pay], result_col=4, cell="E2", formula=F1,
            results=[f"{b + a - d:,}" for _, b, a, d in pay]),
 steps=[dict(cap="The Problem", sub="Net = Basic + Allowance − Deduction"),
        dict(cap="Click E2 & Type", formula=F1, type=True, sel=0, sub="Add, then subtract"),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub="30,000 + 5,000 − 2,000 = 33,000"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="Every employee at once"),
        dict(cap="Payroll Ready!", formula=F1, filled="all", sub="Works the same in Excel")],
 lines=["How to calculate net salary in Google Sheets!",
        "Net salary is basic, plus allowance, minus deduction.",
        "In E2 type: equals B2, plus C2, minus D2.",
        "Press Enter. Ali gets thirty three thousand!",
        "Drag it down for every employee.",
        "Done! Your payroll sheet is ready.", END],
 thumb=dict(line1="NET SALARY", line2="IN SHEETS", badge="GOOGLE SHEETS"),
 desc=["Calculate net salary in Google Sheets with one easy formula — basic salary plus allowance minus deduction, for a simple payroll sheet.",
       "Works the same way in Microsoft Excel.", "",
       "1️⃣ Basic in B, Allowance in C, Deduction in D",
       "2️⃣ In E2 type: =B2+C2-D2",
       "3️⃣ Press Enter (30,000 + 5,000 − 2,000 = 33,000)",
       "4️⃣ Drag the fill handle down to E6",
       "5️⃣ Net salary for every employee — your payroll sheet is ready"],
 hashtags="#shorts #googlesheets #salary #payroll #spreadsheet #officetips #excelnova",
 tags=["net salary formula", "salary sheet google sheets", "payroll google sheets", "google sheets formula", "salary calculation", "excel salary sheet", "excelnova"],
 voice="kokoro"))

# 4) owner voice
fix("fix-laptop-not-turning-on", "Laptop Not Turning On? Try These 5 Fixes 🔋 #shorts",
 ["LAPTOP", "NOT TURNING ON?", "5 fixes"],
 [["Charger", "Check the Charger", "Light on? Try another socket"], ["30 sec", "Hard Reset", "Unplug, hold power 30 seconds"],
  ["Unplug", "Remove USB Devices", "And memory cards"], ["Win + Ctrl + Shift + B", "Wake the Screen", "Maybe only the display is off"],
  ["HDMI", "Try an External Monitor", "Test the laptop screen"]],
 ["Laptop not turning on? Try these five fixes!",
  "One. Check the charger light, and try another socket.",
  "Two. Unplug it, and hold the power button for thirty seconds.",
  "Three. Remove all USB devices and memory cards.",
  "Four. Press Windows, control, shift, B to wake the screen.",
  "Five. Connect an external monitor to test the display.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="LAPTOP", line2="NOT TURNING ON?", badge="5 FIXES", v_keys=["Hard Reset"]),
 ["Laptop not turning on, or power light on but black screen? Try these 5 quick fixes before you take it to a repair shop.", "",
  "1️⃣ Check the charger light and cable, and try another wall socket",
  "2️⃣ Hard reset: unplug the charger (remove the battery if it's removable), hold the power button for 30 seconds, plug in and turn on",
  "3️⃣ Remove all USB devices, memory cards and docks, then try again",
  "4️⃣ Fans running but screen black? Press Win + Ctrl + Shift + B to restart the graphics driver",
  "5️⃣ Connect an external monitor or TV with HDMI — if it shows a picture, the laptop screen or its cable is the problem"],
 "#shorts #laptop #laptopnotturningon #pcfix #laptoprepair #techtips #excelnova",
 ["laptop not turning on", "laptop won't turn on", "laptop power light on but no display", "hard reset laptop", "pc fix", "excelnova"],
 [255, 90, 90], "owner")

# 5) kokoro — PowerPoint
V.append(dict(kind="list", slug="powerpoint-background-music", pl=PPT,
 title="Add Background Music to PowerPoint 🎵 Play Across All Slides #shorts",
 accent=[255, 110, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["ADD", "MUSIC", "in PowerPoint"],
 tips=[["Insert", "Insert → Audio", "Audio on My PC"], ["MP3", "Pick Your Music File", "MP3 works great"],
       ["Playback", "Open the Playback Tab", "Select the audio icon"], ["Background", "Play in Background", "Plays across all slides"],
       ["F5", "Press F5 to Test", "Music starts with the show"]],
 lines=["Add background music to PowerPoint!",
        "One. Go to insert, audio, audio on my PC.",
        "Two. Pick your music file.",
        "Three. Select the audio icon, and open playback.",
        "Four. Click play in background. It plays on every slide.",
        "Five. Press F5 to test your slideshow.",
        "Try it in your next presentation, and subscribe to Excel Nova!"],
 outro=["Try it in", "your next slides!"],
 thumb=dict(line1="ADD", line2="MUSIC", badge="POWERPOINT", v_keys=["Play in Background"]),
 desc=["Add background music to PowerPoint that plays across all slides — in 5 easy steps.", "",
       "1️⃣ Go to the first slide → Insert → Audio → Audio on My PC",
       "2️⃣ Pick your music file (MP3 works great) → Insert",
       "3️⃣ Select the audio icon → Playback tab",
       "4️⃣ Click Play in Background (starts automatically, plays across slides, loops, hides the icon)",
       "5️⃣ Press F5 to start the slideshow and test it",
       "",
       "Works in PowerPoint 2016, 2019, 2021 and Microsoft 365. Use music you have the rights to."],
 hashtags="#shorts #powerpoint #powerpointtips #backgroundmusic #presentation #officetips #excelnova",
 tags=["add music to powerpoint", "powerpoint background music", "play music across all slides", "play in background powerpoint", "microsoft powerpoint tutorial", "excelnova"],
 voice="kokoro"))

# 6) owner voice
fix("fix-pc-wont-sleep", "PC Won't Go to Sleep? Try These 5 Fixes 😴 #shorts",
 ["PC WON'T", "SLEEP?", "5 fixes"],
 [["powercfg /requests", "Find What Keeps It Awake", "Terminal (Admin)"], ["Mouse", "Stop the Mouse Waking It", "Device Manager → Power Management"],
  ["Wake timers", "Disable Wake Timers", "Power Options → Sleep"], ["Sleep", "Check Sleep Settings", "Settings → Power"],
  ["Update", "Update Windows & Drivers", "Windows Update"]],
 ["PC won't go to sleep? Try these five fixes!",
  "One. Run power C F G requests to see what keeps it awake.",
  "Two. Stop your mouse from waking the PC.",
  "Three. Turn off wake timers in power options.",
  "Four. Check your sleep settings.",
  "Five. Install Windows and driver updates.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="PC WON'T", line2="SLEEP?", badge="5 FIXES", v_keys=["powercfg /requests"]),
 ["PC or laptop won't go to sleep, or wakes up by itself, on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Right-click Start → Terminal (Admin) → powercfg /requests (shows which app or device keeps it awake)",
  "2️⃣ Device Manager → Mice and other pointing devices → your mouse → Properties → Power Management → untick \"Allow this device to wake the computer\"",
  "3️⃣ Control Panel → Power Options → Change plan settings → Change advanced power settings → Sleep → Allow wake timers → Disable",
  "4️⃣ Settings → System → Power & battery → Screen and sleep → set when the PC sleeps",
  "5️⃣ Settings → Windows Update → Check for updates (and Advanced options → Optional updates for drivers)"],
 "#shorts #sleepmode #windows11 #pcfix #windowstips #techtips #excelnova",
 ["pc won't sleep", "windows 11 not going to sleep", "laptop wakes up by itself", "powercfg requests", "sleep mode not working", "pc fix", "excelnova"],
 [120, 120, 255], "owner")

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
