#!/usr/bin/env python3
"""Render the b7 news front page for Sunday 29 November 2026 (1024x1024).

Dense-grid angle: navy KPI strip of 6 big numbers directly under the
masthead, a 3-card hero row (Spain wide + Hormuz + Crete), cards 4-13 in
two rows of five, a 2-column ALSO list of 30 briefs, and the world map
bottom-right beside the red-bordered DATE CHECK. All 43 stories are drawn
from the shared canon: 13 cards with mini-scenes + 30 one-line briefs.
Deterministic: fixed palette, fixed geometry, no clock, no randomness.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 8
FD = "/usr/share/fonts/truetype/dejavu"

NAVY = (15, 42, 74)
NAVY2 = (23, 58, 102)
INK = (24, 24, 24)
RED = (200, 30, 30)
CREAM = (250, 246, 236)
PAPER = (255, 252, 245)
GREY = (110, 110, 110)
LINE = (180, 170, 150)
SKY = (207, 227, 238)
LAND = (232, 220, 192)
LAND_LN = (190, 175, 130)
GOLD = (212, 160, 40)

BADGE = {"OFFICIAL": (27, 107, 58), "CONFIRMED": (29, 78, 216),
         "REPORTED": (180, 83, 9), "CLAIM": (220, 38, 38)}


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SERIFI = lambda s: font("DejaVuSerif.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)
F_SANSB = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def pill(draw, x, y, w, h, fill, outline=None):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=fill,
                           outline=outline, width=1)


def text_c(draw, cx, y, s, fnt, fill):
    draw.text((cx - draw.textlength(s, font=fnt) / 2, y), s, font=fnt, fill=fill)


# ---------------------------------------------------------------- scenes
def scene_spain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 244))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(120, 160, 110))
    d.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 14], fill=(236, 228, 205))
    d.polygon([(x + w * 0.30, y + 8), (x + w * 0.70, y + 8),
               (x + w * 0.62, y + 22), (x + w * 0.38, y + 22)], fill=(210, 190, 150))
    for i in range(5):
        cx = x + w * (0.36 + i * 0.07)
        d.rectangle([cx, y + 24, cx + 5, y + h - 26], fill=(245, 240, 220))
    # semicircle of seats: PP blue, Vox green, PSOE red, others grey
    cx, cy, r = x + w * 0.82, y + h - 16, 26
    cols = [(29, 78, 216)] * 6 + [(34, 139, 34)] * 3 + [(220, 38, 38)] * 5 + [(150, 150, 150)] * 2
    import math
    for i, c in enumerate(cols):
        a = math.pi * (1 - i / (len(cols) - 1) * 0.92) - math.pi * 0.04
        px, py = cx + r * math.cos(a), cy - r * math.sin(a) * 0.85
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=c)
    d.text((cx - 9, cy - 8), "186", font=F_SANSB(11), fill=NAVY)
    d.rectangle([x + w - 26, y + 6, x + w - 6, y + 16], fill=(220, 38, 38))
    d.rectangle([x + w - 26, y + 6, x + w - 6, y + 11], fill=(255, 204, 0))


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(178, 205, 226))
    d.ellipse([x + w - 34, y + 4, x + w - 12, y + 26], fill=(255, 214, 90))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(52, 110, 165))
    for i, tx in enumerate((0.06, 0.38, 0.68)):
        bx, bw = x + w * tx, w * 0.26
        d.rectangle([bx, y + h * 0.42, bx + bw, y + h * 0.66], fill=(40, 40, 48))
        d.rectangle([bx + 3, y + h * 0.30, bx + bw - 3, y + h * 0.42], fill=(150, 60, 50))
        d.rectangle([bx + bw * 0.2, y + h * 0.22, bx + bw * 0.45, y + h * 0.30], fill=(240, 240, 240))
    for mx, my in ((0.30, 0.72), (0.62, 0.78), (0.86, 0.70)):
        px, py = x + w * mx, y + h * my
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(30, 30, 30))
        for dx, dy in ((-7, 0), (7, 0), (0, -7), (0, 7), (-5, -5), (5, 5)):
            d.line([px, py, px + dx, py + dy], fill=(30, 30, 30), width=2)


def scene_boat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 218, 235))
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(46, 120, 175))
    d.polygon([(x + w * 0.12, y + h * 0.60), (x + w * 0.88, y + h * 0.60),
               (x + w * 0.78, y + h * 0.78), (x + w * 0.22, y + h * 0.78)], fill=(120, 70, 40))
    for i in range(7):
        px = x + w * (0.22 + i * 0.09)
        d.ellipse([px, y + h * 0.36, px + 9, y + h * 0.36 + 9], fill=(255, 220, 180))
        d.rectangle([px - 1, y + h * 0.36 + 9, px + 10, y + h * 0.60], fill=(220, 80, 60) if i % 2 else (40, 90, 160))
    d.ellipse([x + w * 0.80, y + h * 0.10, x + w * 0.80 + 18, y + h * 0.10 + 18],
              outline=(230, 90, 40), width=4)
    d.polygon([(x, y + h * 0.66), (x + w * 0.30, y + h * 0.52), (x + w * 0.55, y + h * 0.66)],
              fill=(214, 196, 150))


def scene_dove(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 226, 240))
    d.rectangle([x, y, x + w * 0.5, y + h], fill=(60, 110, 200))
    d.rectangle([x + w * 0.5, y, x + w, y + h], fill=(255, 214, 60))
    d.ellipse([x + w * 0.30, y + h * 0.30, x + w * 0.62, y + h * 0.62], fill=(255, 255, 255))
    d.ellipse([x + w * 0.56, y + h * 0.24, x + w * 0.72, y + h * 0.40], fill=(255, 255, 255))
    d.polygon([(x + w * 0.70, y + h * 0.30), (x + w * 0.86, y + h * 0.34),
               (x + w * 0.70, y + h * 0.40)], fill=(255, 170, 0))
    d.polygon([(x + w * 0.30, y + h * 0.34), (x + w * 0.52, y + h * 0.14),
               (x + w * 0.58, y + h * 0.40)], fill=(235, 235, 235))
    d.line([x + w * 0.10, y + h * 0.82, x + w * 0.42, y + h * 0.72], fill=(60, 140, 70), width=3)
    d.ellipse([x + w * 0.12, y + h * 0.76, x + w * 0.12 + 8, y + h * 0.76 + 8], fill=(60, 140, 70))


def scene_capsule(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 42, 84))
    for sx, sy in ((0.15, 0.2), (0.8, 0.15), (0.6, 0.3), (0.3, 0.1), (0.9, 0.4)):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3], fill=(255, 255, 255))
    d.pieslice([x + w * 0.28, y - 6, x + w * 0.72, y + h * 0.44], 180, 360, fill=(220, 60, 50))
    d.pieslice([x + w * 0.36, y - 2, x + w * 0.64, y + h * 0.40], 180, 360, fill=(255, 255, 255))
    for lx in (0.32, 0.5, 0.68):
        d.line([x + w * lx, y + h * 0.30, x + w * (lx - 0.06), y + h * 0.52], fill=(255, 255, 255), width=1)
    d.rounded_rectangle([x + w * 0.40, y + h * 0.52, x + w * 0.60, y + h * 0.74],
                        radius=6, fill=(200, 200, 205))
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(198, 164, 120))


def scene_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 236, 226))
    d.polygon([(x, y + h), (x + w * 0.3, y + h * 0.55), (x + w * 0.6, y + h * 0.75),
               (x + w, y + h * 0.5), (x + w, y + h)], fill=(120, 170, 110))
    d.rectangle([x + w * 0.30, y + h * 0.42, x + w * 0.70, y + h * 0.86], fill=(255, 255, 255),
                outline=(150, 150, 150))
    d.rectangle([x + w * 0.42, y + h * 0.42, x + w * 0.58, y + h * 0.50], fill=(40, 40, 40))
    d.rectangle([x + w * 0.47, y + h * 0.30, x + w * 0.53, y + h * 0.44], fill=(220, 38, 38))
    d.rectangle([x + w * 0.44, y + h * 0.33, x + w * 0.56, y + h * 0.39], fill=(220, 38, 38))
    d.rectangle([x + w * 0.66, y + h * 0.18, x + w * 0.76, y + h * 0.30], fill=(255, 255, 255),
                outline=(120, 120, 120))
    d.line([x + w * 0.68, y + h * 0.27, x + w * 0.71, y + h * 0.24, x + w * 0.74, y + h * 0.28],
           fill=(27, 107, 58), width=2)


def scene_wall(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 206, 170))
    for r in range(3):
        for c in range(6):
            bx, by = x + c * (w / 6), y + h * 0.55 + r * (h * 0.15)
            d.rectangle([bx + 1, by + 1, bx + w / 6 - 1, by + h * 0.15 - 1], fill=(205, 185, 145))
    d.ellipse([x + w * 0.36, y + h * 0.12, x + w * 0.64, y + h * 0.55], fill=(212, 160, 40))
    d.rectangle([x + w * 0.30, y + h * 0.52, x + w * 0.70, y + h * 0.60], fill=(240, 230, 210))
    d.rectangle([x + w * 0.14, y + h * 0.30, x + w * 0.20, y + h * 0.55], fill=(240, 230, 210))
    d.polygon([(x + w * 0.14, y + h * 0.30), (x + w * 0.17, y + h * 0.22),
               (x + w * 0.20, y + h * 0.30)], fill=(200, 60, 60))


def scene_truck(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 214, 170))
    d.polygon([(x, y + h * 0.55), (x + w * 0.4, y + h * 0.30), (x + w * 0.7, y + h * 0.45),
               (x + w, y + h * 0.35), (x + w, y + h), (x, y + h)], fill=(170, 130, 95))
    d.rectangle([x + w * 0.12, y + h * 0.55, x + w * 0.52, y + h * 0.78], fill=(90, 70, 55))
    d.rectangle([x + w * 0.55, y + h * 0.58, x + w * 0.74, y + h * 0.78], fill=(140, 90, 60))
    d.rectangle([x + w * 0.60, y + h * 0.62, x + w * 0.72, y + h * 0.70], fill=(180, 220, 240))
    for wx in (0.22, 0.44, 0.66):
        d.ellipse([x + w * wx, y + h * 0.74, x + w * wx + 10, y + h * 0.74 + 10], fill=(30, 30, 30))
    d.ellipse([x + w * 0.82, y + h * 0.10, x + w * 0.82 + 20, y + h * 0.10 + 20], fill=(255, 214, 90))


def scene_drone(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 190))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(150, 120, 90))
    for bx in (0.08, 0.32, 0.56, 0.78):
        d.rectangle([x + w * bx, y + h * 0.58, x + w * (bx + 0.18), y + h * 0.72], fill=(120, 100, 80))
    cx, cy = x + w * 0.5, y + h * 0.32
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        ex, ey = cx + dx * w * 0.22, cy + dy * h * 0.22
        d.line([cx, cy, ex, ey], fill=(50, 50, 50), width=3)
        d.ellipse([ex - 11, ey - 3, ex + 11, ey + 3], fill=(180, 180, 180))
    d.rectangle([cx - 10, cy - 6, cx + 10, cy + 6], fill=(40, 40, 45))
    d.ellipse([cx - 4, cy - 10, cx + 4, cy - 2], fill=(220, 60, 50))


def scene_street(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 205, 215))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(120, 120, 125))
    d.rectangle([x, y, x + w * 0.22, y + h * 0.62], fill=(170, 150, 120))
    d.rectangle([x + w * 0.78, y, x + w, y + h * 0.62], fill=(160, 140, 115))
    for i in range(6):
        px = x + w * (0.28 + i * 0.09)
        d.ellipse([px, y + h * 0.38, px + 9, y + h * 0.38 + 9], fill=(255, 220, 180))
        d.rectangle([px - 1, y + h * 0.38 + 9, px + 10, y + h * 0.62], fill=(60, 90, 140) if i % 2 else (200, 70, 60))
    d.rectangle([x + w * 0.62, y + h * 0.40, x + w * 0.74, y + h * 0.62], fill=(40, 60, 110))


def scene_tennis(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(90, 160, 110))
    d.rectangle([x + w * 0.10, y + h * 0.16, x + w * 0.90, y + h * 0.86], fill=(70, 110, 190))
    d.rectangle([x + w * 0.10, y + h * 0.16, x + w * 0.90, y + h * 0.86], outline=(255, 255, 255), width=2)
    d.line([x + w * 0.10, y + h * 0.51, x + w * 0.90, y + h * 0.51], fill=(255, 255, 255), width=2)
    d.line([x + w * 0.50, y + h * 0.16, x + w * 0.50, y + h * 0.86], fill=(255, 255, 255), width=1)
    d.ellipse([x + w * 0.68, y + h * 0.30, x + w * 0.68 + 12, y + h * 0.30 + 12], fill=(220, 235, 60))
    d.ellipse([x + w * 0.14, y + h * 0.60, x + w * 0.14 + 16, y + h * 0.60 + 16], fill=(212, 160, 40))
    d.rectangle([x + w * 0.14 + 5, y + h * 0.60 - 6, x + w * 0.14 + 11, y + h * 0.60], fill=(212, 160, 40))


def scene_andes(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 224, 240))
    d.polygon([(x, y + h), (x + w * 0.25, y + h * 0.25), (x + w * 0.5, y + h),
               (x + w * 0.7, y + h * 0.35), (x + w, y + h)], fill=(110, 140, 90))
    d.polygon([(x + w * 0.18, y + h * 0.38), (x + w * 0.25, y + h * 0.25),
               (x + w * 0.32, y + h * 0.38)], fill=(255, 255, 255))
    d.polygon([(x + w * 0.64, y + h * 0.46), (x + w * 0.70, y + h * 0.35),
               (x + w * 0.76, y + h * 0.46)], fill=(255, 255, 255))
    d.rectangle([x + w * 0.38, y + h * 0.55, x + w * 0.62, y + h * 0.88], fill=(255, 255, 255),
                outline=(150, 150, 150))
    d.rectangle([x + w * 0.46, y + h * 0.55, x + w * 0.54, y + h * 0.62], fill=(40, 40, 40))
    d.rectangle([x + w * 0.80, y + h * 0.08, x + w * 0.80 + 16, y + h * 0.08 + 10], fill=(255, 214, 90))
    d.rectangle([x + w * 0.80, y + h * 0.08 + 10, x + w * 0.80 + 16, y + h * 0.08 + 20], fill=(60, 90, 200))


def scene_rocket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(188, 216, 238))
    d.ellipse([x + w * 0.10, y + h * 0.10, x + w * 0.10 + 26, y + h * 0.10 + 14], fill=(255, 255, 255))
    d.ellipse([x + w * 0.60, y + h * 0.22, x + w * 0.60 + 34, y + h * 0.22 + 16], fill=(255, 255, 255))
    d.rectangle([x + w * 0.12, y + h * 0.30, x + w * 0.12 + 8, y + h * 0.78], fill=(120, 120, 125))
    cx = x + w * 0.48
    d.polygon([(cx, y + h * 0.06), (cx + 12, y + h * 0.30), (cx - 12, y + h * 0.30)], fill=(220, 60, 50))
    d.rectangle([cx - 12, y + h * 0.30, cx + 12, y + h * 0.72], fill=(245, 245, 245))
    d.rectangle([cx - 12, y + h * 0.44, cx + 12, y + h * 0.52], fill=(40, 90, 170))
    d.polygon([(cx - 12, y + h * 0.60), (cx - 24, y + h * 0.78), (cx - 12, y + h * 0.78)], fill=(220, 60, 50))
    d.polygon([(cx + 12, y + h * 0.60), (cx + 24, y + h * 0.78), (cx + 12, y + h * 0.78)], fill=(220, 60, 50))
    d.polygon([(cx - 7, y + h * 0.72), (cx + 7, y + h * 0.72), (cx, y + h * 0.95)], fill=(255, 170, 40))
    d.rectangle([x, y + h * 0.88, x + w, y + h], fill=(60, 130, 90))


SCENES = {1: scene_spain, 2: scene_tanker, 3: scene_boat, 4: scene_dove,
          5: scene_capsule, 6: scene_ballot, 7: scene_wall, 8: scene_truck,
          9: scene_drone, 10: scene_street, 11: scene_tennis, 12: scene_andes,
          13: scene_rocket}

CARDS = [
    (1, "OFFICIAL", "MADRID · EUROPE · ELECTION",
     "Spain's right wins 186 of 350 seats; Sánchez concedes",
     "PP 132 + UPN 2 · Vox 52 · Others 48 · PSOE 116 — a majority is 176.",
     "WHY IT MATTERS: Ends Sánchez's 8 years in power. Congress meets 23 Dec.",
     "Interior Ministry · RTÉ · CNN · France 24", "Turnout over 79%, highest since 1982"),
    (2, "CLAIM", "STRAIT OF HORMUZ · MIDDLE EAST · CONFLICT",
     "Iran's Guards say 3 tankers hit mines in Hormuz",
     "Not verified: US says main lanes are clear.",
     "Sun 29 Nov.", "Tasnim · Al Jazeera · CENTCOM", "3 TANKERS HIT"),
    (3, "OFFICIAL", "CRETE, GREECE · EUROPE · MIGRATION",
     "Crete sees 2,027 migrant arrivals in one day",
     "2,027 in 24 h, most this year, minister says.",
     "Sun 29 Nov.", "Kathimerini · AA · Greek Herald", "2,027 ARRIVALS"),
    (4, "CONFIRMED", "KYIV · EASTERN EUROPE · DIPLOMACY",
     "Zelensky offers a ceasefire on the current front line",
     "“A very careful compromise,” he says.",
     "About 08:00 UTC report.", "Al Jazeera · Kyiv Post", None),
    (5, "OFFICIAL", "INNER MONGOLIA · ASIA-PACIFIC · SPACE",
     "Shenzhou-23 lands with Pakistan's first astronaut",
     "189 days in orbit for two of the three crew.",
     "21:21 UTC landing.", "Xinhua · CMSA · RTHK", "LANDED 21:21 UTC"),
    (6, "OFFICIAL", "BERN · EUROPE · REFERENDUM",
     "Swiss voters ease limits on arms exports",
     "54.3% yes in the national referendum.",
     "11:00 UTC polls close.", "swissinfo · AFP", "54.3% YES"),
    (7, "OFFICIAL", "JERUSALEM · MIDDLE EAST · SECURITY",
     "Israel backs pilot deployment of Gaza stabilisation force",
     "Its task: disarm Hamas. Ben-Gvir votes no.",
     "Sun 29 Nov.", "France 24 · CNBC · Arab News", "PILOT APPROVED"),
    (8, "CONFIRMED", "KOHLU, PAKISTAN · SOUTH ASIA · ATTACK",
     "Gunmen kill 11 coal miners in Balochistan",
     "11 dead, taken from two trucks, police say.",
     "Sun 29 Nov.", "Reuters · Dawn · Arab News", "11 MINERS KILLED"),
    (9, "REPORTED", "W. KORDOFAN · AFRICA · CONFLICT",
     "Drone strikes kill 14 civilians in Sudan",
     "14 dead: 8 in a car, 6 in a restaurant.",
     "Sun 29 Nov.", "AFP · Sudan Tribune", "14 KILLED"),
    (10, "CONFIRMED", "SHARIATPUR · SOUTH ASIA · UNREST",
     "Lockdown clashes kill 2 in Bangladesh",
     "2 dead as Awami League lockdown begins.",
     "Sun 29 Nov.", "Dhaka Tribune · TBS · ANI", "2 KILLED"),
    (11, "OFFICIAL", "BOLOGNA, ITALY · EUROPE · SPORT",
     "Italy beat Spain to win a 4th straight Davis Cup",
     "Italy 2-1 Spain, their 4th title in a row.",
     "About 22:00 UTC title won.", "ITF · Tennis Majors", "ITALY 2-1 SPAIN"),
    (12, "CONFIRMED", "QUITO · LATIN AMERICA · ELECTION",
     "Ecuador votes early for mayors; Quito mayor Muñoz leads",
     "39.9% for Muñoz; 79% of tallies counted.",
     "22:00 UTC polls close.", "Primicias · Vistazo · Extra", "PARTIAL COUNT"),
    (13, "OFFICIAL", "CAPE CANAVERAL · N. AMERICA · SPACE",
     "SpaceX launches Cygnus XL cargo ship to the ISS",
     "About 11,000 lb of cargo; due at ISS 1 Dec.",
     "15:47 UTC launch.", "NASA · SpaceX · Space.com", "LAUNCHED 15:47 UTC"),
]

BRIEFS = [
    (14, "Kyiv: 101 of 140 Russian drones downed", "Air Force"),
    (15, "Ukraine: Russian strikes kill at least 3", "AP"),
    (16, "Moscow: says it downed 1,017 drones — CLAIM", "MoD"),
    (17, "Russia: drones hit a rubber factory", "Kyiv Independent"),
    (18, "Albania: second day of street clashes", "Euronews"),
    (19, "Moldova: Gagauzia elects a governor", "Moldova 1"),
    (20, "Vatican: Pope Leo XIV opens Advent", "Vatican News"),
    (21, "Football: Arsenal 2-2 Man City", "Premier League"),
    (22, "Rugby: France beat South Africa 40-34", "AP"),
    (23, "MotoGP: Fernandez wins in Valencia", "MotoGP"),
    (24, "Chess: Sindarov leads Gukesh 3-2 in Geneva", "FIDE"),
    (25, "Israel: Netanyahu-Eisenkot talks fail", "Reuters"),
    (26, "Riyadh: says it downed 3 missiles — CLAIM", "Coalition"),
    (27, "Pakistan: to send troops to Saudi Arabia", "AP"),
    (28, "Gulf: US says it hit Iran mine boat — CLAIM", "CENTCOM"),
    (29, "Iran: says US drone hit a fishing boat — CLAIM", "Xinhua"),
    (30, "Jordan: church attack toll rises to 10", "Petra"),
    (31, "OPEC+: puts off 2027 quotas until June", "OPEC"),
    (32, "Formula 1: Antonelli wins Qatar Grand Prix", "F1"),
    (33, "Kazakhstan: council elections, 58.6% turnout", "CEC"),
    (34, "Libya: recalls its ambassador to Ukraine", "AA"),
    (35, "Algeria: FLN leads local election results", "ANIE"),
    (36, "DR Congo: Ebola deaths pass 6,000", "AFP"),
    (37, "Karachi: building collapse toll rises to 16", "Dawn"),
    (38, "India: highway crash kills 13 pilgrims", "Police"),
    (39, "Seoul: Kim-Xi summit not confirmed", "Korea Times"),
    (40, "China: rocket puts 4 satellites in orbit", "Xinhua"),
    (41, "Cricket: NZ lead India by 243 runs", "Cricinfo"),
    (42, "United States: storms delay over 5,000 flights", "AP"),
    (43, "Skiing: Shiffrin's 100th slalom podium", "AP"),
]

KPIS = [("186", "SEATS · SPAIN RIGHT WINS"), ("3", "TANKERS · HORMUZ MINES CLAIM"),
        ("2,027", "ARRIVALS · CRETE IN ONE DAY"), ("54.3%", "YES · SWISS ARMS VOTE"),
        ("1,246", "DRONES · CLAIMED DOWNED"), ("6,000", "EBOLA · DEATHS IN CONGO")]

UTC = [("08:00", "Zelensky ceasefire offer"), ("11:00", "Swiss polls shut"),
       ("15:47", "Cygnus launch"), ("19:00", "Spain polls shut"),
       ("21:21", "Shenzhou lands"), ("22:00", "Italy win Davis Cup")]

REGIONS = [("Europe", 11), ("Middle East", 9), ("Eastern Europe", 5), ("South Asia", 4),
           ("Africa", 4), ("North America", 3), ("East Asia", 2), ("Asia-Pacific", 1),
           ("Latin America", 1), ("Central Asia", 1), ("Global", 1), ("Oceania", 1)]

PINS = [(1, -3.7, 40.4), (2, 56.5, 26.5), (3, 25.0, 35.3), (4, 30.5, 50.4),
        (5, 112.0, 41.0), (6, 7.4, 46.9), (7, 35.2, 31.8), (8, 69.5, 30.0),
        (9, 28.0, 12.0), (10, 90.4, 23.2), (11, 11.3, 44.5), (12, -78.5, -0.2),
        (13, -80.6, 28.4)]
PIN_NAMES = ["1 Madrid", "2 Hormuz", "3 Crete", "4 Kyiv", "5 Inner Mongolia",
             "6 Bern", "7 Jerusalem", "8 Kohlu", "9 W. Kordofan", "10 Shariatpur",
             "11 Bologna", "12 Quito", "13 Cape Canaveral"]


def draw_card(d, x, y, w, h, card, scene_h, head_px, body_px, max_body):
    num, badge, kicker, head, body, body2, src, callout = card
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=LINE, width=1)
    sh = scene_h
    SCENES[num](d, x + 1, y + 1, w - 2, sh)
    d.rectangle([x + 1, y + 1, x + w - 1, y + sh], outline=LINE, width=1)
    # number disc
    d.ellipse([x + 6, y + 6, x + 24, y + 24], fill=(255, 255, 255), outline=NAVY, width=2)
    ns = str(num)
    d.text((x + 15 - d.textlength(ns, font=F_SANSB(11)) / 2, y + 7), ns,
           font=F_SANSB(11), fill=NAVY)
    # badge pill top-right
    bf = F_SANSB(9)
    bw = d.textlength(badge, font=bf) + 12
    pill(d, x + w - bw - 6, y + 6, bw, 17, BADGE[badge])
    d.text((x + w - bw, y + 8), badge, font=bf, fill=(255, 255, 255))
    # callout chip bottom-right of scene
    if callout:
        cf = F_SANSB(8)
        cw = d.textlength(callout, font=cf) + 10
        pill(d, x + w - cw - 5, y + sh - 19, cw, 14, (20, 20, 20))
        d.text((x + w - cw, y + sh - 18), callout, font=cf, fill=(255, 255, 255))
    tx = x + 7
    tw = w - 14
    cy = y + sh + 5
    kf = F_SANSB(8)
    while d.textlength(kicker, font=kf) > tw and kf.size > 6:
        kf = F_SANSB(kf.size - 1)
    d.text((tx, cy), kicker, font=kf, fill=RED)
    cy += 11
    hf = F_SANSB(head_px)
    hlh = head_px + 3
    for ln in wrap(d, head, hf, tw)[:2]:
        d.text((tx, cy), ln, font=hf, fill=INK)
        cy += hlh
    cy += 1
    bf2 = F_SANS(body_px)
    blh = body_px + 2
    combined = (body + " " + body2) if body2 else body
    for ln in wrap(d, combined, bf2, tw)[:max_body]:
        d.text((tx, cy), ln, font=bf2, fill=(50, 50, 50))
        cy += blh
    sf = F_SERIFI(8)
    sw = d.textlength(src, font=sf)
    d.text((x + w - 7 - sw, y + h - 12), src, font=sf, fill=GREY)


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=LINE, width=1)
    d.text((x + 8, y + 4), "WHERE IT HAPPENED", font=F_SANSB(11), fill=NAVY)
    d.text((x + 8 + d.textlength("WHERE IT HAPPENED", font=F_SANSB(11)) + 8, y + 5),
           "pins = picture numbers", font=F_SERIFI(9), fill=GREY)
    mx, my, mw, mh = x + 6, y + 22, w - 12, h - 52
    d.rectangle([mx, my, mx + mw, my + mh], fill=SKY, outline=LINE)
    lon0, lon1, lat0, lat1 = -125.0, 175.0, -50.0, 78.0

    def proj(lon, lat):
        return (mx + (lon - lon0) / (lon1 - lon0) * mw,
                my + (lat1 - lat) / (lat1 - lat0) * mh)

    continents = [
        [(-168, 65), (-150, 70), (-125, 71), (-105, 70), (-90, 73), (-80, 73),
         (-70, 62), (-60, 55), (-65, 45), (-75, 38), (-81, 25), (-90, 21),
         (-97, 16), (-105, 22), (-114, 29), (-125, 42), (-135, 58), (-155, 58), (-168, 60)],
        [(-80, 10), (-75, 5), (-70, -5), (-60, -10), (-50, -5), (-40, -10),
         (-35, -20), (-45, -30), (-55, -35), (-65, -40), (-70, -30), (-75, -20), (-80, -5)],
        [(-10, 36), (-5, 44), (-2, 48), (0, 51), (5, 55), (10, 58), (15, 60),
         (20, 65), (25, 70), (30, 70), (35, 68), (40, 60), (30, 55), (25, 50),
         (20, 45), (15, 40), (10, 38), (5, 36), (0, 38), (-5, 36)],
        [(-10, 35), (-5, 30), (0, 32), (10, 35), (20, 32), (30, 31), (35, 28),
         (40, 20), (45, 11), (50, 5), (45, -5), (40, -15), (35, -25), (30, -30),
         (20, -35), (15, -25), (10, -10), (5, 0), (0, 5), (-5, 5), (-10, 10), (-15, 20)],
        [(40, 68), (60, 70), (80, 73), (100, 76), (120, 73), (140, 72), (160, 70),
         (170, 66), (160, 60), (150, 55), (140, 45), (130, 40), (120, 35), (110, 25),
         (105, 15), (100, 10), (95, 15), (90, 20), (85, 15), (80, 8), (75, 10),
         (70, 20), (60, 25), (55, 30), (50, 30), (45, 35), (40, 40), (35, 45), (40, 55)],
        [(113, -22), (120, -15), (130, -12), (140, -15), (145, -20), (150, -25),
         (150, -35), (140, -38), (130, -32), (120, -30), (113, -25)],
    ]
    for poly in continents:
        d.polygon([proj(lo, la) for lo, la in poly], fill=LAND, outline=LAND_LN)
    for num, lon, lat in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
        ns = str(num)
        d.text((px - d.textlength(ns, font=F_SANSB(8)) / 2, py - 6), ns,
               font=F_SANSB(8), fill=(255, 255, 255))
    ly = my + mh + 5
    lf = F_SANS(8)
    row1 = "  ·  ".join(PIN_NAMES[:7])
    row2 = "  ·  ".join(PIN_NAMES[7:])
    d.text((x + 8, ly), row1, font=lf, fill=(60, 60, 60))
    d.text((x + 8, ly + 11), row2, font=lf, fill=(60, 60, 60))


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # utility bar
    d.rectangle([0, 0, W, 22], fill=NAVY)
    d.text((M, 4), "THE WORLD IN ONE DAY", font=F_SANSB(11), fill=(255, 255, 255))
    s = "43 STORIES · 12 REGIONS · 13 DRAWN SCENES"
    d.text((W - M - d.textlength(s, font=F_SANSB(11)), 4), s, font=F_SANSB(11),
           fill=(255, 214, 90))
    # masthead
    text_c(d, W // 2, 26, "Sunday 29 November 2026", F_SERIF(44), NAVY)
    d.line([M, 76, W - M, 76], fill=NAVY, width=2)
    # deck
    text_c(d, W // 2, 80, "Spain swings right, Iran claims 3 tankers hit Hormuz mines, "
           "Crete sees 2,027 arrivals in a day", F_SERIFI(15), RED)
    # KPI strip
    ky, kh = 100, 42
    d.rectangle([M, ky, W - M, ky + kh], fill=NAVY)
    cw = (W - 2 * M) / 6
    for i, (num, lab) in enumerate(KPIS):
        cx = M + cw * i
        if i:
            d.line([cx, ky + 6, cx, ky + kh - 6], fill=(90, 120, 160), width=1)
        text_c(d, cx + cw / 2, ky + 3, num, F_SANSB(21), (255, 255, 255))
        text_c(d, cx + cw / 2, ky + 27, lab, F_SANSB(8), (255, 214, 90))
    # UTC strip
    uy = 148
    d.rectangle([M, uy, W - M, uy + 17], fill=(232, 226, 210))
    parts, px = [], M + 6
    d.text((px, uy + 3), "SUNDAY IN UTC", font=F_SANSB(9), fill=NAVY)
    px += d.textlength("SUNDAY IN UTC", font=F_SANSB(9)) + 10
    for t, lab in UTC:
        d.text((px, uy + 3), t, font=F_SANSB(9), fill=RED)
        px += d.textlength(t, font=F_SANSB(9)) + 4
        d.text((px, uy + 3), lab, font=F_SANS(9), fill=INK)
        px += d.textlength(lab, font=F_SANS(9)) + 12
    # region pills
    py = 170
    px = M
    for name, n in REGIONS:
        s = f"{name} {n}"
        wpx = d.textlength(s, font=F_SANSB(9)) + 12
        pill(d, px, py, wpx, 16, (255, 255, 255), outline=NAVY)
        d.text((px + 6, py + 3), s, font=F_SANSB(9), fill=NAVY)
        px += wpx + 5
    # hero row: Spain wide + Hormuz + Crete
    hy, hh = 192, 164
    draw_card(d, M, hy, 548, hh, CARDS[0], 64, 17, 11, 2)
    draw_card(d, M + 548 + 6, hy, 224, hh, CARDS[1], 56, 13, 10, 2)
    draw_card(d, M + 548 + 6 + 224 + 6, hy, 222, hh, CARDS[2], 56, 13, 10, 2)
    # rows of five: cards 4-8, 9-13
    cw5 = (W - 2 * M - 4 * 6) / 5
    for r, y0 in enumerate((362, 490)):
        for c in range(5):
            card = CARDS[3 + r * 5 + c]
            draw_card(d, M + c * (cw5 + 6), y0, cw5, 124, card, 38, 11, 9, 3)
    # ALSO list
    ay = 618
    d.text((M, ay), "ALSO ON SUNDAY 29 NOVEMBER", font=F_SANSB(11), fill=NAVY)
    s = "30 more stories, each with its source"
    d.text((M + d.textlength("ALSO ON SUNDAY 29 NOVEMBER", font=F_SANSB(11)) + 8, ay + 1),
           s, font=F_SERIFI(10), fill=GREY)
    d.line([M, ay + 16, W - M, ay + 16], fill=NAVY, width=1)
    bf = F_SANS(10)
    for i, (n, txt, src) in enumerate(BRIEFS):
        col = 0 if i < 15 else 1
        row = i if i < 15 else i - 15
        bx = M if col == 0 else W // 2 + 4
        by = ay + 20 + row * 11
        d.text((bx, by), f"{n}", font=F_SANSB(10), fill=RED)
        d.text((bx + 20, by), txt, font=bf, fill=INK)
        sw = d.textlength(f"({src})", font=F_SERIFI(9))
        d.text((bx + 20 + d.textlength(txt, font=bf) + 4, by), f"({src})",
               font=F_SERIFI(9), fill=GREY)
    # bottom row: DATE CHECK left, map right
    by0, bh = 806, 132
    d.rectangle([M, by0, M + 396, by0 + bh], fill=PAPER, outline=RED, width=3)
    tw = d.textlength("DATE CHECK", font=F_SANSB(12)) + 14
    d.rectangle([M + 3, by0 + 3, M + 3 + tw, by0 + 22], fill=RED)
    d.text((M + 10, by0 + 6), "DATE CHECK", font=F_SANSB(12), fill=(255, 255, 255))
    dc1 = "Not Sunday's news — Sat 28: Taiwan local elections · Victoria votes · Kunar blast · Myanmar air strikes · LA quake · Libertadores final · Falklands ruling."
    dc2 = "Not yet happened — Mon 30: Duterte ICC trial opens."
    cy = by0 + 28
    for ln in wrap(d, dc1, F_SANS(10), 396 - 16):
        d.text((M + 8, cy), ln, font=F_SANS(10), fill=INK)
        cy += 13
    cy += 4
    for ln in wrap(d, dc2, F_SANSB(10), 396 - 16):
        d.text((M + 8, cy), ln, font=F_SANSB(10), fill=INK)
        cy += 13
    draw_map(d, M + 396 + 8, by0, W - M - (M + 396 + 8), bh)
    # footer: HOW SURE
    fy = 944
    fx = M
    for word, col, note in (("OFFICIAL", BADGE["OFFICIAL"], "an authority's word"),
                            ("CONFIRMED", BADGE["CONFIRMED"], "2+ outlets"),
                            ("REPORTED", BADGE["REPORTED"], "witnesses or one outlet"),
                            ("CLAIM", BADGE["CLAIM"], "one side, unverified")):
        d.text((fx, fy), word, font=F_SANSB(10), fill=col)
        fx += d.textlength(word, font=F_SANSB(10)) + 4
        d.text((fx, fy), "— " + note, font=F_SANS(10), fill=INK)
        fx += d.textlength("— " + note, font=F_SANS(10)) + 16
    d.text((M, fy + 15), "Times are UTC. “Sun 29 Nov” = hour not reported · All scenes are drawn · "
           "43 stories · 12 regions · 13 drawn scenes", font=F_SERIFI(10), fill=GREY)
    d.rectangle([0, 992, W, H], fill=NAVY)
    text_c(d, W // 2, 1000, "43 STORIES · 12 REGIONS · 13 DRAWN SCENES — SUNDAY 29 NOVEMBER 2026",
           F_SANSB(11), (255, 214, 90))
    out = os.environ.get("ENTRY_OUT", "entry.png")
    img.save(out, "PNG")
    print(f"wrote {out} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
