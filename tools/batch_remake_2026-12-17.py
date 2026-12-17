# ExcelNova remake of the NEXORATECHX hit "5 Windows Shortcuts You're NOT Using" (litElF68U0M, 1.2K views).
# Owner 2026-12-17 asked for this one on ExcelNova (exception to rule 27). Same 5 shortcuts, ExcelNova branding.
# usage: python3 batch_remake_2026-12-17.py <work_root>
import json, os, sys
ROOT = sys.argv[1]; CTT = ("Computer Tips & Tricks", "PLLixvGopgLnE")
v = dict(kind="list", slug="windows-shortcuts-not-using", pl=CTT,
 title="5 Windows Shortcuts You're NOT Using 🔥 Win + V, Win + Shift + S #shorts",
 accent=[0, 200, 255], accent2=[255, 60, 160], thumb_first=True,
 intro=["5 WINDOWS", "SHORTCUTS", "you're probably not using"],
 tips=[["Win + V", "Clipboard History", "Paste anything you copied earlier"], ["Win + Shift + S", "Instant Screenshot", "Snip any part of your screen"],
       ["Ctrl + Shift + T", "Reopen Closed Tab", "Brings back the tab you just closed"], ["Win + .", "Emoji Panel", "Emojis & symbols in any app"],
       ["Win + L", "Lock Your PC", "One tap before you walk away"]],
 lines=["Five Windows shortcuts you're probably not using!",
        "One. Windows V opens your clipboard history.",
        "Two. Windows Shift S takes an instant screenshot.",
        "Three. Control Shift T reopens a closed browser tab.",
        "Four. Windows dot opens the emoji panel.",
        "Five. Windows L locks your PC in one tap.",
        "Which one was new to you? Comment below, and subscribe to Excel Nova!"],
 outro=["Which one", "was new to you?"],
 thumb=dict(line1="5 WINDOWS", line2="SHORTCUTS", badge="YOU'RE NOT USING", v_keys=["Win + V", "Win + Shift + S"]),
 desc=["5 Windows shortcuts you're probably not using — work faster on Windows 10 and Windows 11 in 30 seconds.", "",
       "1️⃣ Win + V — Clipboard History (paste anything you copied earlier)",
       "2️⃣ Win + Shift + S — Instant Screenshot (snip any part of your screen)",
       "3️⃣ Ctrl + Shift + T — Reopen Closed Tab (Chrome, Edge, Firefox)",
       "4️⃣ Win + . — Emoji Panel (emojis & symbols in any app 😎)",
       "5️⃣ Win + L — Lock Your PC (one tap before you walk away)"],
 hashtags="#shorts #windows11 #keyboardshortcuts #windowstips #pctips #techtips #excelnova",
 tags=["windows shortcuts", "windows 11 shortcuts", "keyboard shortcuts", "clipboard history", "win shift s screenshot", "windows tips", "pc tips", "excelnova"])
d = os.path.join(ROOT, v["slug"]); os.makedirs(d + "/vo", exist_ok=True)
v.update(work_dir=d, vo_dir=d + "/vo", out=f"{d}/{v['slug']}.mp4", thumb_v_out=f"{d}/{v['slug']}_thumbnail.jpg")
name, pid = v["pl"]
desc = "\n".join(v["desc"]) + "\n\n💬 Which one was new to you? Tell me in the comments!\n🔔 Subscribe to ExcelNova for daily Excel, Office & PC tips!\n" \
       + f"▶ More {name}: https://www.youtube.com/playlist?list={pid}\n\n" + v["hashtags"]
assert "<" not in desc and ">" not in desc
v["description"] = desc; v["playlist"] = pid
json.dump(v, open(d + "/config.json", "w"), ensure_ascii=False, indent=1)
open(d + "/details.md", "w").write(f"# {v['title']}\n\nPlaylist: {pid}\n\n{desc}\n\nTags: {', '.join(v['tags'])}\n")
print(d)
