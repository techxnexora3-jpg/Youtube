# NEXORATECHX — Channel rules for Claude

Rules the channel owner has set. Follow them for every video.

## ⚡ Standard workflow (do every time, automatically, without asking)
1. Pick 5 accurate tips for the topic → write a 7-line narration script (intro, 5 tips, outro; ≤ 29 s spoken).
2. `tools/make_voice.py` (AI male voice am_michael, speed 1.25) → `tools/make_short.py` (30 s, 1080×1920, voice + quiet music) → `tools/make_thumb_v.py` (vertical thumbnail). Check frames before publishing.
3. Commit the MP4, thumbnail and details to `shorts/<date>-<topic>/` and push.
4. **YouTube via Zapier:** upload Public (title, description, tags, category 28, not for kids) → set vertical thumbnail → add to matching playlist(s).
5. **TikTok via Buffer:** `create_post` (customScheduled at the slot, or shareNow if due) to @nexoratechx0 with caption + hashtags, AI-generated label on.
6. Update the "Published so far" table in this file, commit and push.
7. Report links to the owner. One new thread/session per new task.

## Video rules
1. **Length: 30 seconds.** Format: vertical 1080×1920 (Reels / YouTube Shorts).
2. **A narrated voice is required.** The voiceover must explain each step from start to finish. Music alone is not enough; keep it low under the voice.
3. **Complete package every time:** the video, a proper thumbnail, a title, a full description (numbered steps, call to action, hashtags) and tags.
4. **Niche:** tech tips & tricks (Windows, Excel, apps, AI, phones). Every shortcut or tip must be accurate.
5. **Branding:** "NEXORATECHX" logo in the top-left corner; the intro gives the hook; the outro asks "Which one…?" plus SUBSCRIBE.

## Upload rules
6. **Claude uploads to YouTube itself**; the owner doesn't upload by hand.
7. **Visibility: Public**, notify subscribers, not made for kids, category Science & Technology (28), language English.
8. **Do not use Google Drive.**
9. **Hosting route:** commit the files to `shorts/<date>-<topic>/` in this repo (public), then give Zapier YouTube "Upload Video" the raw.githubusercontent.com link.
10. **Thumbnails:** channel is verified (2026-12-06). Shorts thumbnails must be **vertical 1080×1920** (`tools/make_thumb_v.py`); 16:9 thumbnails get cropped in Shorts. After uploading, set the thumbnail with Zapier YouTube "Update Video Thumbnail" (raw.githubusercontent.com link). Keep it as a separate step, not in the upload call.
11. **Playlists:** every new video is added to its matching playlist(s) below right after upload.
12. **One thread per task:** each new task (a new video, playlist work, etc.) gets its own new Claude session/thread. Make a new session using this repo.
13. **Work automatically — do not ask for confirmation.** Pick the topic details, script, design, title and playlist yourself and publish Public, following these rules. Only stop if something is truly blocked.
14. **Platforms:** **YouTube → Zapier** (YouTube actions). **TikTok → Buffer connector** (Buffer MCP `https://mcp.buffer.com/mcp`, added at claude.ai/customize/connectors) — not Zapier. Post every video to both, TikTok using the same raw.githubusercontent.com MP4 link and a short caption with hashtags.
15. **Posting times ("viral time"):** schedule, don't dump. **2 videos per day** on TikTok and YouTube, at **10:00 AM and 4:00 PM Asia/Riyadh** (07:00 and 13:00 UTC) — owner's instruction 2026-12-06 ("from 10 am to 4 pm"), same for YouTube (Zapier) and TikTok (Buffer). YouTube: upload private with `publish_at` set to the slot; if the slot has already passed, upload Public right away. Re-check YouTube Analytics once the channel has data and suggest changes to the owner.
16. **Batch size:** when asked for a batch, make 2 videos per playlist. Buffer free plan allows max 10 scheduled posts at a time.

## TikTok (Buffer)
Organization "My organization" `6b15264df4c7640bdcd191eb` · TikTok channel **@nexoratechx0** `6b15309b5ead0a865d2ff3e8`. Use `create_post` with mode `shareNow`, schedulingType `automatic`, video asset = raw.githubusercontent.com MP4, `metadata.tiktok.isAiGenerated: true` (AI voice). Free plan: 3 channels, 10 scheduled posts.

## Playlists (all Public) — owner has 5
| Playlist | ID |
|---|---|
| 💻 Computer Tips & Tricks \| Shortcuts, Hacks & Hidden Features | PLAeqGajIjBrA |
| 📊 Microsoft Excel Tutorials \| Formulas, Shortcuts & Tricks | PLeoZ6PU0o1iE |
| 📝 Microsoft Word & PowerPoint \| Tips, Tricks & Tutorials | PLFb9ZULlSg2g |
| 🖥️ Windows Tips & Tricks \| Windows 10 & 11 Shortcuts | PLRvjyjR2nRFo |
| 🌐 Internet Tips & Digital Skills \| Browser, Google & Online Tricks | PLDD9JdHkwvtw |

Add a video: YouTube API `POST playlistItems?part=snippet` with `{"snippet":{"playlistId":ID,"resourceId":{"kind":"youtube#video","videoId":VID}}}` (Zapier YouTube API request).

## Published so far
| Date | Title | YouTube | Playlists | TikTok |
|---|---|---|---|---|
| 2026-12-06 | 5 Windows Shortcuts You're NOT Using 🔥 #shorts | https://youtube.com/shorts/litElF68U0M | Windows, Computer | ✅ |
| 2026-12-06 | 5 Excel Tricks That Save You HOURS ⚡ #shorts | https://youtube.com/shorts/zZCZxyzewxQ | Excel | ✅ |
| 2026-12-06 | 5 Chrome Shortcuts You NEED to Know 🚀 #shorts | https://youtube.com/shorts/qJjDWTJVSCY | Internet, Computer | ✅ |
| 2026-12-07 10:00 | 5 File Explorer Shortcuts You'll Use Daily 📁 #shorts | ⏳ pending upload (Zapier throttled) | Computer | ✅ https://tiktok.com/@nexoratechx0/video/7716453610279701781 |
| 2026-12-07 16:00 | 5 Excel Formatting Shortcuts Pros Use 📊 #shorts | ⏳ pending upload (scheduled slot) | Excel | 🗓️ scheduled in Buffer |
| 2026-12-08 10:00 | 5 Microsoft Word Shortcuts You Need 📝 #shorts | ⏳ pending upload (scheduled slot) | Word & PowerPoint | 🗓️ scheduled in Buffer |
| 2026-12-08 16:00 | 5 Windows Multitasking Shortcuts 🪟 #shorts | ⏳ pending upload (scheduled slot) | Windows | 🗓️ scheduled in Buffer |
| 2026-12-09 10:00 | 5 Google Search Tricks You Should Know 🔍 #shorts | ⏳ pending upload (scheduled slot) | Internet | 🗓️ scheduled in Buffer |
| 2026-12-09 16:00 | 5 Typing Shortcuts That Work Almost Everywhere ✍️ #shorts | ⏳ pending upload (scheduled slot) | Computer | 🗓️ scheduled in Buffer |
| 2026-12-10 10:00 | 5 Excel Navigation Tricks to Move FAST 🚀 #shorts | ⏳ pending upload (scheduled slot) | Excel | 🗓️ scheduled in Buffer |
| 2026-12-10 16:00 | 5 PowerPoint Shortcuts to Present Like a Pro 🎤 #shorts | ⏳ pending upload (scheduled slot) | Word & PowerPoint | 🗓️ scheduled in Buffer |
| 2026-12-11 10:00 | 5 Hidden Windows Features You Missed 🤫 #shorts | ⏳ pending upload (scheduled slot) | Windows | 🗓️ scheduled in Buffer |
| 2026-12-11 16:00 | 5 Online Safety Tips Everyone Needs 🔐 #shorts | ⏳ pending upload (scheduled slot) | Internet | 🗓️ scheduled in Buffer |

## Tools
See `tools/README.md` — config-driven voice, video and thumbnail generators.
