# ExcelNova daily batch 2026-12-26 — viral plan: Computer Tips & Tricks 4, PowerPoint 1, rotating 1 (Excel: next after Office).
# No backlog: 6 new — 4 PC fixes, 1 PowerPoint how-to, 1 Excel how-to (profit % = percentage & math hot cluster).
# Voice A/B test (rule 34, even date → owner voice on upload positions 1,3,5): upload order = order of V below; "voice" key per video.
# The Excel Short goes Kokoro (12-23's Excel Short was owner voice).
# Music: lo-fi bed (rule 35). Thumbnails: safe area (rule 36). Video frames: safe area (rule 37).
# usage: python3 batch_howto_2026-12-26.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; DATE = "2026-12-26"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
V = []

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, voice, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags, voice=voice))

# 1) owner voice
fix("fix-taskbar-not-working", "Taskbar Not Working on Windows 11? Try These 5 Fixes 🧰 #shorts",
 ["TASKBAR", "NOT WORKING?", "5 fixes"],
 [["Task Manager", "Restart Explorer", "Windows Explorer → Restart"], ["Auto-hide", "Turn Off Auto-Hide", "Settings → Taskbar behaviors"],
  ["Update", "Install Windows Updates", "Settings → Windows Update"], ["sfc /scannow", "Repair System Files", "Terminal (Admin)"],
  ["DISM", "Repair the Windows Image", "DISM /RestoreHealth"]],
 ["Taskbar not working on Windows? Try these five fixes!",
  "One. In Task Manager, restart Windows Explorer.",
  "Two. Turn off automatically hide the taskbar.",
  "Three. Install the latest Windows updates.",
  "Four. Run S F C scan now as admin.",
  "Five. Run DISM restore health to repair Windows.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="TASKBAR", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Restart Explorer"]),
 ["Taskbar not working, frozen, not responding or missing on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Ctrl + Shift + Esc → Task Manager → right-click Windows Explorer → Restart",
  "2️⃣ Settings → Personalization → Taskbar → Taskbar behaviors → turn off \"Automatically hide the taskbar\"",
  "3️⃣ Settings → Windows Update → Check for updates → install and restart",
  "4️⃣ Right-click Start (or Ctrl + Shift + Esc → Run new task) → Terminal (Admin) → sfc /scannow",
  "5️⃣ Same window → DISM /Online /Cleanup-Image /RestoreHealth → restart"],
 "#shorts #taskbar #windows11 #pcfix #windowstips #techtips #excelnova",
 ["taskbar not working windows 11", "taskbar frozen", "taskbar not responding", "taskbar missing", "restart windows explorer", "pc fix", "excelnova"],
 [0, 170, 255], "owner")

# 2) kokoro — Excel: profit percentage (percentage & math hot cluster)
items = [("Shoes", 400, 500), ("Bag", 250, 300), ("Watch", 600, 690), ("Phone", 1000, 1300), ("Cap", 80, 100)]
F1 = "=(C2-B2)/B2"
V.append(dict(kind="howto", slug="excel-profit-percentage", pl=EXL,
 title="Calculate Profit Percentage in Excel 📈 Easy Profit % Formula #shorts",
 accent=[0, 200, 120], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Product", w=210), dict(h="Cost", w=200), dict(h="Price", w=200), dict(h="Profit %", w=230)],
            rows=[[n, f"{c:,}", f"{p:,}", ""] for n, c, p in items], result_col=3, cell="D2", formula=F1,
            results=[f"{(p - c) / c:.0%}" for _, c, p in items]),
 steps=[dict(cap="The Problem", sub="How much profit % on each item?"),
        dict(cap="Click D2 & Type", formula=F1, type=True, sel=0, sub="(Price − Cost) ÷ Cost"),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub="(500 − 400) ÷ 400 = 25%"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="Every product at once"),
        dict(cap="Format as %", formula=F1, filled="all", sub="Ctrl + Shift + %")],
 lines=["How to calculate profit percentage in Excel!",
        "Profit percent is price minus cost, divided by cost.",
        "In D2 type: equals, bracket C2 minus B2, divided by B2.",
        "Press Enter. Shoes make twenty five percent!",
        "Drag it down for every product.",
        "Press control shift percent to show percent.", END],
 thumb=dict(line1="PROFIT %", line2="IN EXCEL", badge="EXCEL TRICK"),
 desc=["Calculate profit percentage in Excel with one easy formula — (selling price − cost price) ÷ cost price, for shops, sales sheets and business accounts.", "",
       "1️⃣ Cost price in B2:B6, selling price in C2:C6",
       "2️⃣ In D2 type: =(C2-B2)/B2",
       "3️⃣ Press Enter ((500 − 400) ÷ 400 = 0.25)",
       "4️⃣ Drag the fill handle down to D6",
       "5️⃣ Format as percentage: Ctrl + Shift + % (25%, 20%, 15%, 30%, 25%)",
       "",
       "Profit margin instead (profit as % of the selling price)? Use =(C2-B2)/C2"],
 hashtags="#shorts #excel #exceltips #profit #percentage #excelformula #excelnova",
 tags=["profit percentage excel", "excel profit formula", "calculate profit in excel", "excel percentage formula", "profit margin excel", "microsoft excel", "excelnova"],
 voice="kokoro"))

# 3) owner voice
fix("fix-external-hard-drive-not-showing", "External Hard Drive Not Showing? Try These 5 Fixes 💽 #shorts",
 ["HARD DRIVE", "NOT SHOWING?", "5 fixes"],
 [["USB", "Try Another Port & Cable", "Plug straight into the PC"], ["Win + X", "Open Disk Management", "Is the drive listed?"],
  ["Drive letter", "Add a Drive Letter", "Change Drive Letter and Paths"], ["Device Manager", "Reinstall the Drive", "Disk drives → Uninstall → replug"],
  ["Power Options", "Disable USB Suspend", "USB selective suspend → Disabled"]],
 ["External hard drive not showing? Try these five fixes!",
  "One. Try another USB port and cable.",
  "Two. Open Disk Management, and look for the drive.",
  "Three. If it has no letter, add a drive letter.",
  "Four. In Device Manager, uninstall the drive, and plug it back in.",
  "Five. Turn off USB selective suspend in power options.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="HARD DRIVE", line2="NOT SHOWING?", badge="5 FIXES", v_keys=["Add a Drive Letter"]),
 ["External hard drive or USB drive not showing up in File Explorer on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Try another USB port and another cable — plug it straight into the PC, not a hub",
  "2️⃣ Press Win + X → Disk Management → check if the drive is listed",
  "3️⃣ No letter? Right-click its partition → Change Drive Letter and Paths → Add → pick a letter → OK",
  "4️⃣ Win + X → Device Manager → Disk drives → right-click the drive → Uninstall device → unplug and plug it back in",
  "5️⃣ Control Panel → Power Options → Change plan settings → Change advanced power settings → USB settings → USB selective suspend → Disabled",
  "",
  "⚠️ Don't format or initialize a drive that has your files on it — that erases the data."],
 "#shorts #harddrive #externalharddrive #windows11 #pcfix #techtips #excelnova",
 ["external hard drive not showing", "hard drive not detected windows 11", "usb drive not showing", "disk management drive letter", "pc fix", "excelnova"],
 [255, 200, 0], "owner")

# 4) kokoro
fix("fix-screen-rotated-sideways", "Screen Sideways or Upside Down? Try These 5 Fixes 🔄 #shorts",
 ["SCREEN", "SIDEWAYS?", "5 fixes"],
 [["Landscape", "Set Display Orientation", "Settings → System → Display"], ["Ctrl + Alt + Up", "Rotation Shortcut", "Works on some PCs"],
  ["Win + A", "Turn On Rotation Lock", "On tablets & 2-in-1s"], ["Graphics", "Graphics Control Panel", "Rotate display"],
  ["Driver", "Update the Display Driver", "Device Manager → Display adapters"]],
 ["Screen sideways or upside down? Try these five fixes!",
  "One. In display settings, set orientation to landscape.",
  "Two. Press control, alt, up arrow. It works on some PCs.",
  "Three. On tablets, turn on rotation lock.",
  "Four. Use your graphics control panel to rotate.",
  "Five. Update your display driver.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="SCREEN", line2="SIDEWAYS?", badge="5 FIXES", v_keys=["Set Display Orientation"]),
 ["Screen rotated sideways or upside down on Windows 11 or Windows 10? Fix it in seconds with these 5 tips.", "",
  "1️⃣ Right-click the desktop → Display settings → Display orientation → Landscape → Keep changes",
  "2️⃣ Press Ctrl + Alt + Up Arrow (works on some PCs with Intel graphics)",
  "3️⃣ Tablet or 2-in-1? Press Win + A → turn on Rotation lock (or Settings → System → Display → Rotation lock)",
  "4️⃣ Open your graphics control panel (Intel Graphics Command Center, NVIDIA Control Panel or AMD Software) → rotation → 0° / Landscape",
  "5️⃣ Win + X → Device Manager → Display adapters → right-click → Update driver → restart"],
 "#shorts #screenrotation #windows11 #pcfix #windowstips #techtips #excelnova",
 ["screen sideways windows 11", "screen upside down fix", "rotate screen windows", "display orientation", "ctrl alt arrow", "pc fix", "excelnova"],
 [120, 120, 255], "kokoro")

# 5) owner voice — PowerPoint
V.append(dict(kind="list", slug="powerpoint-add-video-autoplay", pl=PPT,
 title="Add a Video to PowerPoint 🎬 Play Automatically in 5 Steps #shorts",
 accent=[255, 110, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["ADD", "VIDEO", "in PowerPoint"],
 tips=[["Insert", "Insert → Video", "This Device"], ["MP4", "Pick Your Video", "MP4 works best"],
       ["Playback", "Open the Playback Tab", "Select the video"], ["Start", "Start: Automatically", "No click needed"],
       ["F5", "Play Full Screen & Test", "Tick it, then press F5"]],
 lines=["Add a video to PowerPoint that plays by itself!",
        "One. Go to insert, video, this device.",
        "Two. Pick your video file.",
        "Three. Select the video, and open playback.",
        "Four. Set start to automatically.",
        "Five. Tick play full screen, and press F5 to test.",
        "Try it in your next presentation, and subscribe to Excel Nova!"],
 outro=["Try it in", "your next slides!"],
 thumb=dict(line1="ADD", line2="VIDEO", badge="POWERPOINT", v_keys=["Start: Automatically"]),
 desc=["Add a video to PowerPoint and make it play automatically — in 5 easy steps.", "",
       "1️⃣ Insert → Video → This Device (older versions: Video on My PC)",
       "2️⃣ Pick your video file (MP4 works best) → Insert",
       "3️⃣ Select the video → Playback tab",
       "4️⃣ Start → Automatically (plays as soon as the slide opens)",
       "5️⃣ Tick Play Full Screen if you like → press F5 to test the slideshow",
       "",
       "Works in PowerPoint 2016, 2019, 2021 and Microsoft 365."],
 hashtags="#shorts #powerpoint #powerpointtips #presentation #video #officetips #excelnova",
 tags=["add video to powerpoint", "powerpoint video autoplay", "play video automatically powerpoint", "insert video in powerpoint", "microsoft powerpoint tutorial", "excelnova"],
 voice="owner"))

# 6) kokoro
fix("fix-low-volume-windows", "Volume Too Low on Windows? Try These 5 Fixes 🔉 #shorts",
 ["VOLUME", "TOO LOW?", "5 fixes"],
 [["Volume mixer", "Check the Volume Mixer", "Settings → System → Sound"], ["Loudness", "Turn On Loudness Equalization", "Speakers → Properties → Enhancements"],
  ["Do nothing", "Stop Auto Volume Drops", "Sound → Communications tab"], ["Driver", "Update the Audio Driver", "Device Manager → Sound"],
  ["Troubleshoot", "Run the Audio Troubleshooter", "Settings → Troubleshoot"]],
 ["Volume too low on Windows? Try these five fixes!",
  "One. Check each app in the volume mixer.",
  "Two. Turn on loudness equalization.",
  "Three. In the communications tab, choose do nothing.",
  "Four. Update your audio driver.",
  "Five. Run the audio troubleshooter.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="VOLUME", line2="TOO LOW?", badge="5 FIXES", v_keys=["Check the Volume Mixer"]),
 ["Laptop or PC volume too low, even at 100%, on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Settings → System → Sound → Volume mixer → turn up the app that is quiet",
  "2️⃣ Win + R → mmsys.cpl → Speakers → Properties → Enhancements → tick Loudness Equalization → OK (if your driver has it)",
  "3️⃣ Same window → Communications tab → \"Do nothing\" (stops Windows lowering the volume during calls)",
  "4️⃣ Win + X → Device Manager → Sound, video and game controllers → right-click your audio device → Update driver",
  "5️⃣ Settings → System → Troubleshoot → Other troubleshooters → Audio → Run"],
 "#shorts #lowvolume #windows11 #pcfix #sound #techtips #excelnova",
 ["volume too low windows 11", "laptop volume low", "loudness equalization", "increase volume windows", "sound too quiet pc", "pc fix", "excelnova"],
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
