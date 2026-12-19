# ExcelNova daily batch 2026-12-19 — viral plan: Computer Tips & Tricks 4, Excel 1, rotating 1 (PowerPoint).
# No backlog: 6 new — 1 Excel hours-worked formula (date & time + attendance = top clusters),
# 4 PC fixes (best playlist per video), 1 PowerPoint how-to (Morph).
# usage: python3 batch_howto_2026-12-18.py <work_root>
import json, os, sys
from datetime import date, timedelta
ROOT = sys.argv[1]; DATE = "2026-12-19"
EXL = ("Microsoft Excel tutorials", "PLM9782FyPzxw"); PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
def dd(x): return x.strftime("%d-%b-%Y")
V = []
F1 = "=(C2-B2)*24"
V.append(dict(kind="howto", slug="excel-total-hours-worked", pl=EXL,
 title="Calculate Hours Worked in Excel ⏰ Time In Time Out Formula #shorts",
 accent=[0, 200, 120], accent2=[255, 200, 0],
 sheet=dict(cols=[dict(h="Name", w=200), dict(h="Time In", w=240), dict(h="Time Out", w=250), dict(h="Hours", w=230)],
            rows=[["Ali", "9:00 AM", "5:30 PM", ""], ["Sara", "8:30 AM", "4:00 PM", ""], ["Usman", "10:00 AM", "6:45 PM", ""],
                  ["Hina", "9:15 AM", "1:15 PM", ""], ["Bilal", "7:45 AM", "4:15 PM", ""]],
            result_col=3, cell="D2", formula=F1, results=["8.5", "7.5", "8.75", "4", "8.5"]),
 steps=[dict(cap="The Problem", sub="How many hours did each person work?"),
        dict(cap="Click D2 & Type", formula=F1, type=True, sel=0, sub="×24 turns time into hours"),
        dict(cap="Press Enter", formula=F1, filled=1, sel=0, sub="Ali: 9:00 AM to 5:30 PM = 8.5 hours"),
        dict(cap="Drag Down", formula=F1, filled="anim", sub="Format column D as Number"),
        dict(cap="Night Shift?", formula=F1, filled="all", sub="=MOD(C2-B2,1)*24 works past midnight")],
 lines=["How to calculate hours worked in Excel!",
        "Here are time in and time out. How many hours did each person work?",
        "In D2 type: equals, C2 minus B2, times twenty four.",
        "Press Enter. Nine AM to five thirty is eight and a half hours!",
        "Drag it down for everyone.",
        "Night shift? Use MOD, C2 minus B2, comma one, times twenty four.", END],
 thumb=dict(line1="HOURS WORKED", line2="IN 1 FORMULA", badge="EXCEL TRICK"),
 desc=["Calculate hours worked in Excel from Time In and Time Out: =(C2-B2)*24.",
       "Perfect for attendance sheets, timesheets and salary calculations.", "",
       "1️⃣ Time In in column B, Time Out in column C",
       "2️⃣ In D2 type =(C2-B2)*24",
       "3️⃣ Press Enter (9:00 AM to 5:30 PM = 8.5 hours)",
       "4️⃣ Drag the fill handle down (format column D as Number, not Time)",
       "5️⃣ Night shift past midnight: =MOD(C2-B2,1)*24"],
 hashtags="#shorts #excel #exceltips #timesheet #attendancesheet #microsoftexcel #excelnova",
 tags=["hours worked excel", "calculate hours in excel", "time in time out excel", "excel timesheet formula", "attendance sheet excel", "excel time formula", "microsoft excel", "excelnova"]))

V.append(dict(kind="list", slug="powerpoint-morph-transition", pl=PPT,
 title="Morph Transition in PowerPoint ✨ Smooth Animation in 5 Steps #shorts",
 accent=[255, 110, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["MORPH", "TRANSITION", "in PowerPoint"],
 tips=[["Ctrl + D", "Duplicate the Slide", "Same objects on both slides"], ["Move & Resize", "Change Slide Two", "Move, resize or recolor objects"],
       ["Transitions", "Choose Morph", "Slide two → Transitions → Morph"], ["Effect Options", "Pick the Effect", "Objects, Words or Characters"],
       ["F5", "Play the Show", "Watch it move smoothly"]],
 lines=["Make smooth animation in PowerPoint with Morph!",
        "One. Press control D to duplicate your slide.",
        "Two. On the new slide, move or resize the objects.",
        "Three. Select slide two, go to Transitions, and choose Morph.",
        "Four. In Effect Options, pick objects, words or characters.",
        "Five. Press F5 and watch it move smoothly.",
        "Try it in your next presentation, and subscribe to Excel Nova!"],
 outro=["Try it in", "your next slides!"],
 thumb=dict(line1="MORPH", line2="TRANSITION", badge="POWERPOINT", v_keys=["Morph"]),
 desc=["Make smooth animations in PowerPoint with the Morph transition — no animation panel needed (PowerPoint 2019, 2021 and Microsoft 365).", "",
       "1️⃣ Select the slide and press Ctrl + D to duplicate it",
       "2️⃣ On the second slide, move, resize or recolor the objects",
       "3️⃣ Select the second slide → Transitions → Morph",
       "4️⃣ Effect Options → Objects, Words or Characters",
       "5️⃣ Press F5 to play the slide show"],
 hashtags="#shorts #powerpoint #morph #powerpointtips #presentation #officetips #excelnova",
 tags=["morph transition powerpoint", "powerpoint morph", "powerpoint animation", "powerpoint tips", "smooth animation powerpoint", "microsoft powerpoint tutorial", "excelnova"]))

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags))


fix("fix-touchpad-not-working", "Laptop Touchpad Not Working? Try These 5 Fixes 🖱️ #shorts",
 ["TOUCHPAD", "NOT WORKING?", "5 fixes"],
 [["Fn + F-key", "Press the Touchpad Key", "The key with the touchpad icon"], ["Touchpad", "Turn It On in Settings", "Bluetooth & devices → Touchpad"],
  ["Mouse plugged in?", "Keep It On with a Mouse", "Touchpad settings → tick the box"], ["Update driver", "Update the Driver", "Device Manager → Mice"],
  ["Restart", "Restart the Laptop", "Fixes stuck drivers"]],
 ["Laptop touchpad not working? Try these five fixes!",
  "One. Press the function key with the touchpad icon.",
  "Two. Turn the touchpad on in Bluetooth and devices settings.",
  "Three. Allow the touchpad to stay on when a mouse is connected.",
  "Four. Update the driver in Device Manager, under mice.",
  "Five. Restart your laptop.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="TOUCHPAD", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Touchpad ON"]),
 ["Laptop touchpad not working on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Press the touchpad key (Fn + the F-key with the touchpad icon — it differs by laptop)",
  "2️⃣ Settings → Bluetooth & devices → Touchpad → turn Touchpad On",
  "3️⃣ In Touchpad settings, tick Leave touchpad on when a mouse is connected",
  "4️⃣ Device Manager → Mice and other pointing devices → right-click → Update driver",
  "5️⃣ Restart the laptop"],
 "#shorts #touchpad #laptop #windows11 #pcfix #windowstips #excelnova",
 ["touchpad not working", "laptop touchpad not working", "touchpad fix windows 11", "enable touchpad windows 11", "touchpad driver", "pc fix", "excelnova"],
 [0, 170, 255])

fix("fix-laptop-overheating", "Laptop Overheating? Try These 5 Fixes 🔥 #shorts",
 ["LAPTOP", "OVERHEATING?", "5 fixes"],
 [["Hard surface", "Use a Hard, Flat Surface", "Not a bed, pillow or lap"], ["Clean vents", "Clean the Air Vents", "Dust blocks the fan"],
  ["Ctrl + Shift + Esc", "Close Heavy Apps", "Task Manager → sort by CPU"], ["Power Mode", "Best Power Efficiency", "Settings → Power & battery"],
  ["Cooling pad", "Use a Cooling Pad", "Extra air under the laptop"]],
 ["Laptop overheating? Try these five fixes!",
  "One. Use it on a hard, flat surface, not a bed or pillow.",
  "Two. Clean the air vents. Dust blocks the fan.",
  "Three. Open Task Manager and close apps using too much CPU.",
  "Four. Set power mode to best power efficiency.",
  "Five. Use a cooling pad for extra air.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="LAPTOP", line2="OVERHEATING?", badge="5 FIXES", v_keys=["Clean Vents"]),
 ["Laptop overheating or getting too hot on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Use the laptop on a hard, flat surface — never on a bed, pillow or blanket",
  "2️⃣ Clean the air vents (turn it off first) — dust blocks the fan",
  "3️⃣ Ctrl + Shift + Esc → Task Manager → sort by CPU → End task on heavy apps you don't need",
  "4️⃣ Settings → System → Power & battery → Power mode → Best power efficiency",
  "5️⃣ Use a laptop cooling pad"],
 "#shorts #laptop #overheating #windows11 #pcfix #techtips #excelnova",
 ["laptop overheating", "laptop getting hot", "how to cool down laptop", "laptop fan noise", "high cpu usage fix", "pc fix", "excelnova"],
 [255, 90, 40], [255, 200, 0])

fix("fix-microphone-not-working", "Microphone Not Working on Windows? Try These 5 Fixes 🎤 #shorts",
 ["MIC", "NOT WORKING?", "5 fixes"],
 [["Privacy", "Allow Microphone Access", "Privacy & security → Microphone"], ["Input", "Pick the Right Mic", "Settings → System → Sound → Input"],
  ["Volume", "Raise Input Volume", "Sound → your mic → Input volume"], ["Mute switch", "Check Mute & Cable", "Headset mute button, plug it in again"],
  ["Update driver", "Update the Driver", "Device Manager → Audio inputs"]],
 ["Microphone not working on Windows? Try these five fixes!",
  "One. In privacy settings, allow apps to use the microphone.",
  "Two. In sound settings, pick the right input device.",
  "Three. Turn up the input volume.",
  "Four. Check the headset mute button and plug it in again.",
  "Five. Update the driver in Device Manager.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="MIC", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Mic Access ON"]),
 ["Microphone not working on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Settings → Privacy & security → Microphone → turn on Microphone access",
  "2️⃣ Settings → System → Sound → Input → choose the right microphone",
  "3️⃣ Click your microphone → raise the Input volume",
  "4️⃣ Check the headset mute button, then unplug and plug it in again",
  "5️⃣ Device Manager → Audio inputs and outputs → right-click → Update driver"],
 "#shorts #microphone #windows11 #pcfix #windowstips #techtips #excelnova",
 ["microphone not working", "mic not working windows 11", "microphone access windows", "headset mic not working", "fix microphone windows 10", "pc fix", "excelnova"],
 [170, 90, 255], [255, 200, 0])

fix("fix-camera-not-working", "Laptop Camera Not Working? Try These 5 Fixes 📷 #shorts",
 ["CAMERA", "NOT WORKING?", "5 fixes"],
 [["Shutter", "Open the Privacy Shutter", "Or press the camera key"], ["Privacy", "Allow Camera Access", "Privacy & security → Camera"],
  ["One app", "Close Other Apps", "Only one app can use it"], ["Update driver", "Update the Driver", "Device Manager → Cameras"],
  ["Restart", "Restart the Laptop", "Fixes a stuck camera"]],
 ["Laptop camera not working? Try these five fixes!",
  "One. Open the privacy shutter, or press the camera key.",
  "Two. In privacy settings, allow camera access.",
  "Three. Close other apps. Only one app can use the camera.",
  "Four. Update the driver in Device Manager, under cameras.",
  "Five. Restart your laptop.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="CAMERA", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Camera Access ON"]),
 ["Laptop camera or webcam not working on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Slide open the camera privacy shutter, or press the camera key (some laptops)",
  "2️⃣ Settings → Privacy & security → Camera → turn on Camera access",
  "3️⃣ Close other apps — only one app can use the camera at a time",
  "4️⃣ Device Manager → Cameras → right-click → Update driver",
  "5️⃣ Restart the laptop"],
 "#shorts #webcam #camera #windows11 #pcfix #windowstips #excelnova",
 ["laptop camera not working", "webcam not working windows 11", "camera access windows", "fix webcam", "camera privacy settings", "pc fix", "excelnova"],
 [0, 210, 200], [255, 200, 0])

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
