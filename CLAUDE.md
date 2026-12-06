# NEXORATECHX — Channel rules for Claude

Rules the channel owner has set. Follow them for every video.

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
10. **Custom thumbnails are blocked** until the channel is verified at youtube.com/verify. Until then, upload without one (a thumbnail in the call makes the upload stop partway, and the tags are lost).

## Published so far
| Date | Title | Link |
|---|---|---|
| 2026-12-06 | 5 Windows Shortcuts You're NOT Using 🔥 #shorts | https://youtube.com/shorts/litElF68U0M |
| 2026-12-06 | 5 Excel Tricks That Save You HOURS ⚡ #shorts | https://youtube.com/shorts/zZCZxyzewxQ |
| 2026-12-06 | 5 Chrome Shortcuts You NEED to Know 🚀 #shorts | https://youtube.com/shorts/qJjDWTJVSCY |

## Thumbnails waiting to be set (after channel verification)
- Windows: `shorts/2026-12-06-windows-shortcuts/nexoratechx_thumbnail.jpg` → video `litElF68U0M`
- Excel: `shorts/2026-12-06-excel-tricks/nexoratechx_excel_thumbnail.jpg` → video `zZCZxyzewxQ`
- Chrome: `shorts/2026-12-06-chrome-shortcuts/nexoratechx_chrome_thumbnail.jpg` → video `qJjDWTJVSCY`

## Tools
See `tools/README.md` — config-driven voice, video and thumbnail generators.
