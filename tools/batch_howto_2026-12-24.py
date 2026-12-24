# ExcelNova daily batch 2026-12-24 — viral plan: Computer Tips & Tricks 4, PowerPoint 1, rotating 1 (Word: next after Excel).
# No backlog: 6 new — 4 PC fixes, 1 PowerPoint how-to, 1 Word how-to.
# Voice A/B test (rule 34, even date → owner voice on upload positions 1,3,5): upload order = order of V below; "voice" key per video.
# No Excel Short today; the next Excel Short goes Kokoro (12-23's was owner voice).
# Music: lo-fi bed from tools/music.py (rule 35) for every Short.
# usage: python3 batch_howto_2026-12-24.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; DATE = "2026-12-24"
WRD = ("Microsoft Word tutorials", "PLR8wZHwACII4"); PPT = ("Microsoft PowerPoint tutorials", "PLWacXjacei-A"); CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
END = "Save this, and subscribe to Excel Nova for daily Excel tricks!"
OUTRO = ["Save this", "for later!"]
V = []

def fix(slug, title, intro, tips, lines, th, desc, hashtags, tags, accent, voice, accent2=[255, 80, 80]):
    V.append(dict(kind="list", slug=slug, pl=CTT, title=title, accent=accent, accent2=accent2, thumb_first=True,
                  intro=intro, tips=tips, lines=lines, outro=["Which fix", "worked for you?"], thumb=th, desc=desc,
                  hashtags=hashtags, tags=tags, voice=voice))

# 1) owner voice
fix("fix-start-menu-not-working", "Start Menu Not Working on Windows 11? Try These 5 Fixes 🪟 #shorts",
 ["START MENU", "NOT WORKING?", "5 fixes"],
 [["Task Manager", "Restart Explorer", "Windows Explorer → Restart"], ["Sign out", "Sign Out and Back In", "Ctrl + Alt + Del → Sign out"],
  ["Win + I", "Install Windows Updates", "Settings → Windows Update"], ["sfc /scannow", "Repair System Files", "Run as administrator"],
  ["DISM", "Run DISM Restore Health", "Fixes the Windows image"]],
 ["Start menu not working? Try these five fixes!",
  "One. In Task Manager, restart Windows Explorer.",
  "Two. Sign out, and sign back in.",
  "Three. Press Windows I, and install Windows updates.",
  "Four. Run S F C scan now as admin.",
  "Five. Then run DISM restore health.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="START MENU", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Restart Explorer"]),
 ["Start Menu not opening or not working on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Ctrl + Shift + Esc → Task Manager → right-click Windows Explorer → Restart",
  "2️⃣ Ctrl + Alt + Del → Sign out, then sign back in",
  "3️⃣ Press Win + I → Windows Update → Check for updates → install and restart",
  "4️⃣ Task Manager → Run new task → type cmd → tick \"Create this task with administrative privileges\" → sfc /scannow",
  "5️⃣ In the same window: DISM /Online /Cleanup-Image /RestoreHealth → restart"],
 "#shorts #startmenu #windows11 #pcfix #windowstips #techtips #excelnova",
 ["start menu not working", "start menu not opening windows 11", "windows 11 start button not working", "restart windows explorer", "pc fix", "excelnova"],
 [0, 150, 255], "owner")

# 2) kokoro — PowerPoint
V.append(dict(kind="list", slug="powerpoint-save-as-video", pl=PPT,
 title="Save PowerPoint as Video 🎬 Convert PPT to MP4 in 5 Steps #shorts",
 accent=[255, 110, 60], accent2=[255, 200, 0], thumb_first=True,
 intro=["PPT TO", "VIDEO", "in PowerPoint"],
 tips=[["File", "File → Export", "Top-left menu"], ["Create a Video", "Click Create a Video", "Right side of Export"],
       ["1080p", "Pick Full HD (1080p)", "Quality drop-down"], ["05.00", "Set Seconds per Slide", "Default is 5 seconds"],
       ["MP4", "Create Video → MP4", "Choose a folder → Save"]],
 lines=["Turn your PowerPoint into a video!",
        "One. Click File, then Export.",
        "Two. Choose create a video.",
        "Three. Pick Full HD, ten eighty p.",
        "Four. Set the seconds for each slide.",
        "Five. Click create video, and save it as M P 4.",
        "Try it with your next presentation, and subscribe to Excel Nova!"],
 outro=["Try it with", "your next slides!"],
 thumb=dict(line1="PPT TO", line2="VIDEO", badge="POWERPOINT", v_keys=["Create a Video"]),
 desc=["Save a PowerPoint presentation as a video (MP4) in 5 easy steps — share it on YouTube, WhatsApp or email.", "",
       "1️⃣ File → Export",
       "2️⃣ Click Create a Video",
       "3️⃣ Choose the quality: Full HD (1080p)",
       "4️⃣ Set \"Seconds spent on each slide\" (default 05.00) — or use recorded timings",
       "5️⃣ Click Create Video → pick a folder → Save as type MPEG-4 Video (.mp4) → Save",
       "",
       "Works in PowerPoint 2016, 2019, 2021 and Microsoft 365."],
 hashtags="#shorts #powerpoint #ppttovideo #powerpointtips #presentation #officetips #excelnova",
 tags=["save powerpoint as video", "convert ppt to mp4", "powerpoint to video", "export powerpoint video", "microsoft powerpoint tutorial", "excelnova"],
 voice="kokoro"))

# 3) owner voice
fix("fix-headphones-not-working", "Headphones Not Working on Windows? Try These 5 Fixes 🎧 #shorts",
 ["HEADPHONES", "NOT WORKING?", "5 fixes"],
 [["Win + Ctrl + V", "Pick the Right Output", "Choose your headphones"], ["Replug", "Replug & Check Volume", "Try another port too"],
  ["Troubleshoot", "Run the Sound Troubleshooter", "Settings → Sound"], ["Enhancements", "Turn Off Enhancements", "Device properties → Off"],
  ["Driver", "Reinstall the Audio Driver", "Device Manager → Sound"]],
 ["Headphones not working on Windows? Try these five fixes!",
  "One. Press Windows, control, V, and pick your headphones.",
  "Two. Unplug and replug them, and check the volume.",
  "Three. In sound settings, run the troubleshooter.",
  "Four. Turn off audio enhancements.",
  "Five. In Device Manager, reinstall the audio driver.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="HEADPHONES", line2="NOT WORKING?", badge="5 FIXES", v_keys=["Win + Ctrl + V"]),
 ["Headphones or earphones not working on Windows 11 or Windows 10 (no sound in headphones)? Try these 5 quick fixes.", "",
  "1️⃣ Press Win + Ctrl + V (Windows 11) or click the speaker icon → choose your headphones as the output",
  "2️⃣ Unplug and plug them back in, try another port, and check the volume isn't muted",
  "3️⃣ Settings → System → Sound → Troubleshoot common sound problems → Output devices",
  "4️⃣ Settings → System → Sound → your headphones → Audio enhancements → Off",
  "5️⃣ Device Manager → Sound, video and game controllers → right-click your audio device → Uninstall device → restart"],
 "#shorts #headphones #nosound #windows11 #pcfix #techtips #excelnova",
 ["headphones not working windows 11", "earphones not working on laptop", "no sound in headphones", "headphones not detected", "pc fix", "excelnova"],
 [180, 90, 255], "owner")

# 4) kokoro — Word
V.append(dict(kind="list", slug="word-add-page-numbers", pl=WRD,
 title="Add Page Numbers in Word 🔢 Skip the First Page (Easy) #shorts",
 accent=[40, 120, 255], accent2=[255, 200, 0], thumb_first=True,
 intro=["PAGE", "NUMBERS", "in Word"],
 tips=[["Insert", "Click the Insert Tab", "Top menu"], ["Page Number", "Click Page Number", "Header & Footer group"],
       ["Bottom", "Bottom of Page", "Pick a style"], ["First page", "Different First Page", "Skip the cover page"],
       ["Close", "Close Header & Footer", "Or double-click the page"]],
 lines=["Add page numbers in Word!",
        "One. Click the insert tab.",
        "Two. Click page number.",
        "Three. Choose bottom of page, and pick a style.",
        "Four. Tick different first page to skip the cover.",
        "Five. Close header and footer. Done!",
        "Try it now, and subscribe to Excel Nova!"],
 outro=["Try it", "right now!"],
 thumb=dict(line1="PAGE", line2="NUMBERS", badge="WORD TRICK", v_keys=["Page Number"]),
 desc=["Add page numbers in Microsoft Word in 5 easy steps — and skip the number on the cover page.", "",
       "1️⃣ Click the Insert tab",
       "2️⃣ Header & Footer group → Page Number",
       "3️⃣ Bottom of Page → pick a style (e.g. Plain Number 2 = center)",
       "4️⃣ Header & Footer tab → tick Different First Page (no number on the cover)",
       "5️⃣ Click Close Header and Footer (or double-click the page)",
       "",
       "Tip: Page Number → Format Page Numbers → Start at, to choose the first number."],
 hashtags="#shorts #word #pagenumbers #wordtips #microsoftword #officetips #excelnova",
 tags=["page numbers in word", "add page numbers word", "word page number skip first page", "different first page word", "microsoft word tutorial", "excelnova"],
 voice="kokoro"))

# 5) owner voice
fix("fix-keyboard-typing-wrong-characters", "Keyboard Typing Wrong Characters? Try These 5 Fixes ⌨️ #shorts",
 ["KEYBOARD", "TYPING WRONG?", "5 fixes"],
 [["Win + Space", "Switch Keyboard Layout", "Or press Alt + Shift"], ["Num Lock", "Turn Off Num Lock", "Letters typing numbers?"],
  ["Language", "Remove Extra Keyboards", "Time & language settings"], ["Sticky Keys", "Turn Off Sticky Keys", "Accessibility → Keyboard"],
  ["Driver", "Reinstall Keyboard Driver", "Device Manager → Keyboards"]],
 ["Keyboard typing wrong characters? Try these five fixes!",
  "One. Press Windows space to switch the keyboard layout.",
  "Two. Letters typing numbers? Turn off num lock.",
  "Three. In language settings, remove extra keyboards.",
  "Four. Turn off sticky keys and filter keys.",
  "Five. In Device Manager, reinstall the keyboard driver.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="KEYBOARD", line2="TYPING WRONG?", badge="5 FIXES", v_keys=["Win + Space"]),
 ["Keyboard typing wrong characters on Windows 11 or Windows 10 (@ and \" swapped, letters typing numbers, wrong language)? Try these 5 quick fixes.", "",
  "1️⃣ Press Win + Space (or Alt + Shift) to switch to the right keyboard layout",
  "2️⃣ Laptop letters typing numbers? Press Num Lock (or Fn + Num Lock) to turn it off",
  "3️⃣ Settings → Time & language → Language & region → your language → Language options → remove keyboards you don't use",
  "4️⃣ Settings → Accessibility → Keyboard → turn off Sticky keys and Filter keys",
  "5️⃣ Device Manager → Keyboards → right-click your keyboard → Uninstall device → restart"],
 "#shorts #keyboard #windows11 #pcfix #windowstips #techtips #excelnova",
 ["keyboard typing wrong characters", "keyboard typing wrong letters", "laptop keyboard typing numbers instead of letters", "change keyboard layout windows 11", "pc fix", "excelnova"],
 [255, 160, 0], "owner")

# 6) kokoro
fix("fix-wifi-not-showing", "Wi-Fi Option Not Showing on Windows? Try These 5 Fixes 📡 #shorts",
 ["WI-FI", "NOT SHOWING?", "5 fixes"],
 [["Win + A", "Turn Off Airplane Mode", "Quick Settings"], ["Fn", "Check the Wi-Fi Key", "Fn + the Wi-Fi key"],
  ["ncpa.cpl", "Enable the Wi-Fi Adapter", "Win + R → ncpa.cpl"], ["Driver", "Reinstall the Wi-Fi Driver", "Device Manager → Network adapters"],
  ["Reset", "Network Reset", "Advanced network settings"]],
 ["Wi-Fi option not showing? Try these five fixes!",
  "One. Press Windows A, and turn off airplane mode.",
  "Two. On a laptop, press the Wi-Fi key with F N.",
  "Three. Open N C P A dot C P L, and enable the Wi-Fi adapter.",
  "Four. In Device Manager, reinstall the Wi-Fi driver.",
  "Five. Run a network reset in settings.",
  "Which fix worked for you? Comment below, and subscribe to Excel Nova!"],
 dict(line1="WI-FI", line2="NOT SHOWING?", badge="5 FIXES", v_keys=["ncpa.cpl"]),
 ["Wi-Fi option missing or not showing on Windows 11 or Windows 10? Try these 5 quick fixes.", "",
  "1️⃣ Press Win + A (Quick Settings) → turn off Airplane mode",
  "2️⃣ Laptop: press the Wi-Fi key (often Fn + F2, F5 or F12) or the Wi-Fi switch",
  "3️⃣ Win + R → type ncpa.cpl → Enter → right-click Wi-Fi → Enable",
  "4️⃣ Device Manager → Network adapters → right-click the Wi-Fi adapter → Uninstall device → restart (Windows reinstalls it)",
  "5️⃣ Settings → Network & internet → Advanced network settings → Network reset → Reset now"],
 "#shorts #wifi #windows11 #pcfix #wifinotshowing #techtips #excelnova",
 ["wifi not showing windows 11", "wifi option missing", "wifi icon not showing laptop", "wifi adapter missing", "pc fix", "excelnova"],
 [0, 200, 120], "kokoro")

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
