# ExcelNova SEO pass — status (2026-12-13)

New titles/descriptions/hashtags/tags/category 27 for all 105 ExcelNova videos are in `new_meta.json`
(built by `build.py` from `titles.py` + `../excelnova_metadata_backup_2026-12-13.json`).

- Applied (videos.update, part=snippet): entries 0–73 of `new_meta.json` (74 videos).
- Stopped by the Zapier MCP daily cap (250 calls/day on the Pro trial, resets 00:00 UTC).

## To finish (after 00:00 UTC)
1. Apply entries 74–104 of `new_meta.json` (31 videos): PUT https://www.googleapis.com/youtube/v3/videos?part=snippet with each entry as the body.
2. Entries 0–73 were sent before some description clean-ups were added (backticks, leftover "Title:/Hashtags/My recommendation" lines).
   Fetch them with videos.list (part=snippet, 50 ids per call), compare description with `new_meta.json`, and re-send only those that differ.
3. Undo: the original metadata of every video is in `../excelnova_metadata_backup_2026-12-13.json`.
