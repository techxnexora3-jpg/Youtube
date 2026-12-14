#!/usr/bin/env python3
"""Pick today's uploads by playlist rotation (owner's rule 20).
Reads the CLAUDE.md log; picks first the playlists that waited longest since their last upload
(then the one with fewest videos) that still have a pending video (max one per playlist per day),
taking that playlist's oldest pending video. Usage: python3 tools/next_uploads.py [N]"""
import json, sys, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
NAMES = {"PLM9782FyPzxw": "Excel", "PLR8wZHwACII4": "Word", "PLWacXjacei-A": "PowerPoint", "PLcC74oyr1w_I": "Office", "PLLixvGopgLnE": "Computer Tips & Tricks"}  # ExcelNova, 5 playlists (2026-12-14)
rows = [l for l in open(f"{R}/CLAUDE.md").read().split("\n") if l.startswith("| 2026-")]
import re
count = {n: 0 for n in NAMES.values()}
last = {n: "0000-00-00" for n in NAMES.values()}  # date each playlist last got a video
pending_titles = set()
for l in rows:
    c = [x.strip() for x in l.strip("|").split("|")]
    if "pending upload" in c[2]:
        pending_titles.add(c[1]); continue
    m = re.search(r"Public (\d{4}-\d\d-\d\d)", c[2]); d = m.group(1) if m else min(c[0][:10], "2026-12-07")  # older rows show planned slots; all were live by 12-07
    for p in ([c[3]] if c[3] in count else c[3].split(",")):
        p = p.strip()
        if p in count: count[p] += 1; last[p] = max(last[p], d)
plan = json.load(open(f"{R}/tools/upload_plan_2026-12.json"))
queue = {n: [e for e in plan if NAMES.get(e["playlist"]) == n and e["title"].replace("|", "¦") in pending_titles] for n in count}
picks = []
order = list(NAMES.values())
used = set()  # at most one video per playlist per day, until every playlist with pending videos had one
while len(picks) < N and any(queue.values()):
    cand = [n for n in order if queue[n] and n not in used] or [n for n in order if queue[n]]
    if not [n for n in order if queue[n] and n not in used]: used.clear()
    n = min(cand, key=lambda n: (last[n], count[n], order.index(n)))
    picks.append(queue[n].pop(0)); count[n] += 1; used.add(n)
for e in picks:
    print(f"{NAMES[e['playlist']]:<30} {e['slug']}")
