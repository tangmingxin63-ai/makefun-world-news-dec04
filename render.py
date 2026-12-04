from functools import lru_cache
from math import sin, cos, pi
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
SCALE = 2
PAPER, INK, MUTED = "#f5ecda", "#192c2c", "#425451"
TEAL, CREAM, RULE = "#102e31", "#fff4df", "#bab19a"
im = Image.new("RGB", (1024 * SCALE, 1024 * SCALE), PAPER)
draw = ImageDraw.Draw(im)


def px(box):
    return tuple(round(value * SCALE) for value in box)


@lru_cache
def font(size, face, bold=False):
    name = "Newsreader" if face == "serif" else "SpaceGrotesk"
    out = ImageFont.truetype(str(ROOT / "fonts" / (name + ".ttf")), size * SCALE)
    out.set_variation_by_axes([680 if bold else 500, min(72, size)] if face == "serif" else [680 if bold else 440])
    return out


def txt(x, y, value, size, color=INK, face="sans", bold=False, anchor="lt"):
    draw.text(px((x, y)), value, font=font(size, face, bold), fill=color, anchor=anchor)


def rule(x1, y, x2, color=RULE, width=1):
    draw.line(px((x1, y, x2, y)), fill=color, width=width * SCALE)


def lines(value, size, width):
    out, current = [], ""
    f = font(size, "sans")
    for word in value.split():
        candidate = (current + " " + word).strip()
        if current and f.getlength(candidate) > width * SCALE:
            out.append(current)
            current = word
        else:
            current = candidate
    return out + [current]


def body(x, y, value, size, width, color=MUTED, leading=23, limit=2):
    wrapped = lines(value, size, width)
    assert len(wrapped) <= limit, wrapped
    for row, line in enumerate(wrapped):
        txt(x, y + row * leading, line, size, color)


def shape(points, fill):
    draw.polygon([px(p) for p in points], fill=fill)


def stroke(points, fill, width=2):
    draw.line([px(p) for p in points], fill=fill, width=width * SCALE, joint="curve")


def dot(x, y, r, fill):
    draw.ellipse(px((x-r, y-r, x+r, y+r)), fill=fill)


def icon(x, y, kind, color):
    def path(points, width=2):
        stroke([(x+a, y+b) for a,b in points], color, width)

    if kind == "market":
        path([(2,8),(2,45),(52,45)])
        path([(6,16),(15,26),(23,21),(33,35),(48,27)])
        path([(37,27),(48,27),(48,37)])
    elif kind == "rail":
        path([(11,39),(11,14),(17,7),(37,7),(43,14),(43,39),(11,39)])
        path([(16,19),(38,19),(38,28),(16,28),(16,19)])
        path([(17,40),(9,49)])
        path([(38,40),(46,49)])
    elif kind == "assembly":
        path([(3,21),(27,7),(51,21),(3,21)])
        path([(10,25),(10,43),(44,43),(44,25)])
        path([(21,26),(21,43)])
        path([(33,26),(33,43)])
        path([(4,48),(50,48)])
    elif kind == "trade":
        path([(4,18),(49,18),(41,10)])
        path([(49,18),(41,26)])
        path([(49,36),(4,36),(12,28)])
        path([(4,36),(12,44)])
    elif kind == "battery":
        path([(3,14),(47,14),(47,39),(3,39),(3,14)])
        path([(47,21),(52,21),(52,32),(47,32)])
        path([(25,18),(18,28),(29,26),(24,35)])
    elif kind == "art":
        path([(4,7),(49,7),(49,45),(4,45),(4,7)])
        path([(9,37),(20,21),(32,35),(41,16)])
        dot(x+34,y+17,2,color)
    else:
        raise ValueError(kind)

txt(48, 35, "THE WORLD DESK", 16, "#945625", bold=True)
txt(976, 35, "FRIDAY   /   04 DEC 2026   /   05:45 UTC", 16, INK, bold=True, anchor="rt")
rule(48, 65, 976, INK)
txt(47, 83, "The world today", 86, face="serif", bold=True)
rule(48, 177, 976, INK, 2)

draw.rectangle(px((48, 198, 975, 519)), fill="#242944")
txt(78, 228, "DIPLOMACY   /   UNITED NATIONS", 16, "#f5c187", bold=True)
txt(75, 273, "UN waits for", 61, CREAM, "serif", True)
txt(75, 332, "a successor", 61, CREAM, "serif", True)
body(79, 414, "The Security Council has yet to agree on a candidate as the current term nears its end.", 21, 382, "#eee4d6", 26, 3)

# The council chamber is a schematic, with permanent members highlighted by count.
cx, cy = 727, 398
for rx, ry in [(206,140),(180,117),(154,95),(129,73)]:
    draw.arc(px((cx-rx,cy-ry,cx+rx,cy+ry)), start=185, end=355, fill="#686b86", width=2*SCALE)
for idx in range(15):
    angle = (195 + idx * (150/14)) * pi / 180
    if idx in {1,4,7,10,13}:
        dot(cx+179*cos(angle), cy+117*sin(angle), 8, "#efb774")
    else:
        dot(cx+179*cos(angle), cy+117*sin(angle), 5, "#a5adcd")
txt(727, 310, "31", 66, CREAM, "serif", True, anchor="mt")
txt(727, 383, "DECEMBER", 17, "#f5c187", bold=True, anchor="mt")
rule(508, 432, 947, "#6a6e89")
txt(508, 449, "CURRENT TERM ENDS", 14, "#f5c187", bold=True)
txt(508, 476, "Five permanent members have veto power.", 16, "#d0cee0")

stories = [
    ("ASIA PACIFIC", "Asian shares mostly slide", "Hong Kong and Shanghai fell early Friday. Australia's benchmark rose.", "market", "#405f78"),
    ("EUROPE", "Italy's general strike", "A nationwide walkout affects public services, with rail disruption expected.", "rail", "#a05a33"),
    ("AFRICA / OVERNIGHT", "Ethiopia shifts to a presidency", "A constitutional vote clears the way for an executive presidency.", "assembly", "#626a36"),
    ("MIDDLE EAST", "Iran courts its neighbors", "At a Eurasian summit, Tehran seeks relief from sanctions.", "trade", "#82516c"),
    ("SOUTH AMERICA / AHEAD", "Brazil's battery auction", "A second auction for new energy storage capacity is scheduled for Friday.", "battery", "#386b5f"),
    ("NORTH AMERICA / AHEAD", "Miami art fair's public day", "Art Basel Miami Beach opens to public ticket holders on Friday.", "art", "#8e6347"),
]

for index, (region, headline, detail, kind, color) in enumerate(stories):
    column, row = index % 2, index // 2
    x, y = 48 + column*476, 541 + row*135
    rule(x, y, x+452)
    txt(x+1, y+13, region, 14, color, bold=True)
    txt(x, y+37, headline, 28, INK, "serif", True)
    body(x+1, y+77, detail, 18, 365, leading=22)
    draw.rounded_rectangle(px((x+391, y+45, x+451, y+105)), radius=10*SCALE, fill="#e8deca")
    icon(x+395, y+49, kind, color)

rule(48, 954, 976, INK, 2)
txt(48, 971, "SOURCES   /   UN · AP · TRENORD · ANEEL · ART BASEL", 14, MUTED, bold=True)
txt(976, 971, "4 DECEMBER 2026", 14, INK, anchor="rt")
im.resize((1024, 1024), Image.Resampling.LANCZOS).quantize(colors=192).save(ROOT / "artwork.png", optimize=True)
