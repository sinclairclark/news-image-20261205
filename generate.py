#!/usr/bin/env python3
"""Render the one-page newspaper front page for Saturday 5 December 2026.

Reads dossier.json, draws a premium newspaper front page with PIL and writes
front-page.png (920x1024, well under the bounty's 1024x1024 / 1 MiB limits).
Deterministic: same input, same bytes.
"""
import json
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
F = "/usr/share/fonts/truetype/noto/"
W, H = 920, 1024
M = 34                      # page margin
CW = W - 2 * M              # content width

PAPER = (248, 243, 231)
INK = (22, 19, 14)
RED = (154, 26, 22)
GRAY = (96, 89, 72)
LIGHT = (233, 226, 208)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(name, size):
    return ImageFont.truetype(F + name, size)


DISPLAY = "NotoSerifDisplay-Black.ttf"
SBLACK = "NotoSerif-Black.ttf"
SBOLD = "NotoSerif-Bold.ttf"
SERIF = "NotoSerif-Regular.ttf"
SITALIC = "NotoSerif-Italic.ttf"
SANSB = "NotoSans-Bold.ttf"
CONDB = "NotoSans-CondensedBold.ttf"
COND = "NotoSans-Condensed.ttf"


def tw(text, fnt):
    return d.textlength(text, font=fnt)


def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(x, y, text, fnt, maxw, lh, color=INK, align="left"):
    for line in wrap(text, fnt, maxw):
        if align == "center":
            d.text((x + (maxw - tw(line, fnt)) / 2, y), line, font=fnt, fill=color)
        else:
            d.text((x, y), line, font=fnt, fill=color)
        y += lh
    return y


def spaced(x, y, text, fnt, color=INK, center=None, gap=3):
    """Letter-spaced text; if center is a width, centre within it."""
    total = sum(tw(ch, fnt) for ch in text) + gap * (len(text) - 1)
    if center is not None:
        x = x + (center - total) / 2
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=color)
        x += tw(ch, fnt) + gap
    return y


def rule(y, thick=3, color=INK):
    d.rectangle([M, y, W - M, y + thick], fill=color)
    return y + thick


def kicker(x, y, text, size=15, color=RED):
    spaced(x, y, text.upper(), font(CONDB, size), color, gap=2)
    return y + size + 6


# ---------------------------------------------------------------- masthead
rule(16, 4)
rule(23, 1)
spaced(M, 34, "MAKE.FUN DAILY  ·  THE ONE-PAGE EDITION  ·  EST. 2026",
       font(CONDB, 14), GRAY, center=CW, gap=2)
mast = font(DISPLAY, 60)
title = "The World in One Page"
d.text((M + (CW - tw(title, mast)) / 2, 48), title, font=mast, fill=INK)
y = 132
f_date = font(SANSB, 12)
d.text((M, y), "Saturday, 5 December 2026", font=f_date, fill=INK)
mid = "VOL. I — No. 340"
d.text((M + (CW - tw(mid, f_date)) / 2, y), mid, font=f_date, fill=GRAY)
right = "PRICE: ONE GLANCE"
d.text((W - M - tw(right, f_date), y), right, font=f_date, fill=INK)
y = rule(y + 20, 4)
y = rule(y + 2, 1)

# ---------------------------------------------------------------- markets band
y += 8
d.rectangle([M, y, W - M, y + 30], fill=INK)
tick = ("MARKETS  ·  S&P 500 7,297 -1.5%  ·  NASDAQ -2.4%  ·  DOW -0.8%  ·  "
        "NIKKEI -2.7%  ·  GOLD $3,783 +0.3%  ·  BRENT $91.63")
tsz = 15
f_tick = font(CONDB, tsz)
while tw(tick, f_tick) > CW - 20 and tsz > 10:
    tsz -= 1
    f_tick = font(CONDB, tsz)
d.text((M + (CW - tw(tick, f_tick)) / 2, y + 6), tick, font=f_tick, fill=PAPER)
y += 42

# ---------------------------------------------------------------- lead + rail
lead_w = 548
rail_x = M + lead_w + 26
rail_w = W - M - rail_x
top = y
yy = kicker(M, y, "Strait of Hormuz — the war at the chokepoint", 15)
yy = para(M, yy, "F-16 DOWN IN THE GULF; PILOT SAVED BY A ROBOT BOAT",
          font(SBLACK, 40), lead_w, 46)
yy += 4
yy = para(M, yy,
          "A US F-16 fighter went down on Friday near the Strait of Hormuz — and its pilot "
          "was plucked from the sea by an American unmanned naval vessel, a rescue no crew "
          "risked its life to make. As the US–Iran war grinds on with no clear exit strategy, "
          "regional leaders voiced open concern, and Iran's top diplomat warned it is “a fact "
          "that at any moment things can go out of control.” Iran has hit at least 15 "
          "US-escorted merchant ships in the strait in two weeks (New York Times count).",
          font(SERIF, 14), lead_w, 19)
lead_bottom = yy

ry = kicker(rail_x, top, "Ukraine", 15)
ry = para(rail_x, ry, "Missile hits Kyiv mall; four killed",
          font(SBOLD, 20), rail_w, 24)
ry += 2
big = font(DISPLAY, 52)
d.text((rail_x, ry), "1.6M", font=big, fill=RED)
ry += 62
ry = para(rail_x, ry,
          "Russian casualties since 2022, the MI6 chief told the Doha Forum — over 600,000 "
          "killed, for just 0.3% of Ukraine taken this year. A missile struck the Oasis "
          "shopping centre in Kyiv, wounding 12 more.",
          font(SERIF, 12.5), rail_w, 16.5)
d.line([rail_x - 13, top + 2, rail_x - 13, max(lead_bottom, ry)], fill=GRAY, width=1)
y = max(lead_bottom, ry) + 10
y = rule(y, 1)

# ---------------------------------------------------------------- three columns
y += 8
col_w = (CW - 2 * 20) // 3
cols = [
    ("China · Disaster", "26", "Killed as truck burns in Fujian tunnel",
     "A truck fire inside a highway tunnel in Fujian province killed 26 people — the "
     "day's deadliest single incident. Early counts said 22; state media raised the toll."),
    ("Russia · Sarov", "5", "Dead in blast at nuclear weapons centre",
     "An explosion and fire tore through Russia's main nuclear weapons research centre "
     "in the secret city of Sarov. Authorities ruled out any radiation leak."),
    ("Health · Zambia", "$40", "Buys a year of HIV protection, delivered",
     "Generic lenacapavir — a twice-yearly jab, nearly 100% effective — reached Zambia "
     "at about $40 per person per year, reaching nearly 190,000 people. Uganda next."),
]
col_top = y
col_bottom = y
for i, (kick, num, head, body) in enumerate(cols):
    x = M + i * (col_w + 20)
    yy = kicker(x, col_top, kick, 13)
    d.text((x, yy), num, font=font(DISPLAY, 44), fill=RED)
    yy += 54
    yy = para(x, yy, head, font(SBOLD, 16.5), col_w, 20)
    yy += 2
    yy = para(x, yy, body, font(SERIF, 12), col_w, 15.5, GRAY if False else INK)
    if i:
        d.line([x - 10, col_top + 2, x - 10, yy], fill=GRAY, width=1)
    col_bottom = max(col_bottom, yy)
y = col_bottom + 8
y = rule(y, 1)

# ---------------------------------------------------------------- four minis
y += 8
mini_w = (CW - 3 * 16) // 4
minis = [
    ("Space · China", "Tianwen-2 touches an asteroid",
     "China's probe sampled Kamo'oalewa — the smallest body ever sampled — from 30 m. "
     "Samples return in 2027."),
    ("Africa · Gambia", "A president chosen by marbles",
     "Gambians voted Saturday, dropping marbles into metal drums to pick their next "
     "president."),
    ("Pakistan · Reko Diq", "30 hostages seized at giant mine",
     "Separatists seized about 30 hostages at the Reko Diq copper-gold mine; at least "
     "two are Australians."),
    ("Cyber · AI", "Hackers breach CIA & FBI systems",
     "Suspected Chinese hackers used an advanced AI tool to breach US networks, as MI6 "
     "warned of AI's risks."),
]
mini_top = y
mini_bottom = y
for i, (kick, head, body) in enumerate(minis):
    x = M + i * (mini_w + 16)
    yy = kicker(x, mini_top, kick, 12)
    yy = para(x, yy, head, font(SBOLD, 14.5), mini_w, 17.5)
    yy += 2
    yy = para(x, yy, body, font(SERIF, 11.5), mini_w, 14.5)
    if i:
        d.line([x - 8, mini_top + 2, x - 8, yy], fill=GRAY, width=1)
    mini_bottom = max(mini_bottom, yy)
y = mini_bottom + 8
y = rule(y, 3)

# ---------------------------------------------------------------- in brief
y += 6
spaced(M, y, "IN BRIEF", font(CONDB, 14), RED, gap=2)
y += 22
briefs = [
    ("WASHINGTON — ", "US payrolls were flat in November (-6,000) yet unemployment fell to 4.0%. "
     "John Bolton drew six months in prison over his memoir; Mike Waltz becomes press secretary on 1 January."),
    ("FORT HOOD — ", "Nidal Hasan, who shot 13 dead in 2009, was executed by firing squad in Texas. "
     "In the Red Sea, Riyadh vowed a military answer to the Houthis; off Tunisia, 23 migrants drowned."),
]
for bold, rest in briefs:
    f_b, f_r = font(SBOLD, 12), font(SERIF, 12)
    lines = wrap(bold + rest, f_r, CW)
    for j, line in enumerate(lines):
        if j == 0 and line.startswith(bold.strip()[:4]):
            d.text((M, y), bold, font=f_b, fill=INK)
            d.text((M + tw(bold, f_b), y), line[len(bold):], font=f_r, fill=INK)
        else:
            d.text((M, y), line, font=f_r, fill=INK)
        y += 15
    y += 3

# ---------------------------------------------------------------- footer
y = rule(y + 2, 1)
y += 6
fin = ("AND FINALLY — Hundreds of dachshunds in festive collars paraded through Zagreb "
       "with their owners on Saturday, the day's most welcome procession.")
y = para(M, y, fin, font(SITALIC, 12.5), CW, 16, INK, align="center")
y += 2
src = ("Sources: Associated Press · AJP · Horizon · Open Chronicle · The News Observatory · "
       "Meskerem Morning Brief · U.S. Bureau of Labor Statistics — full dossier: dossier.json")
y = para(M, y, src, font(COND, 11), CW, 14, GRAY, align="center")
rule(H - 24, 4)
rule(H - 30, 1)

img.save(os.path.join(HERE, "front-page.png"), optimize=True)
print("wrote front-page.png", img.size,
      os.path.getsize(os.path.join(HERE, "front-page.png")), "bytes")
