# ExcelNova growth plan (owner 2026-12-14: "make videos that go viral; upload more of what's going viral; 6–7 a day, as many as upload easily")

## What the channel's own data says (YouTube Analytics, last 28 days)
- **Single-task "How to … in Excel" Shorts get ~6× more views than numbered shortcut lists** (avg 153 vs 25 views).
- Hottest topics: **date & time formulas** (hours→minutes, show date & day), **percentage & math**, **IF formula**, **salary / attendance sheets**, **lookup (XLOOKUP/VLOOKUP)**.
- Excel is the strongest playlist by far (avg 97 views); Word and Computer Tips & Tricks videos get ~10 views — keep them alive with 1 slot, don't flood them.

## Daily system (automatic, every morning 6:13 AM Riyadh)
1. **Measure** — pull YouTube Analytics (last 28 days + last 7 days per video), save to `data/analytics/`.
2. **Analyze** — `python3 tools/viral/analyze.py 6` → `data/viral_plan.json` + `data/VIRAL_REPORT.md`: which topics/formats/playlists are winning *right now* (last 7 days count double).
3. **Plan** — 6 videos/day (7 if YouTube accepts more): ~4 Excel (hot topics), 1 for the best other playlist, 1 rotating (PowerPoint → Computer → Word …). Slots move automatically as the numbers change.
4. **Make** — each Short = ONE practical task (problem → formula → result in the first seconds), title pattern of the winners: "<Task> in Excel <emoji> Easy/Automatic <Formula/Trick>". Variants/sequels of the top videos (same problem, other case; next step; common mistake). First frame = thumbnail.
5. **Upload** — one by one, Zapier first, Buffer if Zapier is blocked; playlist + thumbnail; stop when YouTube's daily limit says no, rest goes first next day.
6. **Report** — links + what's winning today.
