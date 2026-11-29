#!/usr/bin/env python3
"""Draw the news-image entry for make.fun bounty news-image-20261128.

A one-page newspaper front page summing up Saturday 28 November 2026:
date masthead, five stories across regions and fields, one ticker line.
Pure Pillow, system fonts only. Output: entry.png, 1024x1024, < 1 MiB.
Run: python3 draw.py
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (110, 108, 100)
SUMMARY = (60, 60, 60)
WHITE = (255, 255, 255)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/truetype/liberation",
    "/usr/share/fonts/truetype/noto",
]


def font(bold=False, serif=False, size=28):
    names = []
    if serif:
        names += ["DejaVuSerif-Bold.ttf", "DejaVuSerif.ttf",
                  "LiberationSerif-Bold.ttf", "LiberationSerif-Regular.ttf"]
    elif bold:
        names += ["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf",
                  "NotoSans-Bold.ttf"]
    else:
        names += ["DejaVuSans.ttf", "LiberationSans-Regular.ttf",
                  "NotoSans-Regular.ttf"]
    for d in FONT_DIRS:
        for n in names:
            p = os.path.join(d, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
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


def text_block(draw, x, y, text, fnt, max_w, fill=INK, spacing=4):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def kicker(draw, x, y, label, color=RED, size=21):
    f = font(bold=True, size=size)
    draw.text((x, y), label, font=f, fill=color)
    return y + size + 3


def panel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=3)


def story(draw, x, y, w, h, kick, headline, summary, art):
    panel(draw, x, y, w, h)
    art(draw, x + 12, y + 12, w - 24, 84)
    ty = kicker(draw, x + 14, y + 106, kick)
    ty = text_block(draw, x + 14, ty + 2, headline,
                    font(bold=True, size=30), w - 28, spacing=2)
    text_block(draw, x + 14, ty + 6, summary,
               font(size=21), w - 28, fill=SUMMARY, spacing=3)


def jet(draw, x, y, s=1.0, fill=WHITE):
    draw.polygon([(x, y), (x + 26 * s, y + 7 * s), (x + 8 * s, y + 9 * s),
                  (x + 14 * s, y + 16 * s)], fill=fill)


def art_lead(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(16, 42, 74))
    # Island outline.
    isl = [(x + 176, y + 36), (x + 214, y + 60), (x + 228, y + 112),
           (x + 210, y + 170), (x + 178, y + 208), (x + 152, y + 154),
           (x + 146, y + 88)]
    draw.polygon(isl, fill=(64, 170, 150), outline=WHITE)
    # Ballot box.
    draw.rectangle([x + 255, y + 120, x + 350, y + 205], fill=WHITE)
    draw.rectangle([x + 278, y + 136, x + 327, y + 146], fill=INK)
    draw.rectangle([x + 292, y + 92, x + 316, y + 138], fill=(245, 220, 120))
    # Jets.
    jet(draw, x + 36, y + 34, 1.1)
    jet(draw, x + 70, y + 66, 0.9)
    jet(draw, x + 300, y + 42, 1.0)
    draw.text((x + 18, y + 12), "33 AIRCRAFT", font=font(bold=True, size=27),
              fill=WHITE)
    draw.text((x + 18, y + h - 30), "22 CITIES + COUNTIES",
              font=font(bold=True, size=18), fill=(190, 225, 255))


def art_eu(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(24, 52, 120))
    cx, cy, r = x + 92, y + 42, 28
    for i in range(12):
        a = 2 * math.pi * i / 12 - math.pi / 2
        sx = cx + r * math.cos(a)
        sy = cy + r * math.sin(a)
        draw.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(245, 200, 70))
    draw.text((x + 170, y + 12), "EUR 45BN", font=font(bold=True, size=34),
              fill=WHITE)
    draw.text((x + 170, y + 52), "UKRAINE LOAN OPEN",
              font=font(bold=True, size=18), fill=(190, 210, 255))
    draw.line([x + 410, y + 18, x + 438, y + 46], fill=(255, 90, 90), width=5)
    draw.line([x + 438, y + 18, x + 410, y + 46], fill=(255, 90, 90), width=5)


def art_palestine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(38, 74, 54))
    draw.rectangle([x + 42, y + 30, x + 150, y + 72], fill=WHITE)
    draw.rectangle([x + 72, y + 42, x + 120, y + 50], fill=INK)
    draw.rectangle([x + 86, y + 12, x + 108, y + 44], fill=(245, 220, 120))
    draw.text((x + 190, y + 10), "2027", font=font(bold=True, size=42),
              fill=WHITE)
    draw.text((x + 190, y + 56), "ELECTIONS URGED",
              font=font(bold=True, size=18), fill=(205, 240, 210))


def art_myanmar(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(52, 48, 44))
    # Broken schoolhouse roof and walls.
    draw.line([x + 70, y + 42, x + 170, y + 16], fill=(210, 180, 120), width=6)
    draw.line([x + 170, y + 16, x + 235, y + 48], fill=(210, 180, 120), width=6)
    draw.rectangle([x + 92, y + 42, x + 150, y + 74], fill=(120, 105, 82))
    draw.rectangle([x + 178, y + 48, x + 224, y + 74], fill=(96, 84, 66))
    for rx, ry in [(70, 76), (130, 80), (205, 78), (260, 74)]:
        draw.polygon([(x + rx, y + ry), (x + rx + 18, y + ry - 8),
                      (x + rx + 34, y + ry)], fill=(150, 140, 120))
    draw.ellipse([x + 292, y + 8, x + 330, y + 34], fill=(150, 150, 150))
    draw.ellipse([x + 322, y + 2, x + 366, y + 30], fill=(175, 175, 175))
    draw.text((x + 300, y + 48), "MAGWAY", font=font(bold=True, size=20),
              fill=WHITE)


def art_quake(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(28, 30, 46))
    pts = [(x + 20, y + 44), (x + 60, y + 44), (x + 78, y + 18),
           (x + 96, y + 68), (x + 116, y + 28), (x + 134, y + 58),
           (x + 160, y + 44), (x + 230, y + 44)]
    draw.line(pts, fill=(120, 230, 160), width=4)
    for r in (10, 20, 30):
        draw.ellipse([x + 392 - r, y + 38 - r, x + 392 + r, y + 38 + r],
                     outline=(255, 90, 90), width=3)
    draw.text((x + 250, y + 8), "6.7", font=font(bold=True, size=34), fill=WHITE)
    draw.text((x + 340, y + 64), "KAMCHATKA", font=font(bold=True, size=14),
              fill=(255, 210, 210))


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Outer frame and top strip.
d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=4)
d.rectangle([10, 10, W - 11, 56], fill=INK)
strip = font(bold=True, size=23)
msg = "WORLD NEWS  •  ONE DAY IN ONE PICTURE"
d.text(((W - d.textlength(msg, font=strip)) / 2, 19), msg,
       font=strip, fill=WHITE)

# Masthead.
date_f = font(bold=True, serif=True, size=50)
date = "SATURDAY 28 NOVEMBER 2026"
d.text(((W - d.textlength(date, font=date_f)) / 2, 66), date,
       font=date_f, fill=INK)
d.line([30, 132, W - 30, 132], fill=INK, width=3)
d.line([30, 138, W - 30, 138], fill=INK, width=1)
sub_f = font(size=20)
sub = "From Taipei's ballot boxes to Brussels, Gaza politics and Kamchatka"
d.text(((W - d.textlength(sub, font=sub_f)) / 2, 146), sub,
       font=sub_f, fill=GREY)

# Lead panel.
px, py, pw, ph = 22, 184, 980, 260
panel(d, px, py, pw, ph)
art_lead(d, px + 12, py + 12, 400, ph - 24)
tx = px + 436
ty = kicker(d, tx, py + 14, "ASIA  •  ELECTION")
ty = text_block(d, tx, ty + 2, "Taiwan votes as warplanes circle",
                font(bold=True, size=38), pw - 460, spacing=2)
text_block(d, tx, ty + 10,
           "Voters choose mayors and county chiefs in 22 cities and "
           "counties; Taiwan reports 33 Chinese aircraft and warships "
           "nearby.",
           font(size=24), pw - 460, fill=SUMMARY, spacing=4)

# Middle and bottom rows.
my, mh, mw = 458, 252, 482
story(d, 22, my, mw, mh, "EUROPE  •  BUDGET",
      "EU leaves budget and Ukraine loan open",
      "Brussels ends without a 2028-34 deal; a 45bn-euro Ukraine loan "
      "stays blocked.", art_eu)
story(d, 520, my, mw, mh, "MIDDLE EAST  •  VOTE",
      "Eight states press Abbas on elections",
      "Eight governments urge Palestinian votes in early 2027.",
      art_palestine)
by = 720
story(d, 22, by, mw, mh, "ASIA  •  WAR",
      "Myanmar school strike kills at least 30",
      "Opposition blames a military strike on a Magway village school.",
      art_myanmar)
story(d, 520, by, mw, mh, "EARTH  •  QUAKE",
      "M6.7 quake rattles Kamchatka",
      "A deep quake strikes near Yelizovo; no tsunami threat is "
      "reported for Guam.", art_quake)

# Footer ticker.
d.rectangle([10, 980, W - 11, 1014], fill=INK)
tick_f = font(bold=True, size=18)
tick = ("ALSO: 14 MIGRANTS DEAD OFF CANARIES  •  AI HUNTS DEALS  •  "
        "FRANCE: 44,500 MARCH")
d.text(((W - d.textlength(tick, font=tick_f)) / 2, 987), tick,
       font=tick_f, fill=WHITE)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
size = os.path.getsize(out)
print(f"saved {out} {img.size} {size} bytes "
      f"({'OK' if size <= 1048576 else 'TOO BIG'})")
