# ExcelNova daily batch 2026-12-21 — viral plan: Computer Tips & Tricks 4, Excel 1, rotating 1 (Word: longest wait).
# No backlog: 6 new — 1 Excel salary + IF (salary sheets & IF = hot clusters), 4 PC fixes, 1 Word how-to.
# usage: python3 batch_howto_2026-12-21.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; DATE = "2026-12-21"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); WRD = ("Microsoft Word tutorials", "PLR8wZHwACII4"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
V = []

sal = [("Ali", 60000), ("Sara", 45000), ("Usman", 80000), ("Hina", 30000), ("Bilal", 52000)]
def bonus(s): return s * 0.10 if s > 50000 else s * 0.05
F1 = "=IF(B2>50000,B2*10%,B2*5%)"
V.append(dict(kind="howto", slug="excel-bonus-if-formula", pl=EXL,
 title="Calculate Bonus in Excel 💰 IF Formula for Salary Sheet #shorts",
 accent=[0, 200, 120], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Name", w=210), dict(h="Salary", w=250), dict(h="Bonus", w=250)],
            rows=[[n, f"{s:,}", ""] for n, s in sal], result_col=2, cell="C2", formula=F1, results=[f"{bonus(s):,.0f}" for _, s in sal]),
 steps=[dict(cap="The Problem", sub="Over 50,000 gets 10%, others get 5%"),
        dict(cap="Click C2 & Type", formula=F1, type=True, sel=0, sub="IF salary > 50,000 → 10%, else 5%"),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub="Ali: 60,000 × 10% = 6,000"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="Every bonus at once"),
        dict(cap="Total Pay", formula=F1, filled="all", sub="Add it: =B2+C2")],
 lines=["How to calculate bonus in Excel with IF!",
        "Salary over fifty thousand gets ten percent bonus. Others get five percent.",
        "In C2 type: equals IF, B2 greater than fifty thousand, B2 times ten percent, B2 times five percent.",
        "Press Enter. Sixty thousand gets six thousand!",
        "Drag it down for everyone.",
        "Then add salary plus bonus for total pay.", END],
 thumb=dict(line1="BONUS", line2="WITH IF FORMULA", badge="EXCEL TRICK"),
 desc=["Calculate a bonus in Excel with one IF formula: salary over 50,000 gets 10%, everyone else gets 5%.",
       "Perfect for salary sheets, payroll, commission and incentives.", "",
       "1️⃣ Salaries in column B",
       "2️⃣ In C2 type the IF formula shown in the video (IF B2 is greater than 50000 → B2*10%, else B2*5%)",
       "3️⃣ Press Enter (60,000 → 10% = 6,000)",
       "4️⃣ Drag the fill handle down (45,000 → 5% = 2,250)",
       "5️⃣ Total pay: =B2+C2"],
 hashtags="#shorts #excel #exceltips #salarysheet #ifformula #microsoftexcel #excelnova",
 tags=["bonus calculation excel", "excel if formula", "salary sheet excel", "if formula with percentage", "payroll excel", "excel tips", "microsoft excel", "excelnova"]))

V.append(dict(kind="list", slug="word-delete-blank-page", pl=WRD,
 title="Delete a Blank Page in Word 📄 5 Easy Ways #shorts",
 accent=[40, 120, 255], accent2=[255, 200, 0], thumb_first=True,
 intro=["DELETE", "BLANK PAGE", "in Word"],
 tips=[["Ctrl + Shift + 8", "Show Hidden Marks", "See what fills the page"], ["Backspace", "Delete Empty Lines", "Remove extra ¶ marks"],
       ["Page Break", "Delete the Page Break", "Click it, press Delete"], ["Font size 1", "Blank Page After a Table", "Set the last ¶ to size 1"],
       ["Ctrl + G", "Select the Whole Page", "Type \\page, Enter, Delete"]],
 lines=["Delete a blank page in Word!",
        "One. Press control shift eight to show hidden marks.",
        "Two. Delete the empty lines with backspace.",
        "Three. Click the page break and press delete.",
        "Four. After a table? Set the last mark to font size one.",
        "Five. Press control G, type backslash page, then delete.",
        "Try it in your next document, and subscribe to Excel Nova!"],
 outro=["Try it in", "your next document!"],
 thumb=dict(line1="DELETE", line2="BLANK PAGE", badge="WORD TRICK", v_keys=["Ctrl + Shift + 8"]),
 desc=["Delete a blank page in Microsoft Word — 5 easy ways that always work.", "",
       "1️⃣ Ctrl + Shift + 8 (or Home → ¶) shows hidden marks",
       "2️⃣ Delete the empty paragraph marks with Backspace",
       "3️⃣ Click the Page Break line and press Delete",
       "4️⃣ Blank page after a table: select the last ¶ and set the font size to 1",
       "5️⃣ Click on the blank page → Ctrl + G → type \\page → Enter → Close → Delete"],
 hashtags="#shorts #word #msword #wordtips #blankpage #officetips #excelnova",
 tags=["delete blank page in word", "remove blank page word", "word blank page after table", "ms word tips", "microsoft word tutorial", "delete page word", "excelnova"]))

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags))


fix("fix-mouse-not-working", "Mouse Not Working on Windows? Try These 5 Fixes 🖱️ #shorts",
 ["MOUSE", "NOT WORKING?", "5 fixes"],
 [["USB port", "Try Another USB Port", "Unplug it, plug it in again"], ["Battery", "Check the Battery", "Wireless? Charge or replace it"],
  ["Pair again", "Pair It Again", "Bluetooth & devices → Add device"], ["Update driver", "Update the Driver", "Device Manager → Mice"],
  ["Restart", "Restart the PC", "Fixes stuck USB drivers"]],
 ["Mouse not working on Windows? Try these five fixes!",
  "One. Unplug it and try another USB port.",
  "Two. Wireless mouse? Charge it or change the battery.",
  "Three. Bluetooth mouse? Remove it and pair it again.",
  "Four. Update the driver in Device Manager, under mice.",
  "Five. Restart your PC.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="MOUSE", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Try Another Port"]),
 ["Mouse not working on Windows 11 or Windows 10? Try these 5 quick fixes for USB, wireless and Bluetooth mice.", "",
  "1️⃣ Unplug the mouse (or its receiver) and try another USB port",
  "2️⃣ Wireless mouse: charge it or change the battery, and check its On switch",
  "3️⃣ Bluetooth mouse: Settings → Bluetooth & devices → remove it → Add device",
  "4️⃣ Device Manager → Mice and other pointing devices → right-click → Update driver",
  "5️⃣ Restart the PC (no mouse? press Win, then use Tab and the arrow keys)"],
 "#shorts #mouse #windows11 #pcfix #windowstips #techtips #excelnova",
 ["mouse not working", "wireless mouse not working", "bluetooth mouse not working", "usb mouse not working windows 11", "mouse fix", "pc fix", "excelnova"],
 [0, 170, 255])

fix("fix-slow-computer", "Computer Running Slow? Try These 5 Fixes 🐢 #shorts",
 ["COMPUTER", "RUNNING SLOW?", "5 fixes"],
 [["Restart", "Restart Your PC", "Clears memory and stuck apps"], ["Ctrl + Shift + Esc", "Disable Startup Apps", "Task Manager → Startup apps"],
  ["Memory", "Close Heavy Apps", "Task Manager → sort by Memory"], ["Free space", "Free Up Disk Space", "Storage → Temporary files"],
  ["Power Mode", "Best Performance", "Settings → Power & battery"]],
 ["Computer running slow? Try these five fixes!",
  "One. Restart your PC.",
  "Two. In Task Manager, disable apps you don't need at startup.",
  "Three. Close heavy apps that use too much memory.",
  "Four. Free up disk space by deleting temporary files.",
  "Five. Set power mode to best performance.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="COMPUTER", line2="RUNNING SLOW?", badge="5 FIXES", v_keys=["Startup Apps"]),
 ["Computer or laptop running slow on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Restart the PC (clears memory and stuck apps)",
  "2️⃣ Ctrl + Shift + Esc → Task Manager → Startup apps → Disable apps you don't need",
  "3️⃣ Task Manager → Processes → sort by Memory → End task on heavy apps you don't need",
  "4️⃣ Settings → System → Storage → Temporary files → Remove files",
  "5️⃣ Settings → System → Power & battery → Power mode → Best performance"],
 "#shorts #slowpc #windows11 #pcfix #windowstips #techtips #excelnova",
 ["computer running slow", "speed up windows 11", "slow laptop fix", "pc slow fix", "disable startup apps", "pc fix", "excelnova"],
 [255, 150, 0], [255, 220, 80])

fix("fix-wifi-keeps-disconnecting", "Wi-Fi Keeps Disconnecting? Try These 5 Fixes 📶 #shorts",
 ["WI-FI KEEPS", "DISCONNECTING?", "5 fixes"],
 [["Forget", "Forget & Reconnect", "Manage known networks → Forget"], ["Power saving", "Stop Wi-Fi Power Saving", "Adapter → Power Management"],
  ["Router", "Restart the Router", "Unplug it for 30 seconds"], ["Update driver", "Update the Driver", "Device Manager → Network adapters"],
  ["Network reset", "Reset the Network", "Advanced network settings"]],
 ["Wi-Fi keeps disconnecting? Try these five fixes!",
  "One. Forget the network, then connect again.",
  "Two. Stop Windows from turning off the Wi-Fi adapter to save power.",
  "Three. Unplug the router for thirty seconds.",
  "Four. Update the Wi-Fi driver in Device Manager.",
  "Five. Use network reset in advanced network settings.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="WI-FI KEEPS", line2="DISCONNECTING?", badge="5 FIXES", v_keys=["Forget Network"]),
 ["Wi-Fi keeps disconnecting on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Settings → Network & internet → Wi-Fi → Manage known networks → Forget, then connect again",
  "2️⃣ Device Manager → Network adapters → your Wi-Fi adapter → Properties → Power Management → untick Allow the computer to turn off this device to save power",
  "3️⃣ Unplug the router for 30 seconds, then plug it back in",
  "4️⃣ Device Manager → Network adapters → right-click → Update driver",
  "5️⃣ Settings → Network & internet → Advanced network settings → Network reset"],
 "#shorts #wifi #windows11 #pcfix #windowstips #techtips #excelnova",
 ["wifi keeps disconnecting", "wifi disconnecting windows 11", "wifi drops", "wifi problem laptop", "network reset windows 11", "pc fix", "excelnova"],
 [0, 200, 255], [255, 200, 0])

fix("fix-screen-flickering", "Screen Flickering on Windows? Try These 5 Fixes 🖥️ #shorts",
 ["SCREEN", "FLICKERING?", "5 fixes"],
 [["Cable", "Check the Cable", "Plug the monitor cable in firmly"], ["Refresh rate", "Change Refresh Rate", "Display → Advanced display"],
  ["Win + Ctrl + Shift + B", "Restart Graphics Driver", "Screen blinks once — that's normal"], ["Update driver", "Update Display Driver", "Device Manager → Display adapters"],
  ["Task Manager", "Find the Bad App", "Task Manager flickers too? It's the driver"]],
 ["Screen flickering on Windows? Try these five fixes!",
  "One. Check that the monitor cable is plugged in firmly.",
  "Two. Change the refresh rate in advanced display settings.",
  "Three. Press Windows, control, shift, B to restart the graphics driver.",
  "Four. Update the display driver in Device Manager.",
  "Five. If Task Manager does not flicker, an app is the cause. Update or remove it.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="SCREEN", line2="FLICKERING?", badge="5 FIXES", v_keys=["Win + Ctrl + Shift + B"]),
 ["Screen flickering on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Check the monitor cable — unplug it and plug it in firmly",
  "2️⃣ Settings → System → Display → Advanced display → Choose a refresh rate",
  "3️⃣ Press Win + Ctrl + Shift + B to restart the graphics driver (the screen blinks once)",
  "4️⃣ Device Manager → Display adapters → right-click → Update driver",
  "5️⃣ Open Task Manager: if it flickers too, it's the display driver; if not, an app is the cause — update or uninstall it"],
 "#shorts #screenflickering #windows11 #pcfix #windowstips #techtips #excelnova",
 ["screen flickering windows 11", "laptop screen flickering", "monitor flickering fix", "refresh rate windows 11", "display driver update", "pc fix", "excelnova"],
 [170, 90, 255], [255, 200, 0])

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
