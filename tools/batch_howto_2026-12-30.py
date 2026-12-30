# ExcelNova daily batch 2026-12-30 — viral plan: Computer Tips & Tricks 4, PowerPoint 1, rotating 1 (Word: next after Excel).
# Backlog: fix-print-screen-not-working (staged 12-29, both gateways at their daily limit) uploads FIRST and fills 1 CTT slot.
# So 5 new: 3 PC fixes (HDMI no sound = sequel of Headphones, the top 7-day video), 1 Word how-to, 1 PowerPoint how-to. All Kokoro (rule 34).
# Music: lo-fi bed (rule 35). Thumbnails: safe area (rule 36). Video frames: safe area (rule 37).
# usage: python3 batch_howto_2026-12-26.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; DATE = "2026-12-30"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); WRD = ("Microsoft Word tutorials", "PLR8wZHwACII4"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
V = []

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, voice, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags, voice=voice))


# 1)
fix("fix-hdmi-no-sound", "HDMI No Sound on Windows? Try These 5 Fixes 🔊 #shorts",
 ["HDMI", "NO SOUND?", "5 fixes"],
 [["Output", "Pick the TV as Output", "Settings → System → Sound"], ["Replug", "Replug the HDMI Cable", "With the TV turned on"],
  ["TV volume", "Check the TV Volume", "Not muted, right input"], ["Driver", "Update the Audio Driver", "Device Manager"],
  ["Troubleshoot", "Run the Sound Troubleshooter", "Settings → Sound"]],
 ["HDMI connected, but no sound? Try these five fixes!",
  "One. In sound settings, pick your TV as the output.",
  "Two. Unplug and replug the HDMI cable, with the TV on.",
  "Three. Check the TV volume is not muted.",
  "Four. Update the display audio driver.",
  "Five. Run the sound troubleshooter.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="HDMI", line2="NO SOUND?", badge="5 FIXES", v_keys=["Pick the TV as Output"]),
 ["Laptop or PC connected to a TV or monitor with HDMI, but no sound from the TV? Try these 5 fixes on Windows 11 or Windows 10.", "",
  "1️⃣ Settings → System → Sound → Output → choose your TV or monitor (or click the speaker icon on the taskbar → pick the output)",
  "2️⃣ Turn the TV on first, then unplug and replug the HDMI cable (try another HDMI port too)",
  "3️⃣ Check the TV's own volume is up, not muted, and set to the right HDMI input",
  "4️⃣ Win + X → Device Manager → Sound, video and game controllers → right-click the Intel / NVIDIA / AMD High Definition Audio → Update driver",
  "5️⃣ Settings → System → Sound → Troubleshoot common sound problems → Output devices",
  "",
  "Tip: updating the graphics driver from Intel, NVIDIA or AMD also updates the HDMI audio driver."],
 "#shorts #hdmi #nosound #windows11 #pcfix #techtips #excelnova",
 ["hdmi no sound windows 11", "hdmi no audio tv", "laptop hdmi sound not working", "hdmi audio driver", "no sound fix", "pc fix", "excelnova"],
 [0, 200, 255], "kokoro")

# 2) Word (rotating)
V.append(dict(kind="list", slug="word-one-page-landscape", pl=WRD,
 title="Make ONE Page Landscape in Word 📄 Easy Section Break Trick #shorts",
 accent=[40, 120, 255], accent2=[255, 200, 0], thumb_first=True,
 intro=["ONE PAGE", "LANDSCAPE", "in Word"],
 tips=[["Breaks", "Break Before the Page", "Layout → Breaks → Next Page"], ["Breaks", "Break After the Page", "Layout → Breaks → Next Page"],
       ["Click", "Click Inside That Page", "It is its own section now"], ["Orientation", "Orientation → Landscape", "Layout tab"],
       ["Done", "Only That Page Turns", "The rest stays portrait"]],
 lines=["Make only one page landscape in Word!",
        "One. Click at the start of the page. Layout, breaks, next page.",
        "Two. Click at the end of that page. Add another next page break.",
        "Three. Click anywhere inside that page.",
        "Four. Layout, orientation, landscape.",
        "Five. Only that page turns. The rest stays portrait!",
        "Try it in your next document, and subscribe to Excel Nova!"],
 outro=["Try it in", "your next document!"],
 thumb=dict(line1="ONE PAGE", line2="LANDSCAPE", badge="WORD", v_keys=["Orientation → Landscape"]),
 desc=["Make just one page landscape in Microsoft Word, and keep the other pages portrait — perfect for a wide table or chart.", "",
       "1️⃣ Click at the very start of the page → Layout → Breaks → Next Page",
       "2️⃣ Click at the very end of that page → Layout → Breaks → Next Page",
       "3️⃣ Click anywhere inside that page (it is now its own section)",
       "4️⃣ Layout → Orientation → Landscape",
       "5️⃣ Only that page turns landscape — the pages before and after stay portrait",
       "",
       "Quick way: select the content → Layout → Margins → Custom Margins → Landscape → Apply to: Selected text → OK. Press Ctrl + Shift + 8 to see the section breaks.",
       "Works in Word 2016, 2019, 2021 and Microsoft 365."],
 hashtags="#shorts #word #wordtips #msword #landscape #officetips #excelnova",
 tags=["one page landscape in word", "word landscape one page", "section break word", "word page orientation", "microsoft word tutorial", "excelnova"],
 voice="kokoro"))

# 3)
fix("fix-file-wont-delete", "File Won't Delete? Try These 5 Fixes 🗑️ #shorts",
 ["FILE WON'T", "DELETE?", "5 fixes"],
 [["Close", "Close the App Using It", "\"File in use\" error"], ["Task Manager", "Restart Windows Explorer", "Ctrl + Shift + Esc"],
  ["Restart", "Restart the PC", "Then delete it first"], ["del /f", "Force Delete in Terminal", "del /f \"file path\""],
  ["Safe Mode", "Delete in Safe Mode", "Shift + Restart"]],
 ["File won't delete? Try these five fixes!",
  "One. Close the app that is using the file.",
  "Two. Restart Windows Explorer in Task Manager.",
  "Three. Restart the PC, then delete it first.",
  "Four. Force delete it in Terminal, with del slash F.",
  "Five. Boot into safe mode, and delete it there.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="FILE WON'T", line2="DELETE?", badge="5 FIXES", v_keys=["Restart Windows Explorer"]),
 ["File or folder won't delete on Windows 11 or Windows 10 — \"File in use\" or \"The action can't be completed\"? Try these 5 fixes.", "",
  "1️⃣ Close the app that has the file open (the error message usually names it)",
  "2️⃣ Ctrl + Shift + Esc → Task Manager → right-click Windows Explorer → Restart",
  "3️⃣ Restart the PC, then delete the file before opening anything else",
  "4️⃣ Shift + right-click the file → Copy as path → right-click Start → Terminal → type del /f and paste the path → Enter (for a folder: rmdir /s \"folder path\")",
  "5️⃣ Hold Shift and click Restart → Troubleshoot → Advanced options → Startup Settings → Restart → press 4 for Safe Mode → delete the file",
  "",
  "⚠️ Terminal deletes skip the Recycle Bin — double-check the path first."],
 "#shorts #filewontdelete #windows11 #pcfix #windowstips #techtips #excelnova",
 ["file won't delete windows 11", "file in use cannot delete", "force delete file", "can't delete folder", "delete file safe mode", "pc fix", "excelnova"],
 [255, 90, 90], "kokoro")

# 4) PowerPoint
V.append(dict(kind="list", slug="powerpoint-insert-youtube-video", pl=PPT,
 title="Add a YouTube Video to PowerPoint ▶️ Play It in Your Slides #shorts",
 accent=[255, 60, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["YOUTUBE VIDEO", "IN POWERPOINT", "5 steps"],
 tips=[["Copy", "Copy the YouTube Link", "From the address bar"], ["Insert", "Open the Insert Tab", "Top ribbon"],
       ["Video", "Video → Online Videos", "Right side of Insert"], ["Paste", "Paste the Link → Insert", "Resize it on the slide"],
       ["F5", "Press F5 → Click Play", "Needs internet"]],
 lines=["Add a YouTube video to PowerPoint!",
        "One. Copy the YouTube link.",
        "Two. Open the insert tab.",
        "Three. Click video, then online videos.",
        "Four. Paste the link, and click insert.",
        "Five. Press F5, and click play!",
        "Try it in your next presentation, and subscribe to Excel Nova!"],
 outro=["Try it in your", "next presentation!"],
 thumb=dict(line1="YOUTUBE VIDEO", line2="IN POWERPOINT", badge="POWERPOINT", v_keys=["Video → Online Videos"]),
 desc=["Insert a YouTube video into a PowerPoint slide and play it during your slideshow — no download needed.", "",
       "1️⃣ Open the video on YouTube and copy the link from the address bar",
       "2️⃣ In PowerPoint, click the slide → Insert tab",
       "3️⃣ Video → Online Videos (called Online Video in some versions)",
       "4️⃣ Paste the link → Insert, then drag the corners to resize it",
       "5️⃣ Press F5 to start the slideshow and click the video to play it",
       "",
       "The video streams from YouTube, so you need internet while presenting. Works in PowerPoint 2019, 2021 and Microsoft 365."],
 hashtags="#shorts #powerpoint #powerpointtips #youtube #presentation #officetips #excelnova",
 tags=["insert youtube video in powerpoint", "add youtube video to ppt", "powerpoint online video", "embed youtube in powerpoint", "microsoft powerpoint tutorial", "excelnova"],
 voice="kokoro"))

# 5)
fix("fix-right-click-not-working", "Right Click Not Working? Try These 5 Fixes 🖱️ #shorts",
 ["RIGHT CLICK", "NOT WORKING?", "5 fixes"],
 [["Task Manager", "Restart Windows Explorer", "Ctrl + Shift + Esc"], ["Mouse", "Check the Primary Button", "Settings → Mouse"],
  ["Touchpad", "Turn On Touchpad Right-Click", "Settings → Touchpad → Taps"], ["Shift+F10", "Use Shift + F10", "Opens the menu anyway"],
  ["sfc /scannow", "Repair System Files", "Terminal (Admin)"]],
 ["Right click not working? Try these five fixes!",
  "One. Restart Windows Explorer in Task Manager.",
  "Two. Make sure the primary mouse button is set to left.",
  "Three. On a laptop, turn on touchpad right click.",
  "Four. Press shift F10 to open the menu anyway.",
  "Five. Run S F C scan now as admin.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="RIGHT CLICK", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Restart Windows Explorer"]),
 ["Right click not working on the desktop or in File Explorer on Windows 11 or Windows 10? Try these 5 fixes.", "",
  "1️⃣ Ctrl + Shift + Esc → Task Manager → right-click Windows Explorer → Restart",
  "2️⃣ Settings → Bluetooth & devices → Mouse → Primary mouse button → Left",
  "3️⃣ Laptop: Settings → Bluetooth & devices → Touchpad → Taps → tick \"Tap with two fingers to right-click\" and \"Press the lower right corner of the touchpad to right-click\"",
  "4️⃣ Shift + F10 (or the Menu key) opens the right-click menu with the keyboard",
  "5️⃣ Right-click Start → Terminal (Admin) → sfc /scannow → restart",
  "",
  "Mouse button itself broken? Try another mouse or USB port to check."],
 "#shorts #rightclick #windows11 #pcfix #windowstips #techtips #excelnova",
 ["right click not working windows 11", "right click not working on desktop", "touchpad right click", "mouse right click fix", "shift f10", "pc fix", "excelnova"],
 [120, 200, 80], "kokoro")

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
