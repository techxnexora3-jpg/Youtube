# ExcelNova single-task "How to ... in Excel" Short (1080x1920, 30 s) + matching vertical thumbnail.
# Spreadsheet-style visuals: problem -> formula typed in the formula bar -> Enter -> fill down -> final tip.
# FIRST FRAME = THUMBNAIL (rule 31): the thumbnail is drawn first and shown during the intro segment.
# usage: python3 make_howto.py <config.json>      (needs vo_dir/seg0..seg6.wav from make_voice.py)
#        python3 make_howto.py <config.json> --thumb   (thumbnail only)
import sys, json, math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

C = json.load(open(sys.argv[1])); THUMB_ONLY = "--thumb" in sys.argv
W, H, FPS, DUR = 1080, 1920, 30, 30
B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
X = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
M = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
_fc = {}
def F(p, s):
    k = (p, int(s))
    if k not in _fc:
        try: _fc[k] = ImageFont.truetype(p, int(s))
        except Exception: _fc[k] = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int(s))
    return _fc[k]
A1 = tuple(C["accent"]); A2 = tuple(C["accent2"])
WHITE = (245, 248, 255); DIM = (160, 175, 210); GREEN = (33, 214, 120); YEL = (255, 221, 0)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WMP = os.path.join(ROOT, "brand", "logo", "excelnova_logo_watermark.png")  # owner logo 2026-12-20 (was brand/neon/excelnova_corner_watermark.png)
WM = None
if os.path.exists(WMP):
    WM = Image.open(WMP).convert("RGBA"); WM = WM.resize((230, round(230 * WM.size[1] / WM.size[0])), Image.LANCZOS)

S = C["sheet"]; COLS = S["cols"]; ROWS = S["rows"]; RC = S["result_col"]; RES = S["results"]
RESF = S.get("results_fmt", RES); CMAP = {k: tuple(v) for k, v in S.get("color_map", {}).items()}
LET = "ABCDEFG"; RN_W = 70; LET_H = 64; ROW_H = 92
GW = RN_W + sum(c["w"] for c in COLS); GH = LET_H + ROW_H * (1 + len(ROWS))

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

def fit(d, s, font_path, size, maxw):
    while d.textlength(s, font=F(font_path, size)) > maxw and size > 20: size -= 2
    return F(font_path, size)

def grid(filled=0, sel=None, fmt=False, fill_cursor=None, alpha=1.0):
    """Spreadsheet image (GW x GH). filled = number of result rows shown; sel = row index highlighted in result col."""
    g = Image.new("RGBA", (GW, GH), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.rounded_rectangle([0, 0, GW - 1, GH - 1], 22, fill=(250, 251, 253, 255))
    d.rounded_rectangle([0, 0, GW - 1, LET_H + 10], 22, fill=(232, 236, 242, 255)); d.rectangle([0, LET_H - 10, GW, LET_H], fill=(232, 236, 242, 255))
    d.rectangle([0, LET_H, RN_W, GH - 22], fill=(232, 236, 242, 255))
    xs = [RN_W]
    for c in COLS: xs.append(xs[-1] + c["w"])
    for i, c in enumerate(COLS):
        cx = (xs[i] + xs[i + 1]) / 2; lf = F(B, 34)
        d.text((cx - d.textlength(LET[i], font=lf) / 2, 14), LET[i], font=lf, fill=(90, 100, 120))
    for r in range(1 + len(ROWS)):
        y = LET_H + r * ROW_H; lf = F(B, 32)
        d.text((RN_W / 2 - d.textlength(str(r + 1), font=lf) / 2, y + 28), str(r + 1), font=lf, fill=(90, 100, 120))
    # header row
    d.rectangle([RN_W, LET_H, GW, LET_H + ROW_H], fill=(16, 124, 65, 255))
    for i, c in enumerate(COLS):
        f = fit(d, c["h"], X, 38, c["w"] - 20)
        d.text(((xs[i] + xs[i + 1]) / 2 - d.textlength(c["h"], font=f) / 2, LET_H + 26), c["h"], font=f, fill=(255, 255, 255))
    for r, row in enumerate(ROWS):
        y = LET_H + (r + 1) * ROW_H
        if r % 2: d.rectangle([RN_W, y, GW, y + ROW_H], fill=(240, 246, 243, 255))
        for i, c in enumerate(COLS):
            if i == RC:
                if r >= filled: continue
                v = (RESF if fmt else RES)[r]
                col = CMAP.get(v, (16, 124, 65)); f = fit(d, v, X, 40, c["w"] - 20)
            else:
                v = row[i]; col = (25, 30, 45); f = fit(d, v, B, 38, c["w"] - 20)
            d.text(((xs[i] + xs[i + 1]) / 2 - d.textlength(v, font=f) / 2, y + 25), v, font=f, fill=col)
    for x in xs[1:-1]: d.line([(x, LET_H), (x, GH - 12)], fill=(205, 212, 222), width=2)
    for r in range(1, 2 + len(ROWS)): d.line([(RN_W, LET_H + r * ROW_H), (GW, LET_H + r * ROW_H)], fill=(205, 212, 222), width=2)
    if sel is not None:
        y = LET_H + (sel + 1) * ROW_H
        d.rectangle([xs[RC] - 2, y - 2, xs[RC + 1] + 2, y + ROW_H + 2], outline=(16, 124, 65), width=7)
        d.rectangle([xs[RC + 1] - 9, y + ROW_H - 9, xs[RC + 1] + 5, y + ROW_H + 5], fill=(16, 124, 65))
    if fill_cursor is not None:  # (row_from, row_to): green range + plus cursor at bottom right
        r0, r1 = fill_cursor
        y0 = LET_H + (r0 + 1) * ROW_H; y1 = LET_H + (r1 + 2) * ROW_H
        d.rectangle([xs[RC] - 2, y0 - 2, xs[RC + 1] + 2, y1 + 2], outline=(16, 124, 65), width=7)
        px, py = xs[RC + 1] + 4, y1 + 4
        for w_, colr in ((16, (0, 0, 0)), (8, (255, 255, 255))):
            d.line([(px - 26, py), (px + 26, py)], fill=colr, width=w_); d.line([(px, py - 26), (px, py + 26)], fill=colr, width=w_)
    if alpha < 1:
        a = g.split()[3].point(lambda p: int(p * alpha)); g.putalpha(a)
    return g

def fbar(d, y, text, cell, a=1.0, caret=False):
    x0, x1 = 40, W - 40
    d.rounded_rectangle([x0, y, x1, y + 96], 18, fill=(250, 251, 253, int(255 * a)), outline=(16, 124, 65), width=4)
    d.text((x0 + 22, y + 26), cell, font=F(B, 38), fill=(60, 70, 90))
    d.line([(x0 + 130, y + 16), (x0 + 130, y + 80)], fill=(200, 205, 215), width=3)
    d.text((x0 + 150, y + 22), "fx", font=F(X, 40), fill=(16, 124, 65))
    f = fit(d, text or "W", M, 44, x1 - x0 - 250)
    d.text((x0 + 220, y + 24), text, font=f, fill=(20, 25, 40))
    if caret:
        cx = x0 + 220 + d.textlength(text, font=f) + 4
        d.line([(cx, y + 20), (cx, y + 76)], fill=(20, 25, 40), width=4)

# ---------------- thumbnail (also the first frame) ----------------
def make_thumb():
    T = C["thumb"]
    gy = np.linspace(0, 1, H)[:, None, None]; gx = np.linspace(0, 1, W)[None, :, None]
    a1 = np.array(A1)[None, None, :] / 255.0; a2 = np.array(A2)[None, None, :] / 255.0
    t = np.clip(0.55 * gy + 0.45 * gx, 0, 1)
    base = (1 - t) * (a1 * 0.55) + t * (a2 * 0.35) + 0.04
    yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.42) / H) ** 2)
    base = base * (1.25 - np.clip(r * 1.6, 0, 1))[..., None] + 0.03
    img = Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
    Sx = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(Sx)
    for k in range(-H, W, 140): sd.polygon([(k, 0), (k + 50, 0), (k + 50 + H * 0.35, H), (k + H * 0.35, H)], fill=(255, 255, 255, 14))
    img.alpha_composite(Sx); d = ImageDraw.Draw(img)
    def big(y, s, font, col):
        cx = (W - d.textlength(s, font=font)) / 2
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((cx + 10, y + 14), s, font=font, fill=(0, 0, 0, 200), stroke_width=14, stroke_fill=(0, 0, 0, 200))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        ImageDraw.Draw(img).text((cx, y), s, font=font, fill=col + (255,), stroke_width=12, stroke_fill=(10, 10, 20, 255))
    bf = F(X, 58); bw = d.textlength("EXCELNOVA", font=bf); x0 = (W - bw) / 2
    d.rounded_rectangle([x0 - 36, 90, x0 + bw + 36, 190], 50, fill=(12, 14, 26, 230), outline=GREEN, width=5)
    d.text((x0, 105), "EXCEL", font=bf, fill=(255, 255, 255)); d.text((x0 + d.textlength("EXCEL", font=bf), 105), "NOVA", font=bf, fill=GREEN)
    fs = 190
    while max(d.textlength(T["line1"], font=F(X, fs)), d.textlength(T["line2"], font=F(X, fs))) > 990: fs -= 5
    big(250, T["line1"], F(X, fs), (255, 255, 255)); big(250 + fs + 20, T["line2"], F(X, fs), YEL)
    d = ImageDraw.Draw(img)
    by = 250 + 2 * fs + 70; bfnt = F(X, 70); tw = d.textlength(T["badge"], font=bfnt)
    d.rounded_rectangle([(W - tw) / 2 - 46, by + 10, (W + tw) / 2 + 46, by + 130], 34, fill=(0, 0, 0, 160))
    d.rounded_rectangle([(W - tw) / 2 - 46, by, (W + tw) / 2 + 46, by + 120], 34, fill=(230, 20, 40))
    d.text(((W - tw) / 2, by + 20), T["badge"], font=bfnt, fill=(255, 255, 255))
    g = grid(filled=len(ROWS), fmt=True)
    gy0 = by + 170; maxh = H - 200 - gy0; sc = min(1000 / GW, maxh / GH)
    g = g.resize((int(GW * sc), int(GH * sc)), Image.LANCZOS)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([(W - g.width) / 2 + 12, gy0 + 16, (W + g.width) / 2 + 12, gy0 + g.height + 16], 22, fill=(0, 0, 0, 170))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); img.alpha_composite(g, ((W - g.width) // 2, gy0))
    d = ImageDraw.Draw(img)
    fy = gy0 + g.height + 40; ftxt = T.get("formula", S["formula"])
    ff = fit(d, ftxt, M, 64, 960); fw = d.textlength(ftxt, font=ff)
    d.rounded_rectangle([(W - fw) / 2 - 36, fy, (W + fw) / 2 + 36, fy + 110], 30, fill=YEL, outline=(15, 15, 20), width=5)
    d.text(((W - fw) / 2, fy + 55 - ff.size * 0.62), ftxt, font=ff, fill=(15, 15, 20))
    return img.convert("RGB")

THUMB = make_thumb()
THUMB.save(C["thumb_v_out"], quality=92)
if THUMB_ONLY: print("thumb done"); sys.exit(0)

# ---------------- video ----------------
import soundfile as sf
VO = C["vo_dir"]; OUT = C["work_dir"]
_d = [sf.info(f"{VO}/seg{i}.wav").duration for i in range(7)]
if C.get("dur"):  # long-video chapters: "fit" = just long enough for the voice (no 30 s padding)
    DUR = int(math.ceil(sum(_d) + 7 * 0.3 + 1.2)) if C["dur"] == "fit" else int(C["dur"])
_pad = (DUR - sum(_d)) / 7
SEGS = [x + _pad for x in _d]; STARTS = [sum(SEGS[:i]) for i in range(7)]; INTRO = SEGS[0]
N = FPS * DUR

arr = np.zeros((H, W, 3), np.float32); g_ = np.linspace(0, 1, H)[:, None]
arr[..., 0] = 8 + 12 * g_; arr[..., 1] = 14 + 14 * g_; arr[..., 2] = 26 + 26 * g_
BG = Image.fromarray(arr.astype(np.uint8)).convert("RGBA"); bd = ImageDraw.Draw(BG)
for x in range(0, W, 90): bd.line([(x, 0), (x, H)], fill=(22, 34, 52), width=1)
for y in range(0, H, 90): bd.line([(0, y), (W, y)], fill=(22, 34, 52), width=1)
if WM is not None: BG.alpha_composite(WM, (28, 28))
THUMB_RGBA = THUMB.convert("RGBA")
STEPS = C["steps"]; CELL = S["cell"]
GX = (W - GW) // 2; GY = 600

def glow(img, y, s, font_size, color, alpha):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    font = fit(ld, s, X, font_size, 1000); w = ld.textlength(s, font=font)
    ld.text(((W - w) / 2, y), s, font=font, fill=color + (int(255 * alpha),))
    bl = layer.filter(ImageFilter.GaussianBlur(14)); img.alpha_composite(bl); img.alpha_composite(layer)

def hook_bar(img, y):
    """Thumbnail hook (white line1 + yellow line2, thick dark stroke) — so any frame works as the Shorts cover."""
    if not C.get("hook_bar", True): return
    T = C["thumb"]; d = ImageDraw.Draw(img)
    fs = 100
    while max(d.textlength(T["line1"], font=F(X, fs)), d.textlength(T["line2"], font=F(X, fs))) > 1000 and fs > 40: fs -= 4
    for k, (s, col) in enumerate(((T["line1"], (255, 255, 255)), (T["line2"], YEL))):
        w = d.textlength(s, font=F(X, fs))
        d.text(((W - w) / 2, y + k * (fs + 12)), s, font=F(X, fs), fill=col, stroke_width=9, stroke_fill=(10, 10, 20))

_gcache = {}
def gimg(**k):
    key = json.dumps(k, sort_keys=True)
    if key not in _gcache: _gcache[key] = grid(**k)
    return _gcache[key]

ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                       "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", f"{OUT}/video.mp4"], stdin=subprocess.PIPE)
for n in range(N):
    t = n / FPS
    if t < INTRO:
        img = THUMB_RGBA.copy()
        fo = ease((t - (INTRO - 0.35)) / 0.35)
        if fo > 0: img = Image.blend(img, BG, fo)
    elif t < STARTS[6]:
        i = max(k for k in range(1, 6) if STARTS[k] <= t) - 1; lt = t - STARTS[i + 1]; SEG = SEGS[i + 1]; st = STEPS[i]
        img = BG.copy(); d = ImageDraw.Draw(img)
        a = ease(lt / 0.4)
        # step pill + caption
        pill = f"STEP {i + 1}"; pf = F(X, 40); pw = d.textlength(pill, font=pf)
        d.rounded_rectangle([(W - pw) / 2 - 30, 200, (W + pw) / 2 + 30, 262], 31, fill=A2 if i < 4 else YEL)
        d.text(((W - pw) / 2, 208), pill, font=pf, fill=(15, 15, 20))
        glow(img, 290, st["cap"], 84, WHITE, a); d = ImageDraw.Draw(img)
        # formula bar
        ftxt = st.get("formula", "")
        if st.get("type"):
            k = int(len(ftxt) * min(1, max(0, (lt - 0.3) / max(0.6, SEG * 0.55))))
            shown = ftxt[:k]; caret = (n // 8) % 2 == 0 or k < len(ftxt)
        else:
            shown = ftxt; caret = False
        fbar(d, 450, shown, st.get("cell", CELL), caret=caret)
        # grid
        filled = st.get("filled", 0); fc = None
        if filled == "all": filled = len(ROWS)
        elif filled == "anim":
            first = st.get("from", 1)
            filled = first + int((len(ROWS) - first) * min(1, max(0, (lt - 0.5) / max(0.8, SEG * 0.5))))
            fc = (0, max(0, filled - 1))
        sel = st.get("sel"); fmt = bool(st.get("fmt")) and lt > 0.6
        g = gimg(filled=filled, sel=sel, fmt=fmt, fill_cursor=fc)
        img.alpha_composite(g, (GX, GY)); d = ImageDraw.Draw(img)
        # sub caption
        sub = st.get("sub", ""); b = ease((lt - 0.5) / 0.5)
        if sub:
            sf_ = fit(d, sub, B, 54, 1000); sw = d.textlength(sub, font=sf_)
            col = tuple(int(15 + (c - 15) * b) for c in YEL)
            d.text(((W - sw) / 2, GY + GH + 50), sub, font=sf_, fill=col)
        hook_bar(img, 1515)  # YouTube picks the Shorts-shelf cover from the MIDDLE of the video -> every frame carries the hook
        d = ImageDraw.Draw(img)
        for k in range(5):
            x0 = W / 2 - 2 * 60 + k * 60
            d.ellipse([x0 - 12, 1790 - 12, x0 + 12, 1790 + 12], fill=GREEN if k <= i else (40, 55, 80))
    else:
        lt = t - STARTS[6]; img = BG.copy(); a = ease(lt / 0.5)
        glow(img, 560, C["outro"][0], 104, WHITE, a); glow(img, 690, C["outro"][1], 96, GREEN, a)
        d = ImageDraw.Draw(img)
        ftxt = S["formula"]; fff = fit(d, ftxt, M, 60, 960); fw = d.textlength(ftxt, font=fff)
        d.rounded_rectangle([(W - fw) / 2 - 36, 880, (W + fw) / 2 + 36, 990], 30, fill=YEL)
        d.text(((W - fw) / 2, 935 - fff.size * 0.62), ftxt, font=fff, fill=(15, 15, 20))
        pulse = 1 + 0.05 * math.sin(lt * 10); bw, bh = 640 * pulse, 150 * pulse
        d.rounded_rectangle([W / 2 - bw / 2, 1120, W / 2 + bw / 2, 1120 + bh], 75, fill=(230, 20, 40))
        sfnt = F(X, 76); d.text((W / 2 - d.textlength("SUBSCRIBE", font=sfnt) / 2, 1120 + bh / 2 - 42), "SUBSCRIBE", font=sfnt, fill=WHITE)
    ff.stdin.write(img.convert("RGB").tobytes())
ff.stdin.close(); ff.wait()

# ---------------- audio: quiet synth beat + voice ----------------
SR = 44100; tt = np.arange(SR * DUR) / SR; audio = np.zeros_like(tt); beat = 0.5
rng = np.random.default_rng(7)
chords = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66), (164.81, 207.65, 246.94)]
for b in range(int(DUR / beat)):
    s = int(b * beat * SR); k = np.arange(int(0.35 * SR)); env = np.exp(-k / SR * 12)
    kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-k / SR * 30)) * k / SR) * env
    e = min(len(audio), s + len(k)); audio[s:e] += 0.6 * kick[:e - s]
    hs = s + int(beat / 2 * SR); hk = np.arange(int(0.05 * SR)); hat = rng.standard_normal(len(hk)) * np.exp(-hk / SR * 80) * 0.12
    e = min(len(audio), hs + len(hk))
    if hs < len(audio): audio[hs:e] += hat[:e - hs]
for c in range(int(DUR / 2)):
    s = int(c * 2 * SR); k = np.arange(2 * SR); env = np.minimum(1, k / (0.05 * SR)) * np.exp(-k / SR * 0.8)
    pad = sum(np.sign(np.sin(2 * np.pi * f * k / SR)) * 0.04 + np.sin(2 * np.pi * f * k / SR) * 0.06 for f in chords[c % 4])
    e = min(len(audio), s + len(k)); audio[s:e] += (pad * env)[:e - s]
audio *= np.minimum(1, (DUR - tt) / 1.0); audio = audio / np.max(np.abs(audio)) * 0.13
voice = np.zeros_like(audio)
for i in range(7):
    v, vsr = sf.read(f"{VO}/seg{i}.wav")
    if v.ndim > 1: v = v.mean(1)
    v = np.interp(np.arange(0, len(v), vsr / SR), np.arange(len(v)), v)
    s0 = int((STARTS[i] + 0.05) * SR); e = min(len(voice), s0 + len(v)); voice[s0:e] += v[:e - s0]
voice = voice / np.max(np.abs(voice)) * 0.85
audio = np.clip(audio + voice, -1, 1)
with wave.open(f"{OUT}/music.wav", "w") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((audio * 32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{OUT}/video.mp4", "-i", f"{OUT}/music.wav", "-c:v", "copy", "-c:a", "aac",
                "-b:a", "192k", "-shortest", C["out"]], check=True)
print("done")
