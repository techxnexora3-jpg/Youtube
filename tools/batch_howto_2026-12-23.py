# ExcelNova daily batch 2026-12-23 — viral plan: Computer Tips & Tricks 4, PowerPoint 1, rotating 1 (Excel: next after Office).
# No backlog: 6 new — 4 PC fixes, 1 PowerPoint how-to, 1 Excel percentage how-to (percentage & math = top cluster).
# Voice A/B test (rule 34, odd date → owner voice on upload positions 2,4,6): upload order = order of V below; "voice" key per video.
# Excel split across the week: 12-22 had no Excel; today's Excel Short is owner voice, the next Excel Short goes Kokoro.
# usage: python3 batch_howto_2026-12-23.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; DATE = "2026-12-23"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
V = []

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, voice, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags, voice=voice))

# 1) kokoro
fix("fix-brightness-not-working", "Laptop Brightness Not Working? Try These 5 Fixes 🔆 #shorts",
 ["BRIGHTNESS", "NOT WORKING?", "5 fixes"],
 [["Win + A", "Use Quick Settings", "Drag the brightness slider"], ["Fn", "Try the Fn Key", "Fn + the brightness keys"],
  ["Auto", "Turn Off Auto Brightness", "Display → Brightness"], ["Monitors", "Enable the Monitor", "Device Manager → Monitors"],
  ["Update driver", "Update Display Driver", "Device Manager → Display adapters"]],
 ["Laptop brightness not working? Try these five fixes!",
  "One. Press Windows A, and drag the brightness slider.",
  "Two. Hold the F N key, and press the brightness keys.",
  "Three. In display settings, turn off automatic brightness.",
  "Four. In Device Manager, under monitors, enable your monitor.",
  "Five. Update the display driver.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="BRIGHTNESS", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Win + A"]),
 ["Laptop screen brightness not changing on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Press Win + A (Quick Settings) and drag the brightness slider",
  "2️⃣ Hold Fn and press the brightness keys (or turn Fn Lock on/off)",
  "3️⃣ Settings → System → Display → Brightness → turn off \"Change brightness automatically\" / content adaptive brightness",
  "4️⃣ Device Manager → Monitors → Generic PnP Monitor → right-click → Enable device",
  "5️⃣ Device Manager → Display adapters → right-click → Update driver"],
 "#shorts #brightness #laptop #windows11 #pcfix #techtips #excelnova",
 ["laptop brightness not working", "brightness not changing windows 11", "brightness slider missing", "fn brightness keys not working", "pc fix", "excelnova"],
 [255, 200, 0], "kokoro")

# 2) owner voice
fix("fix-black-screen-windows", "Black Screen on Windows? Try These 5 Fixes 🖤 #shorts",
 ["BLACK", "SCREEN?", "5 fixes"],
 [["Win + Ctrl + Shift + B", "Wake the Display", "Restarts the graphics driver"], ["Ctrl + Alt + Del", "Start Explorer", "Task Manager → Run new task → explorer"],
  ["Unplug", "Unplug Extra Screens", "And USB devices"], ["Safe Mode", "Boot in Safe Mode", "Shift + Restart → Startup Settings"],
  ["Roll back", "Fix the Driver", "Roll back or update the display driver"]],
 ["Black screen on Windows? Try these five fixes!",
  "One. Press Windows, control, shift, B to wake the display.",
  "Two. Press control, alt, delete, open Task Manager, and run explorer.",
  "Three. Unplug extra screens and USB devices, then restart.",
  "Four. Hold shift, click restart, and boot in safe mode.",
  "Five. In safe mode, roll back or update the display driver.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="BLACK", line2="SCREEN?", badge="5 FIXES", v_keys=["Win + Ctrl + Shift + B"]),
 ["Black screen on Windows 11 or Windows 10 (with or without a cursor)? Try these 5 quick fixes.", "",
  "1️⃣ Press Win + Ctrl + Shift + B to restart the graphics driver (you hear a beep, the screen blinks)",
  "2️⃣ Ctrl + Alt + Del → Task Manager → Run new task → type explorer.exe → OK",
  "3️⃣ Unplug extra monitors and USB devices, then restart",
  "4️⃣ Hold Shift and click Restart → Troubleshoot → Advanced options → Startup Settings → Restart → press 4 (Safe Mode)",
  "5️⃣ In Safe Mode: Device Manager → Display adapters → Properties → Driver → Roll Back Driver (or Update driver)"],
 "#shorts #blackscreen #windows11 #pcfix #windowstips #techtips #excelnova",
 ["black screen windows 11", "black screen with cursor", "laptop black screen fix", "windows black screen after login", "safe mode windows 11", "pc fix", "excelnova"],
 [120, 120, 255], "owner")

# 3) kokoro — PowerPoint
V.append(dict(kind="list", slug="powerpoint-round-picture", pl=PPT,
 title="Make a Round Picture in PowerPoint ⭕ Crop to Circle in 5 Steps #shorts",
 accent=[255, 110, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["ROUND", "PICTURE", "in PowerPoint"],
 tips=[["Select", "Select the Picture", "Click it once"], ["Crop", "Picture Format → Crop", "Click the arrow under Crop"],
       ["1:1", "Aspect Ratio 1:1", "Makes it a perfect square"], ["Oval", "Crop to Shape → Oval", "Now it's a circle"],
       ["Border", "Add a Border", "Picture Border → color"]],
 lines=["Make a round picture in PowerPoint!",
        "One. Select your picture.",
        "Two. Go to picture format, and click the arrow under crop.",
        "Three. Choose aspect ratio, one to one.",
        "Four. Then crop to shape, and pick the oval.",
        "Five. Add a picture border for a clean look.",
        "Try it in your next presentation, and subscribe to Excel Nova!"],
 outro=["Try it in", "your next slides!"],
 thumb=dict(line1="ROUND", line2="PICTURE", badge="POWERPOINT", v_keys=["Crop to Shape"]),
 desc=["Make a perfectly round (circle) picture in PowerPoint in 5 easy steps — great for team slides and profile photos.", "",
       "1️⃣ Select the picture",
       "2️⃣ Picture Format → click the arrow under Crop",
       "3️⃣ Aspect Ratio → 1:1 (perfect square), then click outside",
       "4️⃣ Crop arrow → Crop to Shape → Oval",
       "5️⃣ Picture Border → pick a color and weight",
       "",
       "Works in PowerPoint 2016, 2019, 2021 and Microsoft 365."],
 hashtags="#shorts #powerpoint #roundpicture #powerpointtips #presentation #officetips #excelnova",
 tags=["round picture powerpoint", "crop picture to circle powerpoint", "crop to shape powerpoint", "powerpoint picture tips", "microsoft powerpoint tutorial", "excelnova"],
 voice="kokoro"))

# 4) owner voice — Excel percentage of total
sal = [("North", 6000), ("South", 4000), ("East", 5000), ("West", 3000), ("Online", 2000)]
TOT = sum(s for _, s in sal)
F1 = "=B2/SUM($B$2:$B$6)"
V.append(dict(kind="howto", slug="excel-percentage-of-total", pl=EXL,
 title="Percentage of Total in Excel 📊 Easy Formula with $ Sign #shorts",
 accent=[0, 200, 120], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Region", w=210), dict(h="Sales", w=250), dict(h="% of Total", w=250)],
            rows=[[n, f"{s:,}", ""] for n, s in sal], result_col=2, cell="C2", formula=F1, results=[f"{s / TOT:.0%}" for _, s in sal]),
 steps=[dict(cap="The Problem", sub="What % of all sales is each region?"),
        dict(cap="Click C2 & Type", formula=F1, type=True, sel=0, sub="$ locks the total range"),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub="6,000 ÷ 20,000 = 30%"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="Every region at once"),
        dict(cap="Format as %", formula=F1, filled="all", sub="Ctrl + Shift + %  — total = 100%")],
 lines=["How to find percentage of total in Excel!",
        "We want each region's share of total sales.",
        "In C2 type: equals B2, divided by SUM, dollar B dollar 2 to dollar B dollar 6.",
        "Press Enter. North is thirty percent!",
        "Drag it down for every region.",
        "Format as percent. They add up to one hundred percent.", END],
 thumb=dict(line1="% OF TOTAL", line2="IN EXCEL", badge="EXCEL TRICK"),
 desc=["Find the percentage of total in Excel with one formula — each item's share of the grand total, for sales, expenses, budgets or marks.",
       "The $ signs lock the total range so the formula works when you drag it down.", "",
       "1️⃣ Sales in B2:B6",
       "2️⃣ In C2 type: =B2/SUM($B$2:$B$6)",
       "3️⃣ Press Enter (6,000 ÷ 20,000 = 0.3)",
       "4️⃣ Drag the fill handle down to C6",
       "5️⃣ Format as percentage: Ctrl + Shift + % (30%, 20%, 25%, 15%, 10% = 100%)"],
 hashtags="#shorts #excel #exceltips #percentage #excelformula #microsoftexcel #excelnova",
 tags=["percentage of total excel", "excel percentage formula", "percent of total", "absolute reference excel", "excel dollar sign", "excel tips", "microsoft excel", "excelnova"],
 voice="owner"))

# 5) kokoro
fix("fix-copy-paste-not-working", "Copy Paste Not Working on Windows? Try These 5 Fixes 📋 #shorts",
 ["COPY PASTE", "NOT WORKING?", "5 fixes"],
 [["Right-click", "Test Right-Click Copy", "If it works, check the Ctrl key"], ["Task Manager", "Restart Explorer", "Windows Explorer → Restart"],
  ["Win + V", "Clear the Clipboard", "Clipboard history → Clear all"], ["Close apps", "Close Clipboard Apps", "Clipboard managers, remote apps"],
  ["sfc /scannow", "Repair System Files", "Terminal (Admin)"]],
 ["Copy paste not working on Windows? Try these five fixes!",
  "One. Try right click copy and paste. If it works, check your control key.",
  "Two. In Task Manager, restart Windows Explorer.",
  "Three. Press Windows V, and clear your clipboard.",
  "Four. Close clipboard manager and remote desktop apps.",
  "Five. Run S F C scan now in terminal as admin.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="COPY PASTE", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Win + V"]),
 ["Copy and paste (Ctrl + C / Ctrl + V) not working on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Try right-click → Copy / Paste. If that works, the Ctrl key may be stuck or broken — try the other Ctrl key",
  "2️⃣ Ctrl + Shift + Esc → Task Manager → right-click Windows Explorer → Restart",
  "3️⃣ Press Win + V → Clear all (clipboard history)",
  "4️⃣ Close clipboard manager, screen-share and remote desktop apps, then try again",
  "5️⃣ Right-click Start → Terminal (Admin) → sfc /scannow → restart"],
 "#shorts #copypaste #windows11 #pcfix #windowstips #techtips #excelnova",
 ["copy paste not working", "ctrl c ctrl v not working", "clipboard not working windows 11", "copy paste fix windows", "pc fix", "excelnova"],
 [0, 200, 200], "kokoro")

# 6) owner voice
fix("fix-apps-not-opening", "Apps Not Opening on Windows 11? Try These 5 Fixes 🚫 #shorts",
 ["APPS", "NOT OPENING?", "5 fixes"],
 [["Restart", "Restart Your PC", "Clears stuck processes"], ["Repair", "Repair the App", "Installed apps → Advanced options"],
  ["Reset", "Reset the App", "Same page → Reset"], ["Store", "Update Your Apps", "Microsoft Store → Library"],
  ["sfc /scannow", "Repair System Files", "Terminal (Admin)"]],
 ["Apps not opening on Windows? Try these five fixes!",
  "One. Restart your PC.",
  "Two. In installed apps, open advanced options, and click repair.",
  "Three. Still stuck? Click reset on the same page.",
  "Four. Update your apps in the Microsoft Store library.",
  "Five. Run S F C scan now in terminal as admin.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="APPS", line2="NOT OPENING?", badge="5 FIXES", v_keys=["Repair the App"]),
 ["Apps not opening on Windows 11 or Windows 10 (Store apps, Photos, Calculator, Settings…)? Try these 5 quick fixes.", "",
  "1️⃣ Restart the PC",
  "2️⃣ Settings → Apps → Installed apps → ⋯ next to the app → Advanced options → Repair",
  "3️⃣ Same page → Reset (this clears the app's data)",
  "4️⃣ Microsoft Store → Library → Get updates",
  "5️⃣ Right-click Start → Terminal (Admin) → sfc /scannow → restart"],
 "#shorts #windows11 #appsnotopening #pcfix #windowstips #techtips #excelnova",
 ["apps not opening windows 11", "app not opening fix", "microsoft store apps not working", "repair app windows 11", "reset app windows", "pc fix", "excelnova"],
 [255, 90, 140], "owner")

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
