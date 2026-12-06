import sys, json, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
C = json.load(open(sys.argv[1])); T = C["thumb"]
A1, A2 = tuple(C["accent"]), tuple(C["accent2"])
W, H = 1280, 720
X = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
f = lambda s: ImageFont.truetype(X, s)
g = np.linspace(0, 1, W)[None, :]
a = np.zeros((H, W, 3)); a[..., 0] = 10 + 30 * g; a[..., 1] = 10 + 5 * g; a[..., 2] = 30 + 40 * g
img = Image.fromarray(a.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(img)
for x in range(0, W, 64): d.line([(x, 0), (x, H)], fill=(25, 32, 64))
for y in range(0, H, 64): d.line([(0, y), (W, y)], fill=(25, 32, 64))
def glow(xy, s, font, col):
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(L).text(xy, s, font=font, fill=col + (255,))
    b = L.filter(ImageFilter.GaussianBlur(16)); img.alpha_composite(b); img.alpha_composite(b); img.alpha_composite(L)
_fs = 120
while max(d.textlength(T["line1"], font=f(_fs)), d.textlength(T["line2"], font=f(_fs))) > 700: _fs -= 4
glow((60, 70 + (120 - _fs)), T["line1"], f(_fs), (255, 255, 255))
glow((60, 200 + (120 - _fs) // 2), T["line2"], f(_fs), A1)
d = ImageDraw.Draw(img)
bw = d.textlength(T["badge"], font=f(58)) + 50
d.rounded_rectangle([60, 360, 60 + bw, 450], 20, fill=A2)
d.text((85, 370), T["badge"], font=f(58), fill=(20, 20, 30) if sum(A2) > 450 else (255, 255, 255))
def key(x, y, w, t, fs=80):
    d.rounded_rectangle([x, y + 14, x + w, y + 174], 30, fill=tuple(int(c * 0.35) for c in A1))
    d.rounded_rectangle([x, y, x + w, y + 160], 30, fill=(20, 28, 58), outline=A1, width=7)
    tw = d.textlength(t, font=f(fs)); d.text((x + (w - tw) / 2, y + 30 + (80 - fs) * 0.6), t, font=f(fs), fill=(255, 255, 255))
for (x, y, w, t, fs) in T["keys"]:
    if t == "+": d.text((x, y), "+", font=f(90), fill=A2)
    else: key(x, y, w, t, fs)
d.text((60, 560), "NEXORA", font=f(56), fill=(255, 255, 255)); d.text((60 + d.textlength("NEXORA", font=f(56)), 560), "TECHX", font=f(56), fill=A1)
d.rounded_rectangle([960, 580, 1240, 670], 45, fill=(230, 20, 40)); d.text((990, 592), "30 SEC", font=f(56), fill=(255, 255, 255))
img.convert("RGB").save(C["thumb_out"], quality=92)
