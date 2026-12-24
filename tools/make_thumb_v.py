# ExcelNova high-CTR vertical thumbnail (1080x1920)
import sys, json, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
C = json.load(open(sys.argv[1])); T = C["thumb"]
A1, A2 = tuple(C["accent"]), tuple(C["accent2"])
W, H = 1080, 1920
X = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
f = lambda s: ImageFont.truetype(X, s)
# vivid diagonal gradient from deep accent to dark, plus radial spotlight
gy = np.linspace(0, 1, H)[:, None, None]; gx = np.linspace(0, 1, W)[None, :, None]
a1 = np.array(A1)[None, None, :] / 255.0; a2 = np.array(A2)[None, None, :] / 255.0
t = np.clip(0.55 * gy + 0.45 * gx, 0, 1)
base = (1 - t) * (a1 * 0.55) + t * (a2 * 0.35) + 0.04
yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.42) / H) ** 2)
base = base * (1.25 - np.clip(r * 1.6, 0, 1))[..., None] + 0.03
img = Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
# diagonal speed stripes
S = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(S)
for k in range(-H, W, 140): sd.polygon([(k, 0), (k + 50, 0), (k + 50 + H * 0.35, H), (k + H * 0.35, H)], fill=(255, 255, 255, 14))
img.alpha_composite(S)
def ctr(s, font): return (W - ImageDraw.Draw(img).textlength(s, font=font)) / 2
def big(y, s, font, col):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((ctr(s, font) + 10, y + 14), s, font=font, fill=(0, 0, 0, 200), stroke_width=14, stroke_fill=(0, 0, 0, 200))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(img).text((ctr(s, font), y), s, font=font, fill=col + (255,), stroke_width=12, stroke_fill=(10, 10, 20, 255))
d = ImageDraw.Draw(img)
# brand pill — kept inside the safe area: YouTube's Shorts grid crops ~150 px off the top and bottom (owner 2026-12-24)
bf = f(58); bw = d.textlength("EXCELNOVA", font=bf); x0 = (W - bw) / 2
d.rounded_rectangle([x0 - 36, 200, x0 + bw + 36, 300], 50, fill=(12, 14, 26, 230), outline=(33, 214, 120), width=5)
d.text((x0, 215), "EXCEL", font=bf, fill=(255, 255, 255)); d.text((x0 + d.textlength("EXCEL", font=bf), 215), "NOVA", font=bf, fill=(33, 214, 120))
# huge hook title (white + yellow), auto-fit
fs = 230
while max(d.textlength(T["line1"], font=f(fs)), d.textlength(T["line2"], font=f(fs))) > 990: fs -= 5
big(400, T["line1"], f(fs), (255, 255, 255))
big(400 + fs + 30, T["line2"], f(fs), (255, 221, 0))
d = ImageDraw.Draw(img)
# badge
by = 400 + 2 * fs + 100; bfnt = f(76); tw = d.textlength(T["badge"], font=bfnt)
d.rounded_rectangle([(W - tw) / 2 - 46, by + 10, (W + tw) / 2 + 46, by + 140], 34, fill=(0, 0, 0, 160))
d.rounded_rectangle([(W - tw) / 2 - 46, by, (W + tw) / 2 + 46, by + 130], 34, fill=(230, 20, 40))
d.text(((W - tw) / 2, by + 22), T["badge"], font=bfnt, fill=(255, 255, 255))
# keycap rows
def row(y, combo):
    keys = [k.strip() for k in combo.split("+")]
    fs = 96
    while True:
        kf = f(fs); ws = [max(180, d.textlength(k, font=kf) + 96) for k in keys]
        tot = sum(ws) + 84 * (len(keys) - 1)
        if tot <= 1010 or fs < 50: break
        fs -= 5
    x = (W - tot) / 2
    for i, (k, kw) in enumerate(zip(keys, ws)):
        d.rounded_rectangle([x, y + 18, x + kw, y + 204], 36, fill=(0, 0, 0))
        d.rounded_rectangle([x, y, x + kw, y + 186], 36, fill=(250, 250, 252), outline=A1, width=8)
        d.text((x + (kw - d.textlength(k, font=kf)) / 2, y + 93 - fs * 0.62), k, font=kf, fill=(15, 18, 30))
        x += kw
        if i < len(keys) - 1:
            d.text((x + (84 - d.textlength("+", font=f(96))) / 2, y + 30), "+", font=f(96), fill=(255, 221, 0), stroke_width=6, stroke_fill=(0, 0, 0)); x += 84
ky = by + 250
for i, combo in enumerate(T["v_keys"]): row(ky + i * 270, combo)
# bottom call-out
py = ky + len(T["v_keys"]) * 270 + 50; pf = f(74); lab = "WATCH TILL END"; pw = d.textlength(lab, font=pf)
if py + 140 < H - 180:  # YouTube cards crop ~150 px top & bottom (owner 2026-12-24)
    d.rounded_rectangle([(W - pw) / 2 - 60, py, (W + pw) / 2 + 60, py + 136], 68, fill=(255, 221, 0))
    d.text(((W - pw) / 2, py + 24), lab, font=pf, fill=(15, 15, 20))
img.convert("RGB").save(C["thumb_v_out"], quality=92)
