# ExcelNova SEO pass — status

New titles/descriptions/hashtags/tags/category 27 for all 105 ExcelNova videos are in `new_meta.json`
(built by `build.py` from `titles.py` + `../excelnova_metadata_backup_2026-12-13.json`).

- 2026-12-13: entries 0–73 applied (videos.update, part=snippet); stopped by the Zapier MCP daily cap.
- 2026-12-14: entries 74–104 applied (all HTTP 200). Entries 0–73 checked against live data (description length + tag count):
  - 7 differed only because they were hand-cleaned when sent (live is the better version, left as is).
  - LaHnOOW4Uxo and eg9cHB0g66I still had backticks; re-sent (200).
- Also fixed: 8uM9OasnliE ("Top 25" in a "Top 50" video), 07Ehdf1soIY (leftover "YouTube SEO Description" line).

**SEO pass complete — all 105 videos done.**
Undo: original metadata of every video is in `../excelnova_metadata_backup_2026-12-13.json`.

## 2026-12-14 — 5 playlists
Playlists reorganised to Excel / Word / PowerPoint / Office / Computer Tips & Tricks (see CLAUDE.md rule 23).
`new_meta.json` "▶ More …" lines now point to each video's new playlist.
- Done: Word (10) and Office (4) videos updated live.
- ✅ Done 2026-12-15: Excel and Computer videos updated live (85 PUTs, all 200). 6 IDs no longer exist on YouTube (deleted by owner): 8rBMAceXmvI, _dnJaoRa0ug, 7ptzmu6XScs, LIxUIRvQglI, YikLq1Klf3I, lA9LpMqv6EA.
- (was) To do: Excel (86) and Computer (5) videos — only the label of the "▶ More …" line changes
  ("Excel, Word & PowerPoint Tips" → "Microsoft Excel tutorials", "Tricks and Tips" → "Computer Tips & Tricks"; links unchanged).
  Fetch the LIVE snippet (videos.list, 50 ids/call), replace just that line, PUT back (keeps hand-cleaned text).
Note: build.py still writes the old 3-playlist lines; `new_meta.json` is the source of truth now.
