# ExcelNova weekly LONG video (1920x1080): a compilation tutorial built from existing how-to Short configs.
# Each chapter = the Short's spreadsheet animation (re-voiced, no 30 s padding) on the right, chapter info on the left.
# usage: python3 make_long.py <long.json> <tts_dir>
#   long.json: {slug, title, playlist, playlist_name, work_dir, out_dir, intro_line, outro_line,
#               thumb:{line1,line2,badge}, desc_top:[...], hashtags, tags:[...],
#               chapters:[{src:"shorts/<folder>", name:"Percentage Increase", lead:"Number 1."}]}
# writes out_dir/<slug>.mp4, out_dir/<slug>_thumbnail.jpg (1280x720), out_dir/details.md, out_dir/upload.json
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

L = json.load(open(sys.argv[1])); TTS = sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WD = L["work_dir"]; OUT = L["out_dir"]; os.makedirs(WD, exist_ok=True); os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1920, 1080, 30
B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; X = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"; M = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def F(p, s): return ImageFont.truetype(p, int(s))
WHITE = (245, 248, 255); DIM = (160, 175, 210); GREEN = (33, 214, 120); YEL = (255, 221, 0); RED = (230, 20, 40)
WM = Image.open(os.path.join(ROOT, "brand/neon/excelnova_corner_watermark.png")).convert("RGBA")
WM = WM.resize((360, round(360 * WM.size[1] / WM.size[0])), Image.LANCZOS)  # thumbnail badge
LOGO = Image.open(os.path.join(ROOT, "brand/logo/excelnova_logo_watermark.png")).convert("RGBA")  # owner logo 2026-12-20: on every video frame
LOGO = LOGO.resize((150, 150), Image.LANCZOS)
N = len(L["chapters"])

def sh(cmd): subprocess.run(cmd, check=True)
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                        capture_output=True, text=True).stdout)
def tts(lines, vo):
    os.makedirs(vo, exist_ok=True); cf = vo + "/lines.json"; json.dump({"lines": lines}, open(cf, "w"))
    sh(["python3", "-I", TTS + "/gen.py", TTS, "am_michael", "1.25", vo, cf])

def bg():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for y in range(H): d.line([(0, y), (W, y)], fill=(int(8 + 10 * y / H), int(14 + 12 * y / H), int(28 + 24 * y / H)))
    for x in range(0, W, 80): d.line([(x, 0), (x, H)], fill=(20, 32, 50))
    for y in range(0, H, 80): d.line([(0, y), (W, y)], fill=(20, 32, 50))
    img = img.convert("RGBA"); img.alpha_composite(LOGO, (40, 25)); return img

def fit(d, s, font, size, maxw):
    while size > 20 and d.textlength(s, font=F(font, size)) > maxw: size -= 2
    return F(font, size)

def wrap(d, s, font, maxw):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = w
    return out + [cur]

ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
       "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2"]

# ---------- intro / outro cards ----------
def card(path, kind):
    img = bg(); d = ImageDraw.Draw(img)
    if kind == "intro":
        t1, t2 = L["thumb"]["line1"], L["thumb"]["line2"]
        f = fit(d, t1, X, 110, 1700); d.text(((W - d.textlength(t1, font=f)) / 2, 150), t1, font=f, fill=WHITE)
        f = fit(d, t2, X, 110, 1700); d.text(((W - d.textlength(t2, font=f)) / 2, 280), t2, font=f, fill=YEL)
        cf = F(B, 40); half = (N + 1) // 2
        for i, ch in enumerate(L["chapters"]):
            col, row = (0, i) if i < half else (1, i - half)
            x = 260 + col * 760; y = 470 + row * 100
            d.rounded_rectangle([x, y, x + 64, y + 64], 16, fill=GREEN)
            s = str(i + 1); d.text((x + 32 - d.textlength(s, font=cf) / 2, y + 8), s, font=cf, fill=(10, 20, 30))
            d.text((x + 88, y + 8), ch["name"], font=cf, fill=WHITE)
    else:
        s1, s2 = "Which formula", "will you use first?"
        f = F(X, 100); d.text(((W - d.textlength(s1, font=f)) / 2, 260), s1, font=f, fill=WHITE)
        f = F(X, 100); d.text(((W - d.textlength(s2, font=f)) / 2, 390), s2, font=f, fill=GREEN)
        bw, bh = 700, 160; d.rounded_rectangle([(W - bw) / 2, 620, (W + bw) / 2, 620 + bh], 80, fill=RED)
        f = F(X, 84); d.text(((W - d.textlength("SUBSCRIBE", font=f)) / 2, 650), "SUBSCRIBE", font=f, fill=WHITE)
    img.convert("RGB").save(path)

def still_clip(png, wav, out, pad=1.0):
    D = dur(wav) + pad
    sh(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", wav, "-filter_complex",
        f"[1:a]adelay=300|300,apad[a]", "-map", "0:v", "-map", "[a]", "-t", f"{D:.2f}"] + ENC + [out])

tts([L["intro_line"], L["outro_line"]], WD + "/vo_io")
card(WD + "/intro.png", "intro"); card(WD + "/outro.png", "outro")
still_clip(WD + "/intro.png", WD + "/vo_io/seg0.wav", WD + "/c00.mp4")
still_clip(WD + "/outro.png", WD + "/vo_io/seg1.wav", WD + "/c99.mp4", pad=2.0)

# ---------- chapters ----------
VW, VH = 600, 1066            # the vertical animation, scaled (1080x1920 -> 600x1066)
VX, VY = W - VW - 110, (H - VH) // 2
for i, ch in enumerate(L["chapters"], 1):
    src = json.load(open(os.path.join(ROOT, ch["src"], "config.json")))
    cd = f"{WD}/ch{i:02d}"; os.makedirs(cd, exist_ok=True)
    c = dict(src)
    lines = list(src["lines"][:6])
    lines[0] = f"{ch['lead']} {lines[0]}"
    lines.append("Next one!" if i < N else "And that's all of them!")
    c.update(lines=lines, hook_bar=False, dur="fit", outro=["Next", "formula"] if i < N else ["All", "done!"],
             work_dir=cd, vo_dir=cd + "/vo", out=cd + "/v.mp4", thumb_v_out=cd + "/th.jpg")
    json.dump(c, open(cd + "/config.json", "w"), ensure_ascii=False)
    tts(lines, cd + "/vo")
    sh(["python3", os.path.join(ROOT, "tools/make_howto.py"), cd + "/config.json"])
    # left panel
    img = bg(); d = ImageDraw.Draw(img)
    pill = f"FORMULA {i} / {N}"; pf = F(X, 40); pw = d.textlength(pill, font=pf)
    d.rounded_rectangle([110, 190, 110 + pw + 56, 258], 34, fill=GREEN); d.text((138, 198), pill, font=pf, fill=(10, 20, 30))
    nf = F(X, 84); y = 290
    for ln in wrap(d, ch["name"], nf, 1000): d.text((110, y), ln, font=nf, fill=WHITE); y += 100
    fx = src["sheet"]["formula"]; ff = fit(d, fx, M, 52, 980); fw = d.textlength(fx, font=ff)
    d.rounded_rectangle([110, y + 30, 110 + fw + 60, y + 130], 26, fill=YEL); d.text((140, y + 52), fx, font=ff, fill=(15, 15, 20))
    y += 180; sf_ = F(R, 36)
    for st in [s for s in src.get("desc", []) if re.match(r"^\d", s)][:5]:
        st = re.sub(r"^\d\ufe0f?\u20e3\s*", "", st)
        for k, ln in enumerate(wrap(d, st, sf_, 1000)[:2]):
            d.text((110 + (0 if k == 0 else 40), y), ("•  " if k == 0 else "") + ln, font=sf_, fill=DIM if k else WHITE); y += 48
        y += 10
    d.rounded_rectangle([VX - 10, VY - 10, VX + VW + 10, VY + VH + 10], 30, outline=tuple(src["accent"]), width=6)
    img.convert("RGB").save(cd + "/panel.png")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cd + "/panel.png", "-i", cd + "/v.mp4", "-filter_complex",
        f"[1:v]scale={VW}:{VH}[v];[0:v][v]overlay={VX}:{VY}:shortest=1[o]", "-map", "[o]", "-map", "1:a"] + ENC + [f"{WD}/c{i:02d}.mp4"])
    print("chapter", i, "ok", flush=True)

# ---------- join ----------
parts = [f"{WD}/c{i:02d}.mp4" for i in range(0, N + 1)] + [f"{WD}/c99.mp4"]
open(WD + "/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
final = f"{OUT}/{L['slug']}.mp4"
sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", WD + "/list.txt", "-c", "copy", "-movflags", "+faststart", final])

# ---------- timestamps + description ----------
def ts(s): s = int(s); return f"{s // 60}:{s % 60:02d}"
t = 0.0; stamps = [f"{ts(0)} Intro"]; t += dur(parts[0])
for i, ch in enumerate(L["chapters"], 1):
    fx = json.load(open(os.path.join(ROOT, ch['src'], 'config.json')))['sheet']['formula']
    stamps.append(f"{ts(t)} {i}. {ch['name']}" + ("" if "<" in fx or ">" in fx else f" — {fx}"))  # YouTube rejects < and >
    t += dur(parts[i])
stamps.append(f"{ts(t)} Which one will you use?")
desc = "\n".join(L["desc_top"]) + "\n\n⏱️ Chapters\n" + "\n".join(stamps) + \
       "\n\n💬 Which formula do you use most? Tell me in the comments!\n🔔 Subscribe to ExcelNova for daily Excel, Office & PC tips!\n" + \
       f"▶ More {L['playlist_name']}: https://www.youtube.com/playlist?list={L['playlist']}\n\n" + L["hashtags"]
assert "<" not in desc and ">" not in desc
assert len(L["title"]) <= 100 and len(desc) < 4900

# ---------- 16:9 thumbnail ----------
th = bg().resize((W, H)); d = ImageDraw.Draw(th)
for k in range(0, W + H, 70): d.line([(k, 0), (k - H, H)], fill=(24, 40, 64), width=22)
th.alpha_composite(WM, (60, 40))
f1 = fit(d, L["thumb"]["line1"], X, 170, 1000); d.text((90, 200), L["thumb"]["line1"], font=f1, fill=WHITE, stroke_width=8, stroke_fill=(0, 0, 0))
f2 = fit(d, L["thumb"]["line2"], X, 170, 1000); d.text((90, 390), L["thumb"]["line2"], font=f2, fill=YEL, stroke_width=8, stroke_fill=(0, 0, 0))
bf = F(X, 64); bt = L["thumb"]["badge"]; bwid = d.textlength(bt, font=bf)
d.rounded_rectangle([90, 640, 90 + bwid + 70, 750], 30, fill=RED); d.text((125, 655), bt, font=bf, fill=WHITE)
cy = 170
for ch in L["chapters"][:6]:
    fx = json.load(open(os.path.join(ROOT, ch["src"], "config.json")))["sheet"]["formula"]
    ff = fit(d, fx, M, 46, 680); fw = d.textlength(fx, font=ff)
    d.rounded_rectangle([1180, cy, 1180 + fw + 50, cy + 96], 24, fill=WHITE if cy % 2 else (225, 255, 235), outline=GREEN, width=4)
    d.text((1205, cy + 22), fx, font=ff, fill=(16, 110, 60)); cy += 130
th.convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{OUT}/{L['slug']}_thumbnail.jpg", quality=92)

json.dump({"title": L["title"], "description": desc, "tags": ", ".join(L["tags"]), "playlist": L["playlist"],
           "video": f"{L['slug']}.mp4", "thumbnail": f"{L['slug']}_thumbnail.jpg", "duration": round(dur(final), 1)},
          open(f"{OUT}/upload.json", "w"), ensure_ascii=False, indent=1)
open(f"{OUT}/details.md", "w").write(f"# {L['title']}\n\nPlaylist: {L['playlist']}\n\n{desc}\n\nTags: {', '.join(L['tags'])}\n")
print("LONG DONE", final, round(dur(final), 1), "s")
