import sys, json as _json
C=_json.load(open(sys.argv[1]))
import subprocess, math, wave, struct, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = C["work_dir"]
W, H, FPS, DUR = 1080, 1920, 30, 30
N = FPS * DUR

B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
X = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
def F(p, s):
    try: return ImageFont.truetype(p, s)
    except Exception: return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)

import os as _os
_WMP = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), "brand", "logo", "excelnova_logo_watermark.png")  # owner logo 2026-12-20 (was brand/neon/excelnova_corner_watermark.png)
WM = None
if _os.path.exists(_WMP):
    WM = Image.open(_WMP).convert("RGBA"); WM = WM.resize((230, round(230 * WM.size[1] / WM.size[0])), Image.LANCZOS)
CYAN = tuple(C["accent"]); MAG = tuple(C["accent2"]); WHITE = (245, 248, 255); DIM = (150, 165, 200)

tips = [tuple(x) for x in C["tips"]]
import soundfile as _sf
VO=C["vo_dir"]
_d=[_sf.info(f"{VO}/seg{i}.wav").duration for i in range(7)]
_pad=(DUR-sum(_d))/7
SEGS=[x+_pad for x in _d]
STARTS=[sum(SEGS[:i]) for i in range(7)]
INTRO=SEGS[0]

# static background: dark gradient + grid
bg = Image.new("RGB", (W, H))
g = np.linspace(0, 1, H)[:, None]
arr = np.zeros((H, W, 3), np.float32)
arr[..., 0] = 8 + 14 * g; arr[..., 1] = 10 + 6 * g; arr[..., 2] = 24 + 30 * g
bg = Image.fromarray(arr.astype(np.uint8))
d = ImageDraw.Draw(bg)
for x in range(0, W, 90): d.line([(x, 0), (x, H)], fill=(22, 30, 58), width=1)
for y in range(0, H, 90): d.line([(0, y), (W, y)], fill=(22, 30, 58), width=1)

random.seed(3)
parts = [(random.random() * W, random.random() * H, random.uniform(20, 80), random.uniform(2, 5)) for _ in range(60)]

BGC=(12,12,36)
def mix(col,a): a=max(0,min(1,a)); return tuple(int(b+(c-b)*a) for c,b in zip(col,BGC))
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

def ctext(d, y, s, font, fill, x=None):
    w = d.textlength(s, font=font)
    d.text(((W - w) / 2 if x is None else x, y), s, font=font, fill=fill)

def glow_text(img, y, s, font, color, alpha=1.0):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    while ld.textlength(s, font=font) > 1000 and font.size > 40:
        font = F(X, font.size - 4)
    w = ld.textlength(s, font=font)
    ld.text(((W - w) / 2, y), s, font=font, fill=color + (int(255 * alpha),))
    blur = layer.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(blur); img.alpha_composite(blur); img.alpha_composite(layer)

def keycaps(img, y, combo, a):
    keys = [k.strip() for k in combo.split("+")]
    fs = 70
    d = ImageDraw.Draw(img)
    while True:
        f = F(X, fs)
        widths = [max(150, d.textlength(k, font=f) + 80) for k in keys]
        plus = 70
        total = sum(widths) + plus * (len(keys) - 1)
        if total <= 1020 or fs <= 40: break
        fs -= 4
    x = (W - total) / 2
    for i, (k, kw) in enumerate(zip(keys, widths)):
        ka = ease(a * 3 - i * 0.4)
        dy = (1 - ka) * 60
        col = mix(CYAN, ka)
        d.rounded_rectangle([x, y + dy + 12, x + kw, y + 150 + dy + 12], 26, fill=(0, 60, 80))
        d.rounded_rectangle([x, y + dy, x + kw, y + 150 + dy], 26, fill=(18, 26, 52), outline=col, width=5)
        tw = d.textlength(k, font=f)
        d.text((x + (kw - tw) / 2, y + dy + 32 + (70 - fs) * 0.5), k, font=f, fill=mix(WHITE, ka))
        x += kw
        if i < len(keys) - 1:
            pw = d.textlength("+", font=f)
            d.text((x + (plus - pw) / 2, y + 32 + (1 - ka) * 60), "+", font=f, fill=mix(MAG, ka))
            x += plus

ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                       "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                       "-crf", "16", "-pix_fmt", "yuv420p", f"{OUT}/video.mp4"], stdin=subprocess.PIPE)

TH = Image.open(C["thumb_v_out"]).convert("RGBA").resize((W, H)) if C.get("thumb_first") and _os.path.exists(C["thumb_v_out"]) else None  # rule 31: first frame = thumbnail
for n in range(N):
    t = n / FPS
    if TH is not None and t < INTRO:
        _b = bg.convert("RGBA"); _f = ease((t - (INTRO - 0.35)) / 0.35)
        ff.stdin.write((Image.blend(TH, _b, _f) if _f > 0 else TH).convert("RGB").tobytes()); continue
    img = bg.copy().convert("RGBA")
    d = ImageDraw.Draw(img)
    for (px, py, sp, r) in parts:
        yy = (py - sp * t) % H
        d.ellipse([px - r, yy - r, px + r, yy + r], fill=CYAN + (90,))
    # top brand bar
    if WM is not None:
        img.alpha_composite(WM, (28, 28)); d = ImageDraw.Draw(img)
    else:
        d.text((60, 70), "EXCEL", font=F(X, 46), fill=WHITE)
        d.text((60 + d.textlength("EXCEL", font=F(X, 46)), 70), "NOVA", font=F(X, 46), fill=(33, 214, 120))

    if t < INTRO:
        a = ease(t / 0.8)
        glow_text(img, 640 - 40 * (1 - a), C["intro"][0], F(X, 130), WHITE, a)
        glow_text(img, 800 - 40 * (1 - a), C["intro"][1], F(X, 130), CYAN, a)
        b = ease((t - 0.6) / 0.8)
        d = ImageDraw.Draw(img)
        ctext(d, 990, C["intro"][2], F(B, 60), mix(MAG, b))
        p = min(1, t / INTRO)
        d.rounded_rectangle([140, 1200, 140 + 800 * p, 1212], 6, fill=CYAN)
    elif t < STARTS[6]:
        i = max(k for k in range(1,6) if STARTS[k] <= t) - 1; lt = t - STARTS[i+1]; TIP = SEGS[i+1]
        combo, title, sub = tips[i]
        a = ease(lt / 0.6)
        out = 1 - ease((lt - (TIP - 0.35)) / 0.35)
        a = a * out
        d = ImageDraw.Draw(img)
        # number badge
        cx, cy, rr = W / 2, 470, 110
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=mix(MAG, a), width=8)
        ctext(d, cy - 78, str(i + 1), F(X, 140), mix(WHITE, a))
        keycaps(img, 760, combo, min(1, lt / 1.2) * out)
        b = ease((lt - 0.7) / 0.6) * out
        glow_text(img, 1040, title, F(X, 96), WHITE, b)
        d = ImageDraw.Draw(img)
        c = ease((lt - 1.1) / 0.6) * out
        ctext(d, 1170, sub, F(R, 52), mix(DIM, c))
        # hook title (thumbnail line1/line2): YouTube picks the Shorts-shelf cover from the middle of the video
        if C.get("hook_bar", True) and "thumb" in C:
            _T = C["thumb"]; _fs = 96
            while max(d.textlength(_T["line1"], font=F(X, _fs)), d.textlength(_T["line2"], font=F(X, _fs))) > 1000 and _fs > 40: _fs -= 4
            for _k, (_s, _c) in enumerate(((_T["line1"], (255, 255, 255)), (_T["line2"], (255, 221, 0)))):
                d.text(((W - d.textlength(_s, font=F(X, _fs))) / 2, 1640 + _k * (_fs + 12)), _s, font=F(X, _fs), fill=_c, stroke_width=9, stroke_fill=(10, 10, 20))
        # progress dots
        for k in range(5):
            x0 = W / 2 - 2 * 60 + k * 60
            col = CYAN if k <= i else (40, 50, 85)
            d.ellipse([x0 - 12, 1560 - 12, x0 + 12, 1560 + 12], fill=col)
    else:
        lt = t - STARTS[6]
        a = ease(lt / 0.5)
        glow_text(img, 680, C["outro"][0], F(X, 110), WHITE, a)
        glow_text(img, 820, C["outro"][1], F(X, 100), CYAN, a)
        d = ImageDraw.Draw(img)
        pulse = 1 + 0.05 * math.sin(lt * 10)
        bw, bh = 640 * pulse, 150 * pulse
        d.rounded_rectangle([W / 2 - bw / 2, 1100, W / 2 + bw / 2, 1100 + bh], 75, fill=(230, 20, 40))
        ctext(d, 1100 + bh / 2 - 42, "SUBSCRIBE", F(X, 76), WHITE)
    ff.stdin.write(img.convert("RGB").tobytes())
ff.stdin.close(); ff.wait()

# --- music: simple synth beat, 120 bpm ---
SR = 44100
tt = np.arange(SR * DUR) / SR
audio = np.zeros_like(tt)
beat = 0.5
chords = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66), (164.81, 207.65, 246.94)]
for b in range(int(DUR / beat)):
    s = int(b * beat * SR)
    k = np.arange(int(0.35 * SR)); env = np.exp(-k / SR * 12)
    kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-k / SR * 30)) * k / SR) * env
    e = min(len(audio), s + len(k)); audio[s:e] += 0.6 * kick[:e - s]
    hs = s + int(beat / 2 * SR); hk = np.arange(int(0.05 * SR))
    hat = np.random.randn(len(hk)) * np.exp(-hk / SR * 80) * 0.12
    e = min(len(audio), hs + len(hk));
    if hs < len(audio): audio[hs:e] += hat[:e - hs]
for c in range(int(DUR / 2)):
    s = int(c * 2 * SR); k = np.arange(2 * SR)
    env = np.minimum(1, k / (0.05 * SR)) * np.exp(-k / SR * 0.8)
    pad = sum(np.sign(np.sin(2 * np.pi * f * k / SR)) * 0.04 + np.sin(2 * np.pi * f * k / SR) * 0.06 for f in chords[c % 4])
    e = min(len(audio), s + len(k)); audio[s:e] += (pad * env)[:e - s]
fade = np.minimum(1, (DUR - tt) / 1.0); audio *= fade
audio = audio / np.max(np.abs(audio)) * 0.13
voice = np.zeros_like(audio)
for i in range(7):
    v, vsr = _sf.read(f"{VO}/seg{i}.wav")
    if v.ndim > 1: v = v.mean(1)
    v = np.interp(np.arange(0, len(v), vsr / SR), np.arange(len(v)), v)
    s0 = int((STARTS[i] + 0.05) * SR); e = min(len(voice), s0 + len(v)); voice[s0:e] += v[:e - s0]
voice = voice / np.max(np.abs(voice)) * 0.85
audio = np.clip(audio + voice, -1, 1)
with wave.open(f"{OUT}/music.wav", "w") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((audio * 32767).astype(np.int16).tobytes())

subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{OUT}/video.mp4", "-i", f"{OUT}/music.wav",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", C["out"]], check=True)
print("done")
