# ExcelNova daily batch 2026-12-31 — viral plan: Computer Tips & Tricks 4, PowerPoint 1, rotating 1 (Office: next after Word).
# Backlog: fix-right-click-not-working (staged 12-30) fills 1 CTT slot and goes FIRST via Buffer (owner 2026-12-30, rule 28).
# 5 new: 3 PC fixes (speaker crackling = sequel of the audio winners), 1 Office (Google Sheets compare two columns = data tools + IF/logic hot clusters), 1 PowerPoint. All Kokoro (owner 2026-12-30, rule 34).
# Music: lo-fi bed (rule 35). Thumbnails: safe area (rule 36). Video frames: safe area (rule 37).
# usage: python3 batch_howto_2026-12-26.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; DATE = "2026-12-31"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); WRD = ("Microsoft Word tutorials", "PLR8wZHwACII4"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE"); OFF = ("Microsoft Office tutorials", "PLcC74oyr1w_I")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
V = []

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, voice, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags, voice=voice))


# 1)
fix("fix-speakers-crackling", "Speakers Crackling or Buzzing? Try These 5 Fixes 🔈 #shorts",
 ["SPEAKERS", "CRACKLING?", "5 fixes"],
 [["Format", "Change the Audio Format", "24 bit, 48000 Hz"], ["Enhancements", "Turn Off Audio Enhancements", "Speaker → Properties"],
  ["Driver", "Update the Audio Driver", "Device Manager"], ["Cable", "Check the Cable & Port", "Try another jack or USB port"],
  ["Troubleshoot", "Run the Sound Troubleshooter", "Settings → Sound"]],
 ["Speakers crackling or buzzing? Try these five fixes!",
  "One. Change the audio format to 24 bit, 48000 hertz.",
  "Two. Turn off audio enhancements.",
  "Three. Update the audio driver.",
  "Four. Check the cable, and try another port.",
  "Five. Run the sound troubleshooter.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="SPEAKERS", line2="CRACKLING?", badge="5 FIXES", v_keys=["Change the Audio Format"]),
 ["Speakers or headphones crackling, popping or buzzing on Windows 11 or Windows 10? Try these 5 fixes.", "",
  "1️⃣ Settings → System → Sound → click your speaker → Format → choose 24 bit, 48000 Hz (Studio Quality) — or try 16 bit, 44100 Hz",
  "2️⃣ Same page → Audio enhancements → Off",
  "3️⃣ Win + X → Device Manager → Sound, video and game controllers → right-click your audio device → Update driver",
  "4️⃣ Push the cable in fully, try another audio jack or USB port, and keep phones away from the speaker wire",
  "5️⃣ Settings → System → Sound → Troubleshoot common sound problems → Output devices",
  "",
  "Crackling only on Bluetooth? Move closer to the PC and turn off other Bluetooth devices nearby."],
 "#shorts #speakers #crackling #windows11 #pcfix #techtips #excelnova",
 ["speakers crackling windows 11", "audio crackling fix", "speaker buzzing pc", "headphones crackling", "audio enhancements", "pc fix", "excelnova"],
 [255, 140, 0], "kokoro")

# 2) Office (rotating) — Google Sheets: compare two columns with IF
L1 = ["Ali", "Sara", "Usman", "Hina", "Bilal", "Zara"]
L2 = ["Ali", "Sarah", "Usman", "Hina", "Bilal", "Zaraa"]
F1 = '=IF(A2=B2,"Match","No Match")'
V.append(dict(kind="howto", slug="google-sheets-compare-two-columns", pl=OFF,
 title="Compare Two Columns in Google Sheets ✅ Match or No Match (IF Formula) #shorts",
 accent=[0, 170, 90], accent2=[255, 90, 90],
 sheet=dict(cols=[dict(h="List 1", w=240), dict(h="List 2", w=240), dict(h="Check", w=300)],
            rows=[[a, b, ""] for a, b in zip(L1, L2)], result_col=2, cell="C2", formula=F1,
            results=["Match" if a.lower() == b.lower() else "No Match" for a, b in zip(L1, L2)]),
 steps=[dict(cap="The Problem", sub="Are both lists the same?"),
        dict(cap="Click C2 & Type", formula=F1, type=True, sel=0, sub="Is A2 equal to B2?"),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub="Ali = Ali → Match"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="Every row checked at once"),
        dict(cap="Mistakes Found!", formula=F1, filled="all", sub="Sarah & Zaraa don't match")],
 lines=["How to compare two columns in Google Sheets!",
        "Are both lists the same? Let's check.",
        "In C2 type: IF, A2 equals B2, then Match, else No Match.",
        "Press Enter. Ali matches!",
        "Drag it down for every row.",
        "Done! Two names don't match.", END],
 thumb=dict(line1="COMPARE", line2="2 COLUMNS", badge="GOOGLE SHEETS"),
 desc=["Compare two columns in Google Sheets with one easy IF formula — find every row where the two lists don't match.", "Works the same way in Microsoft Excel.", "",
       "1️⃣ List 1 in A2:A7, List 2 in B2:B7",
       "2️⃣ In C2 type: =IF(A2=B2,\"Match\",\"No Match\")",
       "3️⃣ Press Enter (Ali = Ali → Match)",
       "4️⃣ Drag the fill handle down to C7",
       "5️⃣ Done: Sarah and Zaraa are spelled differently → No Match",
       "",
       "Note: the = check ignores capital letters (ali = Ali). For an exact, case-sensitive check use =IF(EXACT(A2,B2),\"Match\",\"No Match\")."],
 hashtags="#shorts #googlesheets #spreadsheet #ifformula #comparecolumns #officetips #excelnova",
 tags=["compare two columns google sheets", "google sheets match two columns", "if formula google sheets", "compare two lists excel", "google sheets formula", "excelnova"],
 voice="kokoro"))

# 3)
fix("fix-windows-key-not-working", "Windows Key Not Working? Try These 5 Fixes ⊞ #shorts",
 ["WINDOWS KEY", "NOT WORKING?", "5 fixes"],
 [["Fn + Win", "Check the Win Lock Key", "Gaming keyboards lock it"], ["Task Manager", "Restart Windows Explorer", "Ctrl + Shift + Esc"],
  ["Filter Keys", "Turn Off Filter Keys", "Settings → Accessibility"], ["Driver", "Update the Keyboard Driver", "Device Manager → Keyboards"],
  ["sfc /scannow", "Repair System Files", "Terminal (Admin)"]],
 ["Windows key not working? Try these five fixes!",
  "One. Check the windows lock key on your keyboard.",
  "Two. Restart Windows Explorer in Task Manager.",
  "Three. Turn off filter keys.",
  "Four. Update the keyboard driver.",
  "Five. Run S F C scan now as admin.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="WINDOWS KEY", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Check the Win Lock Key"]),
 ["Windows key (Start key) not working on Windows 11 or Windows 10 — Win + R, Win + E and the Start menu do nothing? Try these 5 fixes.", "",
  "1️⃣ Many gaming keyboards and laptops have a Win Lock key — press Fn + Win, or turn off \"Game mode\" on the keyboard",
  "2️⃣ Ctrl + Shift + Esc → Task Manager → right-click Windows Explorer → Restart",
  "3️⃣ Settings → Accessibility → Keyboard → Filter keys → Off",
  "4️⃣ Right-click Start → Device Manager → Keyboards → right-click your keyboard → Update driver (or Uninstall device → restart)",
  "5️⃣ Right-click Start → Terminal (Admin) → sfc /scannow → restart",
  "",
  "Quick check: try another keyboard — if the Win key works there, your keyboard is the problem."],
 "#shorts #windowskey #keyboard #windows11 #pcfix #techtips #excelnova",
 ["windows key not working", "start button key not working windows 11", "win lock key", "windows key disabled", "keyboard fix", "pc fix", "excelnova"],
 [0, 160, 255], "kokoro")

# 4) PowerPoint
V.append(dict(kind="list", slug="powerpoint-screen-recording", pl=PPT,
 title="Record Your Screen with PowerPoint 🎥 Free Screen Recorder #shorts",
 accent=[255, 110, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["RECORD SCREEN", "WITH POWERPOINT", "free & built-in"],
 tips=[["Insert", "Open the Insert Tab", "Top ribbon"], ["Record", "Click Screen Recording", "Right side of Insert"],
       ["Area", "Select an Area", "Drag a box on the screen"], ["Win+Shift+Q", "Record, Then Stop", "Windows + Shift + Q"],
       ["Save", "Save Media As", "Right-click the video → MP4"]],
 lines=["PowerPoint has a free screen recorder!",
        "One. Open the insert tab.",
        "Two. Click screen recording.",
        "Three. Drag to select an area.",
        "Four. Click record. Press windows, shift, Q to stop.",
        "Five. Right click the video, and save media as.",
        "Try it today, and subscribe to Excel Nova!"],
 outro=["Try it", "today!"],
 thumb=dict(line1="RECORD SCREEN", line2="WITH POWERPOINT", badge="POWERPOINT", v_keys=["Click Screen Recording"]),
 desc=["Record your screen for free with PowerPoint's built-in screen recorder — no extra app needed.", "",
       "1️⃣ Open PowerPoint → Insert tab",
       "2️⃣ Click Screen Recording (right side of the Insert tab)",
       "3️⃣ Click Select Area and drag a box around what you want to record (Audio and Record Pointer are on by default)",
       "4️⃣ Click Record — press Windows + Shift + Q to stop",
       "5️⃣ The video lands on your slide → right-click it → Save Media As → saves an MP4 file",
       "",
       "Works in PowerPoint 2016, 2019, 2021 and Microsoft 365 on Windows."],
 hashtags="#shorts #powerpoint #screenrecording #powerpointtips #screenrecorder #officetips #excelnova",
 tags=["record screen with powerpoint", "powerpoint screen recording", "free screen recorder windows", "how to record screen on pc", "microsoft powerpoint tutorial", "excelnova"],
 voice="kokoro"))

# 5)
fix("fix-mouse-cursor-disappeared", "Mouse Cursor Disappeared? Try These 5 Fixes 🖱️ #shorts",
 ["MOUSE CURSOR", "DISAPPEARED?", "5 fixes"],
 [["Fn key", "Turn the Touchpad Back On", "Fn + touchpad key"], ["Settings", "Check Touchpad Settings", "Bluetooth & devices → Touchpad"],
  ["USB", "Replug the Mouse", "Try another USB port"], ["Driver", "Update the Mouse Driver", "Device Manager"],
  ["Ctrl", "Find It with Ctrl", "Show pointer location"]],
 ["Mouse cursor disappeared? Try these five fixes!",
  "One. On a laptop, press F N and the touchpad key.",
  "Two. Check the touchpad is turned on in settings.",
  "Three. Replug the mouse, or try another U S B port.",
  "Four. Update the mouse driver.",
  "Five. Turn on show pointer location, then press control.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="MOUSE CURSOR", line2="DISAPPEARED?", badge="5 FIXES", v_keys=["Turn the Touchpad Back On"]),
 ["Mouse pointer or cursor disappeared on Windows 11 or Windows 10? Use the keyboard (Tab, arrow keys, Enter) and try these 5 fixes.", "",
  "1️⃣ Laptop: press Fn + the touchpad key (often F5, F6, F7 or F9 — it has a touchpad icon)",
  "2️⃣ Win + I → Bluetooth & devices → Touchpad → turn Touchpad On",
  "3️⃣ Unplug the mouse and plug it into another USB port (wireless: change the battery, replug the receiver)",
  "4️⃣ Win + X → Device Manager → Mice and other pointing devices → right-click → Update driver",
  "5️⃣ Win + R → main.cpl → Pointer Options → tick \"Show location of pointer when I press the CTRL key\" → OK → press Ctrl to find it",
  "",
  "Still gone? Restart the PC — Win + X → U → R."],
 "#shorts #mousecursor #touchpad #windows11 #pcfix #techtips #excelnova",
 ["mouse cursor disappeared windows 11", "cursor not showing", "touchpad not working", "mouse pointer missing", "show pointer location", "pc fix", "excelnova"],
 [180, 100, 255], "kokoro")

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
