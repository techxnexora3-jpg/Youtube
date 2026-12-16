#!/usr/bin/env python3
"""ExcelNova viral engine: turn YouTube Analytics data into tomorrow's topic plan.

Input : the newest data/analytics/*_last28d.json (and *_last7d.json if present) —
        rows of [video, views, estimatedMinutesWatched, averageViewPercentage, likes, subscribersGained]
        from youtubeAnalytics reports (ids=channel==MINE, dimensions=video, sort=-views).
Titles: tools/seo_2026-12-13/new_meta.json + data/analytics/titles_extra.json (new uploads: {id: [title, playlist]}).
Output: data/viral_plan.json + data/VIRAL_REPORT.md

Usage : python3 tools/viral/analyze.py [videos_per_day]   (default 6)
"""
import glob, json, math, os, re, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
PER_DAY = int(sys.argv[1]) if len(sys.argv) > 1 else 6
PL = {"X": "Excel", "W": "Word", "P": "PowerPoint", "O": "Office", "C": "Computer Tips & Tricks"}

# topic clusters (first match wins) — what the video is about
CLUSTERS = [
    ("date & time formulas", r"\b(date|day|time|hours?|minutes?|seconds?|age|month|year|timesheet|work hours)\b"),
    ("salary / attendance / business sheets", r"salary|payroll|attendance|invoice|tracker|template|dashboard|inventory|budget|shipment|project"),
    ("percentage & math formulas", r"percent|subtract|sum\b|sumif|average|count|running total|multiply|divide|math"),
    ("lookup formulas", r"lookup|xlookup|vlookup|index|match"),
    ("data tools (dropdown, duplicates, filter, sort)", r"dropdown|duplicate|filter|sort|validation|unique|flash fill|clean|text"),
    ("charts & visuals", r"chart|graph|rept|conditional format|sparkline"),
    ("shortcut lists", r"shortcut|ctrl|alt\b|keys?\b|keyboard|function keys|f1"),
    ("IF / logic formulas", r"\bif\b|\bifs\b|grade|pass|fail|\band\b|\bor\b"),
    ("courses / lectures", r"lecture|course|tutorial|full"),
]

def cluster(title):
    t = title.lower()
    for name, rx in CLUSTERS:
        if re.search(rx, t):
            return name
    return "other"

def fmt(title):
    """Single-task how-to ('Convert Hours to Minutes in Excel') vs numbered list ('30 Excel Formulas')."""
    return "list" if re.search(r"shortcut", title, re.I) or re.match(r"^\s*(top\s*)?\d+\+?\s", title, re.I) or re.search(r"\b\d{2}\+?\s+(excel|word|ms|shortcut|formula|essential|powerful)", title, re.I) else "single how-to"

def load_titles():
    t = {}
    nm = json.load(open("tools/seo_2026-12-13/new_meta.json"))
    nm = nm if isinstance(nm, dict) else {x["id"]: x for x in nm}
    try:
        sys.path.insert(0, "tools/thumb_redesign"); from specs import S
    except Exception:
        S = {}
    for i, v in nm.items():
        g = S.get(i, ("X",))[0]
        t[i] = (v["snippet"]["title"], {"X": "Excel", "W": "Word", "O": "Office", "P": "Computer Tips & Tricks"}.get(g, "Excel"))
    ex = "data/analytics/titles_extra.json"
    if os.path.exists(ex):
        ids = {"PLM9782FyPzxw": "Excel", "PLR8wZHwACII4": "Word", "PLWacXjacei-A": "PowerPoint", "PLcC74oyr1w_I": "Office", "PLLixvGopgLnE": "Computer Tips & Tricks"}
        t.update({k: (v[0], ids.get(v[1], v[1])) for k, v in json.load(open(ex)).items()})  # playlist may be stored as ID or name
    return t

def latest(pattern):
    fs = sorted(glob.glob(pattern))
    return json.load(open(fs[-1])) if fs else None

def main():
    titles = load_titles()
    d28 = latest("data/analytics/*_last28d.json")
    d7 = latest("data/analytics/*_last7d.json")
    rows = {r[0]: r for r in d28["rows"]}
    recent = {r[0]: r[1] for r in d7["rows"]} if d7 else {}

    vids = []
    for i, r in rows.items():
        if i not in titles:
            continue
        title, pl = titles[i]
        views, mins, avp, likes, subs = r[1], r[2], r[3], max(r[4], 0), max(r[5], 0)
        # score: reach (log views) × retention + engagement; recent 7-day views weigh double (momentum)
        mom = recent.get(i, 0)
        score = math.log1p(views + 2 * mom) * (0.6 + min(avp, 200) / 250) + likes * 0.15 + subs * 1.5
        vids.append(dict(id=i, title=title, playlist=pl, cluster=cluster(title), format=fmt(title),
                         views=views, views7=mom, avp=avp, likes=likes, subs=subs, score=round(score, 2)))
    vids.sort(key=lambda v: -v["score"])

    def agg(key):
        a = defaultdict(lambda: dict(n=0, views=0, score=0.0))
        for v in vids:
            s = a[v[key]]; s["n"] += 1; s["views"] += v["views"]; s["score"] += v["score"]
        gv = sum(v["views"] for v in vids) / max(len(vids), 1); gs = sum(v["score"] for v in vids) / max(len(vids), 1)
        K = 8  # small groups are pulled toward the channel average (a few lucky videos don't win the plan)
        for s in a.values():
            s["avg_views"] = round(s["views"] / s["n"], 1)
            s["adj_views"] = round((s["views"] + K * gv) / (s["n"] + K), 1)
            s["avg_score"] = round((s["score"] + K * gs) / (s["n"] + K), 2)
        return dict(sorted(a.items(), key=lambda kv: -kv[1]["avg_score"]))

    by_pl, by_cl, by_fmt = agg("playlist"), agg("cluster"), agg("format")

    # daily slots: every playlist keeps a presence over the week, but most slots go to what works.
    # weight = avg_score^2 of the playlist; Excel usually wins. At least 1 slot/day rotates to a non-top playlist.
    names = ["Excel", "Word", "PowerPoint", "Office", "Computer Tips & Tricks"]
    gv = sum(v["views"] for v in vids) / max(len(vids), 1)
    w = {p: by_pl[p]["adj_views"] if p in by_pl else gv * 0.8 for p in names}   # untested playlist = explore
    top = max(w, key=w.get)
    slots = {p: 0 for p in names}
    slots[top] = max(1, PER_DAY - 2)
    others = sorted([p for p in names if p != top], key=lambda p: -w[p])
    slots[others[0]] += 1                      # best non-top playlist
    slots["(rotating)"] = 1                    # one slot rotates through the remaining playlists day by day
    rotation = others[1:]

    good_clusters = [c for c, s in by_cl.items() if c not in ("courses / lectures", "other") and s["n"] >= 2][:5]
    winners = [v for v in vids if v["format"] == "single how-to"][:8]

    plan = dict(
        generated_from=d28.get("window"), videos_per_day=PER_DAY,
        slots_per_playlist=slots, rotation_order=rotation,
        best_format=next(iter(by_fmt)), format_stats=by_fmt,
        hot_clusters=good_clusters, cluster_stats=by_cl, playlist_stats=by_pl,
        make_more_like=[dict(id=v["id"], title=v["title"], views=v["views"], retention=v["avp"]) for v in winners],
        rules=[
            "Prefer ONE practical task per Short ('How to X in Excel') over numbered shortcut lists — single how-tos get far more views.",
            "Pick topics from hot_clusters; make sequels/variants of make_more_like (same problem, different case; next step; common mistake).",
            "Title pattern of winners: '<Task> in Excel <emoji> <Easy/Automatic> <Formula/Trick>' — task keyword first.",
            "Hook in first 2 s: show the finished result, then 'here's the formula'.",
            "Never repeat an existing title; check the CLAUDE.md log and new_meta.json.",
        ],
    )
    os.makedirs("data", exist_ok=True)
    json.dump(plan, open("data/viral_plan.json", "w"), indent=1, ensure_ascii=False)

    L = [f"# ExcelNova viral report — data {d28.get('window')}", "",
         f"**Videos per day:** {PER_DAY} → " + ", ".join(f"{p}: {n}" for p, n in slots.items() if n) +
         f" (rotating slot order: {', '.join(rotation)})", "",
         "## What works (avg per video)", "", "| Group | Videos | Avg views | Score |", "|---|---|---|---|"]
    for name, st in [("Format: " + k, v) for k, v in by_fmt.items()] + [("Playlist: " + k, v) for k, v in by_pl.items()] + [("Topic: " + k, v) for k, v in by_cl.items()]:
        L.append(f"| {name} | {st['n']} | {st['avg_views']} | {st['avg_score']} |")
    L += ["", "## Top 15 videos (make more like these)", "", "| Views 28d | Retention % | Title | Topic | Format |", "|---|---|---|---|---|"]
    for v in vids[:15]:
        L.append(f"| {v['views']} | {v['avp']:.0f} | {v['title'][:70].replace('|', '¦')} | {v['cluster']} | {v['format']} |")
    L += ["", "## Rules for tomorrow's topics", ""] + [f"- {r}" for r in plan["rules"]]
    open("data/VIRAL_REPORT.md", "w").write("\n".join(L) + "\n")
    print("\n".join(L[:6])); print("hot:", good_clusters); print("format:", {k: v["avg_views"] for k, v in by_fmt.items()})

if __name__ == "__main__":
    main()
