#!/usr/bin/env python3
"""Draw the front page for news-image-20261203: Thursday 3 December 2026.

Deterministic Pillow drawing, 1024x1024, no network, no clock, no random.
33 stories: 3 leads + 20 grid + 10 ticker, plus an 8-marker world map.
Every story was first reported on Thursday 3 December 2026 in some time
zone (verified by fresh search on the morning of 3 Dec 2026, 00:00-01:00 UTC).
Run: python3 draw_frontpage.py  ->  writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

PAPER = (246, 241, 231)
INK = (17, 17, 17)
NAVY = (15, 42, 74)
NAVY_LT = (28, 68, 110)
RED = (179, 32, 44)
GOLD = (197, 160, 60)
AQUA = (127, 212, 193)
AQUA_DK = (23, 120, 104)
CARD = (255, 255, 255)
GREY = (90, 90, 86)
LINE = (200, 192, 175)
MAP_SEA = (207, 227, 238)
MAP_LAND = (227, 213, 179)
MAP_EDGE = (138, 122, 85)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 46)
F_DATE = font("DejaVuSans-Bold.ttf", 21)
F_SUB = font("DejaVuSans.ttf", 18)
F_KICK = font("DejaVuSans-Bold.ttf", 11)
F_LEAD_H = font("DejaVuSans-Bold.ttf", 22)
F_LEAD_D = font("DejaVuSans.ttf", 14)
F_GRID_H = font("DejaVuSans-Bold.ttf", 14)
F_GRID_K = font("DejaVuSans-Bold.ttf", 10)
F_NUM = font("DejaVuSans-Bold.ttf", 11)
F_MAP_T = font("DejaVuSans-Bold.ttf", 16)
F_LEG = font("DejaVuSans.ttf", 13)
F_LEG_B = font("DejaVuSans-Bold.ttf", 13)
F_TICK = font("DejaVuSans.ttf", 12)
F_FOOT = font("DejaVuSans.ttf", 11)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, color, width, max_lines, lh):
    lines = wrap(draw, text, fnt, width)[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += lh
    return y


# ---------------------------------------------------------------- stories
LEADS = [
    {
        "kick": "LEAD 1  ·  NEW YORK",
        "head": "JFK's new Terminal 6 welcomes its first passengers",
        "deck": "$4.2bn terminal opens with five gates and seven flights; "
                "first arrival from Tokyo Haneda at 10:40. Terminal 7 closes for good.",
        "scene": "jfk",
    },
    {
        "kick": "LEAD 2  ·  MIAMI",
        "head": "Pantone paints Miami Aqua Splash",
        "deck": "The 2027 Colour of the Year opens its one-day show at the "
                "Rubell Museum.",
        "scene": "pantone",
    },
    {
        "kick": "LEAD 3  ·  GENEVA",
        "head": "Game 8: Gukesh has White",
        "deck": "The champion trails Sindarov 4\u00bd\u20132\u00bd at halfway in Geneva.",
        "scene": "chess",
    },
]

GRID = [
    ("USA", "California sues Kalshi over \u2018illegal sports betting\u2019"),
    ("USA", "Epstein files bill passes Senate unanimously; Trump to decide"),
    ("USA", "Trump: $1.5 trillion defence ask \u2018cannot be cut\u2019"),
    ("WORLD", "Rubio warns NATO the Ukraine war could \u2018metastasize\u2019"),
    ("AFRICA", "41 elephants die of thirst in Botswana\u2019s Kalahari"),
    ("SPACE", "NASA tests space crops: cucumbers beat melons in orbit-like air"),
    ("UK", "Parliament bans smart glasses on the Westminster estate"),
    ("MIDDLE EAST", "Saudi coalition says it hit a Houthi launcher in Hajjah"),
    ("USA", "LAFD seeks the bill for a 100-rescuer river raft stunt"),
    ("AMERICAS", "Bolivia\u2019s diesel strike drags on as troops guard roads"),
    ("INDIA", "Delimitation Bill clears the Lok Sabha, 363\u2013166"),
    ("INDIA", "Two more AAP MLAs quit and switch to the BJP"),
    ("INDIA", "Tata Steel scraps its Rs 28,000-crore Apollo deal"),
    ("INDIA", "Jagannath Nayak named new chief of defence lab DRDO"),
    ("ARTS", "Art Basel Miami Beach: VIP preview, day two"),
    ("SPORT", "South Africa beat Bangladesh by six wickets in 1st ODI"),
    ("SPORT", "Australia v England: fifth T20I in Canberra today"),
    ("SPORT", "Four Indian women reach World Boxing Cup finals"),
    ("SPORT", "Abhay Singh stuns world No. 7 Makin in Hong Kong"),
    ("TECH", "Global Technology Summit opens in New Delhi"),
]

TICKER = [
    "Karnataka wedding shooting",
    "Kharge cries foul on Bills",
    "Pixel 11 cheaper",
    "Persons with Disabilities Day",
    "AWS Greenlight for AI agents",
    "Golden Himalayas from the ISS",
    "ISRO eyes early-2027 PSLV",
    "India 5G to hit 1.2bn by 2032",
    "Rain warning for Tamil Nadu",
    "Gujarat Energy\u2013Qatar LNG deal",
]

MARKERS = [
    # (number, label, story tag, lat, lon)
    (1, "New York", "JFK Terminal 6", 40.64, -73.78),
    (2, "Miami", "Pantone Aqua Splash", 25.81, -80.20),
    (3, "Geneva", "Chess, Game 8", 46.20, 6.14),
    (4, "Sacramento", "California sues Kalshi", 38.58, -121.49),
    (5, "Central Kalahari", "41 elephants", -22.60, 24.00),
    (6, "London", "Smart-glasses ban", 51.50, -0.13),
    (7, "La Paz", "Diesel strike", -16.50, -68.15),
    (8, "New Delhi", "Delimitation Bill", 28.61, 77.21),
]

# Rough continent outlines, (lon, lat) pairs, equirectangular.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-75, 62),
     (-70, 45), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20),
     (-115, 28), (-125, 40), (-125, 49), (-145, 60), (-168, 66)],
    [(-55, 60), (-45, 60), (-40, 70), (-55, 76), (-68, 76), (-60, 70), (-55, 60)],
    [(-80, 9), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-40, -5),
     (-35, -9), (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -50),
     (-73, -53), (-70, -40), (-72, -20), (-80, -5), (-80, 9)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (40, 15), (43, 11), (48, 11), (51, 10), (40, 0), (35, -18), (32, -29),
     (25, -34), (18, -35), (15, -27), (12, -18), (9, 4), (-8, 5), (-17, 15)],
    [(0, 36), (10, 38), (20, 40), (25, 40), (30, 36), (36, 36), (40, 38),
     (45, 40), (50, 45), (55, 50), (60, 55), (70, 60), (80, 68), (90, 72),
     (100, 76), (110, 74), (120, 72), (140, 72), (160, 70), (178, 66),
     (170, 60), (160, 55), (150, 60), (140, 50), (130, 45), (127, 40),
     (120, 30), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22),
     (85, 20), (80, 10), (77, 8), (72, 20), (68, 23), (60, 25), (55, 26),
     (50, 29), (48, 30), (44, 29), (40, 31), (36, 36), (30, 36), (20, 38),
     (10, 38), (0, 36)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (-5, 50)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (130, -32), (137, -35),
     (140, -38), (145, -38), (150, -37), (153, -32), (150, -27), (146, -19),
     (142, -11), (137, -12), (132, -12), (126, -14), (122, -17), (118, -20),
     (113, -22)],
    [(95, 5), (100, 7), (105, 2), (110, -6), (115, -8), (120, -10),
     (125, -9), (130, -4), (135, -2), (140, -8), (135, -7), (128, -3),
     (120, 0), (112, -7), (105, -5), (98, 2), (95, 5)],
    [(130, 31), (133, 34), (137, 35), (140, 38), (141, 42), (143, 44),
     (141, 40), (138, 36), (133, 33), (130, 31)],
]


def draw_scene_jfk(d, x0, y0, w, h):
    # Sky, sun, terminal block, runway, plane silhouette. Fits a 58px box.
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(183, 216, 240))
    d.ellipse([x0 + w - 46, y0 + 4, x0 + w - 20, y0 + 30], fill=(255, 214, 90))
    d.rectangle([x0, y0 + h - 14, x0 + w, y0 + h], fill=(120, 130, 138))
    d.rectangle([x0 + 14, y0 + 26, x0 + w - 14, y0 + h - 14], fill=(240, 244, 248),
                outline=NAVY, width=2)
    for i in range(7):
        gx = x0 + 26 + i * 30
        d.rectangle([gx, y0 + 30, gx + 18, y0 + 38], fill=(120, 190, 220))
    d.rectangle([x0 + 14, y0 + 40, x0 + w - 14, y0 + 42], fill=NAVY)
    # Plane: fuselage + wings + tail, drawn over the sky above the terminal.
    px, py = x0 + w // 2 - 52, y0 + 2
    d.polygon([(px, py + 8), (px + 96, py + 8), (px + 106, py + 12),
               (px + 96, py + 16), (px, py + 16)], fill=INK)
    d.polygon([(px + 34, py + 8), (px + 52, py - 2), (px + 62, py + 8)],
              fill=INK)
    d.polygon([(px + 8, py + 8), (px + 2, py + 2), (px + 12, py + 8)],
              fill=INK)
    d.polygon([(px + 44, py + 16), (px + 56, py + 26), (px + 64, py + 16)],
              fill=INK)


def draw_scene_pantone(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=AQUA)
    for i, yy in enumerate(range(y0 + 8, y0 + h - 4, 12)):
        d.arc([x0 + 6, yy, x0 + w - 6, yy + 16], 200, 340,
              fill=(255, 255, 255), width=2)
    d.rectangle([x0 + 10, y0 + h - 30, x0 + 148, y0 + h - 8], fill=(255, 255, 255))
    d.text((x0 + 16, y0 + h - 27), "PANTONE 14-4812", font=F_GRID_K, fill=AQUA_DK)
    d.ellipse([x0 + w - 46, y0 + 8, x0 + w - 12, y0 + 42], fill=(255, 255, 255))
    d.ellipse([x0 + w - 40, y0 + 14, x0 + w - 18, y0 + 36], fill=AQUA_DK)


def draw_scene_chess(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(232, 222, 200))
    sq = 12
    ox, oy = x0 + 10, y0 + 5
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * sq, oy + r * sq,
                             ox + (c + 1) * sq, oy + (r + 1) * sq],
                            fill=INK)
    # Pieces as discs: white king, black queen.
    d.ellipse([ox + 2 * sq + 2, oy + 0 * sq + 2, ox + 3 * sq - 2, oy + 1 * sq - 2],
              fill=(255, 255, 255), outline=INK, width=2)
    d.ellipse([ox + 1 * sq + 2, oy + 2 * sq + 2, ox + 2 * sq - 2, oy + 3 * sq - 2],
              fill=INK, outline=(255, 255, 255), width=1)
    d.text((ox + 4 * sq + 8, oy + 4), "4\u00bd\u20132\u00bd", font=F_LEAD_D, fill=INK)
    d.text((ox + 4 * sq + 8, oy + 24), "Game 8", font=F_GRID_K, fill=RED)
    d.text((ox + 4 * sq + 8, oy + 38), "today", font=F_GRID_K, fill=INK)


SCENES = {"jfk": draw_scene_jfk, "pantone": draw_scene_pantone,
          "chess": draw_scene_chess}


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.text((16, 14), "THE WORLD IN ONE PAGE", font=F_TITLE, fill=(255, 255, 255))
    d.text((16, 66), "THURSDAY  3  DECEMBER  2026", font=F_DATE, fill=GOLD)
    right = "33 STORIES  \u00b7  6 CONTINENTS  \u00b7  1 MAP"
    rw = d.textlength(right, font=F_DATE)
    d.text((W - 16 - rw, 66), right, font=F_DATE, fill=(255, 255, 255))
    d.rectangle([0, 96, W, 100], fill=GOLD)
    d.text((16, 106),
           "33 stories, 6 continents, one front page and a map  \u2014  Edition v1",
           font=F_SUB, fill=INK)

    # ---- leads ----
    ly, lh = 132, 198
    widths = [460, 256, 256]
    xs = [16, 16 + 460 + 10, 16 + 460 + 10 + 256 + 10]
    for lead, x0, w0 in zip(LEADS, xs, widths):
        d.rectangle([x0, ly, x0 + w0, ly + lh], fill=CARD, outline=LINE, width=1)
        d.rectangle([x0, ly, x0 + w0, ly + 22], fill=RED)
        d.text((x0 + 8, ly + 4), lead["kick"], font=F_KICK, fill=(255, 255, 255))
        y = ly + 30
        y = draw_text_block(d, x0 + 8, y, lead["head"], F_LEAD_H, INK,
                            w0 - 16, 3, 25)
        y = draw_text_block(d, x0 + 8, y + 4, lead["deck"], F_LEAD_D, GREY,
                            w0 - 16, 3, 17)
        SCENES[lead["scene"]](d, x0 + 8, ly + lh - 66, w0 - 16, 58)

    # ---- grid: 5 cols x 4 rows ----
    gy0, gy1 = 340, 696
    cols, rows = 5, 4
    gx0, gx1 = 16, 1008
    cw = (gx1 - gx0 - (cols - 1) * 8) // cols
    ch = (gy1 - gy0 - (rows - 1) * 8) // rows
    kick_colors = {"USA": RED, "WORLD": NAVY_LT, "AFRICA": (150, 90, 20),
                   "SPACE": (90, 60, 140), "UK": (0, 110, 90),
                   "MIDDLE EAST": (150, 60, 60), "AMERICAS": (20, 110, 60),
                   "INDIA": (190, 110, 0), "ARTS": (170, 40, 120),
                   "SPORT": (30, 90, 160), "TECH": (60, 60, 60)}
    for i, (kick, head) in enumerate(GRID):
        r, c = divmod(i, cols)
        x0 = gx0 + c * (cw + 8)
        y0 = gy0 + r * (ch + 8)
        d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=CARD, outline=LINE, width=1)
        d.rectangle([x0, y0, x0 + cw, y0 + 3], fill=kick_colors.get(kick, RED))
        d.text((x0 + 7, y0 + 8), kick, font=F_GRID_K,
               fill=kick_colors.get(kick, RED))
        num = str(i + 1)
        nw = d.textlength(num, font=F_NUM)
        d.ellipse([x0 + cw - 24, y0 + 7, x0 + cw - 7, y0 + 24], fill=NAVY)
        d.text((x0 + cw - 24 + (17 - nw) / 2, y0 + 8), num, font=F_NUM,
               fill=(255, 255, 255))
        draw_text_block(d, x0 + 7, y0 + 26, head, F_GRID_H, INK,
                        cw - 14, 4, 16)

    # ---- map panel ----
    my0, my1 = 706, 918
    d.rectangle([16, my0, 1008, my1], fill=CARD, outline=LINE, width=1)
    d.text((28, my0 + 8), "THE WORLD MAP \u2014 8 PLACES", font=F_MAP_T, fill=NAVY)
    mx0, myy0, mx1, myy1 = 28, my0 + 34, 668, my1 - 10
    d.rectangle([mx0, myy0, mx1, myy1], fill=MAP_SEA, outline=LINE, width=1)

    def project(lon, lat):
        x = mx0 + (lon + 180.0) / 360.0 * (mx1 - mx0)
        y = myy0 + (78.0 - lat) / (78.0 + 58.0) * (myy1 - myy0)
        return x, y

    for poly in CONTINENTS:
        pts = [project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=MAP_LAND, outline=MAP_EDGE)
    pts = {}
    for num, label, tag, lat, lon in MARKERS:
        x, y = project(lon, lat)
        pts[num] = (x, y)
        d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=RED,
                  outline=(255, 255, 255), width=2)
        nw = d.textlength(str(num), font=F_NUM)
        d.text((x - nw / 2, y - 7), str(num), font=F_NUM, fill=(255, 255, 255))
    # Legend.
    lx = 684
    ly = my0 + 34
    for num, label, tag, lat, lon in MARKERS:
        d.ellipse([lx, ly, lx + 16, ly + 16], fill=RED)
        nw = d.textlength(str(num), font=F_NUM)
        d.text((lx + (16 - nw) / 2, ly + 1), str(num), font=F_NUM,
               fill=(255, 255, 255))
        d.text((lx + 22, ly), label, font=F_LEG_B, fill=INK)
        tw = d.textlength(label, font=F_LEG_B)
        d.text((lx + 22 + tw + 6, ly + 1), "\u2014 " + tag, font=F_LEG, fill=GREY)
        ly += 21

    # ---- ticker ----
    ty0, ty1 = 928, 996
    d.rectangle([16, ty0, 1008, ty1], fill=INK)
    d.text((28, ty0 + 6), "THE WIRE", font=F_GRID_K, fill=GOLD)
    line1 = " \u2022 ".join(TICKER[:5])
    line2 = " \u2022 ".join(TICKER[5:])
    d.text((28, ty0 + 22), line1, font=F_TICK, fill=(255, 255, 255))
    d.text((28, ty0 + 44), line2, font=F_TICK, fill=(255, 255, 255))

    # ---- footer ----
    d.text((16, 1002),
           "Drawn deterministically in Pillow  \u00b7  Every story first reported "
           "Thursday 3 December 2026 (any time zone)  \u00b7  v1 \u2014 more as the day breaks",
           font=F_FOOT, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
