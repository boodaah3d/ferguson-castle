#!/usr/bin/env python3
"""Draws the site's pixel art as SVG files in public/art. Run: python3 tools/pixel-art.py"""
import random
from pathlib import Path

ART = Path(__file__).resolve().parent.parent / "public" / "art"

INK = "#14142b"
STONE = "#8a8ca6"
LIGHT = "#b7b9cf"
SHADE = "#5d5f7c"
MORTAR = "#45466a"
RED = "#c8413b"
DARKRED = "#8f2b33"
GOLD = "#ffc857"
ORANGE = "#f2812f"
CREAM = "#f6e7bd"
WOOD = "#8a5a35"

# 5x7 lettering for the banner
FONT = {
    " ": "..... ..... ..... ..... ..... ..... .....",
    "F": "##### #.... #.... ####. #.... #.... #....",
    "E": "##### #.... #.... ####. #.... #.... #####",
    "R": "####. #...# #...# ####. #.#.. #..#. #...#",
    "G": ".###. #...# #.... #.### #...# #...# .###.",
    "U": "#...# #...# #...# #...# #...# #...# .###.",
    "S": ".#### #.... #.... .###. ....# ....# ####.",
    "O": ".###. #...# #...# #...# #...# #...# .###.",
    "N": "#...# ##..# ##..# #.#.# #..## #..## #...#",
    "C": ".###. #...# #.... #.... #.... #...# .###.",
    "A": ".###. #...# #...# ##### #...# #...# #...#",
    "T": "##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
    "L": "#.... #.... #.... #.... #.... #.... #####",
}


class Canvas:
    def __init__(self, w, h):
        self.w, self.h, self.px = w, h, {}

    def rect(self, x, y, w, h, color):
        for j in range(y, y + h):
            for i in range(x, x + w):
                if 0 <= i < self.w and 0 <= j < self.h:
                    self.px[i, j] = color

    def grid(self, x, y, rows, colors):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in colors:
                    self.rect(x + i, y + j, 1, 1, colors[ch])

    def save(self, name, label=""):
        runs = {}
        for j in range(self.h):
            i = 0
            while i < self.w:
                color, start = self.px.get((i, j)), i
                while i < self.w and self.px.get((i, j)) == color:
                    i += 1
                if color:
                    runs.setdefault(color, []).append(f"M{start} {j}h{i - start}v1h-{i - start}z")
        paths = "".join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in runs.items())
        title = f"<title>{label}</title>" if label else ""
        (ART / name).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
            f'width="{self.w * 8}" height="{self.h * 8}" shape-rendering="crispEdges">{title}{paths}</svg>\n'
        )


def stonework(c, x, y, w, h, rng):
    """Brick courses, 4 rows each, with staggered joints."""
    c.rect(x, y, w, h, MORTAR)
    for course, top in enumerate(range(y, y + h, 4)):
        bx = x - (4 if course % 2 else 0)
        while bx < x + w:
            left, right = max(bx, x), min(bx + 7, x + w)
            height = min(3, y + h - top)
            if right > left:
                face = rng.choice([STONE, STONE, STONE, SHADE])
                c.rect(left, top, right - left, height, face)
                c.rect(left, top, right - left, 1, LIGHT if face == STONE else STONE)
            bx += 8


def merlons(c, x, y, w, rng, size=5):
    count = (w + size - 1) // (size * 2 - 1)
    gap = (w - count * size) / max(count - 1, 1)
    for n in range(count):
        mx = x + round(n * (size + gap))
        c.rect(mx, y, size, 5, STONE)
        c.rect(mx, y, size, 1, LIGHT)
        c.rect(mx + size - 1, y + 1, 1, 4, SHADE)


def tower(c, x, top, w, bottom, rng):
    merlons(c, x, top, w, rng, size=4)
    c.rect(x, top + 5, w, 2, LIGHT)
    stonework(c, x, top + 7, w, bottom - top - 7, rng)
    c.rect(x, top + 7, 1, bottom - top - 7, INK)
    c.rect(x + w - 1, top + 7, 1, bottom - top - 7, INK)
    mid = x + w // 2 - 1
    c.rect(mid, top + 13, 3, 7, INK)
    c.rect(mid + 1, top + 12, 1, 1, INK)
    c.rect(mid + 1, top + 15, 1, 4, GOLD)


def flag(c, x, y):
    c.rect(x, y, 1, 12, WOOD)
    c.rect(x, y - 1, 1, 1, GOLD)
    c.grid(x + 1, y, ["rrrr....", "rrrrrrrr", "rrrrrr..", "dddd....", "dd......"], {"r": RED, "d": DARKRED})


def word(c, text, cx, y, scale):
    width = (len(text) * 6 - 1) * scale
    x = cx - width // 2
    for n, ch in enumerate(text):
        rows = FONT[ch].split()
        for dx, dy, color in ((1, 1, INK), (0, 0, CREAM)):
            for j, row in enumerate(rows):
                for i, bit in enumerate(row):
                    if bit == "#":
                        shade = GOLD if color == CREAM and j >= 4 else color
                        c.rect(x + (n * 6 + i) * scale + dx, y + j * scale + dy, scale, scale, shade)


def plaque(c, x, y, w, h):
    c.rect(x, y, w, h, INK)
    c.rect(x + 1, y + 1, w - 2, h - 2, DARKRED)
    c.rect(x + 2, y + 2, w - 4, h - 4, RED)
    for px, py in ((x + 3, y + 3), (x + w - 5, y + 3), (x + 3, y + h - 5), (x + w - 5, y + h - 5)):
        c.rect(px, py, 2, 2, GOLD)


def banner(name, w, h, tower_w, lines, scale):
    rng = random.Random(7)
    c = Canvas(w, h)
    wall_top = 18
    merlons(c, tower_w + 2, wall_top, w - 2 * tower_w - 4, rng)
    c.rect(tower_w, wall_top + 5, w - 2 * tower_w, 1, LIGHT)
    stonework(c, tower_w, wall_top + 6, w - 2 * tower_w, h - wall_top - 6, rng)
    for x in (0, w - tower_w):
        tower(c, x, 11, tower_w, h, rng)
        flag(c, x + tower_w // 2, 0)

    line_h = 8 * scale + 2
    plate_h = len(lines) * line_h + 7
    plate_w = max((len(t) * 6 - 1) * scale for t in lines) + 14
    plate_y = wall_top + 8
    plaque(c, (w - plate_w) // 2, plate_y, plate_w, plate_h)
    for n, text in enumerate(lines):
        word(c, text, w // 2, plate_y + 5 + n * line_h, scale)

    # arched gate under the name
    gate_top = plate_y + plate_h + 3
    half = 9
    for j in range(gate_top, h):
        inset = max(0, (4, 2, 1)[j - gate_top] if j - gate_top < 3 else 0)
        c.rect(w // 2 - half + inset - 1, j, (half - inset) * 2 + 2, 1, INK)
        for i in range(w // 2 - half + inset + 1, w // 2 + half - inset - 1):
            bar = (i - w // 2) % 4 == 0 or (j - gate_top) % 5 == 4
            c.rect(i, j, 1, 1, SHADE if bar else INK)

    # torches beside the gate
    for tx in (w // 2 - half - 8, w // 2 + half + 6):
        c.grid(tx, gate_top, [".y.", "yoy", "ooo", "www", ".w.", ".w."], {"y": GOLD, "o": ORANGE, "w": WOOD})
    c.save(name, "Ferguson Castle")


def icon(name, rows):
    c = Canvas(16, 16)
    c.grid(0, 0, rows, {"k": INK, "w": CREAM, "s": LIGHT, "d": SHADE, "r": RED, "g": GOLD, "b": WOOD})
    c.save(name)


ART.mkdir(parents=True, exist_ok=True)
banner("banner.svg", 240, 82, 22, ["FERGUSON CASTLE"], 2)
banner("banner-narrow.svg", 128, 104, 13, ["FERGUSON", "CASTLE"], 2)

icon("chess.svg", [
    "................",
    "......k.k.......",
    ".....kwkwk......",
    "....kwwwwwk.....",
    "...kwwkwwwsk....",
    "..kwwwwwwwwsk...",
    ".kwwwwwwwwwsk...",
    ".kwwwkkwwwwsk...",
    "..kkk.kwwwwsk...",
    ".....kwwwwsk....",
    "....kwwwwwsk....",
    "....kwwwwwsk....",
    "...kkkkkkkkkk...",
    "..kbbbbbbbbbbk..",
    "..kkkkkkkkkkkk..",
    "................",
])

# magnifying glass over a letter A
icon("boggle-solver.svg", [
    "....kkkkk.......",
    "..kkssssskk.....",
    "..kswwwwwsk.....",
    ".kswwwkwwwsk....",
    ".kswwkwkwwsk....",
    ".kswkwwwkwsk....",
    ".kswkkkkkwsk....",
    ".kswkwwwkwsk....",
    "..kswwwwwsk.....",
    "..kkssssskkk....",
    "....kkkkk.kgk...",
    "...........kbk..",
    "............kbk.",
    ".............kbk",
    "..............kk",
    "................",
])

# two letter dice, rattling
icon("word-rattle.svg", [
    "................",
    ".kkkkkkkk....g..",
    ".kwwwwwwk..g....",
    ".kwkwwkwk.......",
    ".kwkwwkwk...g...",
    ".kwkkkkwk.......",
    ".kwkwwkwk.......",
    ".kwwwwwwkkkkkkk.",
    ".kkkkkkkkrrrrrk.",
    "........krwwwrk.",
    "..g.....krwrwrk.",
    "........krwwrrk.",
    "....g...krwrwrk.",
    "..g.....krrrrrk.",
    "........kkkkkkk.",
    "................",
])

icon("favicon.svg", [
    "................",
    ".kkk..kkkk..kkk.",
    ".ksk..kssk..ksk.",
    ".kskkkksskkkksk.",
    ".kssssssssssssk.",
    ".kddddddddddddk.",
    "..ksssssssssdk..",
    "..kskkssssskdk..",
    "..kskksssskkdk..",
    "..kssssssssssk..",
    "..ksssskkssssk..",
    "..kssskrrksssk..",
    "..kssskrrksssk..",
    "..kssskrrksssk..",
    "..kkkkkkkkkkkk..",
    "................",
])
