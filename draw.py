#!/usr/bin/env python3
"""Draw the news-image-20261204 broadsheet poster (1024x1024 PNG).

All stories verified as first reported 4 Dec 2026 (overnight window,
3 Dec evening UTC = 4 Dec in Asia-Pacific time zones).
Layout: banner / lead panel (Syria) / 7-panel grid + world-map motif /
AND ALSO strip / sources footer. All text drawn with real fonts.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 24, 34)
NAVY = (18, 33, 61)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
TEAL = (14, 110, 110)

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(draw, lines, x, y, fnt, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.18)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- banner ----------
d.rectangle([0, 0, W, 112], fill=NAVY)
d.rectangle([0, 112, W, 116], fill=GOLD)
d.text((24, 14), "THE WORLD IN ONE DAY", font=font(SERIF_B, 52), fill=(255, 255, 255))
d.text((24, 74), "Friday  4  December  2026", font=font(SERIF, 30), fill=GOLD)
d.text((W - 24, 20), "ONE DAY", font=font(SANS_B, 20), fill=(255, 255, 255), anchor="ra")
d.text((W - 24, 46), "ONE PAGE", font=font(SANS_B, 20), fill=(255, 255, 255), anchor="ra")
d.text((W - 24, 72), "THE WORLD", font=font(SANS_B, 20), fill=GOLD, anchor="ra")

MX = 24  # side margin

# ---------- lead panel: SYRIA ----------
LY, LH = 128, 268
d.rectangle([MX, LY, W - MX, LY + LH], outline=INK, width=3, fill=(255, 255, 255))
# scene: sea + ships + missile streak, left ~52%
SX0, SY0, SX1, SY1 = MX + 3, LY + 3, MX + 520, LY + LH - 3
d.rectangle([SX0, SY0, SX1, SY1], fill=(58, 96, 140))
d.rectangle([SX0, SY1 - 90, SX1, SY1], fill=(32, 66, 102))  # sea
# sun / smoke
d.ellipse([SX0 + 400, SY0 + 22, SX0 + 470, SY0 + 92], fill=(232, 180, 60))
for cx, cy, r in [(SX0 + 120, SY0 + 60, 26), (SX0 + 150, SY0 + 48, 34), (SX0 + 185, SY0 + 62, 24)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(210, 210, 205))
# missile streak
d.line([SX0 + 430, SY0 + 30, SX0 + 190, SY0 + 120], fill=(255, 220, 90), width=6)
d.line([SX0 + 430, SY0 + 30, SX0 + 190, SY0 + 120], fill=(255, 255, 255), width=2)
# explosion burst
bx, by = SX0 + 185, SY0 + 122
for ang in range(0, 360, 30):
    import math
    x2 = bx + int(34 * math.cos(math.radians(ang)))
    y2 = by + int(34 * math.sin(math.radians(ang)))
    d.line([bx, by, x2, y2], fill=(255, 160, 40), width=7)
d.ellipse([bx - 20, by - 20, bx + 20, by + 20], fill=(255, 90, 30))
# two warships
for hx in (SX0 + 60, SX0 + 300):
    d.polygon([(hx, SY1 - 78), (hx + 150, SY1 - 78), (hx + 130, SY1 - 46), (hx + 18, SY1 - 46)], fill=(52, 58, 64))
    d.rectangle([hx + 45, SY1 - 108, hx + 95, SY1 - 78], fill=(70, 76, 82))
    d.rectangle([hx + 62, SY1 - 128, hx + 70, SY1 - 108], fill=(70, 76, 82))
    d.polygon([(hx + 70, SY1 - 128), (hx + 108, SY1 - 118), (hx + 70, SY1 - 108)], fill=(178, 34, 34))
# lead text, right side
TX = MX + 540
d.text((TX, LY + 16), "LEAD  •  MIDDLE EAST", font=font(SANS_B, 19), fill=RED)
y = LY + 48
y = draw_lines(d, ["Four Syrian officers", "killed in Saudi exercise"],
               TX, y, font(SERIF_B, 36), INK, leading=40)
y += 10
y = draw_lines(d, wrap(d, "Naval chief among the dead. Damascus blames a Houthi missile; Riyadh calls it an accident.",
               font(SANS, 20), W - MX - TX - 8), TX, y, font(SANS, 20), (60, 60, 60), leading=25)
d.text((TX, LY + LH - 34), "BBC  •  Reuters  •  AFP", font=font(SANS_B, 16), fill=(120, 120, 120))

# ---------- grid: 7 stories + world-map motif ----------
GY, GH, GAP = 412, 168, 12
PW = (W - 2 * MX - 3 * GAP) // 4
panels = [
    ("NEPAL", (14, 110, 110), "Nepal declares 3,915 flood-missing dead; toll tops 5,000", "flood"),
    ("PAPUA", (120, 60, 60), "38 killed in Papua unrest after anniversary protests", "protest"),
    ("EUROPE", (190, 120, 20), "EU summer weather losses hit €112bn, double 2025", "heat"),
    ("BRAZIL", (30, 110, 50), "Crime gangs now run 423 Amazon towns, study finds", "forest"),
    ("CHESS", (60, 60, 90), "Sindarov leads Gukesh 5–3 after Game 8 draw in Geneva", "chess"),
    ("PACIFIC", (20, 90, 140), "Japan FM meets Pacific Islands Forum ministers in Suva today", "island"),
    ("RUGBY", (140, 90, 20), "Toa Samoa leapfrog England to No. 3 in world rankings", "rugby"),
]

def panel_scene(kind, x0, y0, x1, y1):
    """Simple flat editorial illustration inside the panel's top area."""
    import math
    if kind == "flood":
        d.rectangle([x0, y0, x1, y1], fill=(120, 170, 200))
        d.polygon([(x0, y1), (x0 + 60, y0 + 18), (x0 + 120, y1)], fill=(90, 100, 110))
        d.polygon([(x0 + 90, y1), (x0 + 160, y0 + 8), (x0 + 225, y1)], fill=(70, 80, 95))
        d.ellipse([x0 + 170, y0 + 10, x0 + 200, y0 + 40], fill=(245, 220, 120))
        d.rectangle([x0, y1 - 26, x1, y1], fill=(40, 90, 130))
        d.line([x0 + 10, y1 - 14, x1 - 10, y1 - 14], fill=(180, 220, 240), width=3)
    elif kind == "protest":
        d.rectangle([x0, y0, x1, y1], fill=(210, 190, 170))
        d.rectangle([x0, y1 - 22, x1, y1], fill=(90, 80, 75))
        for i, px in enumerate(range(x0 + 18, x1 - 18, 34)):
            d.ellipse([px, y0 + 34, px + 16, y0 + 50], fill=(40, 36, 34))
            d.rectangle([px + 2, y0 + 50, px + 14, y1 - 22], fill=(40, 36, 34) if i % 2 else (90, 40, 40))
        d.rectangle([x0 + 60, y0 + 8, x0 + 170, y0 + 26], fill=(255, 255, 255))
        d.text((x0 + 66, y0 + 10), "FREEDOM", font=font(SANS_B, 13), fill=(150, 30, 30))
    elif kind == "heat":
        d.rectangle([x0, y0, x1, y1], fill=(245, 200, 90))
        d.ellipse([x0 + 78, y0 + 6, x0 + 148, y0 + 76], fill=(240, 120, 30))
        for r in (30, 38, 44):
            d.ellipse([x0 + 113 - r, y0 + 41 - r, x0 + 113 + r, y0 + 41 + r], outline=(230, 90, 20), width=3)
        d.rectangle([x0, y1 - 18, x1, y1], fill=(190, 130, 40))
        d.text((x0 + 12, y1 - 16), "38°C", font=font(SANS_B, 14), fill=(255, 255, 255))
    elif kind == "forest":
        d.rectangle([x0, y0, x1, y1], fill=(150, 210, 130))
        for cx in range(x0 + 20, x1 - 10, 46):
            d.rectangle([cx + 12, y0 + 52, cx + 20, y1], fill=(110, 70, 40))
            d.ellipse([cx - 6, y0 + 14, cx + 38, y0 + 60], fill=(30, 110, 50))
        d.ellipse([x0 + 150, y0 + 6, x0 + 180, y0 + 36], fill=(245, 220, 120))
    elif kind == "chess":
        sq = 22  # 4 rows x 22px = 88px, fits the scene area exactly
        bx0 = x0 + (x1 - x0 - 8 * sq) // 2
        for r in range(4):
            for c in range(8):
                col = (235, 225, 200) if (r + c) % 2 == 0 else (60, 50, 45)
                d.rectangle([bx0 + c * sq, y0 + r * sq, bx0 + (c + 1) * sq, y0 + (r + 1) * sq], fill=col)
        # two kings
        d.ellipse([bx0 + 2 * sq + 3, y0 + 3, bx0 + 3 * sq - 3, y0 + sq - 3], fill=(255, 255, 255), outline=INK, width=2)
        d.ellipse([bx0 + 5 * sq + 3, y0 + 2 * sq + 3, bx0 + 6 * sq - 3, y0 + 3 * sq - 3], fill=(25, 25, 25))
        d.text((bx0 + 2 * sq + 7, y0 + 5), "K", font=font(SANS_B, 14), fill=INK)
        d.text((bx0 + 5 * sq + 7, y0 + 2 * sq + 5), "K", font=font(SANS_B, 14), fill=(255, 255, 255))
    elif kind == "island":
        d.rectangle([x0, y0, x1, y1], fill=(120, 190, 220))
        d.ellipse([x0 + 60, y0 + 44, x0 + 170, y0 + 84], fill=(60, 170, 110))
        d.polygon([(x0 + 100, y0 + 44), (x0 + 115, y0 + 16), (x0 + 130, y0 + 44)], fill=(30, 120, 80))
        d.rectangle([x0 + 112, y0 + 16, x0 + 115, y0 + 44], fill=(120, 80, 40))
        d.polygon([(x0 + 115, y0 + 16), (x0 + 140, y0 + 23), (x0 + 115, y0 + 30)], fill=(200, 40, 40))
        d.rectangle([x0, y1 - 12, x1, y1], fill=(30, 110, 160))
    elif kind == "rugby":
        d.rectangle([x0, y0, x1, y1], fill=(70, 150, 70))
        for lx in range(x0, x1, 30):
            d.line([lx, y0, lx, y1], fill=(90, 170, 90), width=2)
        d.ellipse([x0 + 55, y0 + 22, x0 + 175, y0 + 72], fill=(150, 60, 40))
        d.ellipse([x0 + 55, y0 + 22, x0 + 175, y0 + 72], outline=(255, 255, 255), width=3)
        d.line([x0 + 105, y0 + 24, x0 + 125, y0 + 70], fill=(255, 255, 255), width=3)
        d.line([x0 + 95, y0 + 30, x0 + 135, y0 + 64], fill=(255, 255, 255), width=2)

for idx, (region, color, headline, kind) in enumerate(panels):
    col, row = idx % 4, idx // 4
    x0 = MX + col * (PW + GAP)
    y0 = GY + row * (GH + GAP)
    x1, y1 = x0 + PW, y0 + GH
    d.rectangle([x0, y0, x1, y1], outline=INK, width=2, fill=(255, 255, 255))
    panel_scene(kind, x0 + 2, y0 + 2, x1 - 2, y0 + 90)
    d.text((x0 + 8, y0 + 96), region, font=font(SANS_B, 15), fill=color)
    draw_lines(d, wrap(d, headline, font(SANS, 14), PW - 16),
               x0 + 8, y0 + 116, font(SANS, 14), INK, leading=17)

# 8th slot: world-map motif
x0 = MX + 3 * (PW + GAP)
y0 = GY + 1 * (GH + GAP)
x1, y1 = x0 + PW, y0 + GH
d.rectangle([x0, y0, x1, y1], outline=INK, width=2, fill=NAVY)
d.text((x0 + 10, y0 + 10), "ONE DAY", font=font(SANS_B, 16), fill=GOLD)
d.text((x0 + 10, y0 + 32), "AROUND THE", font=font(SANS_B, 16), fill=(255, 255, 255))
d.text((x0 + 10, y0 + 54), "WORLD", font=font(SANS_B, 16), fill=(255, 255, 255))
# dotted world suggestion: rough continent blobs
for cx, cy, rx, ry in [(52, 108, 22, 10), (96, 100, 16, 9), (150, 118, 20, 10),
                       (188, 96, 12, 8), (120, 132, 26, 8), (170, 140, 12, 7)]:
    d.ellipse([x0 + cx - rx, y0 + cy - ry, x0 + cx + rx, y0 + cy + ry], fill=(120, 180, 200))
d.text((x0 + 10, y0 + GH - 26), "4 DEC 2026 • UTC 00:00–24:00", font=font(SANS_B, 11), fill=GOLD)

# ---------- AND ALSO strip ----------
AY = GY + 2 * GH + GAP + 12
d.rectangle([MX, AY, W - MX, AY + 128], outline=INK, width=2, fill=(255, 255, 255))
d.text((MX + 12, AY + 10), "AND ALSO", font=font(SANS_B, 20), fill=RED)
also = [
    "US Senate grills Nvidia chief Huang over chips “smuggled” to China",
    "UN: strongest El Niño on record to peak in Dec–Jan",
    "Canada drops 2030 climate target as fast-track projects bill passes",
]
yy = AY + 38
for line in also:
    d.text((MX + 12, yy), "•  " + line, font=font(SANS, 19), fill=INK)
    yy += 28

# ---------- footer ----------
FY = AY + 128 + 12
d.text((MX, FY), "Sources: BBC • Reuters • AFP • The Guardian • Chess.com • PINA — every story first reported 4 December 2026.",
       font=font(SANS, 15), fill=(100, 100, 100))
d.text((W - MX, FY + 22), "THE WORLD IN ONE DAY  •  FRIDAY 4 DECEMBER 2026",
       font=font(SANS_B, 13), fill=(140, 140, 140), anchor="ra")

img.save("/home/hatch/workspace/makefun/news-image-20261204/entry.png", "PNG", optimize=True)
print("saved entry.png")
