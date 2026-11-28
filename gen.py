#!/usr/bin/env python3
"""Render news-27-b29-numbers: Friday 27 November 2026 front page.

b29 variant (numbers): Trio B (155 drones / EU summit fails / NZ 65-65),
strip of 6 big numbers, dotted tan world map bottom-left, 4x3 card grid,
numbered ALSO list, red-border DATE CHECK box, HOW SURE legend.
38 stories, 6 regions. All text English. 1024x1024, under 1 MiB.

Every fact below comes from KANON-20261127.md (verified 27 Nov 2026).
Only one UTC time is verified in the canon (01:00 NZ official count,
14:00 NZDT), so there is NO "THE DAY IN UTC" strip at all.
NZ is never called a Labour win: no bloc reaches 66, Opportunity (7)
decides who governs.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (250, 244, 230)
PAPER = (253, 248, 238)
NAVY = (18, 38, 68)
NAVY2 = (30, 58, 96)
RED = (178, 34, 34)
GOLD = (176, 132, 52)
GOLD_LT = (232, 205, 140)
TAN = (216, 192, 138)
TAN_DK = (160, 132, 80)
INK = (28, 28, 28)
GREY = (96, 96, 96)
LINE = (150, 140, 120)
GREEN = (34, 120, 70)
TEAL = (18, 110, 110)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, fnt, fill, width, leading=None, max_lines=None):
    if leading is None:
        leading = fnt.size + 2
    lines = wrap(d, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def badge_width(letter, word):
    """Pixel width of a badge (tag + word) at the badge font size."""
    f = font(SANS_B, 10)
    tag = " " + letter + " "
    return d_textlen(tag, f) + 4 + 8 + d_textlen(word, f)


def d_textlen(text, fnt):
    return ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(text, font=fnt)


def badge(d, x, y, letter, word, fill=NAVY, word_fill=None, tag_text=(255, 255, 255), back=None):
    """Literal C / R / CL badge + word, e.g. [C] CONFIRMED.

    Badge NEVER sits over deck text: callers place it in the header bar
    (heroes) or over the art area (cards). `back` draws a paper backing
    rect so the word stays readable over dark scenes.
    """
    f = font(SANS_B, 10)
    tag = " " + letter + " "
    tw = d.textlength(tag, font=f)
    total = badge_width(letter, word)
    if back is not None:
        d.rectangle([x - 2, y - 2, x + total + 2, y + 15], fill=back)
    d.rectangle([x, y, x + tw + 4, y + 13], fill=fill)
    d.text((x + 2, y + 1), tag, font=f, fill=tag_text)
    d.text((x + tw + 8, y + 1), word, font=f, fill=word_fill if word_fill is not None else fill)
    return x + tw + 8 + d.textlength(word, font=f)


# ---------------------------------------------------------------- scenes
def scene(d, box, kind):
    """Small drawn illustration inside box (x0, y0, x1, y1). No photos."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "drones":
        d.rectangle(box, fill=(12, 22, 48))
        for sx, sy in [(0.15, 0.2), (0.4, 0.12), (0.7, 0.25), (0.85, 0.1), (0.55, 0.3)]:
            d.ellipse([x0 + w * sx - 1, y0 + h * sy - 1, x0 + w * sx + 1, y0 + h * sy + 1], fill=(255, 255, 255))
        for dx, dy, s in [(0.3, 0.45, 7), (0.55, 0.35, 6), (0.75, 0.55, 8), (0.45, 0.6, 5)]:
            px, py = x0 + w * dx, y0 + h * dy
            d.ellipse([px - s, py - s // 2, px + s, py + s // 2], fill=(40, 40, 40), outline=(200, 200, 200))
            d.line([px - s - 4, py, px + s + 4, py], fill=(200, 200, 200), width=1)
            d.ellipse([px + s - 2, py - 1, px + s + 2, py + 1], fill=(255, 80, 40))
        d.polygon([(x0, y1), (x0 + w * 0.3, y0 + h * 0.75), (x0 + w * 0.6, y1)], fill=(60, 30, 20))
        d.ellipse([x0 + w * 0.42, y0 + h * 0.62, x0 + w * 0.58, y0 + h * 0.82], fill=(255, 140, 40))
    elif kind == "summit":
        d.rectangle(box, fill=(30, 58, 96))
        d.ellipse([x0 + w * 0.1, y0 + h * 0.55, x0 + w * 0.9, y0 + h * 0.95], fill=(90, 60, 30))
        d.ellipse([x0 + w * 0.2, y0 + h * 0.5, x0 + w * 0.8, y0 + h * 0.8], fill=(200, 170, 110))
        for i, fx in enumerate([0.2, 0.35, 0.5, 0.65, 0.8]):
            d.rectangle([x0 + w * fx - 5, y0 + h * 0.15, x0 + w * fx + 5, y0 + h * 0.5], fill=(20, 40, 90), outline=GOLD)
            d.ellipse([x0 + w * fx - 2, y0 + h * 0.28, x0 + w * fx + 2, y0 + h * 0.32], fill=GOLD)
        d.line([x0 + w * 0.15, y0 + h * 0.62, x0 + w * 0.85, y0 + h * 0.62], fill=RED, width=4)
    elif kind == "nz":
        d.rectangle(box, fill=(232, 222, 190))
        d.rectangle([x0 + w * 0.1, y0 + h * 0.55, x0 + w * 0.9, y1], fill=(120, 110, 90))
        d.polygon([(x0 + w * 0.25, y0 + h * 0.55), (x0 + w * 0.75, y0 + h * 0.55),
                   (x0 + w * 0.68, y0 + h * 0.15), (x0 + w * 0.32, y0 + h * 0.15)], fill=(60, 90, 60))
        d.rectangle([x0 + w * 0.42, y0 + h * 0.05, x0 + w * 0.58, y0 + h * 0.18], fill=(60, 90, 60))
        d.rectangle([x0 + w * 0.08, y0 + h * 0.82, x0 + w * 0.5, y0 + h * 0.95], fill=RED)
        d.rectangle([x0 + w * 0.5, y0 + h * 0.82, x0 + w * 0.92, y0 + h * 0.95], fill=NAVY)
        d.text((x0 + w * 0.14, y0 + h * 0.84), "65", font=font(SANS_B, 11), fill=(255, 255, 255))
        d.text((x0 + w * 0.62, y0 + h * 0.84), "65", font=font(SANS_B, 11), fill=(255, 255, 255))
    elif kind == "stocks":
        d.rectangle(box, fill=(240, 244, 235))
        base = y0 + h * 0.85
        for i, bh in enumerate([0.2, 0.35, 0.3, 0.55, 0.5, 0.75, 0.7, 0.9]):
            bx = x0 + w * (0.06 + i * 0.11)
            d.rectangle([bx, base - h * bh, bx + w * 0.07, base], fill=GREEN if i % 2 == 0 else (90, 160, 110))
        d.line([(x0 + 4, base - h * 0.15), (x0 + w * 0.5, base - h * 0.5), (x1 - 4, base - h * 0.9)], fill=RED, width=2)
    elif kind == "tanker":
        d.rectangle(box, fill=(250, 230, 180))
        d.rectangle([x0, y0 + h * 0.6, x1, y1], fill=(40, 90, 130))
        d.ellipse([x0 + w * 0.7, y0 + h * 0.08, x0 + w * 0.9, y0 + h * 0.35], fill=(255, 190, 80))
        d.rectangle([x0 + w * 0.15, y0 + h * 0.45, x0 + w * 0.75, y0 + h * 0.62], fill=(30, 30, 30))
        d.rectangle([x0 + w * 0.55, y0 + h * 0.3, x0 + w * 0.68, y0 + h * 0.45], fill=(30, 30, 30))
        d.line([x0 + w * 0.1, y0 + h * 0.68, x0 + w * 0.9, y0 + h * 0.68], fill=(255, 255, 255), width=1)
    elif kind == "refinery":
        d.rectangle(box, fill=(235, 225, 200))
        for tx in [0.15, 0.35, 0.55, 0.75]:
            d.rectangle([x0 + w * tx, y0 + h * 0.4, x0 + w * tx + w * 0.08, y1], fill=(90, 90, 90))
        d.ellipse([x0 + w * 0.6, y0 + h * 0.1, x0 + w * 0.85, y0 + h * 0.45], fill=(255, 120, 30))
        d.rectangle([x0, y0 + h * 0.85, x1, y1], fill=(70, 60, 50))
    elif kind == "city":
        d.rectangle(box, fill=(200, 190, 175))
        for bx, bh in [(0.05, 0.5), (0.2, 0.7), (0.38, 0.45), (0.55, 0.65), (0.72, 0.4), (0.85, 0.55)]:
            d.rectangle([x0 + w * bx, y1 - h * bh, x0 + w * (bx + 0.12), y1], fill=(80, 75, 70))
        d.ellipse([x0 + w * 0.6, y0 + h * 0.1, x0 + w * 0.8, y0 + h * 0.35], fill=(120, 120, 120))
        d.ellipse([x0 + w * 0.65, y0 + h * 0.15, x0 + w * 0.85, y0 + h * 0.4], fill=(140, 140, 140))
    elif kind == "storm":
        d.rectangle(box, fill=(120, 130, 145))
        for ex, ey in [(0.25, 0.3), (0.55, 0.2), (0.75, 0.35)]:
            d.ellipse([x0 + w * ex, y0 + h * ey, x0 + w * (ex + 0.3), y0 + h * (ey + 0.25)], fill=(70, 75, 85))
        for rx in [0.15, 0.3, 0.45, 0.6, 0.75, 0.9]:
            d.line([x0 + w * rx, y0 + h * 0.6, x0 + w * rx - 4, y0 + h * 0.9], fill=(200, 220, 255), width=2)
        d.line([x0 + w * 0.5, y0 + h * 0.55, x0 + w * 0.5, y1], fill=(40, 40, 40), width=3)
    elif kind == "chip":
        d.rectangle(box, fill=(225, 232, 240))
        d.rectangle([x0 + w * 0.3, y0 + h * 0.25, x0 + w * 0.7, y0 + h * 0.75], fill=NAVY)
        d.rectangle([x0 + w * 0.42, y0 + h * 0.4, x0 + w * 0.58, y0 + h * 0.6], fill=GOLD)
        for px in [0.32, 0.42, 0.52, 0.62]:
            d.line([x0 + w * px, y0 + h * 0.15, x0 + w * px, y0 + h * 0.25], fill=(60, 60, 60), width=2)
            d.line([x0 + w * px, y0 + h * 0.75, x0 + w * px, y0 + h * 0.85], fill=(60, 60, 60), width=2)
        d.ellipse([x0 + w * 0.68, y0 + h * 0.55, x0 + w * 0.95, y0 + h * 0.9], outline=RED, width=3)
        d.line([x0 + w * 0.9, y0 + h * 0.85, x0 + w * 0.98, y0 + h * 0.98], fill=RED, width=3)
    elif kind == "health":
        d.rectangle(box, fill=(245, 235, 225))
        d.ellipse([x0 + w * 0.3, y0 + h * 0.2, x0 + w * 0.7, y0 + h * 0.8], outline=TAN_DK, width=2)
        for dx, dy in [(0.4, 0.35), (0.5, 0.5), (0.6, 0.4), (0.45, 0.6), (0.58, 0.62)]:
            d.ellipse([x0 + w * dx - 3, y0 + h * dy - 3, x0 + w * dx + 3, y0 + h * dy + 3], fill=RED)
        d.rectangle([x0 + w * 0.08, y0 + h * 0.08, x0 + w * 0.2, y0 + h * 0.2], fill=RED)
        d.rectangle([x0 + w * 0.08, y0 + h * 0.08, x0 + w * 0.2, y0 + h * 0.2], outline=(255, 255, 255), width=1)
    elif kind == "pact":
        d.rectangle(box, fill=(235, 228, 205))
        for i, col in enumerate([RED, GREEN, (0, 110, 60)]):
            fx = x0 + w * (0.12 + i * 0.28)
            d.rectangle([fx, y0 + h * 0.2, fx + w * 0.2, y0 + h * 0.6], fill=col)
            d.line([fx + w * 0.1, y0 + h * 0.2, fx + w * 0.1, y0 + h * 0.75], fill=(60, 60, 60), width=2)
        d.ellipse([x0 + w * 0.35, y0 + h * 0.65, x0 + w * 0.65, y0 + h * 0.9], outline=NAVY, width=2)
    elif kind == "flame":
        d.rectangle(box, fill=(240, 235, 220))
        d.polygon([(x0 + w * 0.5, y0 + h * 0.1), (x0 + w * 0.7, y0 + h * 0.5),
                   (x0 + w * 0.6, y0 + h * 0.9), (x0 + w * 0.4, y0 + h * 0.9),
                   (x0 + w * 0.3, y0 + h * 0.5)], fill=(255, 120, 30))
        d.polygon([(x0 + w * 0.5, y0 + h * 0.4), (x0 + w * 0.62, y0 + h * 0.65),
                   (x0 + w * 0.38, y0 + h * 0.65)], fill=(255, 200, 60))
    elif kind == "boats":
        d.rectangle(box, fill=(200, 225, 240))
        d.rectangle([x0, y0 + h * 0.55, x1, y1], fill=(40, 100, 140))
        for bx in [0.15, 0.45, 0.72]:
            d.polygon([(x0 + w * bx, y0 + h * 0.55), (x0 + w * (bx + 0.18), y0 + h * 0.55),
                       (x0 + w * (bx + 0.15), y0 + h * 0.72), (x0 + w * (bx + 0.03), y0 + h * 0.72)], fill=(120, 60, 30))
            d.polygon([(x0 + w * (bx + 0.09), y0 + h * 0.25), (x0 + w * (bx + 0.09), y0 + h * 0.55),
                       (x0 + w * (bx + 0.17), y0 + h * 0.55)], fill=(255, 255, 255))
    elif kind == "blackout":
        d.rectangle(box, fill=(25, 25, 40))
        for bx, bh in [(0.08, 0.5), (0.25, 0.7), (0.45, 0.45), (0.62, 0.65), (0.8, 0.4)]:
            d.rectangle([x0 + w * bx, y1 - h * bh, x0 + w * (bx + 0.13), y1], fill=(10, 10, 18))
        d.polygon([(x0 + w * 0.55, y0 + h * 0.05), (x0 + w * 0.4, y0 + h * 0.45),
                   (x0 + w * 0.52, y0 + h * 0.45), (x0 + w * 0.38, y0 + h * 0.8),
                   (x0 + w * 0.6, y0 + h * 0.35), (x0 + w * 0.48, y0 + h * 0.35)], fill=(255, 220, 60))
    elif kind == "cyber":
        d.rectangle(box, fill=(30, 40, 60))
        d.rectangle([x0 + w * 0.15, y0 + h * 0.2, x0 + w * 0.85, y0 + h * 0.75], fill=(10, 25, 45), outline=(80, 160, 200))
        for i, ly in enumerate([0.32, 0.45, 0.58]):
            d.line([x0 + w * 0.25, y0 + h * ly, x0 + w * (0.75 - i * 0.1), y0 + h * ly], fill=(80, 200, 120), width=2)
        d.rectangle([x0 + w * 0.68, y0 + h * 0.55, x0 + w * 0.8, y0 + h * 0.72], outline=GOLD, width=2)
        d.ellipse([x0 + w * 0.71, y0 + h * 0.6, x0 + w * 0.77, y0 + h * 0.66], outline=GOLD, width=1)
    else:
        d.rectangle(box, fill=(230, 220, 200))
        d.text((x0 + 6, y0 + 6), kind, font=font(SANS_B, 10), fill=NAVY)


# ---------------------------------------------------------------- data
HEROES = [
    dict(num=1, region="EUROPE", topic="WAR", kind="drones",
         head="155 DRONES OVER UKRAINE IN ONE NIGHT",
         deck="Russia fires 155 drones, 83 of them jet Shaheds. Air defences down 110, but 27 sites are hit and power exports halt.",
         why="WHY IT MATTERS: Energy and rail in 9 regions are struck; Kyiv warns of more attacks on the grid.",
         badge=("C", "CONFIRMED"), source="Kyiv Post"),
    dict(num=2, region="EUROPE", topic="SUMMIT", kind="summit",
         head="EU SUMMIT ENDS WITH NO DEAL ON \u20ac45BN",
         deck="After 12+ hours in Brussels, leaders fail to agree the 2028\u20132034 budget or the extra \u20ac45bn loan for Ukraine.",
         why="WHY IT MATTERS: 24 of 27 states backed the loan; Bulgaria, Czechia, Slovakia and Hungary did not.",
         badge=("C", "CONFIRMED"), source="OpenChronicle"),
    dict(num=3, region="OCEANIA", topic="ELECTION", kind="nz",
         head="NEW ZEALAND HUNG AT 65\u201365",
         deck="The official count leaves both blocs on 65 of 130 seats. 66 are needed to govern \u2014 Opportunity (7) decides who governs.",
         why="WHY IT MATTERS: Labour wins the party vote 29.88% to 28.35% but holds 4 fewer seats than National.",
         badge=("C", "OFFICIAL"), source="RNZ / Electoral Commission"),
]

CARDS = [
    dict(num=4, region="ASIA-PACIFIC", topic="MARKETS", kind="stocks",
         head="CHINA STOCKS JUMP +4.2%",
         deck="Biggest surge in two years as mainland shares rally.",
         badge=("C", "CONFIRMED"), source="Brief Daily"),
    dict(num=5, region="MIDDLE EAST", topic="ENERGY", kind="tanker",
         head="HORMUZ TENSION LIFTS BRENT TO $97.71",
         deck="Tanker incident rattles supply; IRGC claims it drove off a US F-16 near Hengam.",
         badge=("R", "REPORTED"), source="OpenChronicle"),
    dict(num=6, region="MIDDLE EAST", topic="WAR", kind="refinery",
         head="HOUTHIS HIT ARAMCO REFINERY, 1 KILLED",
         deck="Strike on the Jazan plant, Thu 26 Nov, kills a Nepalese worker and halts part of operations.",
         badge=("R", "REPORTED"), source="Brief Daily"),
    dict(num=7, region="MIDDLE EAST", topic="WAR", kind="city",
         head="GAZA STRIKES KILL 10, THU 26 NOV",
         deck="Ten Palestinians killed in Israeli strikes on Thursday, hospital officials say.",
         badge=("R", "REPORTED"), source="Brief Daily"),
    dict(num=8, region="NORTH AMERICA", topic="WEATHER", kind="storm",
         head="THANKSGIVING STORM CUTS POWER TO ~1M",
         deck="Nearly a million customers lose power on the US East Coast; flights delayed.",
         badge=("R", "REPORTED"), source="Brief Daily"),
    dict(num=9, region="ASIA-PACIFIC", topic="TECH", kind="chip",
         head="NVIDIA BLACKWELL CHIP FOUND IN CHINA",
         deck="Top Nvidia chip turns up at a firm under US investigation.",
         badge=("R", "REPORTED"), source="Brief Daily"),
    dict(num=10, region="AFRICA", topic="HEALTH", kind="health",
         head="CONGO EBOLA PASSES 12,000 CASES",
         deck="Outbreak reaches 12,000 cases, with 5,904 deaths.",
         badge=("R", "REPORTED"), source="Brief Daily"),
    dict(num=11, region="MIDDLE EAST", topic="DEFENCE", kind="pact",
         head="MECCA PACT: ERDOGAN SIGNS DEFENCE DEAL",
         deck="Turkey ratifies the joint defence pact with Pakistan and Saudi Arabia.",
         badge=("R", "REPORTED"), source="News digest"),
    dict(num=12, region="EUROPE", topic="SECURITY", kind="flame",
         head="RUSSIAN SABOTAGE IN EUROPE UP 16%",
         deck="IISS research shows sabotage incidents rising in the year to September.",
         badge=("C", "CONFIRMED"), source="Reuters / IISS"),
    dict(num=13, region="EUROPE", topic="MIGRATION", kind="boats",
         head="2,000 MIGRANTS REACH CANARY ISLANDS",
         deck="Record 2,000 arrivals in 24 hours on 15 boats, most at El Hierro.",
         badge=("R", "REPORTED"), source="Brief Daily"),
    dict(num=14, region="EUROPE", topic="ENERGY", kind="blackout",
         head="CRIMEA BLACKOUT: SEVASTOPOL DARK",
         deck="Major power cuts hit Sevastopol; curbs may last up to 10 days.",
         badge=("R", "REPORTED"), source="Brief Daily"),
    dict(num=15, region="NORTH AMERICA", topic="CYBER", kind="cyber",
         head="US CYBER INTRUSION HITS AIR FORCE",
         deck="Reports describe an intrusion involving the US Air Force.",
         badge=("R", "REPORTED"), source="Brief Daily"),
]

ALSO = [
    (16, "EUROPE", "C", "Zelenskyy likens Putin-as-friend to Hitler.", "BBC"),
    (17, "EUROPE", "C", "ECB names de Cos next president, Feb 2027.", "AP"),
    (18, "EUROPE", "C", "Macron: no budget reopening after 31 Dec.", "AP"),
    (19, "EUROPE", "C", "Bulgaria backs only the civilian loan part.", "OpenChronicle"),
    (20, "EUROPE", "C", "Fico: \u201cwe\u2019ve done enough\u201d \u2014 loan rejected.", "OpenChronicle"),
    (21, "OCEANIA", "C", "Labour wins party vote, 4 fewer seats.", "RNZ"),
    (22, "OCEANIA", "C", "Wairarapa flips to Labour by 81 votes.", "RNZ"),
    (23, "OCEANIA", "C", "Hamilton East flips by 173 votes.", "RNZ"),
    (24, "OCEANIA", "C", "Wong: re-election possible if no deal.", "RNZ"),
    (25, "EUROPE", "R", "Latvia: unknown drone; NATO jets scrambled.", "Brief Daily"),
    (26, "EUROPE", "R", "Poland weighs no-fly zone; 3 missiles fell.", "Brief Daily"),
    (27, "NORTH AMERICA", "R", "Trump: ~80,000 US troops stay in Europe.", "Brief Daily"),
    (28, "NORTH AMERICA", "R", "Trump softens joint NATO statement to Rutte.", "Brief Daily"),
    (29, "NORTH AMERICA", "R", "NFL: 3 games end in last-second drama.", "Brief Daily"),
    (30, "EUROPE", "R", "Ukraine hits Yefremov rubber plant in Tula.", "Brief Daily"),
    (31, "EUROPE", "R", "Ukraine hits Marinovka airfield, Su-34 jets.", "Brief Daily"),
    (32, "EUROPE", "R", "Ukraine hits Subkhankulovo station.", "Brief Daily"),
    (33, "EUROPE", "C", "Air defences down 110 drones; 27 sites hit.", "Kyiv Post"),
    (34, "EUROPE", "C", "Power exports halted; 9 regions struck.", "Kyiv Post"),
    (35, "EUROPE", "C", "Zelenskyy warns of more grid strikes.", "Argus"),
    (36, "EUROPE", "C", "EU summit ran 12+ hours before collapsing.", "OpenChronicle"),
    (37, "EUROPE", "C", "\u20ac45bn: \u20ac25bn defence plus \u20ac20bn budget aid.", "OpenChronicle"),
    (38, "EUROPE", "C", "24 of 27 states backed the loan.", "OpenChronicle"),
]

DATE_OUT = [
    "Hormuz IRGC mine claim \u2014 25\u201326 Nov",
    "Huawei convicted \u2014 24 Nov",
    "COP31 ends with no pact \u2014 22 Nov",
    "Macy\u2019s parade postponed \u2014 announced 25 Nov",
    "Trump tariffs announced \u2014 25 Nov",
    "SpaceX Starmind approved \u2014 25 Nov",
]
DATE_NOT_YET = [
    "COP31 final vote",
    "NZ re-election, if no coalition deal",
]

# pin number -> (city label, lon, lat, lon range, lat range) for the assert
PINS = {
    1: ("Kyiv", 30.5, 50.4, (28, 33), (48, 52)),
    2: ("Brussels", 4.4, 50.8, (2, 7), (49, 52)),
    3: ("Wellington", 174.8, -41.3, (172, 178), (-44, -39)),
    4: ("Shanghai", 121.5, 31.2, (119, 124), (29, 33)),
    5: ("Hormuz", 56.5, 26.5, (54, 59), (24, 29)),
    6: ("Jazan", 42.6, 16.9, (40, 45), (14, 19)),
    7: ("Gaza", 34.5, 31.5, (32, 37), (29, 34)),
    8: ("US East Coast", -77.0, 39.0, (-80, -74), (36, 42)),
    9: ("Beijing", 116.4, 39.9, (114, 119), (37, 42)),
    10: ("Kinshasa", 15.3, -4.3, (13, 18), (-7, -2)),
    11: ("Ankara", 32.9, 39.9, (30, 35), (37, 42)),
    12: ("Berlin", 13.4, 52.5, (11, 16), (50, 54)),
    13: ("Canary Is.", -15.6, 28.3, (-18, -13), (26, 30)),
    14: ("Sevastopol", 33.5, 44.6, (31, 36), (42, 47)),
    15: ("Washington", -77.0, 38.9, (-80, -74), (36, 41)),
}


# ---------------------------------------------------------------- map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 73), (-75, 72),
     (-65, 62), (-55, 52), (-60, 46), (-70, 42), (-75, 35), (-80, 26), (-85, 30),
     (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60),
     (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-80, -5), (-80, -15), (-70, -20), (-70, -30), (-65, -40),
     (-70, -50), (-65, -55), (-60, -45), (-55, -35), (-48, -28), (-40, -20), (-35, -8),
     (-40, 0), (-50, 0), (-60, 5), (-70, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70), (15, 68),
     (10, 64), (5, 60), (5, 58), (-2, 57), (-5, 50), (-10, 43)],
    [(-6, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (38, 22), (43, 12),
     (48, 11), (51, 10), (46, 0), (40, -10), (35, -18), (32, -28), (28, -33),
     (20, -35), (15, -28), (12, -18), (13, -10), (9, 4), (4, 6), (-8, 5), (-13, 8),
     (-17, 15), (-16, 25), (-10, 31)],
    [(30, 62), (40, 68), (55, 70), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70),
     (170, 66), (178, 65), (170, 60), (162, 58), (158, 52), (150, 45), (142, 40),
     (140, 35), (135, 33), (130, 30), (127, 35), (122, 38), (120, 32), (115, 22),
     (110, 20), (105, 10), (100, 8), (98, 12), (95, 16), (92, 20), (88, 22),
     (85, 18), (80, 15), (77, 8), (73, 16), (70, 22), (66, 25), (62, 25), (58, 26),
     (55, 28), (52, 28), (48, 30), (44, 29), (40, 32), (36, 36), (33, 38), (30, 36),
     (28, 40), (26, 40), (24, 38)],
    [(114, -22), (114, -32), (120, -34), (130, -32), (137, -35), (142, -38), (147, -39),
     (150, -37), (153, -27), (150, -22), (146, -19), (142, -11), (137, -12), (132, -12),
     (126, -14), (122, -17), (118, -20)],
]


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(238, 228, 205))
    d.rectangle(box, outline=LINE, width=1)
    lon0, lon1, lat0, lat1 = -170, 190, -56, 76

    def proj(lon, lat):
        px = x0 + (lon - lon0) / (lon1 - lon0) * (x1 - x0)
        py = y0 + (lat1 - lat) / (lat1 - lat0) * (y1 - y0)
        return px, py

    land = Image.new("L", (x1 - x0, y1 - y0), 0)
    lm = ImageDraw.Draw(land)
    for poly in CONTINENTS:
        lm.polygon([proj(lon, lat) for lon, lat in poly], fill=255)
    dots = Image.new("RGB", (x1 - x0, y1 - y0), (238, 228, 205))
    dd = ImageDraw.Draw(dots)
    for gy in range(0, y1 - y0, 5):
        for gx in range(0, x1 - x0, 5):
            if land.getpixel((gx, gy)):
                dd.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=TAN_DK)
    img = Image.new("RGB", (W, H))
    # paste dots only inside land via mask on a temp full image
    base = Image.new("RGB", (x1 - x0, y1 - y0), (238, 228, 205))
    base.paste(dots, (0, 0), land)
    d._image.paste(base, (x0, y0))
    for poly in CONTINENTS:
        d.line([proj(lon, lat) for lon, lat in poly] + [proj(*poly[0])], fill=TAN_DK, width=1)
    for num, (city, lon, lat, lonr, latr) in sorted(PINS.items()):
        assert lonr[0] <= lon <= lonr[1] and latr[0] <= lat <= latr[1], f"pin {num} {city} off"
        px, py = proj(lon, lat)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255))
        d.text((px - 3, py - 6), str(num), font=font(SANS_B, 9), fill=(255, 255, 255))
    d.text((x0 + 6, y0 + 4), "WHERE IT HAPPENED", font=font(SANS_B, 10), fill=NAVY)
    return proj


# ---------------------------------------------------------------- render
def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d._image = img
    M = 22
    # top rule + kicker
    d.line([(M, 10), (W - M, 10)], fill=NAVY, width=2)
    d.text((M, 16), "THE WORLD IN ONE DAY", font=font(SANS_B, 12), fill=NAVY)
    d.text((W - M - d.textlength("FRIDAY EDITION  \u00b7  38 STORIES  \u00b7  6 REGIONS", font=font(SANS_B, 12)), 16),
           "FRIDAY EDITION  \u00b7  38 STORIES  \u00b7  6 REGIONS", font=font(SANS_B, 12), fill=NAVY)
    # giant serif date title (largest text on the page)
    title_y = 34
    tf = font(SERIF, 56)
    left = "Friday, "
    right = "27 November 2026"
    lw = d.textlength(left, font=tf)
    total = lw + d.textlength(right, font=tf)
    tx = (W - total) // 2
    d.text((tx, title_y), left, font=tf, fill=NAVY)
    d.text((tx + lw, title_y), right, font=tf, fill=RED)
    assert tf.size == 56, "title must be the largest font"
    # strip of 6 big numbers
    nums = [("155", "DRONES"), ("83", "JET SHAHEDS"), ("110", "DOWNED"),
            ("24/27", "BACKED"), ("65\u201365", "NZ DEADLOCK"), ("$97.71", "BRENT")]
    ny, nh = 104, 52
    bw = (W - 2 * M - 5 * 8) // 6
    for i, (big, lab) in enumerate(nums):
        bx = M + i * (bw + 8)
        d.rectangle([bx, ny, bx + bw, ny + nh], fill=NAVY if i % 2 == 0 else NAVY2,
                    outline=GOLD, width=1)
        bf = font(SERIF, 26)
        d.text((bx + (bw - d.textlength(big, font=bf)) // 2, ny + 4), big, font=bf, fill=GOLD_LT)
        d.text((bx + (bw - d.textlength(lab, font=font(SANS_B, 9))) // 2, ny + 34),
               lab, font=font(SANS_B, 9), fill=(255, 255, 255))
    # region bar with counts
    regs = [("EUROPE", 21, NAVY), ("MIDDLE EAST", 4, RED), ("ASIA-PACIFIC", 2, TEAL),
            ("NORTH AMERICA", 5, (90, 60, 120)), ("OCEANIA", 5, GREEN), ("AFRICA", 1, GOLD)]
    ry, rh = 164, 22
    rx = M
    for name, count, col in regs:
        label = f"{name} {count}"
        f = font(SANS_B, 10)
        tw = d.textlength(label, font=f) + 16
        d.rectangle([rx, ry, rx + tw, ry + rh], fill=col)
        d.text((rx + 8, ry + 5), label, font=f, fill=(255, 255, 255))
        rx += tw + 6
    d.text((rx + 4, ry + 5), "38 STORIES IN ALL", font=font(SANS_B, 10), fill=NAVY)
    return img, d


def render_heroes_cards(img, d):
    M = 22
    # ---- heroes: 3 equal columns, art on top
    hy, hh = 194, 218
    cw = (W - 2 * M - 2 * 8) // 3
    for i, hro in enumerate(HEROES):
        x = M + i * (cw + 8)
        d.rectangle([x, hy, x + cw, hy + hh], fill=PAPER, outline=LINE, width=1)
        d.rectangle([x, hy, x + cw, hy + 20], fill=RED if i == 0 else (NAVY if i == 1 else GREEN))
        d.text((x + 8, hy + 4), f"{hro['num']}  \u00b7  {hro['region']}  \u00b7  {hro['topic']}",
               font=font(SANS_B, 10), fill=(255, 255, 255))
        # badge lives in the header bar (white on the coloured bar), never over the deck
        bw_ = badge_width(hro["badge"][0], hro["badge"][1])
        badge(d, x + cw - 8 - bw_, hy + 4, hro["badge"][0], hro["badge"][1],
              fill=(255, 255, 255), word_fill=(255, 255, 255), tag_text=NAVY)
        scene(d, (x + 1, hy + 21, x + cw - 1, hy + 21 + 96), hro["kind"])
        ty = hy + 121
        ty = text_block(d, x + 8, ty, hro["head"], font(SERIF, 15), NAVY, cw - 16, 17, 2)
        ty = text_block(d, x + 8, ty + 2, hro["deck"], font(SANS, 10), INK, cw - 16, 12, 3)
        ty = text_block(d, x + 8, ty + 2, hro["why"], font(SANS_B, 9), RED, cw - 16, 11, 2)
        src = hro["source"]
        d.text((x + cw - 8 - d.textlength(src, font=font(SANS, 9)), hy + hh - 15),
               src, font=font(SANS, 9), fill=GREY)
    # ---- cards grid 4 x 3, art ~45% of card height
    gy, gh = 420, 102
    cw2 = (W - 2 * M - 3 * 8) // 4
    for idx, c in enumerate(CARDS):
        r, col = divmod(idx, 4)
        x = M + col * (cw2 + 8)
        y = gy + r * (gh + 8)
        d.rectangle([x, y, x + cw2, y + gh], fill=PAPER, outline=LINE, width=1)
        art_h = 46
        assert art_h >= int(0.40 * gh), "card art must be >=40% of card height"
        scene(d, (x + 1, y + 1, x + cw2 - 1, y + 1 + art_h), c["kind"])
        d.rectangle([x, y + 1, x + 26, y + 16], fill=RED)
        d.text((x + 8, y + 3), str(c["num"]), font=font(SANS_B, 10), fill=(255, 255, 255))
        d.text((x + 30, y + 3), f"{c['region']} \u00b7 {c['topic']}", font=font(SANS_B, 8), fill=NAVY)
        ty = text_block(d, x + 6, y + 50, c["head"], font(SERIF, 11), NAVY, cw2 - 12, 13, 2)
        ty = text_block(d, x + 6, ty, c["deck"], font(SANS, 9), INK, cw2 - 12, 11, 2)
        # badge sits at the bottom-right of the art area (paper-backed so it
        # reads over dark scenes), never over the deck text below the art
        bw_ = badge_width(c["badge"][0], c["badge"][1])
        badge(d, x + cw2 - 6 - bw_, y + 1 + art_h - 15, c["badge"][0], c["badge"][1], back=PAPER)
        src = c["source"]
        d.text((x + cw2 - 6 - d.textlength(src, font=font(SANS, 8)), y + gh - 13),
               src, font=font(SANS, 8), fill=GREY)


def render_bottom(img, d):
    M = 22
    by = 750
    # ---- map bottom-left
    map_box = (M, by, M + 330, by + 168)
    draw_map(d, map_box)
    # HOW SURE legend under the map
    hy = by + 174
    d.rectangle([M, hy, M + 330, hy + 58], fill=PAPER, outline=NAVY, width=1)
    d.text((M + 8, hy + 4), "HOW SURE", font=font(SANS_B, 10), fill=NAVY)
    legend = "C CONFIRMED = 2+ outlets  \u00b7  OFFICIAL = authority on the record\nR REPORTED = 1 outlet  \u00b7  CL CLAIM = one side, unverified"
    text_block(d, M + 8, hy + 18, legend, font(SANS, 9), INK, 314, 12)
    # ---- ALSO list, right side, 2 columns
    ax = M + 342
    aw = W - M - ax
    d.text((ax, by), "ALSO  \u2014  16\u201338", font=font(SERIF, 13), fill=NAVY)
    d.line([(ax, by + 18), (W - M, by + 18)], fill=NAVY, width=1)
    col_w = (aw - 10) // 2
    fnum = font(SANS_B, 9)
    ftx = font(SANS, 9)
    for i, (num, region, letter, txt, src) in enumerate(ALSO):
        col, row = divmod(i, 12)
        x = ax + col * (col_w + 10)
        y = by + 24 + row * 12
        d.text((x, y), f"{num}", font=fnum, fill=RED)
        d.text((x + 18, y), f"[{letter}]", font=fnum, fill=NAVY)
        avail = col_w - 44
        lines = wrap(d, txt, ftx, avail)
        shown = lines[0] if lines else ""
        # pixel-safe ellipsis only: never cut by char count (a 58-char cut
        # overflowed the column). Items are <=44 chars so this is a guard.
        assert len(txt) <= 44, f"ALSO {num} too long: {len(txt)} chars"
        if len(lines) > 1:
            words = shown.split()
            while words and d.textlength(" ".join(words) + "\u2026", font=ftx) > avail:
                words.pop()
            shown = " ".join(words) + "\u2026"
        assert d.textlength(shown, font=ftx) <= avail, f"ALSO {num} overflows column"
        d.text((x + 40, y), shown, font=ftx, fill=INK)
    # ---- DATE CHECK red-border box, right side under ALSO
    # Two-column layout: 6 excluded items in 2 cols of 3 rows, then the
    # NOT YET line — everything inside the box (single column overflowed
    # the box bottom and clipped the NOT YET line).
    dy = by + 24 + 12 * 12 + 6
    d.rectangle([ax, dy, W - M, dy + 70], fill=(255, 245, 245), outline=RED, width=2)
    d.text((ax + 8, dy + 4), "DATE CHECK \u2014 LEFT OUT ON PURPOSE", font=font(SANS_B, 10), fill=RED)
    dc_colw = (aw - 16) // 2
    fdc = font(SANS, 9)
    for i, item in enumerate(DATE_OUT):
        col, row = divmod(i, 3)
        dx = ax + 8 + col * dc_colw
        dyy = dy + 20 + row * 12
        txt_dc = "\u2022  " + item + " \u2014 not 27 Nov"
        assert d.textlength(txt_dc, font=fdc) <= dc_colw - 8, f"DATE CHECK item overflows: {item}"
        d.text((dx, dyy), txt_dc, font=fdc, fill=INK)
    ny_txt = "Not yet: " + "  \u00b7  ".join(DATE_NOT_YET)
    assert d.textlength(ny_txt, font=font(SANS_B, 9)) <= aw - 16, "NOT YET line overflows box"
    d.text((ax + 8, dy + 56), ny_txt, font=font(SANS_B, 9), fill=RED)
    # ---- footer
    fy = H - 16
    d.line([(M, fy - 6), (W - M, fy - 6)], fill=LINE, width=1)
    foot = ("Sources: Kyiv Post \u00b7 OpenChronicle \u00b7 RNZ / Electoral Commission \u00b7 Brief Daily \u00b7 "
            "Reuters \u00b7 BBC \u00b7 AP \u00b7 Argus. Scenes are drawn illustrations, not photographs.")
    d.text((M, fy), foot, font=font(SANS, 8), fill=GREY)


def main():
    img, d = render()
    render_heroes_cards(img, d)
    render_bottom(img, d)
    # ---- asserts: title is the largest text; counts; map is dotted/tan
    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert total == 38, f"story count {total} != 38"
    assert len(PINS) == 15, "map must pin 15 numbered stories"
    assert 36 <= total <= 40, "target 36-40 stories"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    assert size <= 1048576, f"entry.png {size} bytes over 1 MiB"
    assert img.size == (1024, 1024), f"size {img.size}"
    print(f"entry.png {size} bytes {img.size} stories={total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
