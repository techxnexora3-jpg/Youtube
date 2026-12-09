#!/usr/bin/env python3
"""Pick today's uploads by playlist rotation (owner's rule 20).
Counts published videos per playlist from the CLAUDE.md log, then repeatedly picks the
playlist with the fewest videos that still has a pending video (max one per playlist per day),
taking that playlist's oldest pending video. Usage: python3 tools/next_uploads.py [N]"""
import json, sys, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
NAMES = {"PLAeqGajIjBrA": "Computer", "PLeoZ6PU0o1iE": "Excel", "PLFb9ZULlSg2g": "Word & PowerPoint",
         "PLRvjyjR2nRFo": "Windows", "PLDD9JdHkwvtw": "Internet", "PLYYb7paPDo7Y": "AI Tools",
         "PLH1vs6aliHIQ": "Software", "PLV2Ae3zsyxfw": "Canva"}
rows = [l for l in open(f"{R}/CLAUDE.md").read().split("\n") if l.startswith("| 2026-")]
count = {n: 0 for n in NAMES.values()}
pending_titles = set()
for l in rows:
    c = [x.strip() for x in l.strip("|").split("|")]
    if "pending upload" in c[2]:
        pending_titles.add(c[1]); continue
    for p in c[3].split(","):
        p = p.strip()
        if p in count: count[p] += 1
plan = json.load(open(f"{R}/tools/upload_plan_2026-12.json"))
queue = {n: [e for e in plan if NAMES[e["playlist"]] == n and e["title"] in pending_titles] for n in count}
picks = []
order = list(NAMES.values())
used = set()  # at most one video per playlist per day, until every playlist with pending videos had one
while len(picks) < N and any(queue.values()):
    cand = [n for n in order if queue[n] and n not in used] or [n for n in order if queue[n]]
    if not [n for n in order if queue[n] and n not in used]: used.clear()
    n = min(cand, key=lambda n: (count[n], order.index(n)))
    picks.append(queue[n].pop(0)); count[n] += 1; used.add(n)
for e in picks:
    print(f"{NAMES[e['playlist']]:<18} {e['slug']}")
