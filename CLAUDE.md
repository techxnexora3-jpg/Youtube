# NEXORATECHX — Channel rules for Claude

Rules the channel owner has set. Follow them for every video.

## ⚡ Standard workflow (do every time, automatically, without asking)
1. Pick 5 accurate tips for the topic → write a 7-line narration script (intro, 5 tips, outro; ≤ 29 s spoken).
2. `tools/make_voice.py` (AI male voice am_michael, speed 1.25) → `tools/make_short.py` (30 s, 1080×1920, voice + quiet music) → `tools/make_thumb_v.py` (vertical thumbnail). Check frames before publishing.
3. Commit the MP4, thumbnail and details to `shorts/<date>-<topic>/` and push.
4. **YouTube via Zapier:** upload Public (title, description, tags, category 28, not for kids) → set vertical thumbnail → add to matching playlist(s).
5. ~~TikTok~~ — removed by the owner on 2026-12-07. Do not post to TikTok.
6. Update the "Published so far" table in this file, commit and push.
7. Report links to the owner. One new thread/session per new task.

## Video rules
1. **Length: 30 seconds.** Format: vertical 1080×1920 (Reels / YouTube Shorts).
2. **A narrated voice is required.** The voiceover must explain each step from start to finish. Music alone is not enough; keep it low under the voice.
3. **Complete package every time:** the video, a proper thumbnail, a title, a full description (numbered steps, call to action, hashtags) and tags.
4. **Niche:** tech tips & tricks (Windows, Excel, apps, AI, phones). Every shortcut or tip must be accurate.
5. **Branding:** "NEXORATECHX" logo in the top-left corner; the intro gives the hook; the outro asks "Which one…?" plus SUBSCRIBE.

19. **Always create a thumbnail for every video and save it** (owner, 2026-12-07): every Short gets its own vertical 1080×1920 thumbnail from `tools/make_thumb_v.py`, saved as `shorts/<date>-<topic>/<topic>_thumbnail.jpg` in this repo (committed and pushed), and set on YouTube right after upload. No video goes out without it; if setting it fails (429), retry later. **Verify:** a thumbnail set while the video is still processing may not stick as vertical. After upload, check `videos?part=snippet` — `snippet.thumbnails.shortsAspectRatio` must exist; if it doesn't, set the thumbnail again.
20. **Owner's instruction 2026-12-09:** use the owner's 8 playlists for ALL videos — every video goes into its matching playlist (Computer, Excel, Word & PowerPoint, Windows, Internet, AI Tools, Software, Canva; IDs in the Playlists table). Target: **8 videos published on YouTube every day** (1 per playlist). Zapier allows ~5 uploads/day, so publish as many as it allows and tell the owner which are left for manual upload (`PUBLISH_NOW.md`). **Rotate playlists (owner 2026-12-09):** never fill the same playlists every day while others stay empty. Upload order = `python3 tools/next_uploads.py` — playlists that waited longest since their last upload first (then the emptiest), at most one video per playlist per day, so all 8 playlists get videos in turn.
21. **No `<` or `>` in YouTube descriptions** — YouTube rejects the upload ("invalid video description"). Write menu paths with → (e.g. Settings → System). `tools/save_batch.py` cleans this automatically.

## Upload rules
6. **Claude uploads to YouTube itself**; the owner doesn't upload by hand.
7. **Visibility: Public**, notify subscribers, not made for kids, category Science & Technology (28), language English.
8. **Do not use Google Drive.**
9. **Hosting route:** commit the files to `shorts/<date>-<topic>/` in this repo (public), then give Zapier YouTube "Upload Video" the raw.githubusercontent.com link.
10. **Thumbnails:** channel is verified (2026-12-06). Shorts thumbnails must be **vertical 1080×1920** (`tools/make_thumb_v.py`); 16:9 thumbnails get cropped in Shorts. After uploading, set the thumbnail with Zapier YouTube "Update Video Thumbnail" (raw.githubusercontent.com link). Keep it as a separate step, not in the upload call.
11. **Playlists:** every new video is added to its matching playlist(s) below right after upload.
12. **One thread per task:** each new task (a new video, playlist work, etc.) gets its own new Claude session/thread. Make a new session using this repo.
13. **Work automatically — do not ask for confirmation.** Pick the topic details, script, design, title and playlist yourself and publish Public, following these rules. Only stop if something is truly blocked.
14. **Platforms: YouTube only, via Zapier (Buffer as YouTube backup — see rule 28).** TikTok was removed by the owner on 2026-12-07 — do not post to TikTok.
15. **Posting times ("viral time") — UPDATED 2026-12-07 below in rule 18; old text:** schedule, don't dump. **2 videos per day** on YouTube, at **10:00 AM and 4:00 PM Asia/Riyadh** (07:00 and 13:00 UTC) — owner's instruction 2026-12-06 ("from 10 am to 4 pm"). YouTube: upload private with `publish_at` set to the slot; if the slot has already passed, upload Public right away. Re-check YouTube Analytics once the channel has data and suggest changes to the owner.
16. **Batch size:** when asked for a batch, make 2 videos per playlist.
17. **Zapier upload limit:** Zapier's YouTube "Upload Video" stops ("throttled without retry") after about 5 uploads; it worked again ~20 h later. Upload at most 5 per run, oldest slot first, and retry the rest later.
18. **Owner's instruction 2026-12-07 (overrides 15):** every day make **1 video per playlist** (8 playlists → 8 videos; changed from 2 per playlist on 2026-12-07), each with its proper vertical thumbnail, and **publish them Public immediately** (no scheduling). **Finish everything before 4:00 PM Asia/Riyadh** daily. Start work early (routine runs 7:17 AM). If the upload limit (rule 17) stops uploads, publish as many as possible before 4 PM, oldest first, and keep the rest for the next day — tell the owner.

## TikTok
Removed by the owner on 2026-12-07. The 9 TikTok posts still scheduled in Buffer were deleted. Videos already posted (Windows, Excel, Chrome, File Explorer on @nexoratechx0) stay on TikTok unless the owner deletes them in the TikTok app.

## Playlists (all Public) — owner has 8
| Playlist | ID |
|---|---|
| 💻 Computer Tips & Tricks \| Shortcuts, Hacks & Hidden Features | PLAeqGajIjBrA |
| 📊 Microsoft Excel Tutorials \| Formulas, Shortcuts & Tricks | PLeoZ6PU0o1iE |
| 📝 Microsoft Word & PowerPoint \| Tips, Tricks & Tutorials | PLFb9ZULlSg2g |
| 🖥️ Windows Tips & Tricks \| Windows 10 & 11 Shortcuts | PLRvjyjR2nRFo |
| 🌐 Internet Tips & Digital Skills \| Browser, Google & Online Tricks | PLDD9JdHkwvtw |
| 🤖 AI Tools & ChatGPT Tutorials \| Prompts, Tips & AI Hacks | PLYYb7paPDo7Y |
| ⚙️ Software Tips & Installation Guides \| Setup, Fixes & Free Apps | PLH1vs6aliHIQ |
| 🎨 Graphic Design & Canva Tutorials \| Design Tips, Tricks & Hacks | PLV2Ae3zsyxfw |

Add a video: YouTube API `POST playlistItems?part=snippet` with `{"snippet":{"playlistId":ID,"resourceId":{"kind":"youtube#video","videoId":VID}}}` (Zapier YouTube API request).

## Published so far
| Date | Title | YouTube | Playlists | TikTok (old) |
|---|---|---|---|---|
| 2026-12-06 | 5 Windows Shortcuts You're NOT Using 🔥 #shorts | https://youtube.com/shorts/litElF68U0M | Windows, Computer | ✅ |
| 2026-12-06 | 5 Excel Tricks That Save You HOURS ⚡ #shorts | https://youtube.com/shorts/zZCZxyzewxQ | Excel | ✅ |
| 2026-12-06 | 5 Chrome Shortcuts You NEED to Know 🚀 #shorts | https://youtube.com/shorts/qJjDWTJVSCY | Internet, Computer | ✅ |
| 2026-12-07 10:00 | 5 File Explorer Shortcuts You'll Use Daily 📁 #shorts | ✅ https://youtube.com/shorts/UCl_y9vjLMQ (Public) | Computer | ✅ https://tiktok.com/@nexoratechx0/video/7716453610279701781 |
| 2026-12-07 16:00 | 5 Excel Formatting Shortcuts Pros Use 📊 #shorts | ✅ https://youtube.com/shorts/gZuAeZG_ulI (Public) | Excel | — (TikTok removed) |
| 2026-12-08 10:00 | 5 Microsoft Word Shortcuts You Need 📝 #shorts | ✅ https://youtube.com/shorts/6AuzJWaX8Go (Public) | Word & PowerPoint | — (TikTok removed) |
| 2026-12-08 16:00 | 5 Windows Multitasking Shortcuts 🪟 #shorts | ✅ https://youtube.com/shorts/mzy1GWEfG5w (Public) | Windows | — (TikTok removed) |
| 2026-12-09 10:00 | 5 Google Search Tricks You Should Know 🔍 #shorts | ✅ https://youtube.com/shorts/OQlXb36OYxE (Public) | Internet | — (TikTok removed) |
| 2026-12-09 16:00 | 5 Typing Shortcuts That Work Almost Everywhere ✍️ #shorts | ✅ Public 2026-12-08 — https://youtube.com/shorts/EdSGe6yZQzY (vertical thumbnail verified, in playlist) | Computer | — (TikTok removed) |
| 2026-12-10 10:00 | 5 Excel Navigation Tricks to Move FAST 🚀 #shorts | ✅ Public 2026-12-08 — https://youtube.com/shorts/0nxIUPkMAtY (vertical thumbnail verified, in playlist) | Excel | — (TikTok removed) |
| 2026-12-10 16:00 | 5 PowerPoint Shortcuts to Present Like a Pro 🎤 #shorts | ✅ Public 2026-12-08 — https://youtube.com/shorts/uM0Z5syGQoU (vertical thumbnail verified, in playlist) | Word & PowerPoint | — (TikTok removed) |
| 2026-12-11 10:00 | 5 Hidden Windows Features You Missed 🤫 #shorts | ✅ Public 2026-12-08 — https://youtube.com/shorts/fxLSy-XVg9g (vertical thumbnail verified, in playlist) | Windows | — (TikTok removed) |
| 2026-12-11 16:00 | 5 Online Safety Tips Everyone Needs 🔐 #shorts | ✅ Public 2026-12-08 — https://youtube.com/shorts/HhMlteTHY9E (vertical thumbnail verified, in playlist) | Internet | — (TikTok removed) |
| 2026-12-12 | 5 ChatGPT Prompt Tricks for Better Answers 🤖 #shorts | ✅ Public 2026-12-09 — https://youtube.com/shorts/_Oq3wowYxKI (vertical thumbnail verified, in playlist) | AI Tools | — |
| 2026-12-12 | 5 Canva Shortcuts to Design Faster 🎨 #shorts | ✅ Public 2026-12-09 — https://youtube.com/shorts/f2MIh8GlkYc (vertical thumbnail verified, in playlist) | Canva | — |
| 2026-12-08 | 5 Mouse Tricks You Didn't Know 🖱️ #shorts | ✅ Public 2026-12-10 — https://youtube.com/shorts/uCsIGvVuA4I (vertical thumbnail verified, in playlist) | Computer | — |
| 2026-12-08 | 5 Excel Formulas Everyone Should Know 📊 #shorts | ✅ Public 2026-12-09 — https://youtube.com/shorts/8mufopgOAG4 (vertical thumbnail verified, in playlist) | Excel | — |
| 2026-12-08 | 5 Hidden Microsoft Word Tricks 📝 #shorts | ✅ Public 2026-12-09 — https://youtube.com/shorts/ZcU8gZ6MGes (vertical thumbnail verified, in playlist) | Word & PowerPoint | — |
| 2026-12-08 | 5 ChatGPT Features You're Not Using 🤖 #shorts | ✅ Public 2026-12-10 — https://youtube.com/shorts/sp6UTrBizjw (vertical thumbnail verified, in playlist) | AI Tools | — |
| 2026-12-08 | 5 Free Apps Every Windows PC Needs ⚙️ #shorts | ✅ Public 2026-12-09 — https://youtube.com/shorts/j-oCZQ1RYE4 (vertical thumbnail verified, in playlist) | Software | — |
| 2026-12-08 | 5 Windows Shortcuts That Save Time ⏱️ #shorts | ✅ Public 2026-12-10 — https://youtube.com/shorts/Y2s48i7mCtI (vertical thumbnail verified, in playlist) | Windows | — |
| 2026-12-08 | 5 Canva Design Tips for Pro Results 🎨 #shorts | ✅ Public 2026-12-12 — https://youtube.com/shorts/0AuFB66poD0 (in Canva playlist, vertical thumbnail verified) | Canva | — |
| 2026-12-08 | 5 Gmail Tricks You Should Be Using 📧 #shorts | ✅ Public 2026-12-10 — https://youtube.com/shorts/FIKSbbOWl3g (vertical thumbnail verified, in playlist) | Internet | — |
| 2026-12-09 | 5 Ways to Speed Up a Slow PC 🚀 #shorts | ✅ Public 2026-12-12 — https://youtube.com/shorts/FXD_r1TpBGQ (in Computer playlist, vertical thumbnail verified 2026-12-13) | Computer | — |
| 2026-12-09 | 5 Excel Date Formulas You Need 📅 #shorts | ✅ Public 2026-12-12 — https://youtube.com/shorts/v1hqlrenIT8 (in Excel playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-09 | 5 PowerPoint Design Tricks Pros Use ✨ #shorts | ✅ Public 2026-12-12 — https://youtube.com/shorts/mUTibs5M_Dw (in Word & PowerPoint playlist, vertical thumbnail verified) | Word & PowerPoint | — |
| 2026-12-09 | 5 Windows Shortcuts Power Users Love 💪 #shorts | ✅ Public 2026-12-12 — https://youtube.com/shorts/ZmjHhUq28Yg (in Windows playlist, vertical thumbnail verified) | Windows | — |
| 2026-12-09 | 5 YouTube Shortcuts You Should Know ▶️ #shorts | ✅ Public 2026-12-12 — https://youtube.com/shorts/bmmacTxtN4c (in Internet playlist, vertical thumbnail verified) | Internet | — |
| 2026-12-09 | 5 Ways to Use AI Every Day 🤖 #shorts | ✅ Public 2026-12-12 — https://youtube.com/shorts/krXf1VaTgBY (in AI Tools playlist, vertical thumbnail verified) | AI Tools | — |
| 2026-12-09 | 5 Hidden VLC Tricks You'll Love 🎬 #shorts | ✅ Public 2026-12-11 — https://youtube.com/shorts/scosD0etuRA (in Software playlist, vertical thumbnail set 2026-12-12) | Software | — |
| 2026-12-09 | 5 Canva Features Beginners Miss 🎨 #shorts | ✅ Public 2026-12-13 — https://youtube.com/shorts/QOfNTwHoWL0 (in Canva playlist, vertical thumbnail verified) | Canva | — |
| 2026-12-10 | 5 Laptop Battery Tips That Really Work 🔋 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Computer | — |
| 2026-12-10 | 5 Excel Text Formulas That Clean Data 🧹 #shorts | ✅ Public 2026-12-13 — https://youtube.com/shorts/HbtidC4puwk (in Excel playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-10 | 5 Word Formatting Shortcuts to Save Time 📝 #shorts | ✅ Public 2026-12-13 — https://youtube.com/shorts/469Sbt3FIQc (in Word & PowerPoint playlist, vertical thumbnail verified) | Word & PowerPoint | — |
| 2026-12-10 | 5 Windows Settings You Should Turn On ⚙️ #shorts | ✅ Public 2026-12-13 — https://youtube.com/shorts/qXOqpl777e8 (in Windows playlist, thumbnail pending (429 retry)) | Windows | — |
| 2026-12-10 | 5 Hidden Chrome Features You Should Use 🌐 #shorts | ✅ Public 2026-12-13 — https://youtube.com/shorts/SHNagnqvDz0 (in Internet playlist, thumbnail pending (429 retry)) | Internet | — |
| 2026-12-10 | 5 AI Mistakes Everyone Makes 🤖 #shorts | ✅ Public 2026-12-13 — https://youtube.com/shorts/x1CUmkwnOyE (in AI Tools playlist, vertical thumbnail verified) | AI Tools | — |
| 2026-12-10 | 5 Tips to Install Software Safely 🛡️ #shorts | ✅ Public 2026-12-13 — https://youtube.com/shorts/1AlsRk4VLus (in Software playlist, vertical thumbnail verified) | Software | — |
| 2026-12-10 | 5 Canva Text Tricks for Eye-Catching Designs ✍️ #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Canva | — |
| 2026-12-11 | 5 PC Shortcuts Every Beginner Needs 💻 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Computer | — |
| 2026-12-11 | 5 Excel Chart Tricks in Seconds 📈 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Excel | — |
| 2026-12-11 | 5 PowerPoint Presenting Tricks 🎯 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Word & PowerPoint | — |
| 2026-12-11 | 5 Quick Fixes When Windows Acts Up 🛠️ #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Windows | — |
| 2026-12-11 | 5 Tips for Faster Wi-Fi at Home 📶 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Internet | — |
| 2026-12-11 | 5 Free AI Chatbots You Can Use Today 🤖 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | AI Tools | — |
| 2026-12-11 | 5 Free Alternatives to Paid Software 💸 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Software | — |
| 2026-12-11 | 5 Canva Photo Editing Tricks 📸 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Canva | — |
| 2026-12-12 | 5 Function Keys You Should Know ⌨️ #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Computer | — |
| 2026-12-12 | 5 Excel Data Tools Everyone Should Use 🧰 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Excel | — |
| 2026-12-12 | 5 Microsoft Word Features You Didn't Know 📝 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Word & PowerPoint | — |
| 2026-12-12 | 5 Windows Features You Should Try 🪄 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Windows | — |
| 2026-12-12 | 5 Google Maps Tricks You Should Know 🗺️ #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Internet | — |
| 2026-12-12 | 5 ChatGPT Prompts for Students 🎓 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | AI Tools | — |
| 2026-12-12 | 5 Ways to Uninstall Apps on Windows 🗑️ #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Software | — |
| 2026-12-12 | 5 Canva Video Editing Tricks 🎬 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Canva | — |
| 2026-12-13 | 5 Tips to Make Your Computer Last Longer 💻 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Computer | — |
| 2026-12-13 | 5 Excel Math Formulas You'll Use Every Day 🧮 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Excel | — |
| 2026-12-13 | 5 Word Table Tricks You Need 📋 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Word & PowerPoint | — |
| 2026-12-13 | 5 Ways to Take a Screenshot on Windows 📸 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Windows | — |
| 2026-12-13 | 5 Google Docs Tricks You Should Know 📄 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Internet | — |
| 2026-12-13 | 5 Tips for Better AI Images 🎨 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | AI Tools | — |
| 2026-12-13 | 5 ZIP File Tricks on Windows 🗜️ #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Software | — |
| 2026-12-13 | 5 Canva Presentation Tips 🎤 #shorts | ⏭️ skipped — made for NEXORATECHX; owner switched to ExcelNova (not for old videos) | Canva | — |
| 2026-12-13 | 5 Excel Flash Fill Tricks (Ctrl + E) ⚡ ¦ ExcelNova #shorts | ✅ Public 2026-12-14 — https://youtube.com/shorts/bEXdvOKgfWQ (in playlist, vertical thumbnail set) | Excel | — |
| 2026-12-13 | 5 Excel Printing Tricks Everyone Needs 🖨️ ¦ ExcelNova #shorts | ✅ Public 2026-12-14 via Buffer — https://youtube.com/shorts/9_enkbHKjGg (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-13 | 5 Word Tricks for Perfect Documents 📄 ¦ ExcelNova #shorts | ✅ Public 2026-12-14 — https://youtube.com/shorts/3UT8lf3nWqc (in playlist, vertical thumbnail set) | Word | — |
| 2026-12-13 | 5 PowerPoint Tricks to Save Time ⏱️ ¦ ExcelNova #shorts | ✅ Public 2026-12-14 — https://youtube.com/shorts/9f5mOgjiEmU (in playlist, vertical thumbnail set) | PowerPoint | — |
| 2026-12-13 | No Sound on Windows? Try These 5 Fixes 🔊 ¦ ExcelNova #shorts | ✅ Public 2026-12-13 via Buffer — https://youtube.com/shorts/0FDxtTA45V4 (in Computer Tips & Tricks since 2026-12-14, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-13 | PC Frozen? 5 Quick Fixes 🧊 ¦ ExcelNova #shorts | ✅ Public 2026-12-13 via Buffer — https://youtube.com/shorts/epK3AopkbK4 (in Computer Tips & Tricks since 2026-12-14, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-13 | 5 Hidden Keyboard Tricks You'll Use Daily ⌨️ ¦ ExcelNova #shorts | ✅ Public 2026-12-14 — https://youtube.com/shorts/EfRSN1ZQ7ek (in playlist, vertical thumbnail set) | Computer Tips & Tricks | — |
| 2026-12-13 | 5 Google Sheets Tricks Excel Users Should Know 📗 ¦ ExcelNova #shorts | ✅ Public 2026-12-14 — https://youtube.com/shorts/C6qWpKf7Jpk (in playlist, vertical thumbnail set) | Office | — |
| 2026-12-15 | Calculate Percentage Increase in Excel 📈 Easy % Change Formula #shorts | ✅ Public 2026-12-15 via Buffer — https://youtube.com/shorts/kqweRHSgEiA (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-15 | Calculate Overtime Hours in Excel ⏰ Attendance Sheet Formula #shorts | ✅ Public 2026-12-15 — https://youtube.com/shorts/atn0XRRhE3w (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-15 | Calculate Age from Date of Birth in Excel 🎂 DATEDIF Formula #shorts | ✅ Public 2026-12-15 — https://youtube.com/shorts/5l8pVtjuvsg (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-15 | Pass or Fail in Excel ✅ IF AND Formula Made Easy #shorts | ✅ Public 2026-12-15 — https://youtube.com/shorts/J85dhwihy2M (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-15 | Remove Duplicates in Google Sheets 🧹 UNIQUE Formula Trick #shorts | ✅ Public 2026-12-15 — https://youtube.com/shorts/ZODmLB6ih6k (in playlist, vertical thumbnail verified) | Office | — |
| 2026-12-15 | How to Screenshot Part of Your Screen on Windows ✂️ Win + Shift + S #shorts | ✅ Public 2026-12-15 — https://youtube.com/shorts/DQNXad7HPqc (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-16 | Count Working Days Between Two Dates in Excel 📅 NETWORKDAYS #shorts | ✅ Public 2026-12-16 — https://youtube.com/shorts/sTd-ibRfILc (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-16 | Wi-Fi Connected but No Internet? Try These 5 Fixes 🌐 #shorts | 🗑️ YjUg1hKpcss deleted 2026-12-17 (owner) — replaced by v2 https://youtube.com/shorts/NEZwNifM9I0 | Computer Tips & Tricks | — |
| 2026-12-16 | Calculate Discount Price in Excel 🏷️ Easy Percentage Formula #shorts | ✅ Public 2026-12-16 — https://youtube.com/shorts/0W9PPgH0Fyk (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-16 | VLOOKUP in Excel 🔍 Find Price by Product Code (Easy) #shorts | ✅ Public 2026-12-16 — https://youtube.com/shorts/2MCfRDbsf_E (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-16 | Count Present Days in Excel ✅ Attendance Sheet COUNTIF Formula #shorts | ✅ Public 2026-12-16 — https://youtube.com/shorts/O7SBhctjZA4 (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-16 | Remove Background from a Picture in PowerPoint 🖼️ No App Needed #shorts | ✅ Public 2026-12-16 via Buffer — https://youtube.com/shorts/EFvO5e2jqVQ (in playlist, vertical thumbnail verified) | PowerPoint | — |
| 2026-12-17 | Wi-Fi Connected but No Internet? Try These 5 Fixes 🌐 #shorts (v2 re-upload) | ✅ Public 2026-12-17 — https://youtube.com/shorts/NEZwNifM9I0 (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-17 | Convert Minutes to Hours in Excel ⏱️ Easy Time Formula #shorts | ✅ Public 2026-12-17 — https://youtube.com/shorts/LT-cCIIAC-c (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-17 | Bluetooth Not Working on Windows? Try These 5 Fixes 🎧 #shorts | ✅ Public 2026-12-17 — https://youtube.com/shorts/2yOTK-EOuqE (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-17 | Capitalize Names in Excel & Google Sheets 🔠 PROPER Formula #shorts | ✅ Public 2026-12-17 — https://youtube.com/shorts/0GRCOWst6Nw (in playlist, vertical thumbnail verified) | Office | — |
| 2026-12-17 | USB Device Not Recognized? Try These 5 Fixes 🔌 #shorts | ✅ Public 2026-12-17 — https://youtube.com/shorts/H7_A-UocWjo (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-17 | Laptop Keyboard Not Working? Try These 5 Fixes ⌨️ #shorts | ✅ Public 2026-12-17 via Buffer — https://youtube.com/shorts/NaXAdrLZaOY (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-17 | 10 Excel Formulas Every Office Worker Needs 📊 Beginner to Pro Tutorial (LONG 4:26) | ✅ Public 2026-12-18 — https://youtube.com/watch?v=Z4pHwCqPLiE (in playlist, thumbnail set) | Excel | — |
| 2026-12-17 | 5 Windows Shortcuts You're NOT Using 🔥 Win + V, Win + Shift + S #shorts (ExcelNova remake of litElF68U0M) | ✅ Public 2026-12-18 — https://youtube.com/shorts/-L4d6rc30HA (in playlist, thumbnail set) | Computer Tips & Tricks | — |
| 2026-12-18 | Laptop Battery Draining Fast? Try These 5 Fixes 🔋 #shorts | ✅ Public 2026-12-18 — https://youtube.com/shorts/avEQgJYaots (in playlist, thumbnail set) | Computer Tips & Tricks | — |
| 2026-12-18 | Calculate Due Date in Excel 📅 Add Days to a Date (Easy) #shorts | ✅ Public 2026-12-18 — https://youtube.com/shorts/WZwJM_bg96Q (in playlist, thumbnail set) | Excel | — |
| 2026-12-18 | Printer Not Printing? Try These 5 Fixes 🖨️ #shorts | ✅ Public 2026-12-18 — https://youtube.com/shorts/UOcVelazhUA (in playlist, thumbnail set) | Computer Tips & Tricks | — |
| 2026-12-18 | Table of Contents in Word 📑 Automatic in 5 Steps #shorts | ✅ Public 2026-12-18 via Buffer — https://youtube.com/shorts/t7HtN7Qzh4c (in playlist, thumbnail set) | Word | — |
| 2026-12-19 | Calculate Hours Worked in Excel ⏰ Time In Time Out Formula #shorts | ✅ Public 2026-12-19 — https://youtube.com/shorts/cQrj2dB9GrI (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-19 | Laptop Touchpad Not Working? Try These 5 Fixes 🖱️ #shorts | ✅ Public 2026-12-19 — https://youtube.com/shorts/z0LNYsg5j58 (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-19 | Morph Transition in PowerPoint ✨ Smooth Animation in 5 Steps #shorts | ✅ Public 2026-12-19 — https://youtube.com/shorts/qp4EIa8Q8Vs (in playlist, vertical thumbnail verified) | PowerPoint | — |
| 2026-12-19 | Laptop Overheating? Try These 5 Fixes 🔥 #shorts | ✅ Public 2026-12-19 — https://youtube.com/shorts/eMAFeDS05gA (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-19 | Microphone Not Working on Windows? Try These 5 Fixes 🎤 #shorts | ✅ Public 2026-12-19 — https://youtube.com/shorts/-vOehNESZTo (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-19 | Laptop Camera Not Working? Try These 5 Fixes 📷 #shorts | ✅ Public 2026-12-19 via Buffer — https://youtube.com/shorts/VhMzeusJe-s (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-20 | 9 Excel Date & Time Formulas You Need 📅 Beginner to Pro Tutorial (LONG) | ✅ Public 2026-12-20 — https://youtube.com/watch?v=3wpkWFWVY20 (in playlist, thumbnail set) | Excel | — |
| 2026-12-20 | Get Day Name from Date in Excel 📅 TEXT Formula (Monday, Tuesday) #shorts | ✅ Public 2026-12-20 — https://youtube.com/shorts/q-Zg6j7Q1MA (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-20 | Windows Update Stuck? Try These 5 Fixes 🔄 #shorts | ✅ Public 2026-12-20 — https://youtube.com/shorts/Q8TsKuM-lho (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-20 | Days Between Two Dates in Excel 📆 Easy Formula (No Function Needed) #shorts | ✅ Public 2026-12-20 — https://youtube.com/shorts/EDXmajVkexY (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-20 | Drop-Down List in Google Sheets ⬇️ Easy in 5 Steps #shorts | ✅ Public 2026-12-20 — https://youtube.com/shorts/Gu4_9lr1Wy0 (in playlist, vertical thumbnail verified) | Office | — |
| 2026-12-20 | Calculate Expiry Date in Excel ⏳ Add Months with EDATE #shorts | ✅ Public 2026-12-20 via Buffer — https://youtube.com/shorts/frZ6Tgjlfwk (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-21 | Calculate Bonus in Excel 💰 IF Formula for Salary Sheet #shorts | ✅ Public 2026-12-21 — https://youtube.com/shorts/BGg6CNo_7tY (in playlist, vertical thumbnail verified) | Excel | — |
| 2026-12-21 | Mouse Not Working on Windows? Try These 5 Fixes 🖱️ #shorts | ✅ Public 2026-12-21 — https://youtube.com/shorts/evlJLcW8lGc (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-21 | Delete a Blank Page in Word 📄 5 Easy Ways #shorts | ✅ Public 2026-12-21 — https://youtube.com/shorts/APt8uH-BYek (in playlist, vertical thumbnail verified) | Word | — |
| 2026-12-21 | Computer Running Slow? Try These 5 Fixes 🐢 #shorts | ✅ Public 2026-12-21 — https://youtube.com/shorts/G56OYwKh8jM (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-21 | Wi-Fi Keeps Disconnecting? Try These 5 Fixes 📶 #shorts | ✅ Public 2026-12-21 — https://youtube.com/shorts/d9-h4XVvpYQ (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |
| 2026-12-21 | Screen Flickering on Windows? Try These 5 Fixes 🖥️ #shorts | ✅ Public 2026-12-21 via Buffer — https://youtube.com/shorts/TJco17IHNaI (in playlist, vertical thumbnail verified) | Computer Tips & Tricks | — |

## Tools
See `tools/README.md` — config-driven voice, video and thumbnail generators.

## 2026-12-13 — CHANNEL SWITCH: ExcelNova (owner's decision, overrides older channel rules)
22. From 2026-12-13 ALL work goes to **ExcelNova** — https://www.youtube.com/@mianusman5623 — channel `UC8KYyrgjMJYNXXc6IRqm-EA`, uploads playlist `UU8KYyrgjMJYNXXc6IRqm-EA`. Zapier YouTube default connection = `024270b7-7c45-8620-8af3-e5cf165b0761` (ExcelNova). NEXORATECHX is no longer used.
23. ExcelNova has **5 playlists** (owner 2026-12-14 — replaces the 3-playlist setup; old IDs kept and renamed):
    | Playlist | ID | What goes in |
    |---|---|---|
    | 📊 Microsoft Excel – Formulas, Functions, Dashboards & Automation | PLM9782FyPzxw | Excel formulas, functions, dashboards, salary/attendance sheets, automation, Excel shortcuts |
    | 📝 Microsoft Word – Formatting, Professional CVs, Templates & Tips | PLR8wZHwACII4 | Word formatting, CVs, templates, Word shortcuts |
    | 📽️ Microsoft PowerPoint – Presentations, Slides, Animations & Designs | PLWacXjacei-A | PowerPoint slides, animations, designs |
    | 💻 Microsoft Office – Tutorials, Shortcuts & Productivity Tips | PLcC74oyr1w_I | multi-app Office tutorials/shortcuts, productivity (also Google Sheets/Docs) |
    | ⚙️ Computer Tips & Tricks – Windows, Settings & Troubleshooting | PLLixvGopgLnE | Windows tips, settings, software, keyboard/mouse basics, browser, PC fixes |
    Each video goes in ONE playlist. Description line: "▶ More <playlist short name>: https://www.youtube.com/playlist?list=<ID>".
24. Branding: every new video/thumbnail/description says **ExcelNova** (not NEXORATECHX). Videos rendered with NEXORATECHX branding must be re-rendered before uploading to ExcelNova. **Brand kit (owner 2026-12-14):** `brand/neon/` (neon logo, banner, watermarks; generator `tools/brand/make_neon.py`). Every new Short shows the neon EXCELNOVA corner badge (`brand/neon/excelnova_corner_watermark.png`, drawn by make_short.py top-left). **Owner 2026-12-20: use the owner's logo as the watermark on EVERY video** — `brand/logo/excelnova_logo_watermark.png` (made from the owner's HD file `brand/logo/excelnova_logo_owner_1024.jpg`; the owner asked for good quality and a bit bigger) is drawn top-left on every frame by make_short.py / make_howto.py (280 px) and make_long.py (175 px); the first frame (= thumbnail) keeps the thumbnail design. Preview: `brand/logo/watermark_preview.png`. Profile picture, banner and channel watermark can't be set through the API/Zapier — the owner sets them in Studio → Customization → Branding.
25. Always make **high-CTR thumbnails** (big bold 2–4 word hook, strong contrast, bright accent colors, one clear focal visual) and verify the vertical thumbnail after upload.
26. Owner: work automatically, never ask permission.
27. Old NEXORATECHX videos are NOT re-made (exception: the owner may ask for a specific one, e.g. 2026-12-17 "5 Windows Shortcuts You're NOT Using" litElF68U0M, 1.2K views — re-made with ExcelNova branding) or uploaded to ExcelNova (owner: "not for old video"). Only NEW videos, made for ExcelNova, with new high-CTR thumbnails (make_thumb_v.py ExcelNova style). Daily mix: Excel first, then Word, PowerPoint, Office and Computer Tips & Tricks in turn.
28. **Two gateways — use whichever is clear** (owner 2026-12-13: "check both zapier and buffer, which gateway is clear publish video with him"; "when zapier block go to buffer and finish job"). Note: the Zapier MCP itself has a **250 calls/day cap** on the Pro trial (resets 00:00 UTC) — budget calls; when it is hit, nothing via Zapier works (incl. the Buffer action) until the reset. When Zapier `youtube_upload_video` is throttled, upload with Zapier action **Buffer › Add to Queue** (`buffer_add_to_queue`): organizationId `6b15264df4c7640bdcd191eb`, channelId `6b1e8380ce80d47a499b3861` (ExcelNova YouTube), method `share_now`, dynamic_properties: text = description, video = raw.githubusercontent mp4 URL, yt_title, yt_category "27", yt_visibility "public", yt_license "youtube", yt_made_for_kids false, scheduling_type "direct". (The Buffer MCP's own upload_asset/create_post need extra connector permissions — use the Zapier action.) Then read the Buffer post (`get_post`) until status "sent"; its `externalLink` holds the YouTube video ID. Then do the usual playlist add + vertical thumbnail via Zapier YouTube and verify `shortsAspectRatio`. **Order confirmed by the owner 2026-12-14: always Zapier first, Buffer only when Zapier is throttled.** (Buffer turns subscriber notifications off and can't set playlist/thumbnail, so Zapier is better.)
29. **Owner: "you are responsible for growth."** Titles = searchable keyword first (what people type), then a short hook; ≤ 70 chars where possible; no markdown (`**`, `#`, "Title:"). Description first 2 lines = keyword-rich summary; then steps; then CTA; 3–8 relevant hashtags. Tags = topic keywords only (no unrelated tags). Category 27 Education. Backup of old metadata: `tools/excelnova_metadata_backup_2026-12-13.json`.
30. **YouTube daily upload limit (seen 2026-12-14).** This channel can only upload a few videos per rolling 24 h. When the limit is hit, Zapier `youtube_upload_video` says "throttled without retry" and Buffer says "The daily posting limit for this channel has been reached" — most likely both are the same YouTube limit, not a gateway problem. Wait about 24 h after the last successful upload, then try again (Zapier first, then Buffer). Upload new videos one at a time, spread through the day. **Seen 2026-12-15:** Zapier was throttled at 06:24 Riyadh (~22 h after the last 12-14 Zapier upload) and Buffer allowed 1 upload, then the limit; at 13:05 Riyadh Zapier accepted 5 in a row. A retry ~6–7 h after hitting the limit worked. **Best practice:** the limit is a rolling 24 h from the previous batch, so the daily run's first upload is usually blocked if yesterday's batch went out after ~06:15 Riyadh; retry at the time yesterday's batch went out (+10 min). **2026-12-16:** retry at 13:20 Riyadh → Zapier took 5, the 6th went via Buffer. Pattern: about 5 Zapier uploads + 1 Buffer upload per 24 h.
31. **Shorts cover vs thumbnail (found 2026-12-14).** Zapier/API `thumbnails.set` changes every standard thumbnail size (default/mq/hq/sd/maxres/hq720 and `sardefault`), which is what search, suggestions, the home feed and Studio use. It does NOT change the **Shorts feed / channel Shorts tab cover** (`i.ytimg.com/vi/<id>/oar2.jpg`), which stays the old cover or frame. That cover can only be changed by the owner: in YouTube Studio on a computer (Content → Shorts → the Short → Thumbnail → Upload, if the channel has the option), or in the YouTube app by picking a frame (Edit). For NEW Shorts, make the video's first frame look like the thumbnail so the cover is good too. Check a cover with `curl https://i.ytimg.com/vi/<id>/oar2.jpg`. **Test 2026-12-14:** the owner uploaded the new thumbnail for 13 Shorts in Studio on a computer and 1 in the YouTube phone app — after ~1 h the oar2 cover was still the old one for all (only the normal thumbnail changed). Don't ask the owner to do more by hand unless a later check shows these covers did change. Later the same day the owner saw the NEW thumbnails in most places on mobile (oar2 still old after 2 h) — so oar2 matters little; a manual Studio upload of the thumbnail works like the API. **Re-check 2026-12-15 (~1 day later): oar2 still old for all 13 hand-changed Shorts — the oar2 cover does not follow thumbnail uploads. Stop asking the owner for manual cover work.** All old-video thumbnails are done (7 long videos were deleted from the channel). **Found 2026-12-16:** the oar2 Shorts-shelf cover is a frame YouTube picks itself from the MIDDLE of the video (measured 12.5–19.3 s on 9 Shorts); the first frame and the thumbnail do not change it. Fix: `make_short.py` and `make_howto.py` now draw the thumbnail's hook title (line1 white / line2 yellow) on every step frame (turn off with config `"hook_bar": false`), so whatever frame YouTube picks looks like the thumbnail. **Re-upload queued (owner asked 2026-12-16 for the real thumbnail on the Wi-Fi Short):** `shorts/2026-12-16-fix-wifi-no-internet/fix-wifi-no-internet_v2.mp4` (same title/description/tags as YjUg1hKpcss, playlist PLLixvGopgLnE, same thumbnail) — upload it FIRST in the next upload window, then set thumbnail + playlist. Delete the old YjUg1hKpcss only after the owner says yes. **Done 2026-12-17:** v2 is live as NEZwNifM9I0; old YjUg1hKpcss deleted 2026-12-17 on the owner's request (had 185 views).
32. **Owner 2026-12-14 — daily target: as many Shorts as upload easily, about 6–7 per day** (replaces "2 per playlist"; the owner: "upload what you can easily upload daily, 6 or 7"). **Make what goes viral:** every day measure the channel with YouTube Analytics and run `tools/viral/analyze.py` → `data/viral_plan.json` decides how many per playlist and which topics (more of what is winning now). Plan and findings: `data/VIRAL_PLAN.md`, `data/VIRAL_REPORT.md`. Single-task "How to … in Excel" Shorts beat numbered shortcut lists ~6×. Render them with `tools/make_howto.py` (spreadsheet visuals: problem → formula typed → Enter → fill down; first frame = thumbnail). List-style Shorts: `make_short.py` with `"thumb_first": true`. Rotating-slot history: `data/rotation_log.json`. Upload via Zapier first, Buffer when Zapier is blocked (rule 28); YouTube's own daily limit (rule 30) decides the final count — the rest goes first next day. Daily routine: scheduled task "ExcelNova daily Shorts (viral plan)", 6:13 AM Riyadh, runs in the main session (needs the Zapier connector).
33. **Owner 2026-12-17 — one LONG video per week (Sunday), Shorts stay on the daily routine.** Make it with `tools/make_long.py longs/<date>-<slug>/long.json <tts_dir>`: 1920×1080, 8–10 chapters built from existing how-to Shorts configs (each chapter = the Short's spreadsheet animation re-voiced, on the right; chapter number, formula and steps on the left), intro card listing the chapters, outro with SUBSCRIBE, 16:9 thumbnail (1280×720), chapter timestamps in the description. Output: `longs/<date>-<slug>/` (<slug>.mp4, <slug>_thumbnail.jpg, details.md, upload.json). On a long-video day make only 5 Shorts (the long video uses one upload slot). Old long videos (courses/lectures) averaged ~10 views vs ~170 for how-to Shorts — measure the long video's views before making more than one per week. **Owner 2026-12-17: never delete old videos unless the owner asks** (the Wi-Fi replacement was a one-off).
