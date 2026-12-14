#!/usr/bin/env python3
"""ExcelNova neon brand kit (owner's reference style: dark badge, glowing gradient ring,
big glossy letters, icon row). Original artwork.

Outputs (brand/neon/):
  excelnova_logo_neon_2048.png   master logo, 2048x2048
  excelnova_logo_neon_800.png    YouTube profile picture (800x800)
  excelnova_watermark_150.png    YouTube video watermark (transparent, 150x150)
  excelnova_watermark_600.png    same, high-res
  excelnova_corner_watermark.png transparent "EXCELNOVA" badge for video corners
  excelnova_banner_neon.png      YouTube banner 2560x1440
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "brand", "neon"); os.makedirs(OUT, exist_ok=True)
FD = "/usr/share/fonts/opentype/inter/"
BLACK = FD + "InterDisplay-Black.otf"
XB = FD + "Inter-ExtraBold.otf"
MED = FD + "Inter-Medium.otf"
SEMI = FD + "Inter-SemiBold.otf"
F = lambda p, s: ImageFont.truetype(p, int(s))

GREEN = (40, 230, 130); CYAN = (0, 210, 255); TEAL = (0, 190, 170); YEL = (255, 214, 0)
BLUE = (70, 140, 255); ORANGE = (255, 120, 40); PURPLE = (175, 105, 255); WHITE = (255, 255, 255)

# ---------- helpers ----------
def lin_grad(w, h, stops, angle=0):
    """Linear gradient through colour stops [(pos, (r,g,b)), ...]; angle in degrees (0 = left→right)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    a = math.radians(angle); t = (x * math.cos(a) + y * math.sin(a))
    t = (t - t.min()) / max(t.max() - t.min(), 1)
    out = np.zeros((h, w, 3), np.float32)
    for (p0, c0), (p1, c1) in zip(stops[:-1], stops[1:]):
        m = (t >= p0) & (t <= p1); u = ((t - p0) / max(p1 - p0, 1e-6))[m][:, None]
        out[m] = np.array(c0) * (1 - u) + np.array(c1) * u
    return Image.fromarray(out.clip(0, 255).astype(np.uint8)).convert("RGBA")

def conic(size, stops, start=-90):
    y, x = np.mgrid[0:size, 0:size].astype(np.float32); c = size / 2
    t = ((np.degrees(np.arctan2(y - c, x - c)) - start) % 360) / 360
    out = np.zeros((size, size, 3), np.float32)
    for (p0, c0), (p1, c1) in zip(stops[:-1], stops[1:]):
        m = (t >= p0) & (t <= p1); u = ((t - p0) / max(p1 - p0, 1e-6))[m][:, None]
        out[m] = np.array(c0) * (1 - u) + np.array(c1) * u
    return Image.fromarray(out.clip(0, 255).astype(np.uint8)).convert("RGBA")

def fill_mask(mask, fill):
    """Colour/gradient `fill` (RGBA image or colour) through an L mask → RGBA layer."""
    if not isinstance(fill, Image.Image):
        fill = Image.new("RGBA", mask.size, tuple(fill) + (255,))
    layer = Image.new("RGBA", mask.size, (0, 0, 0, 0)); layer.paste(fill, (0, 0), mask); return layer

def glow_layer(mask, color, radius, strength=1.0):
    g = mask.filter(ImageFilter.GaussianBlur(radius))
    if strength != 1.0: g = g.point(lambda v: min(255, int(v * strength)))
    return fill_mask(g, color)

def text_mask(size, xy, text, font, anchor="mm"):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).text(xy, text, font=font, fill=255, anchor=anchor); return m

def gloss(mask, top=0.45):
    """White highlight on the upper part of a mask (glossy look)."""
    w, h = mask.size; bbox = mask.getbbox()
    if not bbox: return Image.new("RGBA", mask.size, (0, 0, 0, 0))
    y0, y1 = bbox[1], bbox[3]
    g = np.zeros((h, w), np.float32); yy = np.arange(h)
    v = np.clip(1 - (yy - y0) / max((y1 - y0) * top, 1), 0, 1) * 0.55
    g[:] = v[:, None]
    hl = Image.fromarray((g * 255).astype(np.uint8)); hl = ImageChops.multiply(hl, mask)
    return fill_mask(hl, WHITE)

def star(d, cx, cy, r, fill, thin=0.2):
    pts = [(cx + (r if k % 2 == 0 else r * thin) * math.cos(-math.pi / 2 + k * math.pi / 4),
            cy + (r if k % 2 == 0 else r * thin) * math.sin(-math.pi / 2 + k * math.pi / 4)) for k in range(8)]
    d.polygon(pts, fill=fill)

# ---------- icons (line style, neon) ----------
def icon(kind, s, color):
    """Return RGBA icon of size s (with glow)."""
    m = Image.new("L", (s, s), 0); d = ImageDraw.Draw(m); w = max(2, int(s * 0.07)); p = s * 0.12
    if kind == "excel":
        d.rounded_rectangle([p, p, s - p, s - p], s * 0.12, outline=255, width=w)
        for k in (1, 2):
            x = p + (s - 2 * p) * k / 3; d.line([(x, p), (x, s - p)], fill=255, width=w // 2 + 1)
            y = p + (s - 2 * p) * k / 3; d.line([(p, y), (s - p, y)], fill=255, width=w // 2 + 1)
        c = (s - 2 * p) / 3; d.rectangle([p + c * 2 + w, p + w, s - p - w, p + c - w // 2], fill=255)
    elif kind == "word":
        d.rounded_rectangle([p * 1.4, p, s - p * 1.4, s - p], s * 0.08, outline=255, width=w)
        for k, ln in enumerate([0.75, 0.75, 0.55, 0.7]):
            y = p + (s - 2 * p) * (0.25 + k * 0.17); x0 = p * 1.4 + w * 2.2
            d.line([(x0, y), (x0 + (s - 2.8 * p - w * 4.4) * ln, y)], fill=255, width=w // 2 + 1)
    elif kind == "ppt":
        d.rounded_rectangle([p, p * 1.5, s - p, s - p * 2.2], s * 0.08, outline=255, width=w)
        cx, cy = s / 2, (p * 1.5 + s - p * 2.2) / 2; r = s * 0.14
        d.polygon([(cx - r * 0.7, cy - r), (cx - r * 0.7, cy + r), (cx + r, cy)], fill=255)
        d.line([(s / 2, s - p * 2.2), (s / 2, s - p * 1.1)], fill=255, width=w)
        d.line([(s * 0.35, s - p * 1.1), (s * 0.65, s - p * 1.1)], fill=255, width=w)
    elif kind == "pc":
        d.rounded_rectangle([p, p * 1.3, s - p, s * 0.68], s * 0.06, outline=255, width=w)
        d.line([(s / 2, s * 0.68), (s / 2, s * 0.82)], fill=255, width=w)
        d.line([(s * 0.3, s * 0.84), (s * 0.7, s * 0.84)], fill=255, width=w)
        # gear-ish spark on screen
        star(d, s / 2, s * 0.42, s * 0.14, 255, 0.35)
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    img.alpha_composite(glow_layer(m, color, s * 0.08, 1.4))
    img.alpha_composite(fill_mask(m, color))
    return img

# ---------- nova mark (spreadsheet staircase + star), used in place of the reference's brain ----------
def nova_mark(s, neon=True):
    m = Image.new("L", (s, s), 0); d = ImageDraw.Draw(m)
    g0, g1 = s * 0.08, s * 0.80; c = (g1 - g0) / 3; gap = s * 0.035; oy = s * 0.18
    cells = {(0, 2), (1, 2), (2, 2), (1, 1), (2, 1), (2, 0)}
    top = Image.new("L", (s, s), 0); td = ImageDraw.Draw(top)
    for col in range(3):
        for row in range(3):
            x0 = g0 + col * c + gap; y0 = g0 + oy + row * c + gap; box = [x0, y0, x0 + c - 2 * gap, y0 + c - 2 * gap]
            if (col, row) == (2, 0): td.rounded_rectangle(box, s * 0.05, fill=255)
            elif (col, row) in cells: d.rounded_rectangle(box, s * 0.05, fill=255)
            else: d.rounded_rectangle(box, s * 0.05, outline=255, width=max(2, int(s * 0.018)))
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    gfill = lin_grad(s, s, [(0, GREEN), (1, CYAN)], 45)
    if neon:
        img.alpha_composite(glow_layer(m, GREEN, s * 0.05, 1.3)); img.alpha_composite(glow_layer(top, YEL, s * 0.06, 1.5))
    img.alpha_composite(fill_mask(m, gfill)); img.alpha_composite(fill_mask(top, YEL))
    sd = Image.new("L", (s, s), 0); star(ImageDraw.Draw(sd), g0 + 2.5 * c, g0 + oy - s * 0.02, s * 0.15, 255)
    if neon: img.alpha_composite(glow_layer(sd, YEL, s * 0.05, 1.6))
    img.alpha_composite(fill_mask(sd, (255, 250, 210)))
    return img

# ---------- the round neon logo ----------
def neon_logo(S=2048, with_bg=True, icons=True):
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    cx = cy = S / 2; R = S * 0.47
    disc = Image.new("L", (S, S), 0); ImageDraw.Draw(disc).ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
    if with_bg:
        bg = lin_grad(S, S, [(0, (8, 16, 24)), (1, (2, 6, 10))], 90)
        img.alpha_composite(fill_mask(disc, bg))
        # soft inner light
        inner = Image.new("L", (S, S), 0); ImageDraw.Draw(inner).ellipse([cx - R * 0.7, cy - R * 0.8, cx + R * 0.7, cy + R * 0.4], fill=90)
        img.alpha_composite(fill_mask(ImageChops.multiply(inner.filter(ImageFilter.GaussianBlur(S * 0.08)), disc), (20, 120, 90)))
    # neon ring (green → cyan → yellow → green)
    ring = Image.new("L", (S, S), 0); rd = ImageDraw.Draw(ring); wR = S * 0.018
    rd.ellipse([cx - R, cy - R, cx + R, cy + R], outline=255, width=int(wR))
    ringc = conic(S, [(0, CYAN), (0.35, GREEN), (0.65, YEL), (0.85, GREEN), (1, CYAN)])
    img.alpha_composite(fill_mask(ring.filter(ImageFilter.GaussianBlur(S * 0.03)).point(lambda v: min(255, v * 3)), ringc))
    img.alpha_composite(fill_mask(ring.filter(ImageFilter.GaussianBlur(S * 0.008)).point(lambda v: min(255, v * 2)), ringc))
    img.alpha_composite(fill_mask(ring, ringc))
    thin = Image.new("L", (S, S), 0); ImageDraw.Draw(thin).ellipse([cx - R + wR * 0.35, cy - R + wR * 0.35, cx + R - wR * 0.35, cy + R - wR * 0.35], outline=200, width=max(2, int(wR * 0.25)))
    img.alpha_composite(fill_mask(thin, WHITE))

    # big EXCEL (gradient, glossy, glow) + swoosh sweeping under it
    fE = F(BLACK, S * 0.215); yE = S * 0.37
    mE = text_mask((S, S), (cx - S * 0.03, yE), "EXCEL", fE)
    # swoosh: crescent under the word, tips rising at both ends
    bx = [cx - S * 0.41, yE - S * 0.03, cx + S * 0.43, yE + S * 0.165]
    big = Image.new("L", (S, S), 0); ImageDraw.Draw(big).ellipse(bx, fill=255)
    cut = Image.new("L", (S, S), 0); ImageDraw.Draw(cut).ellipse([bx[0] + S * 0.02, bx[1] - S * 0.03, bx[2] - S * 0.005, bx[3] - S * 0.028], fill=255)
    sw = ImageChops.subtract(big, cut)
    keep = Image.new("L", (S, S), 0); ImageDraw.Draw(keep).rectangle([0, yE + S * 0.02, S, S], fill=255)
    sw = ImageChops.multiply(sw, keep.filter(ImageFilter.GaussianBlur(S * 0.01)))
    swc = lin_grad(S, S, [(0, (0, 120, 255)), (0.55, CYAN), (1, (230, 255, 255))], 0)
    img.alpha_composite(glow_layer(sw, CYAN, S * 0.014, 1.6)); img.alpha_composite(fill_mask(sw, swc))
    gE = lin_grad(S, S, [(0, (110, 255, 150)), (0.5, (20, 235, 170)), (1, (0, 190, 255))], 35)
    img.alpha_composite(glow_layer(mE, (0, 255, 170), S * 0.012, 0.8))
    img.alpha_composite(fill_mask(mE.filter(ImageFilter.MaxFilter(11)), (2, 14, 12)))
    img.alpha_composite(fill_mask(mE, gE))
    gl = gloss(mE, 0.42); gl.putalpha(gl.getchannel("A").point(lambda v: int(v * 0.45))); img.alpha_composite(gl)
    # nova mark top-right (instead of the reference's brain)
    ms = int(S * 0.17); nm = nova_mark(ms); img.alpha_composite(nm, (int(cx + S * 0.20), int(yE - S * 0.30)))

    # NOVA with play-button O
    fN = F(BLACK, S * 0.165); yN = S * 0.565
    word = "N V A"; tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    wN = tmp.textlength("N", font=fN); wV = tmp.textlength("V", font=fN); wA = tmp.textlength("A", font=fN)
    oD = S * 0.145; gap = S * 0.012
    total = wN + gap + oD + gap + wV + gap + wA; x = cx - total / 2
    mN = Image.new("L", (S, S), 0); nd = ImageDraw.Draw(mN)
    nd.text((x, yN), "N", font=fN, fill=255, anchor="lm"); x += wN + gap
    ox, oy = x + oD / 2, yN; x += oD + gap
    nd.ellipse([ox - oD / 2, oy - oD / 2, ox + oD / 2, oy + oD / 2], fill=255)
    nd.text((x, yN), "V", font=fN, fill=255, anchor="lm"); x += wV + gap
    nd.text((x, yN), "A", font=fN, fill=255, anchor="lm")
    gN = lin_grad(S, S, [(0, (255, 255, 255)), (0.5, (225, 235, 245)), (1, (170, 185, 200))], 90)
    img.alpha_composite(glow_layer(mN, (180, 220, 255), S * 0.012, 0.9))
    img.alpha_composite(fill_mask(mN.filter(ImageFilter.MaxFilter(7)), (10, 20, 30)))
    img.alpha_composite(fill_mask(mN, gN)); img.alpha_composite(gloss(mN, 0.5))
    # play triangle inside the O (cut out, then neon)
    tri = Image.new("L", (S, S), 0); r = oD * 0.26
    ImageDraw.Draw(tri).polygon([(ox - r * 0.6, oy - r), (ox - r * 0.6, oy + r), (ox + r, oy)], fill=255)
    circ = Image.new("L", (S, S), 0); ImageDraw.Draw(circ).ellipse([ox - oD * 0.36, oy - oD * 0.36, ox + oD * 0.36, oy + oD * 0.36], fill=255)
    img.alpha_composite(fill_mask(circ, (6, 14, 22)))
    img.alpha_composite(glow_layer(tri, CYAN, S * 0.008, 1.6)); img.alpha_composite(fill_mask(tri, CYAN))

    # tagline
    d = ImageDraw.Draw(img); fT = F(MED, S * 0.036); yT = S * 0.675
    tag = "FORMULAS   →   RESULTS"
    d.text((cx, yT), tag, font=fT, fill=(225, 235, 240), anchor="mm")
    # letter-spaced look via thin lines either side
    tw = d.textlength(tag, font=fT)
    for sgn in (-1, 1):
        x0 = cx + sgn * (tw / 2 + S * 0.02); d.line([(x0, yT), (x0 + sgn * S * 0.05, yT)], fill=(120, 200, 190), width=max(2, int(S * 0.002)))

    if icons:
        items = [("excel", "EXCEL", GREEN), ("word", "WORD", BLUE), ("ppt", "POWERPOINT", ORANGE), ("pc", "PC TIPS", PURPLE)]
        span = S * 0.68; x0 = cx - span / 2; step = span / 4; iy = S * 0.765; isz = int(S * 0.075)
        fL = F(SEMI, S * 0.020)
        for k, (kind, lab, col) in enumerate(items):
            icx = x0 + step * (k + 0.5)
            img.alpha_composite(icon(kind, isz, col), (int(icx - isz / 2), int(iy - isz / 2)))
            d = ImageDraw.Draw(img)
            d.text((icx, iy + isz * 0.78), lab, font=fL, fill=(230, 236, 240), anchor="mm")
            if k:
                sx = x0 + step * k; d.line([(sx, iy - isz * 0.45), (sx, iy + isz * 0.95)], fill=(90, 110, 120), width=max(2, int(S * 0.0015)))
    # clip everything to the disc + ring glow area
    outer = Image.new("L", (S, S), 0); ImageDraw.Draw(outer).ellipse([cx - R * 1.06, cy - R * 1.06, cx + R * 1.06, cy + R * 1.06], fill=255)
    img.putalpha(ImageChops.multiply(img.getchannel("A"), outer.filter(ImageFilter.GaussianBlur(S * 0.01))))
    return img

def save_logo():
    L = neon_logo(2048)
    bg = Image.new("RGBA", L.size, (3, 6, 10, 255)); bg.alpha_composite(L)
    bg.convert("RGB").save(f"{OUT}/excelnova_logo_neon_2048.png")
    bg.convert("RGB").resize((800, 800), Image.LANCZOS).save(f"{OUT}/excelnova_logo_neon_800.png")
    L.save(f"{OUT}/excelnova_logo_neon_transparent_2048.png")
    return L

def save_watermarks():
    # YouTube "video watermark" (shown small in the corner, becomes a Subscribe button): simple, readable
    S = 1200; img = Image.new("RGBA", (S, S), (0, 0, 0, 0)); cx = cy = S / 2; R = S * 0.44
    disc = Image.new("L", (S, S), 0); ImageDraw.Draw(disc).ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
    img.alpha_composite(fill_mask(disc, (6, 12, 18)))
    ring = Image.new("L", (S, S), 0); ImageDraw.Draw(ring).ellipse([cx - R, cy - R, cx + R, cy + R], outline=255, width=int(S * 0.05))
    ringc = conic(S, [(0, CYAN), (0.35, GREEN), (0.65, YEL), (0.85, GREEN), (1, CYAN)])
    img.alpha_composite(fill_mask(ring.filter(ImageFilter.GaussianBlur(S * 0.03)).point(lambda v: min(255, v * 2)), ringc))
    img.alpha_composite(fill_mask(ring, ringc))
    nm = nova_mark(int(S * 0.56)); img.alpha_composite(nm, (int(cx - S * 0.28), int(cy - S * 0.30)))
    img.resize((600, 600), Image.LANCZOS).save(f"{OUT}/excelnova_watermark_600.png")
    img.resize((150, 150), Image.LANCZOS).save(f"{OUT}/excelnova_watermark_150.png")
    # corner badge for inside videos: mark + EXCELNOVA, transparent
    W, H = 1400, 360; b = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pill = Image.new("L", (W, H), 0); ImageDraw.Draw(pill).rounded_rectangle([10, 10, W - 10, H - 10], H / 2 - 10, fill=255)
    b.alpha_composite(fill_mask(pill, (4, 10, 14, )).point(lambda v: v) if False else fill_mask(pill, (4, 10, 14)))
    b.putalpha(ImageChops.multiply(b.getchannel("A"), Image.new("L", (W, H), 190)))
    rl = Image.new("L", (W, H), 0); ImageDraw.Draw(rl).rounded_rectangle([10, 10, W - 10, H - 10], H / 2 - 10, outline=255, width=10)
    b.alpha_composite(fill_mask(rl, lin_grad(W, H, [(0, GREEN), (0.6, CYAN), (1, YEL)], 0)))
    b.alpha_composite(nova_mark(250), (70, 50))
    d = ImageDraw.Draw(b); fs = 170
    while d.textlength("EXCELNOVA", font=F(BLACK, fs)) > W - 340 - 90: fs -= 4
    f = F(BLACK, fs)
    d.text((340, H / 2), "EXCEL", font=f, fill=WHITE, anchor="lm")
    d.text((340 + d.textlength("EXCEL", font=f), H / 2), "NOVA", font=f, fill=YEL, anchor="lm")
    b.save(f"{OUT}/excelnova_corner_watermark.png")

def save_banner(logo):
    W, H = 2560, 1440
    img = lin_grad(W, H, [(0, (4, 10, 16)), (0.5, (6, 18, 22)), (1, (3, 6, 12))], 20)
    # neon streaks
    st = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(st)
    for k, (y, a) in enumerate([(380, -6), (1080, 5), (560, 3), (900, -4)]):
        sd.line([(-100, y), (W + 100, y + math.tan(math.radians(a)) * W)], fill=255, width=4 if k < 2 else 2)
    cols = lin_grad(W, H, [(0, CYAN), (0.5, GREEN), (1, YEL)], 0)
    img.alpha_composite(fill_mask(st.filter(ImageFilter.GaussianBlur(14)).point(lambda v: min(255, v * 2)), cols))
    img.alpha_composite(fill_mask(st.point(lambda v: v // 2), cols))
    # faint grid
    g = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(g)
    for x in range(0, W, 90): gd.line([(x, 0), (x, H)], fill=18, width=2)
    for y in range(0, H, 54): gd.line([(0, y), (W, y)], fill=18, width=2)
    img.alpha_composite(fill_mask(g, (120, 255, 200)))
    # glow blobs
    blob = Image.new("L", (W, H), 0); bd = ImageDraw.Draw(blob)
    bd.ellipse([700, 380, 1300, 1060], fill=120); bd.ellipse([1500, 450, 2050, 950], fill=70)
    img.alpha_composite(fill_mask(blob.filter(ImageFilter.GaussianBlur(160)), (20, 200, 140)))
    # safe area content (1546 x 423 centred)
    sx0, sy0 = (W - 1546) // 2, (H - 423) // 2
    lg = logo.resize((440, 440), Image.LANCZOS); img.alpha_composite(lg, (sx0 - 20, sy0 - 8))
    tx = sx0 + 450; S = 2048
    fE = F(BLACK, 178)
    mE = text_mask((W, H), (tx, sy0 + 120), "EXCEL", fE, anchor="lm")
    gE = lin_grad(W, H, [(0, (60, 255, 160)), (0.5, (0, 215, 190)), (1, (0, 170, 255))], 60)
    img.alpha_composite(glow_layer(mE, (0, 220, 160), 22, 1.2)); img.alpha_composite(fill_mask(mE, gE)); img.alpha_composite(gloss(mE))
    d = ImageDraw.Draw(img); xN = tx + d.textlength("EXCEL", font=fE) + 10
    mN = text_mask((W, H), (xN, sy0 + 120), "NOVA", fE, anchor="lm")
    img.alpha_composite(glow_layer(mN, (255, 220, 60), 22, 1.0)); img.alpha_composite(fill_mask(mN, lin_grad(W, H, [(0, (255, 240, 120)), (1, (255, 190, 0))], 90))); img.alpha_composite(gloss(mN))
    d = ImageDraw.Draw(img)
    d.text((tx + 6, sy0 + 250), "Excel  •  Word  •  PowerPoint  •  Office  •  PC Tips", font=F(SEMI, 50), fill=(220, 236, 240), anchor="lm")
    lab = "NEW SHORTS EVERY DAY  ▶"; f3 = F(XB, 44); pw = d.textlength(lab, font=f3) + 72
    pm = Image.new("L", (W, H), 0); ImageDraw.Draw(pm).rounded_rectangle([tx, sy0 + 312, tx + pw, sy0 + 392], 40, fill=255)
    img.alpha_composite(glow_layer(pm, (255, 40, 60), 18, 1.0)); img.alpha_composite(fill_mask(pm, (235, 30, 45)))
    d = ImageDraw.Draw(img); d.text((tx + 36, sy0 + 352), lab, font=f3, fill=WHITE, anchor="lm")
    # side icons (outside safe area: desktop/TV)
    for kind, col, x, y in [("excel", GREEN, 260, 560), ("word", BLUE, 380, 860), ("ppt", ORANGE, 2160, 540), ("pc", PURPLE, 2050, 860)]:
        img.alpha_composite(icon(kind, 150, col), (x, y))
    img.convert("RGB").save(f"{OUT}/excelnova_banner_neon.png", optimize=True)
    p = img.convert("RGB").resize((1280, 720)); pd = ImageDraw.Draw(p)
    pd.rectangle([sx0 // 2, sy0 // 2, (sx0 + 1546) // 2, (sy0 + 423) // 2], outline=(255, 0, 0), width=3)
    p.save(f"{OUT}/banner_neon_preview_safe_area.jpg", quality=88)

if __name__ == "__main__":
    logo = save_logo(); save_watermarks(); save_banner(logo)
    print(sorted(os.listdir(OUT)))
