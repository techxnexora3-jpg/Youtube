# ExcelNova daily batch 2026-12-27 (SUNDAY, rule 33) — the long video takes one slot, so 5 Shorts:
# viral plan Computer Tips & Tricks 4 → 3, PowerPoint 1, rotating 1 (Word: next after Excel). No backlog.
# Voice A/B test (rule 34, odd date → owner voice on upload positions 2,4,6). Upload order: 1 = long video (Kokoro),
# then the Shorts in the order of V below (positions 2–6) → owner voice on Shorts 1,3,5 of V.
# Music: lo-fi bed (rule 35). Thumbnails: safe area (rule 36). Video frames: safe area (rule 37).
# usage: python3 batch_howto_2026-12-26.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; DATE = "2026-12-27"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); WRD = ("Microsoft Word tutorials", "PLR8wZHwACII4"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
V = []

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, voice, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags, voice=voice))


# Short 1 (upload position 2) owner voice
fix("fix-desktop-icons-missing", "Desktop Icons Missing on Windows? Try These 5 Fixes 🖥️ #shorts",
 ["DESKTOP ICONS", "MISSING?", "5 fixes"],
 [["View", "Show Desktop Icons", "Right-click desktop → View"], ["Themes", "Desktop Icon Settings", "Tick This PC, Recycle Bin"],
  ["Task Manager", "Restart Explorer", "Windows Explorer → Restart"], ["OneDrive", "Check OneDrive Desktop", "Files may be in OneDrive"],
  ["sfc /scannow", "Repair System Files", "Terminal (Admin)"]],
 ["Desktop icons missing on Windows? Try these five fixes!",
  "One. Right click the desktop, view, show desktop icons.",
  "Two. In desktop icon settings, tick the icons you want.",
  "Three. In Task Manager, restart Windows Explorer.",
  "Four. Check the desktop folder inside OneDrive.",
  "Five. Run S F C scan now as admin.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="DESKTOP ICONS", line2="MISSING?", badge="5 FIXES", v_keys=["Show Desktop Icons"]),
 ["Desktop icons missing or disappeared on Windows 11 or Windows 10? Get them back with these 5 quick fixes.", "",
  "1️⃣ Right-click the desktop → View → tick \"Show desktop icons\"",
  "2️⃣ Settings → Personalization → Themes → Desktop icon settings → tick This PC (Computer), Recycle Bin and the others → OK",
  "3️⃣ Ctrl + Shift + Esc → Task Manager → right-click Windows Explorer → Restart",
  "4️⃣ Files gone? Open File Explorer → OneDrive → Desktop (OneDrive backup can move your desktop files there)",
  "5️⃣ Right-click Start → Terminal (Admin) → sfc /scannow → restart"],
 "#shorts #desktopicons #windows11 #pcfix #windowstips #techtips #excelnova",
 ["desktop icons missing windows 11", "desktop icons disappeared", "show desktop icons", "desktop icon settings", "restart windows explorer", "pc fix", "excelnova"],
 [0, 200, 255], "owner")

# Short 2 (position 3) kokoro
fix("fix-blue-screen-error", "Blue Screen Error on Windows? Try These 5 Fixes 💙 #shorts",
 ["BLUE SCREEN", "ERROR?", "5 fixes"],
 [["Stop code", "Note the Stop Code", "Search it later"], ["USB", "Unplug New Devices", "Undo recent hardware"],
  ["Update", "Install Windows Updates", "Settings → Windows Update"], ["Driver", "Update or Roll Back Drivers", "Device Manager"],
  ["mdsched", "Test Your Memory (RAM)", "Windows Memory Diagnostic"]],
 ["Blue screen error on Windows? Try these five fixes!",
  "One. Write down the stop code on the blue screen.",
  "Two. Unplug any new USB devices and hardware.",
  "Three. Install the latest Windows updates.",
  "Four. Update, or roll back, a recent driver.",
  "Five. Run Windows memory diagnostic to test your RAM.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="BLUE SCREEN", line2="ERROR?", badge="5 FIXES", v_keys=["Note the Stop Code"]),
 ["Blue screen error (BSOD) on Windows 11 or Windows 10? Try these 5 fixes.", "",
  "1️⃣ Write down the stop code on the blue screen (for example CRITICAL_PROCESS_DIED) and search it later",
  "2️⃣ Unplug new USB devices and undo any hardware you added recently, then restart",
  "3️⃣ Settings → Windows Update → Check for updates → install and restart",
  "4️⃣ Win + X → Device Manager → right-click the device → Update driver (or Properties → Driver → Roll Back Driver after a bad update)",
  "5️⃣ Win + R → mdsched → Restart now and check for problems (Windows Memory Diagnostic tests your RAM)",
  "",
  "PC keeps crashing before Windows loads? Start it in Safe Mode and try the same fixes."],
 "#shorts #bluescreen #bsod #windows11 #pcfix #techtips #excelnova",
 ["blue screen error windows 11", "bsod fix", "blue screen of death", "stop code windows", "windows memory diagnostic", "pc fix", "excelnova"],
 [60, 130, 255], "kokoro")

# Short 3 (position 4) owner voice
fix("fix-slow-startup-windows", "PC Slow to Start? Try These 5 Fixes to Boot Faster 🚀 #shorts",
 ["SLOW", "STARTUP?", "5 fixes"],
 [["Startup apps", "Disable Startup Apps", "Task Manager → Startup apps"], ["Fast startup", "Turn On Fast Startup", "Power Options"],
  ["Update", "Install Windows Updates", "Settings → Windows Update"], ["Storage", "Free Up Disk Space", "Settings → System → Storage"],
  ["Virus scan", "Run a Quick Scan", "Windows Security"]],
 ["PC slow to start? Try these five fixes!",
  "One. In Task Manager, disable startup apps you don't need.",
  "Two. Turn on fast startup in power options.",
  "Three. Install the latest Windows updates.",
  "Four. Free up space on your C drive.",
  "Five. Run a quick virus scan in Windows Security.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="SLOW", line2="STARTUP?", badge="5 FIXES", v_keys=["Disable Startup Apps"]),
 ["Windows 11 or Windows 10 PC slow to start or boot? Make it start faster with these 5 fixes.", "",
  "1️⃣ Ctrl + Shift + Esc → Task Manager → Startup apps → right-click apps you don't need → Disable",
  "2️⃣ Control Panel → Power Options → Choose what the power buttons do → Change settings that are currently unavailable → tick \"Turn on fast startup\" → Save changes",
  "3️⃣ Settings → Windows Update → Check for updates → install and restart",
  "4️⃣ Settings → System → Storage → Cleanup recommendations (or turn on Storage Sense) to free up the C drive",
  "5️⃣ Windows Security → Virus & threat protection → Quick scan",
  "",
  "Still slow? Moving Windows from a hard disk (HDD) to an SSD makes the biggest difference."],
 "#shorts #slowstartup #windows11 #pcfix #fastboot #techtips #excelnova",
 ["pc slow to start", "slow startup windows 11", "boot faster windows", "disable startup apps", "fast startup windows", "pc fix", "excelnova"],
 [255, 160, 0], "owner")

# Short 4 (position 5) kokoro — PowerPoint
V.append(dict(kind="list", slug="powerpoint-save-as-pdf", pl=PPT,
 title="Save PowerPoint as PDF 📄 Easy Way in 5 Steps #shorts",
 accent=[255, 110, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["SAVE", "AS PDF", "in PowerPoint"],
 tips=[["File", "File → Export", "Top left corner"], ["PDF/XPS", "Create PDF/XPS Document", "Then Create PDF/XPS"],
       ["Folder", "Pick a Folder & Name", "Where to save it"], ["Options", "Choose Slides (Optional)", "All slides or a range"],
       ["Publish", "Click Publish", "Your PDF is ready"]],
 lines=["Save your PowerPoint as a PDF, the easy way!",
        "One. Click file, then export.",
        "Two. Choose create PDF, X P S document.",
        "Three. Pick a folder and a file name.",
        "Four. Use options to choose which slides.",
        "Five. Click publish. Your PDF is ready!",
        "Try it with your next presentation, and subscribe to Excel Nova!"],
 outro=["Try it with", "your next slides!"],
 thumb=dict(line1="SAVE", line2="AS PDF", badge="POWERPOINT", v_keys=["Create PDF/XPS Document"]),
 desc=["Save a PowerPoint presentation as a PDF in 5 easy steps — perfect for sharing, printing or sending by email.", "",
       "1️⃣ File → Export",
       "2️⃣ Create PDF/XPS Document → Create PDF/XPS",
       "3️⃣ Pick a folder and type a file name (Save as type: PDF)",
       "4️⃣ Optional: Options → choose all slides or a range, or handouts",
       "5️⃣ Click Publish — your PDF is ready",
       "",
       "Shortcut: File → Save As → Save as type: PDF (*.pdf) works too. Works in PowerPoint 2016, 2019, 2021 and Microsoft 365."],
 hashtags="#shorts #powerpoint #powerpointtips #pdf #presentation #officetips #excelnova",
 tags=["save powerpoint as pdf", "convert powerpoint to pdf", "ppt to pdf", "export powerpoint pdf", "microsoft powerpoint tutorial", "excelnova"],
 voice="kokoro"))

# Short 5 (position 6) owner voice — Word (rotating slot)
V.append(dict(kind="list", slug="word-remove-red-underlines", pl=WRD,
 title="Remove Red Underlines in Word ✍️ Turn Off Spell Check in 5 Steps #shorts",
 accent=[40, 120, 255], accent2=[255, 80, 80], thumb_first=True,
 intro=["REMOVE", "RED LINES", "in Word"],
 tips=[["Ignore All", "Right-click → Ignore All", "Or Add to Dictionary"], ["Language", "Do Not Check Spelling", "Review → Language"],
       ["Proofing", "Turn Off Spell Check", "File → Options → Proofing"], ["Grammar", "Turn Off Blue Lines", "Mark grammar errors"],
       ["This file", "Hide in This Document", "Hide spelling errors"]],
 lines=["Remove the red underlines in Word!",
        "One. Right click the word, and choose ignore all.",
        "Two. In review, language, tick do not check spelling.",
        "Three. In file, options, proofing, turn off check spelling as you type.",
        "Four. Turn off mark grammar errors too.",
        "Five. Or hide spelling errors in this document only.",
        "Try it in your next document, and subscribe to Excel Nova!"],
 outro=["Try it in", "your next document!"],
 thumb=dict(line1="REMOVE", line2="RED LINES", badge="WORD", v_keys=["Turn Off Spell Check"]),
 desc=["Remove the red (and blue) underlines in Microsoft Word — turn off spell check for one word, one part, or the whole document.", "",
       "1️⃣ Right-click the underlined word → Ignore All (or Add to Dictionary)",
       "2️⃣ Select text → Review → Language → Set Proofing Language → tick \"Do not check spelling or grammar\" → OK",
       "3️⃣ File → Options → Proofing → untick \"Check spelling as you type\"",
       "4️⃣ Same place → untick \"Mark grammar errors as you type\" (removes the blue lines)",
       "5️⃣ Same place → tick \"Hide spelling errors in this document only\" and \"Hide grammar errors in this document only\"",
       "",
       "Works in Word 2016, 2019, 2021 and Microsoft 365."],
 hashtags="#shorts #word #wordtips #msword #spellcheck #officetips #excelnova",
 tags=["remove red lines in word", "turn off spell check word", "remove red underline word", "word proofing options", "microsoft word tutorial", "excelnova"],
 voice="owner"))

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
