import sys, json, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
C = json.load(open(sys.argv[1])); T = C["thumb"]
A1, A2 = tuple(C["accent"]), tuple(C["accent2"])
W, H = 1080, 1920
X = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
f = lambda s: ImageFont.truetype(X, s)
gy = np.linspace(0, 1, H)[:, None]; gx = np.linspace(0, 1, W)[None, :]
a = np.zeros((H, W, 3)); a[..., 0] = 10 + 25 * gy + 10 * gx; a[..., 1] = 10 + 5 * gy; a[..., 2] = 28 + 40 * gy
img = Image.fromarray(a.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(img)
for x in range(0, W, 72): d.line([(x, 0), (x, H)], fill=(24, 30, 62))
for y in range(0, H, 72): d.line([(0, y), (W, y)], fill=(24, 30, 62))
# accent glow blob
G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(G).ellipse([140, 300, 940, 1100], fill=A1 + (70,))
img.alpha_composite(G.filter(ImageFilter.GaussianBlur(160)))
def ctr(s, font): return (W - ImageDraw.Draw(img).textlength(s, font=font)) / 2
def glow(y, s, font, col):
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(L).text((ctr(s, font), y), s, font=font, fill=col + (255,))
    b = L.filter(ImageFilter.GaussianBlur(20)); img.alpha_composite(b); img.alpha_composite(b); img.alpha_composite(L)
d = ImageDraw.Draw(img)
# brand
bf = f(64); bw = d.textlength("NEXORATECHX", font=bf); x0 = (W - bw) / 2
d.text((x0, 150), "NEXORA", font=bf, fill=(255, 255, 255)); d.text((x0 + d.textlength("NEXORA", font=bf), 150), "TECHX", font=bf, fill=A1)
# title, auto-fit
fs = 200
while max(d.textlength(T["line1"], font=f(fs)), d.textlength(T["line2"], font=f(fs))) > 960: fs -= 5
glow(360, T["line1"], f(fs), (255, 255, 255))
glow(360 + fs + 20, T["line2"], f(fs), A1)
d = ImageDraw.Draw(img)
# badge
by = 360 + 2 * fs + 90; bfnt = f(70); tw = d.textlength(T["badge"], font=bfnt)
d.rounded_rectangle([(W - tw) / 2 - 40, by, (W + tw) / 2 + 40, by + 120], 30, fill=A2)
d.text(((W - tw) / 2, by + 20), T["badge"], font=bfnt, fill=(20, 20, 30) if sum(A2) > 450 else (255, 255, 255))
# keycap rows
def row(y, combo):
    keys = [k.strip() for k in combo.split("+")]
    fs = 90
    while True:
        kf = f(fs); ws = [max(170, d.textlength(k, font=kf) + 90) for k in keys]
        tot = sum(ws) + 80 * (len(keys) - 1)
        if tot <= 1000 or fs < 50: break
        fs -= 5
    x = (W - tot) / 2
    for i, (k, kw) in enumerate(zip(keys, ws)):
        d.rounded_rectangle([x, y + 16, x + kw, y + 196], 34, fill=tuple(int(c * 0.35) for c in A1))
        d.rounded_rectangle([x, y, x + kw, y + 180], 34, fill=(20, 28, 58), outline=A1, width=8)
        d.text((x + (kw - d.textlength(k, font=kf)) / 2, y + 90 - fs * 0.62), k, font=kf, fill=(255, 255, 255))
        x += kw
        if i < len(keys) - 1:
            d.text((x + (80 - d.textlength("+", font=f(90))) / 2, y + 30), "+", font=f(90), fill=A2); x += 80
ky = by + 230
for i, combo in enumerate(T["v_keys"]): row(ky + i * 260, combo)
# 30 sec pill
py = ky + len(T["v_keys"]) * 260 + 60; pf = f(72); pw = d.textlength("30 SEC", font=pf)
d.rounded_rectangle([(W - pw) / 2 - 60, py, (W + pw) / 2 + 60, py + 130], 65, fill=(230, 20, 40))
d.text(((W - pw) / 2, py + 22), "30 SEC", font=pf, fill=(255, 255, 255))
img.convert("RGB").save(C["thumb_v_out"], quality=90)
