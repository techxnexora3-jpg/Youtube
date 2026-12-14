#!/usr/bin/env python3
"""ExcelNova thumbnail redesign for existing videos.
Usage: python3 tools/thumb_redesign/make.py [video_id ...]   (no ids = all)
Writes thumbnails/excelnova_2026-12-14/<id>.jpg (1080x1920 vertical or 1280x720 16:9)."""
import os, re, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from specs import S
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = f"{R}/thumbnails/excelnova_2026-12-14"
XB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
if not os.path.exists(MONO): MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
F = lambda s: ImageFont.truetype(XB, int(s))
M = lambda s: ImageFont.truetype(MONO, int(s))
YEL, RED, WHITE, INK = (255, 221, 0), (230, 20, 40), (255, 255, 255), (15, 18, 30)
# group palette: (main accent, deep accent, tile letter)
PAL = {"X": ((33, 214, 120), (16, 124, 65), "X"), "W": ((60, 140, 255), (24, 80, 190), "W"),
       "O": ((255, 120, 40), (200, 60, 20), "O"), "P": ((170, 100, 255), (0, 190, 255), "PC")}

def background(W, H, a1, a2):
    gy = np.linspace(0, 1, H)[:, None, None]; gx = np.linspace(0, 1, W)[None, :, None]
    c1 = np.array(a1)[None, None, :] / 255.0; c2 = np.array(a2)[None, None, :] / 255.0
    t = np.clip(0.55 * gy + 0.45 * gx, 0, 1)
    base = (1 - t) * (c1 * 0.55) + t * (c2 * 0.35) + 0.04
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W * 0.5) / W) ** 2 + ((yy - H * 0.42) / H) ** 2)
    base = base * (1.25 - np.clip(r * 1.6, 0, 1))[..., None] + 0.03
    img = Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
    st = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    step = max(W, H) // 14
    for k in range(-H, W, step):
        sd.polygon([(k, 0), (k + step * 0.36, 0), (k + step * 0.36 + H * 0.35, H), (k + H * 0.35, H)], fill=(255, 255, 255, 13))
    img.alpha_composite(st)
    return img

def shadow_text(img, xy, s, font, col, sw):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0] + sw * 0.8, xy[1] + sw), s, font=font, fill=(0, 0, 0, 200), stroke_width=sw, stroke_fill=(0, 0, 0, 200))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(sw * 0.8)))
    ImageDraw.Draw(img).text(xy, s, font=font, fill=col + (255,), stroke_width=sw, stroke_fill=(10, 10, 20, 255))

def brand(d, x, y, size, center=None):
    bf = F(size); bw = d.textlength("EXCELNOVA", font=bf)
    if center is not None: x = center - bw / 2
    pad, h = size * 0.62, size * 1.72
    d.rounded_rectangle([x - pad, y, x + bw + pad, y + h], h / 2, fill=(12, 14, 26, 235), outline=(33, 214, 120), width=max(3, int(size / 12)))
    d.text((x, y + size * 0.26), "EXCEL", font=bf, fill=WHITE)
    d.text((x + d.textlength("EXCEL", font=bf), y + size * 0.26), "NOVA", font=bf, fill=(33, 214, 120))

def tile(img, x, y, s, g):
    """Generic app tile (not an official logo): rounded square, white sheet, big letter."""
    a1, a2, L = PAL[g]; d = ImageDraw.Draw(img)
    d.rounded_rectangle([x + s * 0.05, y + s * 0.07, x + s * 1.05, y + s * 1.07], s * 0.22, fill=(0, 0, 0, 150))
    d.rounded_rectangle([x, y, x + s, y + s], s * 0.22, fill=a2, outline=a1, width=max(3, int(s * 0.03)))
    # white "page" with grid lines on the right
    px0, py0, px1, py1 = x + s * 0.48, y + s * 0.18, x + s * 0.86, y + s * 0.82
    d.rounded_rectangle([px0, py0, px1, py1], s * 0.05, fill=(245, 248, 250))
    for i in range(1, 4):
        yy = py0 + (py1 - py0) * i / 4; d.line([px0 + s * 0.04, yy, px1 - s * 0.04, yy], fill=a2, width=max(2, int(s * 0.025)))
    # letter block on the left
    d.rounded_rectangle([x + s * 0.12, y + s * 0.26, x + s * 0.56, y + s * 0.74], s * 0.06, fill=a1)
    lf = F(s * (0.34 if len(L) == 1 else 0.2))
    d.text((x + s * 0.34 - d.textlength(L, font=lf) / 2, y + s * 0.5 - lf.size * 0.62), L, font=lf, fill=WHITE)

def keys_visual(img, box, rows, accent):
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(img); W = x1 - x0
    rh = min((y1 - y0) / len(rows), W * 0.26); gap = rh * 0.42
    for ri, combo in enumerate(rows):
        seq = "|" in combo
        keys = [k.strip() for k in (combo.split("|") if seq else combo.split(" + "))]
        sep = "" if seq else "+"
        fs = rh * 0.48
        while True:
            kf = F(fs); ws = [max(rh * 0.95, d.textlength(k, font=kf) + rh * 0.5) for k in keys]
            tot = sum(ws) + gap * (len(keys) - 1)
            if tot <= W or fs < 14: break
            fs -= 2
        x = x0 + (W - tot) / 2; y = y0 + ri * rh + rh * 0.06; kh = rh * 0.8
        for i, (k, kw) in enumerate(zip(keys, ws)):
            d.rounded_rectangle([x, y + kh * 0.1, x + kw, y + kh * 1.1], kh * 0.2, fill=(0, 0, 0))
            d.rounded_rectangle([x, y, x + kw, y + kh], kh * 0.2, fill=(250, 250, 252), outline=accent, width=max(3, int(kh * 0.045)))
            d.text((x + (kw - d.textlength(k, font=kf)) / 2, y + kh / 2 - fs * 0.62), k, font=kf, fill=INK)
            x += kw
            if i < len(keys) - 1:
                pf = F(kh * 0.5)
                if sep: d.text((x + (gap - d.textlength(sep, font=pf)) / 2, y + kh * 0.16), sep, font=pf, fill=YEL, stroke_width=max(2, int(kh * 0.03)), stroke_fill=(0, 0, 0))
                else: d.ellipse([x + gap / 2 - kh * 0.05, y + kh / 2 - kh * 0.05, x + gap / 2 + kh * 0.05, y + kh / 2 + kh * 0.05], fill=YEL)
                x += gap

def formula_visual(img, box, text, accent):
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(img); W = x1 - x0
    h = min((y1 - y0) * 0.36, W * 0.22)
    fs = h * 0.46
    while d.textlength(text, font=M(fs)) > W - h * 1.9 and fs > 12: fs -= 1
    by = y0 + (y1 - y0 - h * 2.1) / 2
    d.rounded_rectangle([x0 + 8, by + 12, x1 + 8, by + h + 12], h * 0.18, fill=(0, 0, 0, 170))
    d.rounded_rectangle([x0, by, x1, by + h], h * 0.18, fill=(250, 250, 252), outline=accent, width=max(3, int(h * 0.05)))
    fx = F(h * 0.4); d.text((x0 + h * 0.28, by + h / 2 - h * 0.25), "fx", font=fx, fill=(120, 125, 140))
    d.line([x0 + h * 1.05, by + h * 0.18, x0 + h * 1.05, by + h * 0.82], fill=(200, 200, 210), width=3)
    d.text((x0 + h * 1.3, by + h / 2 - fs * 0.62), text, font=M(fs), fill=(16, 124, 65))
    # result chip under the bar
    lab = "AUTO RESULT ✓"; lf = F(h * 0.34); cy = by + h * 1.3
    cw = d.textlength(lab, font=lf) + h * 0.8
    d.rounded_rectangle([x0 + (W - cw) / 2, cy, x0 + (W + cw) / 2, cy + h * 0.8], h * 0.4, fill=YEL)
    d.text((x0 + (W - d.textlength(lab, font=lf)) / 2, cy + h * 0.4 - lf.size * 0.62), lab, font=lf, fill=INK)

def grid_visual(img, box, accent):
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(img)
    cols, rows = 4, 5; W, H = x1 - x0, y1 - y0
    cw, ch = W / cols, min(H / rows, W / cols * 0.42)
    top = y0 + (H - ch * rows) / 2
    d.rectangle([x0 + 8, top + 10, x1 + 8, top + ch * rows + 10], fill=(0, 0, 0, 150))
    for r in range(rows):
        for c in range(cols):
            fill = accent if r == 0 else ((255, 245, 190) if (r == 2 and c == 3) else (250, 250, 252))
            d.rectangle([x0 + c * cw, top + r * ch, x0 + (c + 1) * cw, top + (r + 1) * ch], fill=fill, outline=(150, 160, 170), width=2)
            if r > 0:
                L = [0.6, 0.45, 0.7, 0.35][(r + c) % 4]
                d.rounded_rectangle([x0 + c * cw + cw * 0.15, top + r * ch + ch * 0.38, x0 + c * cw + cw * (0.15 + L * 0.7), top + r * ch + ch * 0.62], 4, fill=(170, 178, 190))
    d.rectangle([x0 + 3 * cw, top + 2 * ch, x0 + 4 * cw, top + 3 * ch], outline=(16, 124, 65), width=6)

def chart_visual(img, box, accent):
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(img); W, H = x1 - x0, y1 - y0
    d.rounded_rectangle([x0 + 8, y0 + 12, x1 + 8, y1 + 12], 24, fill=(0, 0, 0, 150))
    d.rounded_rectangle([x0, y0, x1, y1], 24, fill=(250, 250, 252), outline=accent, width=5)
    vals = [0.45, 0.7, 0.55, 0.9, 0.75]; n = len(vals); bw = W * 0.8 / n
    cols = [accent, YEL, (60, 140, 255), (255, 120, 40), RED]
    for i, v in enumerate(vals):
        bx = x0 + W * 0.1 + i * bw
        d.rounded_rectangle([bx + bw * 0.15, y1 - H * 0.1 - H * 0.72 * v, bx + bw * 0.85, y1 - H * 0.1], 8, fill=cols[i])
    d.line([x0 + W * 0.08, y1 - H * 0.1, x1 - W * 0.06, y1 - H * 0.1], fill=(80, 85, 100), width=4)

def dropdown_visual(img, box, accent):
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(img); W = x1 - x0
    h = min((y1 - y0) / 4.6, W * 0.16); f = F(h * 0.42)
    d.rectangle([x0 + 8, y0 + 12, x1 + 8, y0 + h + 12], fill=(0, 0, 0, 160))
    d.rectangle([x0, y0, x1, y0 + h], fill=(250, 250, 252), outline=accent, width=5)
    d.text((x0 + h * 0.3, y0 + h / 2 - h * 0.26), "Select…", font=f, fill=INK)
    d.rectangle([x1 - h, y0, x1, y0 + h], fill=accent); d.polygon([(x1 - h * 0.7, y0 + h * 0.4), (x1 - h * 0.3, y0 + h * 0.4), (x1 - h * 0.5, y0 + h * 0.65)], fill=WHITE)
    for i, t in enumerate(["Present", "Absent", "Leave"]):
        yy = y0 + h * (1.1 + i); fill = (255, 245, 190) if i == 0 else (250, 250, 252)
        d.rectangle([x0, yy, x1 - h, yy + h], fill=fill, outline=(170, 175, 185), width=2)
        d.text((x0 + h * 0.3, yy + h / 2 - h * 0.26), t, font=f, fill=INK)

def apps_visual(img, box):
    x0, y0, x1, y1 = box; W = x1 - x0; s = min(W / 3.6, (y1 - y0) * 0.8)
    gap = (W - 3 * s) / 2
    for i, g in enumerate(["X", "W", "O"]): tile(img, x0 + i * (s + gap), y0 + ((y1 - y0) - s) / 2, s, g)

def doc_visual(img, box, accent):
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(img); W, H = x1 - x0, y1 - y0
    pw = min(W * 0.62, H * 0.8); px = x0 + (W - pw) / 2
    d.rounded_rectangle([px + 10, y0 + 14, px + pw + 10, y1 + 14], 18, fill=(0, 0, 0, 150))
    d.rounded_rectangle([px, y0, px + pw, y1], 18, fill=(250, 250, 252), outline=accent, width=5)
    d.rectangle([px + pw * 0.1, y0 + H * 0.1, px + pw * 0.75, y0 + H * 0.17], fill=accent)
    for i in range(7):
        yy = y0 + H * (0.27 + i * 0.09); L = [0.8, 0.7, 0.78, 0.5, 0.8, 0.66, 0.4][i]
        d.rounded_rectangle([px + pw * 0.1, yy, px + pw * (0.1 + L), yy + H * 0.035], 5, fill=(170, 178, 190))
    d.rectangle([px + pw * 0.1, y0 + H * 0.45, px + pw * 0.62, y0 + H * 0.5], fill=(255, 235, 120))

def visual(img, box, v, g):
    a1 = PAL[g][0]
    if v.startswith("k:"): keys_visual(img, box, re.split(r"(?<!\+ );", v[2:]), a1)
    elif v.startswith("f:"): formula_visual(img, box, v[2:], a1)
    elif v == "g": grid_visual(img, box, a1)
    elif v == "c": chart_visual(img, box, a1)
    elif v == "d": dropdown_visual(img, box, a1)
    elif v == "a": apps_visual(img, box)
    elif v == "w": doc_visual(img, box, a1)
    else: raise ValueError(v)

def pill(d, cx, y, text, font, fill, col, padx, h):
    tw = d.textlength(text, font=font)
    d.rounded_rectangle([cx - tw / 2 - padx, y + h * 0.08, cx + tw / 2 + padx, y + h * 1.08], h * 0.3, fill=(0, 0, 0, 160))
    d.rounded_rectangle([cx - tw / 2 - padx, y, cx + tw / 2 + padx, y + h], h * 0.3, fill=fill)
    d.text((cx - tw / 2, y + h / 2 - font.size * 0.62), text, font=font, fill=col)

def vertical(vid, g, l1, l2, badge, v):
    W, H = 1080, 1920; a1, a2, _ = PAL[g]
    img = background(W, H, a1, a2 if g != "P" else (40, 20, 120)); d = ImageDraw.Draw(img)
    brand(d, 0, 100, 58, center=W / 2)
    tile(img, W / 2 - 110, 270, 220, g)
    fs = 215
    while max(d.textlength(l1, font=F(fs)), d.textlength(l2, font=F(fs))) > 990: fs -= 5
    y = 560
    shadow_text(img, ((W - d.textlength(l1, font=F(fs))) / 2, y), l1, F(fs), WHITE, 12)
    shadow_text(img, ((W - d.textlength(l2, font=F(fs))) / 2, y + fs + 25), l2, F(fs), YEL, 12)
    d = ImageDraw.Draw(img)
    by = y + 2 * fs + 95; bf = F(70)
    while d.textlength(badge, font=bf) > 880: bf = F(bf.size - 4)
    pill(d, W / 2, by, badge, bf, RED, WHITE, 46, 124)
    vt = by + 190; vb = 1620
    if v.startswith("k:"): vb = min(vb, vt + 270 * len(re.split(r"(?<!\+ );", v[2:])))
    visual(img, (60, vt, W - 60, vb), v, g)
    d = ImageDraw.Draw(img)
    pill(d, W / 2, 1690, "WATCH TILL END", F(72), YEL, INK, 60, 132)
    return img

def horizontal(vid, g, l1, l2, badge, v):
    W, H = 1280, 720; a1, a2, _ = PAL[g]
    img = background(W, H, a1, a2 if g != "P" else (40, 20, 120)); d = ImageDraw.Draw(img)
    brand(d, 56, 34, 34)
    LW = 690; fs = 124
    while max(d.textlength(l1, font=F(fs)), d.textlength(l2, font=F(fs))) > LW: fs -= 4
    y = 150
    shadow_text(img, (48, y), l1, F(fs), WHITE, 9)
    shadow_text(img, (48, y + fs + 12), l2, F(fs), YEL, 9)
    d = ImageDraw.Draw(img)
    bf = F(52)
    while d.textlength(badge, font=bf) > LW - 60: bf = F(bf.size - 3)
    tw = d.textlength(badge, font=bf); by = y + 2 * fs + 60
    pill(d, 48 + 34 + tw / 2, by, badge, bf, RED, WHITE, 34, 92)
    pill(d, 48 + 34 + d.textlength("STEP BY STEP ▶", font=F(44)) / 2, 600, "STEP BY STEP ▶", F(44), YEL, INK, 34, 80)
    tile(img, 1010, 40, 200, g)
    visual(img, (760, 280, 1250, 660), v, g)
    return img

def make(vid):
    g, shape, l1, l2, badge, v = S[vid]
    img = (vertical if shape == "V" else horizontal)(vid, g, l1, l2, badge, v)
    os.makedirs(OUT, exist_ok=True); p = f"{OUT}/{vid}.jpg"
    q = 90
    while True:
        img.convert("RGB").save(p, quality=q, optimize=True)
        if os.path.getsize(p) < 1_900_000 or q < 60: break
        q -= 8
    return p

if __name__ == "__main__":
    ids = sys.argv[1:] or list(S)
    for i in ids: print(make(i))
