#!/usr/bin/env python3
"""news-image-20261204 entry r2 — broadsheet front page, drawn with PIL.
All 40 stories dated Friday 4 December 2026. Deterministic output."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (15, 36, 64)
NAVY2 = (23, 52, 88)
CREAM = (247, 242, 231)
PAPER = (255, 253, 247)
INK = (20, 20, 20)
GREY = (90, 90, 90)
RED = (185, 28, 28)
RED_DK = (140, 20, 20)
TEAL = (13, 74, 74)
GOLD = (201, 162, 39)
GREEN = (21, 101, 52)
BLUE = (30, 64, 175)
AMBER = (146, 64, 14)
SEA = (220, 235, 245)
LAND = (227, 217, 189)
LINE = (200, 190, 170)

FD = "/usr/share/fonts/truetype/dejavu/"

def f_serif_b(size): return ImageFont.truetype(FD + "DejaVuSerif-Bold.ttf", size)
def f_sans(size): return ImageFont.truetype(FD + "DejaVuSans.ttf", size)
def f_sans_b(size): return ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", size)
def f_mono(size): return ImageFont.truetype(FD + "DejaVuSansMono.ttf", size)

def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def badge(d, x, y, label):
    """Verification pill. Returns width used."""
    colors = {"OFFICIAL": GREEN, "CONFIRMED": BLUE, "REPORTED": AMBER, "CLAIM": RED}
    c = colors[label]
    font = f_sans_b(10)
    tw = font.getlength(label)
    w = int(tw) + 12
    h = 15
    if label == "CLAIM":
        d.rounded_rectangle([x, y, x + w, y + h], radius=7, outline=c, width=2)
        d.text((x + 6, y + 2), label, font=font, fill=c)
    else:
        d.rounded_rectangle([x, y, x + w, y + h], radius=7, fill=c)
        d.text((x + 6, y + 2), label, font=font, fill=(255, 255, 255))
    return w

def section_label(d, x, y, text):
    d.text((x, y), text, font=f_sans_b(13), fill=RED)
    d.line([(x, y + 17), (x + 1000, y + 17)], fill=LINE, width=1)

# ---------------------------------------------------------------- masthead
def draw_masthead(d):
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.rectangle([0, 88, W, 91], fill=GOLD)
    d.text((20, 7), "T H E   W O R L D   I N   O N E   D A Y   ·   O N E   D A Y   ·   O N E   P A G E",
           font=f_sans_b(11), fill=GOLD)
    d.text((20, 24), "Friday 4 December 2026", font=f_serif_b(40), fill=(255, 255, 255))
    d.text((20, 68), "Kyiv mourns 13  ·  AI-stock rout from Seoul to Wall Street  ·  F-16 down over Hormuz",
           font=f_sans(13), fill=(220, 225, 235))
    # top-right box
    d.rectangle([812, 10, 1004, 78], outline=GOLD, width=2)
    d.text((908, 14), "40 STORIES · 6 CONTINENTS", font=f_sans_b(11), fill=(255, 255, 255), anchor="ma")
    d.text((908, 33), "ALL DATED 4 DEC", font=f_sans_b(11), fill=(255, 255, 255), anchor="ma")
    d.text((908, 52), "TIMES UTC", font=f_sans_b(11), fill=GOLD, anchor="ma")

# ---------------------------------------------------------------- timeline
def draw_timeline(d, y):
    d.rectangle([0, y, W, y + 20], fill=TEAL)
    txt = ("FRIDAY, UTC — 04:30 RBI 6.00% · 06:30 KOSPI −5.01% · 13:30 US payrolls −6,000 · "
           "19:30 Tunisia: 23 dead · 21:00 Nvidia −7.8%")
    d.text((512, y + 3), txt, font=f_sans_b(12), fill=(255, 255, 255), anchor="ma")

# ---------------------------------------------------------------- numbers
NUMBERS = [
    ("13", "mourned\nin Kyiv"),
    ("−5.01%", "Seoul's KOSPI,\none day"),
    ("−6,000", "US jobs\nin November"),
    ("6.00%", "India repo rate,\n+0.5 pt"),
    ("62", "Papua riot dead,\npolice say"),
    ("23", "dead as boat sinks\noff Tunisia"),
    ("41.7°C", "Sydney's west,\nheatwave peak"),
]

def draw_numbers(d, y):
    d.text((12, y), "FRIDAY IN NUMBERS", font=f_sans_b(13), fill=RED)
    d.line([(12, y + 17), (1012, y + 17)], fill=LINE, width=1)
    by = y + 20
    bw, gap = 138, 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = 12 + i * (bw + gap)
        d.rectangle([x, by, x + bw, by + 48], fill=PAPER, outline=LINE, width=1)
        d.rectangle([x, by, x + bw, by + 4], fill=RED)
        d.text((x + bw / 2, by + 7), num, font=f_sans_b(24), fill=NAVY, anchor="ma")
        lines = lab.split("\n")
        ly = by + 31
        for ln in lines:
            d.text((x + bw / 2, ly), ln, font=f_sans(10), fill=GREY, anchor="ma")
            ly += 10

# ---------------------------------------------------------------- lead scenes
def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 22, 44))
    # stars
    for sx, sy in [(20, 8), (60, 14), (110, 6), (160, 12), (220, 8), (270, 14), (300, 6)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 220))
    # skyline
    base = y + h
    for bx, bw_, bh in [(0, 34, 26), (36, 26, 36), (64, 30, 22), (96, 24, 40),
                        (122, 34, 28), (158, 26, 44), (186, 30, 24), (218, 26, 34),
                        (246, 30, 26), (278, 34, 38)]:
        d.rectangle([x + bx, base - bh, x + bx + bw_, base], fill=(4, 10, 24))
        for wy in range(base - bh + 5, base - 4, 9):
            for wx in range(bx + 5, bx + bw_ - 5, 9):
                if (wx * 7 + wy * 3) % 11 < 4:
                    d.rectangle([x + wx, wy, x + wx + 3, wy + 4], fill=(255, 210, 90))
    # half-mast flag
    px = x + w - 52
    d.line([(px, y + 8), (px, base - 2)], fill=(200, 200, 200), width=2)
    d.rectangle([px + 2, y + 12, px + 34, y + 22], fill=(0, 87, 183))
    d.rectangle([px + 2, y + 22, px + 34, y + 32], fill=(255, 215, 0))
    # candles
    for i, cx in enumerate([x + 14, x + 30, x + 46]):
        d.rectangle([cx, base - 10, cx + 5, base - 2], fill=(240, 230, 210))
        d.ellipse([cx + 1, base - 16, cx + 4, base - 10], fill=(255, 180, 40))

def scene_rout(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)
    for gy in [y + 12, y + 26, y + 40]:
        d.line([(x + 118, gy), (x + w - 6, gy)], fill=(235, 235, 235), width=1)
    legend = [("KOSPI −5.01%", RED), ("NASDAQ −2.3%", (200, 60, 60)), ("NIKKEI −2.7%", (150, 40, 40))]
    for i, (lab, col) in enumerate(legend):
        ly = y + 10 + i * 16
        d.line([(x + 8, ly + 4), (x + 26, ly + 4)], fill=col, width=3)
        d.text((x + 30, ly), lab, font=f_sans_b(9), fill=col)
    lines = [
        ([(120, 8), (170, 18), (220, 30), (270, 42), (300, 50)], RED),
        ([(120, 6), (170, 14), (220, 22), (270, 31), (300, 38)], (200, 60, 60)),
        ([(120, 4), (170, 10), (220, 16), (270, 21), (300, 26)], (150, 40, 40)),
    ]
    for pts, col in lines:
        xy = [(x + px, y + py) for px, py in pts]
        d.line(xy, fill=col, width=3)
        d.ellipse([xy[-1][0] - 3, xy[-1][1] - 3, xy[-1][0] + 3, xy[-1][1] + 3], fill=col)

def scene_f16(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + 40], fill=(178, 214, 240))
    d.rectangle([x, y + 40, x + w, y + h], fill=(38, 110, 170))
    d.ellipse([x + w - 58, y + 4, x + w - 26, y + 36], fill=(255, 200, 60))
    # jet silhouette
    jx, jy = x + 60, y + 16
    d.polygon([(jx, jy + 6), (jx + 70, jy + 2), (jx + 96, jy + 6), (jx + 70, jy + 10),
               (jx + 78, jy + 18), (jx + 62, jy + 12), (jx + 30, jy + 12), (jx + 20, jy + 18),
               (jx + 12, jy + 10), (jx, jy + 6)], fill=(30, 30, 40))
    d.polygon([(jx + 8, jy + 6), (jx + 2, jy - 6), (jx + 10, jy + 4)], fill=(30, 30, 40))
    # drone boat on sea
    bx, by = x + 200, y + 46
    d.polygon([(bx, by), (bx + 52, by), (bx + 44, by + 10), (bx + 8, by + 10)], fill=(40, 40, 50))
    d.line([(bx + 26, by), (bx + 26, by - 12)], fill=(40, 40, 50), width=2)
    d.ellipse([bx + 22, by - 16, bx + 30, by - 8], fill=(255, 255, 255))
    for wx in [x + 180, x + 210, x + 240]:
        d.line([(wx, by + 14), (wx + 26, by + 14)], fill=(200, 225, 245), width=1)
    d.text((x + 8, y + 46), "STRAIT OF HORMUZ", font=f_sans_b(9), fill=(220, 235, 245))

LEADS = [
    dict(num="1", kicker="UKRAINE · KYIV", head="KYIV MOURNS 13",
         body="Day of Mourning for 13 killed in strikes on 2–3 Dec — toll later put at 14. Fresh missiles hit Kyiv again Friday.",
         why="Why: day three of attacks on the capital.",
         src="Fri 4 Dec · Kyiv city admin · Reuters", badge="OFFICIAL", scene=scene_kyiv),
    dict(num="2", kicker="MARKETS · ASIA TO WALL STREET", head="AI-STOCK ROUT",
         body="KOSPI −5.01% to 5,241.55 after a WSJ report put OpenAI revenue near $50bn. Nikkei −2.7%; Nvidia −7.8%.",
         why="Why: one report shook three continents.",
         src="Fri 4 Dec · Korea Exchange · WSJ · Reuters", badge="CONFIRMED", scene=scene_rout),
    dict(num="3", kicker="GULF · STRAIT OF HORMUZ", head="F-16 DOWN OVER HORMUZ",
         body="F-16 downed over the Strait of Hormuz; the pilot was picked up by a drone boat. Trump: it “may have been hit”.",
         why="Why: the first US jet lost over the strait.",
         src="Fri 4 Dec · CBS · AP · Reuters", badge="REPORTED", scene=scene_f16),
]

def draw_leads(d, y):
    cw, gap = 328, 8
    ch = 224
    for i, L in enumerate(LEADS):
        x = 12 + i * (cw + gap)
        d.rectangle([x, y, x + cw, y + ch], fill=PAPER, outline=NAVY, width=2)
        d.rectangle([x, y, x + cw, y + 26], fill=NAVY)
        d.text((x + 10, y + 4), L["num"], font=f_sans_b(16), fill=GOLD)
        d.text((x + 30, y + 6), L["kicker"], font=f_sans_b(11), fill=(255, 255, 255))
        L["scene"](d, x + 8, y + 32, cw - 16, 58)
        ty = y + 98
        # headline sized to fit the card width
        hsize = 24
        while hsize > 18 and f_serif_b(hsize).getlength(L["head"]) > cw - 22:
            hsize -= 1
        d.text((x + 10, ty), L["head"], font=f_serif_b(hsize), fill=NAVY)
        ty += 32
        for ln in wrap(L["body"], f_sans(15), cw - 20):
            d.text((x + 10, ty), ln, font=f_sans(15), fill=INK)
            ty += 19
        ty += 2
        for ln in wrap(L["why"], f_sans(13), cw - 20):
            d.text((x + 10, ty), ln, font=f_sans(13), fill=RED_DK)
            ty += 16
        sy = y + ch - 22
        d.text((x + 10, sy), L["src"], font=f_sans(10), fill=GREY)
        bw = badge(d, x + cw - 78, sy - 2, L["badge"])

# ---------------------------------------------------------------- mid icons
def icon(d, x, y, kind, col):
    if kind == "boat":
        d.polygon([(x + 2, y + 14), (x + 22, y + 14), (x + 18, y + 20), (x + 6, y + 20)], fill=col)
        d.line([(x + 12, y + 14), (x + 12, y + 4)], fill=col, width=2)
        d.polygon([(x + 13, y + 5), (x + 20, y + 12), (x + 13, y + 12)], fill=col)
    elif kind == "flame":
        d.polygon([(x + 12, y + 2), (x + 18, y + 10), (x + 20, y + 15), (x + 16, y + 21),
                   (x + 8, y + 21), (x + 4, y + 15), (x + 6, y + 10)], fill=col)
        d.ellipse([x + 9, y + 13, x + 15, y + 19], fill=(255, 220, 120))
    elif kind == "bars":
        for i, bh in enumerate([8, 14, 6]):
            c = RED if i == 2 else col
            d.rectangle([x + 3 + i * 7, y + 20 - bh, x + 8 + i * 7, y + 20], fill=c)
    elif kind == "pct":
        d.text((x + 2, y + 3), "%", font=f_sans_b(18), fill=col)
    elif kind == "mine":
        d.ellipse([x + 6, y + 6, x + 18, y + 18], fill=col)
        for dx, dy in [(0, -6), (0, 6), (-6, 0), (6, 0), (-4, -4), (4, -4), (-4, 4), (4, 4)]:
            d.line([(x + 12, y + 12), (x + 12 + dx, y + 12 + dy)], fill=col, width=2)
    elif kind == "gavel":
        d.rectangle([x + 4, y + 4, x + 20, y + 9], fill=col)
        d.line([(x + 12, y + 9), (x + 18, y + 21)], fill=col, width=3)
    elif kind == "court":
        d.line([(x + 3, y + 4), (x + 21, y + 4)], fill=col, width=2)
        for i in range(3):
            d.line([(x + 5 + i * 7, y + 5), (x + 5 + i * 7, y + 19)], fill=col, width=2)
        d.line([(x + 3, y + 20), (x + 21, y + 20)], fill=col, width=2)
    elif kind == "rad":
        d.ellipse([x + 10, y + 10, x + 14, y + 14], fill=col)
        for a in [90, 210, 330]:
            import math
            r = math.radians(a)
            d.polygon([(x + 12, y + 12),
                       (x + 12 + 9 * math.cos(r - 0.4), y + 12 + 9 * math.sin(r - 0.4)),
                       (x + 12 + 9 * math.cos(r + 0.4), y + 12 + 9 * math.sin(r + 0.4))], fill=col)
    elif kind == "sun":
        d.ellipse([x + 7, y + 7, x + 17, y + 17], fill=col)
        for a in range(0, 360, 45):
            import math
            r = math.radians(a)
            d.line([(x + 12 + 10 * math.cos(r), y + 12 + 10 * math.sin(r)),
                    (x + 12 + 12 * math.cos(r), y + 12 + 12 * math.sin(r))], fill=col, width=2)
    elif kind == "train":
        d.rectangle([x + 4, y + 4, x + 20, y + 19], fill=col)
        d.rectangle([x + 7, y + 7, x + 11, y + 11], fill=(255, 255, 255))
        d.rectangle([x + 13, y + 7, x + 17, y + 11], fill=(255, 255, 255))
        d.ellipse([x + 6, y + 19, x + 10, y + 22], fill=col)
        d.ellipse([x + 14, y + 19, x + 18, y + 22], fill=col)
    elif kind == "flags":
        d.line([(x + 6, y + 4), (x + 6, y + 21)], fill=col, width=2)
        d.line([(x + 18, y + 4), (x + 18, y + 21)], fill=col, width=2)
        d.polygon([(x + 6, y + 4), (x + 14, y + 7), (x + 6, y + 10)], fill=RED)
        d.polygon([(x + 18, y + 4), (x + 10, y + 7), (x + 18, y + 10)], fill=col)
    elif kind == "mega":
        d.polygon([(x + 3, y + 8), (x + 16, y + 4), (x + 16, y + 14), (x + 3, y + 12)], fill=col)
        d.rectangle([x + 16, y + 6, x + 20, y + 12], fill=col)
        d.line([(x + 9, y + 12), (x + 9, y + 20)], fill=col, width=2)

MIDS = [
    ("4", "TUNISIA · MIGRATION", "Boat sinks off Tunisia: 23 dead",
     "Boat left Maloulch; 4 children dead.", "Why: the Med crossing stays lethal.",
     "Fri 4 Dec · Reuters · AFP", "CONFIRMED", "boat"),
    ("5", "INDONESIA · PAPUA", "Papua riots killed 62",
     "39 dead in Wamena; 11,111 displaced.", "Why: the toll goes beyond the dead.",
     "Fri 4 Dec · Indonesian police · AP", "OFFICIAL", "flame"),
    ("6", "UNITED STATES · JOBS", "US payrolls shrink by 6,000",
     "Economists expected about +86,000.", "Why: a 92,000 miss.",
     "Fri 4 Dec · BLS · Reuters", "OFFICIAL", "bars"),
    ("7", "INDIA · ECONOMY", "India lifts key rate to 6%",
     "Repo 5.50% → 6.00%; inflation above 6%.", "Why: twice the expected move.",
     "Fri 4 Dec · RBI · Reuters", "OFFICIAL", "pct"),
    ("8", "IRAN · STRAIT OF HORMUZ", "Guards say 3 tankers hit mines",
     "No ship named, no verification.", "Why: a claim, not a fact.",
     "Fri 4 Dec · IRGC via Reuters", "CLAIM", "mine"),
    ("9", "USA · JUSTICE", "Bolton gets 6 months in jail",
     "Trump's ex-adviser fined $2.25m.", "Why: prison, not just a fine.",
     "Fri 4 Dec · CNN · NPR", "CONFIRMED", "gavel"),
    ("10", "S. KOREA · COURTS", "Yoon's term cut to 23 years",
     "Seoul High Court cut 30 years.", "Why: seven years off; he stays in.",
     "Fri 4 Dec · Yonhap · Reuters", "OFFICIAL", "court"),
    ("11", "RUSSIA · NUCLEAR", "Sarov nuclear blast kills 5",
     "Blast at weapons centre; no leak.", "Why: the no-leak line is key.",
     "Fri 4 Dec · NBC · Reuters", "REPORTED", "rad"),
    ("12", "AUSTRALIA · WEATHER", "Sydney tops 41°C in heatwave",
     "Western Sydney hit 41.7°C.", "Why: fire bans as heat builds.",
     "Fri 4 Dec · BoM · Reuters", "CONFIRMED", "sun"),
    ("13", "ITALY · LABOUR", "24-hour strike hits Italy",
     "Air and motorway staff out too.", "Why: a Friday transport shutdown.",
     "Fri 4 Dec · ENAC · Reuters", "CONFIRMED", "train"),
    ("14", "URUGUAY · MERCOSUR", "Milei takes Mercosur helm",
     "Lula spoke of a “red line”.", "Why: two visions, one chair.",
     "Fri 4 Dec · Reuters · Mercopress", "CONFIRMED", "flags"),
    ("15", "LEBANON · BEIRUT", "Beirut “day of rage”: 13 held",
     "Supporters clashed with troops.", "Why: the army moved fast.",
     "Fri 4 Dec · Lebanese army · AFP", "OFFICIAL", "mega"),
]

def draw_mids(d, y):
    cw, ch, gap = 328, 80, 8
    for i, (num, kick, head, fact, why, src, bdg, ic) in enumerate(MIDS):
        r, c = divmod(i, 3)
        x = 12 + c * (cw + gap)
        yy = y + r * (ch + 1)
        d.rectangle([x, yy, x + cw, yy + ch], fill=PAPER, outline=LINE, width=1)
        d.rectangle([x, yy, x + 4, yy + ch], fill=NAVY)
        # icon top-right
        d.rectangle([x + cw - 34, yy + 5, x + cw - 8, yy + 31], fill=(238, 232, 218), outline=LINE)
        icon(d, x + cw - 33, yy + 6, ic, NAVY)
        tx = x + 12
        d.text((tx, yy + 3), num + "  " + kick, font=f_sans_b(10), fill=RED)
        d.text((tx, yy + 17), head, font=f_sans_b(15), fill=INK)
        d.text((tx, yy + 35), fact, font=f_sans(14), fill=INK)
        d.text((tx, yy + 51), why, font=f_sans(13), fill=RED_DK)
        d.text((tx, yy + 66), src, font=f_sans(10), fill=GREY)
        badge(d, x + cw - 76, yy + 64, bdg)

# ---------------------------------------------------------------- map
CONTINENTS = {
    "na": [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60), (-55, 47),
           (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-115, 30),
           (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-168, 66)],
    "sa": [(-80, 9), (-75, 11), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
           (-58, -38), (-65, -45), (-70, -54), (-73, -37), (-70, -20), (-80, -5), (-80, 9)],
    "eu": [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (2, 51), (5, 53), (8, 57), (10, 59),
           (18, 56), (21, 55), (24, 59), (28, 60), (30, 70), (40, 68), (35, 64), (30, 60),
           (24, 58), (21, 54), (19, 45), (12, 45), (8, 44), (3, 43), (-2, 37), (-9, 37), (-10, 36)],
    "af": [(-17, 15), (-10, 31), (-5, 35), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12),
           (51, 11), (48, 0), (40, -10), (35, -20), (32, -29), (25, -34), (18, -35),
           (15, -27), (12, -18), (9, -1), (9, 4), (-8, 4), (-13, 8), (-17, 15)],
    "as": [(30, 70), (40, 68), (55, 69), (70, 72), (90, 75), (110, 74), (130, 72), (150, 70),
           (170, 67), (178, 65), (170, 60), (162, 56), (158, 52), (142, 50), (140, 40),
           (135, 35), (130, 33), (127, 35), (122, 38), (120, 32), (122, 28), (118, 25),
           (110, 20), (108, 12), (105, 9), (100, 7), (97, 16), (92, 21), (88, 22),
           (80, 15), (77, 8), (72, 20), (66, 25), (60, 25), (57, 27), (52, 28),
           (48, 30), (44, 29), (40, 32), (36, 36), (30, 36), (28, 41), (30, 46), (28, 45), (30, 70)],
    "au": [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32), (132, -32),
           (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -32),
           (153, -27), (150, -23), (146, -19), (142, -11), (141, -13), (136, -12),
           (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
}
PINS = [  # (num, lon, lat, lead) — nudged apart so none overlap at this scale
    ("1", 26, 56, True), ("2", 127, 37.5, True), ("3", 62, 20, True),
    ("4", 6, 28, False), ("5", 141, -4, False), ("6", -77, 39, False),
    ("7", 82, 16, False), ("8", 58, 38, False), ("9", -87, 39, False),
    ("10", 134, 30, False), ("11", 48, 60, False), ("12", 151, -34, False),
    ("13", 14, 45, False), ("14", -56, -35, False), ("15", 40, 27, False),
]

def draw_map(d, y):
    d.rectangle([12, y, 1012, y + 80], fill=SEA, outline=NAVY, width=1)
    mx, my, mw, mh = 12, y, 1000, 80
    def proj(lon, lat):
        return (mx + (lon + 170) / 360 * mw, my + (75 - lat) / 130 * mh)
    for pts in CONTINENTS.values():
        d.polygon([proj(lo, la) for lo, la in pts], fill=LAND, outline=(180, 170, 140))
    d.rectangle([mx + 6, my + mh - 20, mx + 196, my + mh - 4], fill=(255, 255, 255))
    d.text((mx + 10, my + mh - 17), "WHERE IT HAPPENED · PINS 1–15", font=f_sans_b(10), fill=NAVY)
    for num, lon, lat, lead in PINS:
        px, py = proj(lon, lat)
        col = RED if lead else NAVY
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=col, outline=(255, 255, 255), width=2)
        d.text((px, py - 5), num, font=f_sans_b(8), fill=(255, 255, 255), anchor="ma")

# ---------------------------------------------------------------- also list
ALSO = [
    (16, "Ukraine says it struck a Russian explosives plant", "Kyiv"),
    (17, "Paris: European leaders meet on Russia's shadow fleet", "Gov.UK"),
    (18, "Gaza: hospitals run out of oxygen", "QNA"),
    (19, "Myanmar: monks march against ICJ Rohingya ruling", "AP"),
    (20, "Hong Kong: life terms for 3 over Abby Choi's murder", "Fed. Court"),
    (21, "Japan: Kobe court recognises a foreign same-sex marriage", "AP"),
    (22, "USA: report says China-linked hackers used AI on CIA, FBI", "Reuters"),
    (23, "USA: judge rules against detaining legal-status refugees", "Reuters"),
    (24, "USA: top court won't halt Hasan execution", "Reuters"),
    (25, "Chess: Sindarov leads 5½–3½ in Geneva", "FIDE"),
    (26, "Syria: Israel says it killed 6 gunmen", "IDF"),
    (27, "Gaza: girl, 3, killed by Israeli fire", "QNA"),
    (28, "DR Congo: army says drones killed 12", "FARDC"),
    (29, "Canada: adds 23,900 jobs; jobless 6.4%", "StatCan"),
    (30, "Arizona: Trump opens site of TSMC's 5th fab", "Reuters"),
    (31, "Markets: Bitcoin slides to a two-year low", "Reuters"),
    (32, "France: police arrest Swedish writer Andreas Malm", "Reuters"),
    (33, "Spain: capsized diesel tanker towed in to remove fuel", "Reuters"),
    (34, "Cricket: Italy beat Nepal in debut ODI", "ICC"),
    (35, "Space: Falcon 9 lifts CHORUS radar sats", "Spaceflight Now"),
    (36, "Faith: Hanukkah's first candle lit at sundown", "Hebcal"),
    (37, "OECD lifts 2026 world growth view to 3.2%", "OECD"),
    (38, "Riyadh: Saudis down Houthi missile late Friday", "Reuters"),
    (39, "Tehran: Pakistan offers to host US–Iran talks", "Reuters"),
    (40, "Shiveluch volcano erupts, ash 10 km high", "KVERT"),
]

def draw_also(d, y):
    d.text((12, y), "ALSO ON FRIDAY 4 DECEMBER", font=f_sans_b(13), fill=RED)
    d.line([(12, y + 17), (1012, y + 17)], fill=LINE, width=1)
    font = f_sans(13)
    col_w = 494
    for i, (num, txt, outlet) in enumerate(ALSO):
        col, row = divmod(i, 13)
        x = 12 + col * (col_w + 12)
        yy = y + 20 + int(row * 13.5)
        d.text((x, yy), f"{num}. {txt} · {outlet}", font=font, fill=INK)

# ---------------------------------------------------------------- date check + footer
def draw_datecheck(d, y):
    d.rectangle([12, y, 1012, y + 42], outline=RED, width=2, fill=(255, 245, 245))
    d.text((22, y + 4), "DATE CHECK — NOT 4 DECEMBER, SO LEFT OUT:", font=f_sans_b(12), fill=RED_DK)
    d.text((22, y + 19), "Kim Jong Un's return to Pyongyang (21:00 UTC 3 Dec) · Kyiv Oasis mall strike (3 Dec) · Sverdlov plant hit (23:23 UTC 3 Dec) · Reagan Forum speech & Hasan execution (5 Dec).",
           font=f_sans(11), fill=INK)
    d.text((22, y + 31), "Kyiv toll: 13 announced, later updated to 14.", font=f_sans_b(11), fill=RED_DK)

def draw_footer(d, y):
    d.text((12, y), "OFFICIAL", font=f_sans_b(11), fill=GREEN)
    d.text((78, y), "authority's own word", font=f_sans(11), fill=INK)
    d.text((220, y), "CONFIRMED", font=f_sans_b(11), fill=BLUE)
    d.text((298, y), "2+ outlets", font=f_sans(11), fill=INK)
    d.text((380, y), "REPORTED", font=f_sans_b(11), fill=AMBER)
    d.text((456, y), "one outlet's figures", font=f_sans(11), fill=INK)
    d.text((590, y), "CLAIM", font=f_sans_b(11), fill=RED)
    d.text((638, y), "one side, unverified", font=f_sans(11), fill=INK)
    d.text((12, y + 15), "Times UTC · Drawings are illustrations, not photos · 40 dated stories · 6 continents",
           font=f_sans(10), fill=GREY)

# ---------------------------------------------------------------- compose
def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    draw_masthead(d)                    # 0–91
    draw_timeline(d, 91)                # 91–111
    draw_numbers(d, 111)                # label 111, boxes 131–179
    y = 185
    draw_leads(d, y)                    # 185–409
    y = 415
    draw_mids(d, y)                     # 415–657 (3×80 + 2)
    y = 663
    draw_map(d, y)                      # 663–743
    y = 749
    draw_also(d, y)                     # header 749, rows 769–944
    y = 950
    draw_datecheck(d, y)                # 950–992
    draw_footer(d, 998)                 # 998–1023
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("saved", out, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()
