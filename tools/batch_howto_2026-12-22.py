# ExcelNova daily batch 2026-12-22 — viral plan: Computer Tips & Tricks 4, PowerPoint 1, rotating 1 (Office: next after Word).
# No backlog: 6 new — 4 PC fixes, 1 PowerPoint how-to, 1 Google Sheets how-to (Office).
# Voice A/B test (rule 34, even date → owner voice on upload positions 1,3,5): upload order = order of V below; "voice" key per video.
# usage: python3 batch_howto_2026-12-22.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; DATE = "2026-12-22"
PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); OFF = ("Microsoft Office tutorials", "PLcC74oyr1w_I"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
OUTRO = ["Save this", "for later!"]
V = []

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, voice, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags, voice=voice))

# 1) owner voice
fix("fix-laptop-not-charging", "Laptop Plugged In but Not Charging? Try These 5 Fixes 🔌 #shorts",
 ["LAPTOP", "NOT CHARGING?", "5 fixes"],
 [["Cable & socket", "Check the Charger", "Both ends, another wall socket"], ["Power reset", "Do a Power Reset", "Unplug, hold power 30 seconds"],
  ["80% limit", "Turn Off Charge Limit", "Battery care in the maker's app"], ["Batteries", "Reinstall Battery Driver", "Device Manager → Batteries"],
  ["BIOS", "Update BIOS & Chipset", "From your laptop maker's site"]],
 ["Laptop plugged in but not charging? Try these five fixes!",
  "One. Check the charger cable and try another wall socket.",
  "Two. Shut down, unplug, and hold the power button for thirty seconds.",
  "Three. Stuck at eighty percent? Turn off the charge limit in your laptop's app.",
  "Four. In Device Manager, reinstall the battery driver.",
  "Five. Update the BIOS from your laptop maker's website.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="LAPTOP", line2="NOT CHARGING?", badge="5 FIXES", v_keys=["Power Reset"]),
 ["Laptop plugged in but not charging on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Check both ends of the charger cable and try another wall socket",
  "2️⃣ Power reset: shut down, unplug the charger, hold the power button for 30 seconds, then plug in again",
  "3️⃣ Stuck at 80%? Turn off the battery care / charge limit in your laptop maker's app (Lenovo Vantage, MyASUS, Dell Power Manager…)",
  "4️⃣ Device Manager → Batteries → Microsoft ACPI-Compliant Control Method Battery → Uninstall device → restart",
  "5️⃣ Update the BIOS and chipset drivers from your laptop maker's website"],
 "#shorts #laptop #notcharging #windows11 #pcfix #techtips #excelnova",
 ["laptop not charging", "plugged in not charging", "laptop battery not charging", "laptop stuck at 80 percent", "laptop charger fix", "pc fix", "excelnova"],
 [0, 200, 120], "owner")

# 2) kokoro
fix("fix-second-monitor-not-detected", "Second Monitor Not Detected? Try These 5 Fixes 🖥️ #shorts",
 ["MONITOR", "NOT DETECTED?", "5 fixes"],
 [["HDMI", "Check the Cable", "Both ends, try another port"], ["Win + P", "Choose Extend", "Or Duplicate"],
  ["Detect", "Click Detect", "Display → Multiple displays"], ["Win + Ctrl + Shift + B", "Restart Graphics Driver", "The screen blinks once"],
  ["Update driver", "Update the Driver", "Device Manager → Display adapters"]],
 ["Second monitor not detected? Try these five fixes!",
  "One. Check the cable at both ends, and try another port.",
  "Two. Press Windows P and choose extend.",
  "Three. In display settings, open multiple displays and click detect.",
  "Four. Press Windows, control, shift, B to restart the graphics driver.",
  "Five. Update the display driver in Device Manager.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="MONITOR", line2="NOT DETECTED?", badge="5 FIXES", v_keys=["Win + P"]),
 ["Second monitor not detected on Windows 11 or Windows 10? Try these 5 quick fixes for HDMI and DisplayPort screens.", "",
  "1️⃣ Check the cable at both ends, turn the monitor on and pick the right input; try another port or cable",
  "2️⃣ Press Win + P → Extend (or Duplicate)",
  "3️⃣ Settings → System → Display → Multiple displays → Detect",
  "4️⃣ Press Win + Ctrl + Shift + B to restart the graphics driver (the screen blinks once)",
  "5️⃣ Device Manager → Display adapters → right-click → Update driver"],
 "#shorts #dualmonitor #windows11 #pcfix #windowstips #techtips #excelnova",
 ["second monitor not detected", "dual monitor setup", "hdmi monitor not detected", "extend display windows 11", "monitor not working", "pc fix", "excelnova"],
 [0, 170, 255], "kokoro")

# 3) owner voice — PowerPoint
V.append(dict(kind="list", slug="powerpoint-add-slide-numbers", pl=PPT,
 title="Add Slide Numbers in PowerPoint 🔢 Easy in 5 Steps #shorts",
 accent=[255, 110, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["SLIDE", "NUMBERS", "in PowerPoint"],
 tips=[["Insert", "Open the Insert Tab", "On the top ribbon"], ["Header & Footer", "Click Header & Footer", "In the Text group"],
       ["Slide number", "Tick Slide Number", "On the Slide tab"], ["Title slide", "Hide on Title Slide", "Tick Don't show on title slide"],
       ["Apply to All", "Click Apply to All", "Every slide gets a number"]],
 lines=["Add slide numbers in PowerPoint!",
        "One. Open the insert tab.",
        "Two. Click header and footer.",
        "Three. Tick slide number.",
        "Four. Tick don't show on title slide, if you want.",
        "Five. Click apply to all. Every slide is numbered!",
        "Try it in your next presentation, and subscribe to Excel Nova!"],
 outro=["Try it in", "your next slides!"],
 thumb=dict(line1="SLIDE", line2="NUMBERS", badge="POWERPOINT", v_keys=["Header & Footer"]),
 desc=["Add slide numbers to every slide in PowerPoint in 5 easy steps (PowerPoint 2016, 2019, 2021 and Microsoft 365).", "",
       "1️⃣ Open the Insert tab",
       "2️⃣ Click Header & Footer (Text group)",
       "3️⃣ On the Slide tab, tick Slide number",
       "4️⃣ Optional: tick Don't show on title slide",
       "5️⃣ Click Apply to All — every slide gets its number, and it updates when you move slides"],
 hashtags="#shorts #powerpoint #slidenumbers #powerpointtips #presentation #officetips #excelnova",
 tags=["slide numbers powerpoint", "add page numbers powerpoint", "powerpoint header and footer", "powerpoint tips", "microsoft powerpoint tutorial", "excelnova"],
 voice="owner"))

# 4) kokoro — Office: checkbox in Google Sheets (data tools cluster)
V.append(dict(kind="list", slug="google-sheets-checkbox", pl=OFF,
 title="Checkbox in Google Sheets ☑️ To-Do List & Count Ticks #shorts",
 accent=[30, 180, 90], accent2=[255, 200, 0], thumb_first=True,
 intro=["CHECKBOX", "IN SHEETS", "to-do list"],
 tips=[["Select", "Select the Cells", "Where the boxes should go"], ["Insert", "Insert → Checkbox", "Boxes appear at once"],
       ["Space", "Click or Press Space", "Ticked = TRUE, empty = FALSE"], ["=COUNTIF(B2:B10,TRUE)", "Count the Ticks", "How many are done"],
       ["Format", "Strike Done Tasks", "Conditional formatting"]],
 lines=["Add checkboxes in Google Sheets!",
        "One. Select the cells for your boxes.",
        "Two. Go to Insert, then Checkbox.",
        "Three. Click a box, or press space, to tick it.",
        "Four. Count the ticks with COUNTIF, range, TRUE.",
        "Five. Use conditional formatting to strike out done tasks.",
        "Try it in your next sheet, and subscribe to Excel Nova!"],
 outro=["Try it in", "your next sheet!"],
 thumb=dict(line1="CHECKBOX", line2="IN SHEETS", badge="GOOGLE SHEETS", v_keys=["Insert → Checkbox"]),
 desc=["Add checkboxes in Google Sheets to make a to-do list, attendance or task tracker — and count how many are ticked.", "",
       "1️⃣ Select the cells where the checkboxes should go",
       "2️⃣ Insert → Checkbox",
       "3️⃣ Click a box (or select it and press Space) to tick it — ticked = TRUE, empty = FALSE",
       "4️⃣ Count ticked boxes: =COUNTIF(B2:B10,TRUE)",
       "5️⃣ Strike out done tasks: Format → Conditional formatting → Custom formula is =$B2=TRUE → Strikethrough",
       "",
       "In Excel 365: Insert → Checkbox"],
 hashtags="#shorts #googlesheets #checkbox #todolist #spreadsheet #productivity #excelnova",
 tags=["checkbox google sheets", "google sheets to do list", "insert checkbox google sheets", "count checkboxes google sheets", "google sheets tips", "excelnova"],
 voice="kokoro"))

# 5) owner voice
fix("fix-100-percent-disk-usage", "100% Disk Usage on Windows? Try These 5 Fixes 💽 #shorts",
 ["DISK", "100% USAGE?", "5 fixes"],
 [["Restart", "Restart Your PC", "Clears stuck tasks"], ["Ctrl + Shift + Esc", "Disable Startup Apps", "Task Manager → Startup apps"],
  ["SysMain", "Stop SysMain", "services.msc → SysMain → Disabled"], ["Quick scan", "Scan for Viruses", "Windows Security → Quick scan"],
  ["Check", "Check the Drive", "C: → Properties → Tools → Check"]],
 ["Disk at one hundred percent in Task Manager? Try these five fixes!",
  "One. Restart your PC.",
  "Two. In Task Manager, disable apps you don't need at startup.",
  "Three. In services, stop SysMain and set it to disabled.",
  "Four. Run a quick scan in Windows Security.",
  "Five. Check your drive for errors in its properties.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="DISK", line2="100% USAGE?", badge="5 FIXES", v_keys=["Stop SysMain"]),
 ["Disk usage stuck at 100% in Task Manager on Windows 11 or Windows 10? Try these 5 quick fixes to make your PC fast again.", "",
  "1️⃣ Restart the PC (clears stuck tasks and updates)",
  "2️⃣ Ctrl + Shift + Esc → Task Manager → Startup apps → Disable apps you don't need",
  "3️⃣ Win + R → services.msc → SysMain → Stop → Startup type: Disabled",
  "4️⃣ Windows Security → Virus & threat protection → Quick scan",
  "5️⃣ This PC → right-click C: → Properties → Tools → Check (error checking)",
  "",
  "Still at 100% on an old hard drive (HDD)? Upgrading to an SSD is the biggest speed boost."],
 "#shorts #diskusage #windows11 #pcfix #slowpc #techtips #excelnova",
 ["100 disk usage", "disk usage 100 windows 11", "task manager disk 100", "sysmain disable", "slow pc fix", "pc fix", "excelnova"],
 [255, 160, 0], "owner")

# 6) kokoro
fix("fix-windows-search-not-working", "Windows Search Not Working? Try These 5 Fixes 🔍 #shorts",
 ["SEARCH", "NOT WORKING?", "5 fixes"],
 [["Restart", "Restart Your PC", "The quickest fix"], ["Task Manager", "Restart Explorer", "Windows Explorer → Restart"],
  ["Troubleshoot", "Run the Troubleshooter", "Search and Indexing"], ["Rebuild", "Rebuild the Index", "Indexing Options → Advanced"],
  ["Update", "Install Updates", "Settings → Windows Update"]],
 ["Windows search not working? Try these five fixes!",
  "One. Restart your PC.",
  "Two. In Task Manager, right click Windows Explorer, and click restart.",
  "Three. Run the search and indexing troubleshooter.",
  "Four. In indexing options, click advanced, then rebuild.",
  "Five. Install the latest Windows updates.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="SEARCH", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Restart Explorer"]),
 ["Windows search bar not working or showing no results on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Restart the PC",
  "2️⃣ Ctrl + Shift + Esc → Task Manager → right-click Windows Explorer → Restart",
  "3️⃣ Settings → System → Troubleshoot → Other troubleshooters → Search and Indexing → Run",
  "4️⃣ Settings → Privacy & security → Searching Windows → Advanced indexing options → Advanced → Rebuild",
  "5️⃣ Settings → Windows Update → Check for updates"],
 "#shorts #windowssearch #windows11 #pcfix #windowstips #techtips #excelnova",
 ["windows search not working", "search bar not working windows 11", "start menu search not working", "rebuild search index", "windows 11 fix", "pc fix", "excelnova"],
 [170, 90, 255], "kokoro")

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
