#!/usr/bin/env python3
"""ExcelNova brand kit: logo (800x800, 3 variants) + YouTube banner (2560x1440).
Original design (spreadsheet grid + nova star), not Microsoft's logo.
Output: brand/excelnova_logo*.png, brand/excelnova_banner.png
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "brand"); os.makedirs(OUT, exist_ok=True)
FB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FM = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
if not os.path.exists(FM): FM = FB
F = lambda s, p=FB: ImageFont.truetype(p, int(s))
GREEN, GREEN2, DARK, YEL, WHITE, INK = (33, 214, 120), (12, 120, 64), (6, 22, 16), (255, 212, 0), (255, 255, 255), (10, 14, 12)

def gradient(w, h, c1, c2, diag=True):
    y, x = np.mgrid[0:h, 0:w]
    t = ((x / w + y / h) / 2) if diag else (y / h)
    a = np.array(c1)[None, None] * (1 - t[..., None]) + np.array(c2)[None, None] * t[..., None]
    return Image.fromarray(a.astype(np.uint8))

def star(d, cx, cy, r, fill, thin=0.22):
    """4-point nova star."""
    pts = []
    for k in range(8):
        ang = -math.pi / 2 + k * math.pi / 4
        rr = r if k % 2 == 0 else r * thin
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)

def glow(img, cx, cy, r, color, alpha=170):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (alpha,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * 0.45)))

def mark(size, bg=True):
    """The ExcelNova mark: rounded tile, 3x3 spreadsheet grid with an 'N' path of highlighted cells, nova star."""
    S = size; img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    if bg:
        tile = gradient(S, S, (16, 70, 44), (4, 18, 12)).convert("RGBA")
        m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, S - 1, S - 1], S * 0.22, fill=255)
        img.paste(tile, (0, 0), m)
    d = ImageDraw.Draw(img)
    # grid: rising staircase of cells (growth) — top cell yellow, nova star above it
    g0, g1 = S * 0.18, S * 0.86; c = (g1 - g0) / 3; gap = S * 0.024; oy = S * 0.04
    lit = {(0, 2), (1, 2), (2, 2), (1, 1), (2, 1), (2, 0)}
    for col in range(3):
        for row in range(3):
            x0 = g0 + col * c + gap; y0 = g0 + oy + row * c + gap; x1 = x0 + c - 2 * gap; y1 = y0 + c - 2 * gap
            fill = (YEL if (col, row) == (2, 0) else GREEN) if (col, row) in lit else (255, 255, 255, 30)
            if (col, row) not in lit:
                ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).rounded_rectangle([x0, y0, x1, y1], S * 0.04, fill=fill)
                img.alpha_composite(ov); d = ImageDraw.Draw(img)
            else:
                d.rounded_rectangle([x0, y0, x1, y1], S * 0.04, fill=fill)
    sx, sy = g0 + 2.5 * c, g0 + oy - S * 0.07
    glow(img, sx, sy, S * 0.12, YEL, 140)
    d = ImageDraw.Draw(img)
    star(d, sx, sy, S * 0.13, WHITE)
    star(d, sx, sy, S * 0.075, YEL, 0.3)
    return img

def logo_variants():
    # 1) mark only (best as YouTube profile picture — shown as a circle)
    L = Image.new("RGBA", (800, 800), DARK + (255,))
    bg = gradient(800, 800, (10, 46, 30), (3, 12, 8)).convert("RGBA"); L.alpha_composite(bg)
    glow(L, 400, 400, 300, GREEN, 60)
    L.alpha_composite(mark(560, bg=False), (120, 120))
    L.convert("RGB").save(f"{OUT}/excelnova_logo.png")
    # 2) mark + EN letters (circle-safe)
    L2 = Image.new("RGBA", (800, 800)); L2.alpha_composite(gradient(800, 800, (14, 90, 54), (3, 16, 10)).convert("RGBA"))
    glow(L2, 400, 330, 260, GREEN, 50)
    L2.alpha_composite(mark(400, bg=False), (200, 90))
    d = ImageDraw.Draw(L2); t = "EXCELNOVA"; f = F(92)
    tw = d.textlength(t, font=f); x = (800 - tw) / 2
    d.text((x, 530), "EXCEL", font=f, fill=WHITE); d.text((x + d.textlength("EXCEL", font=f), 530), "NOVA", font=f, fill=YEL)
    d.text(((800 - d.textlength("LEARN • PRACTICE • GROW", font=F(30, FM))) / 2, 650), "LEARN • PRACTICE • GROW", font=F(30, FM), fill=(180, 230, 200))
    L2.convert("RGB").save(f"{OUT}/excelnova_logo_text.png")
    # 3) transparent mark (for watermarks / video corner)
    mark(800).save(f"{OUT}/excelnova_mark_transparent.png")

def banner():
    W, H = 2560, 1440
    img = gradient(W, H, (8, 40, 26), (2, 10, 7)).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for x in range(0, W, 80): d.line([(x, 0), (x, H)], fill=(255, 255, 255, 14), width=2)
    for y in range(0, H, 48): d.line([(0, y), (W, y)], fill=(255, 255, 255, 14), width=2)
    img.alpha_composite(ov)
    # diagonal light stripes
    st = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    for k in range(-H, W, 140): sd.polygon([(k, 0), (k + 60, 0), (k + 60 - H * 0.5, H), (k - H * 0.5, H)], fill=(255, 255, 255, 7))
    img.alpha_composite(st)
    glow(img, W // 2 - 380, H // 2, 420, GREEN, 55); glow(img, W // 2 + 560, H // 2 - 80, 300, YEL, 35)
    # floating formula chips at the sides (visible on TV/desktop, outside the safe area)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    chips = [("=XLOOKUP( )", 150, 330), ("=IF( )", 260, 1040), ("=SUM(B2:B9)", 1960, 300), ("Ctrl + E", 2120, 1060), ("=TODAY()", 2200, 690), ("%", 330, 690)]
    for txt, x, y in chips:
        f = F(54, FM); tw = d.textlength(txt, font=f)
        d.rounded_rectangle([x, y, x + tw + 60, y + 92], 46, fill=(255, 255, 255, 22), outline=(255, 255, 255, 50), width=2)
        d.text((x + 30, y + 16), txt, font=f, fill=(220, 255, 235, 170))
    img.alpha_composite(ov)
    # SAFE AREA (1546x423, centred): mark + name + tagline
    sx0, sy0 = (W - 1546) // 2, (H - 423) // 2
    m = mark(360); img.alpha_composite(m, (sx0 + 10, sy0 + 32))
    d = ImageDraw.Draw(img)
    tx = sx0 + 420; f = F(170)
    d.text((tx + 6, sy0 + 26 + 8), "EXCELNOVA", font=f, fill=(0, 0, 0, 150))
    d.text((tx, sy0 + 26), "EXCEL", font=f, fill=WHITE)
    d.text((tx + d.textlength("EXCEL", font=f), sy0 + 26), "NOVA", font=f, fill=YEL)
    f2 = F(50, FM)
    d.text((tx + 6, sy0 + 232), "Excel • Word • PowerPoint • Office • PC Tips", font=f2, fill=(205, 240, 220))
    # pill
    f3 = F(44); lab = "NEW SHORTS EVERY DAY  ▶"; pw = d.textlength(lab, font=f3) + 70
    d.rounded_rectangle([tx, sy0 + 316, tx + pw, sy0 + 396], 40, fill=(230, 30, 40))
    d.text((tx + 35, sy0 + 330), lab, font=f3, fill=WHITE)
    img.convert("RGB").save(f"{OUT}/excelnova_banner.png", optimize=True)
    # preview with safe-area guides (not for upload)
    p = img.copy(); pd = ImageDraw.Draw(p)
    pd.rectangle([sx0, sy0, sx0 + 1546, sy0 + 423], outline=(255, 0, 0, 255), width=6)
    pd.rectangle([(W - 2560) // 2, (H - 423) // 2, W, (H + 423) // 2], outline=(0, 160, 255, 255), width=4)
    p.convert("RGB").resize((1280, 720)).save(f"{OUT}/banner_preview_safe_area.jpg", quality=88)

if __name__ == "__main__":
    logo_variants(); banner()
    print(sorted(os.listdir(OUT)))
