#!/usr/bin/env python3
"""Copy a rendered batch into the repo and update the upload plan, CLAUDE.md log and PUBLISH_NOW.md.
Usage: python3 tools/save_batch.py <batch_dir with meta.json> <YYYY-MM-DD>"""
import json, shutil, os, sys
B, D = sys.argv[1], sys.argv[2]
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PL = {"PLAeqGajIjBrA": ("Computer", "💻 Computer Tips & Tricks"), "PLeoZ6PU0o1iE": ("Excel", "📊 Microsoft Excel Tutorials"),
      "PLFb9ZULlSg2g": ("Word & PowerPoint", "📝 Microsoft Word & PowerPoint"), "PLRvjyjR2nRFo": ("Windows", "🖥️ Windows Tips & Tricks"),
      "PLDD9JdHkwvtw": ("Internet", "🌐 Internet Tips & Digital Skills"), "PLYYb7paPDo7Y": ("AI Tools", "🤖 AI Tools & ChatGPT Tutorials"),
      "PLH1vs6aliHIQ": ("Software", "⚙️ Software Tips & Installation Guides"), "PLV2Ae3zsyxfw": ("Canva", "🎨 Graphic Design & Canva Tutorials"),
      # ExcelNova (from 2026-12-13)
      "PLM9782FyPzxw": ("Excel, Word & PowerPoint Tips", "Excel, Word & PowerPoint Tips"), "PLcC74oyr1w_I": ("Computer Fix", "Computer Fix"),
      "PLLixvGopgLnE": ("Tricks and Tips", "Tricks and Tips")}
EN = {"PLM9782FyPzxw", "PLcC74oyr1w_I", "PLLixvGopgLnE"}
plan = json.load(open(f"{R}/tools/upload_plan_2026-12.json"))
log = open(f"{R}/CLAUDE.md").read()
rows = []
norm = lambda t: t.replace("|", "¦")  # titles may contain | (breaks the log table)
def yt_safe(t):  # YouTube rejects < and > in descriptions
    t = t.replace("Shift + > — Speed Up (Shift + < slows down)", "Shift + . — Speed Up (Shift + , slows down)")
    return t.replace(" > ", " → ").replace("<", "‹").replace(">", "›")
for m in json.load(open(f"{B}/meta.json")):
    m["description"] = yt_safe(m["description"])
    s = m["slug"]; rd = f"shorts/{D}-{s}"; d = f"{R}/{rd}"; os.makedirs(d, exist_ok=True)
    for f in [f"{s}.mp4", f"{s}_thumbnail.jpg", "config.json"]: shutil.copy(f"{B}/{s}/{f}", d)
    c = json.load(open(f"{d}/config.json"))
    c.update(vo_dir=".", work_dir=".", out=f"{s}.mp4", thumb_v_out=f"{s}_thumbnail.jpg")
    json.dump(c, open(f"{d}/config.json", "w"), indent=1, ensure_ascii=False)
    open(f"{d}/details.md", "w").write(f"# {m['title']}\n\nPlaylist: {m['playlist']}\n\n{m['description']}\n\nTags: {', '.join(m['tags'])}\n")
    for p in plan:
        if p["slug"] == s: p["description"] = m["description"]
    if not any(p["slug"] == s for p in plan):
        plan.append(dict(m, repo_dir=rd, due_utc=f"{D}T13:00:00Z", due_riyadh=f"{D}T16:00:00+03:00"))
    if norm(m["title"]) not in log:
        rows.append(f"| {D} | {norm(m['title'])} | ⏳ pending upload (Zapier limit) | {PL[m['playlist']][0]} | — |")
json.dump(plan, open(f"{R}/tools/upload_plan_2026-12.json", "w"), ensure_ascii=False, indent=1)
if rows:
    last = [l for l in log.split("\n") if l.startswith("| 2026-")][-1]
    log = log.replace(last, last + "\n" + "\n".join(rows), 1); open(f"{R}/CLAUDE.md", "w").write(log)
# rebuild the manual upload sheet from everything still pending
pend = [l for l in log.split("\n") if "⏳ pending upload" in l]
items = [p for p in plan if p["playlist"] in EN and any(f"| {norm(p['title'])} |" in l for l in pend)]
raw = "https://raw.githubusercontent.com/techxnexora3-jpg/youtube/main/"
o = [f"# Publish now — manual upload sheet\n\n{len(items)} videos waiting because Zapier's YouTube upload only allows about 5 a day. For each one in YouTube Studio: Create → Upload → video link below (download first) → paste title, description, tags → Category: Education → Not made for kids → set thumbnail → add to playlist → Public.\n\nTell Claude which ones you uploaded so it doesn't upload them twice.\n"]
for i, p in enumerate(items, 1):
    o.append(f"## {i}. {p['title']}\n\n- **Video:** {raw}{p['repo_dir']}/{p['slug']}.mp4\n- **Thumbnail:** {raw}{p['repo_dir']}/{p['slug']}_thumbnail.jpg\n- **Playlist:** {PL[p['playlist']][1]}\n- **Tags:** {', '.join(p['tags'])}\n\n**Description:**\n\n```\n{p['description']}\n```\n")
open(f"{R}/PUBLISH_NOW.md", "w").write("\n".join(o))
print(f"saved {len(rows)} new; plan {len(plan)}; pending {len(items)}")
