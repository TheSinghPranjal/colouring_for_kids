"""Numbers & Counting: 0 to 20 with things to count, plus number games."""

from lib import Template, circle, ellipse, petal, poly, rect, star, union
from sketches.glyphs import glyph_shape, text_width, write_word

CAT = "numbers_123"

WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen",
         "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty"]


def _heart(cx, cy, s):
    return union(circle(cx - s * 0.5, cy, s * 0.55), circle(cx + s * 0.5, cy, s * 0.55),
                 poly([(cx - s * 1.02, cy + s * 0.2), (cx + s * 1.02, cy + s * 0.2), (cx, cy + s * 1.2)], s * 0.1))


def _flower(cx, cy, r):
    return union(*[petal((cx, cy), i * 72 - 90, r, r * 0.7) for i in range(5)])


def _fish(cx, cy, r):
    cx -= r * 0.25
    return union(ellipse(cx, cy, r * 0.75, r * 0.55), poly([(cx + r * 0.6, cy), (cx + r * 1.1, cy - r * 0.5), (cx + r * 1.1, cy + r * 0.5)], r * 0.1))


def _balloon(cx, cy, r):
    return union(ellipse(cx, cy - r * 0.1, r * 0.8, r), poly([(cx - r * 0.18, cy + r * 1.05), (cx + r * 0.18, cy + r * 1.05), (cx, cy + r * 0.85)]))


def _butterfly(cx, cy, r):
    return union(ellipse(cx - r * 0.5, cy - r * 0.3, r * 0.55, r * 0.5), ellipse(cx + r * 0.5, cy - r * 0.3, r * 0.55, r * 0.5),
                 ellipse(cx - r * 0.4, cy + r * 0.4, r * 0.4, r * 0.35), ellipse(cx + r * 0.4, cy + r * 0.4, r * 0.4, r * 0.35))


def _apple(cx, cy, r):
    return union(circle(cx - r * 0.3, cy, r * 0.75), circle(cx + r * 0.3, cy, r * 0.75))


# (thing, plural label, shape, demo colour) per number, so each page counts something new.
THINGS = [
    None,
    ("Sun", lambda x, y, r: star(x, y, r * 1.1, r * 0.75, n=12, r=4), "yellow"),
    ("Apple", _apple, "red"),
    ("Balloon", _balloon, "blue"),
    ("Star", lambda x, y, r: star(x, y, r * 1.1, r * 0.5), "yellow"),
    ("Fish", _fish, "orange"),
    ("Heart", lambda x, y, r: _heart(x, y - r * 0.3, r * 0.85), "pink"),
    ("Flower", _flower, "purple"),
    ("Butterfly", _butterfly, "skyblue"),
    ("Ball", circle, "green"),
    ("Star", lambda x, y, r: star(x, y, r * 1.1, r * 0.5), "orange"),
    ("Apple", _apple, "green"),
    ("Balloon", _balloon, "red"),
    ("Heart", lambda x, y, r: _heart(x, y - r * 0.3, r * 0.85), "red"),
    ("Fish", _fish, "skyblue"),
    ("Flower", _flower, "pink"),
    ("Ball", circle, "blue"),
    ("Butterfly", _butterfly, "yellow"),
    ("Star", lambda x, y, r: star(x, y, r * 1.1, r * 0.5), "purple"),
    ("Apple", _apple, "red"),
    ("Balloon", _balloon, "teal"),
]

_DIGIT_COLOURS = ["red", "orange", "green", "blue", "purple", "pink", "teal"]


def _number_page(n):
    def make():
        word = WORDS[n]
        t = Template(f"number_{n}", f"{word.capitalize()} ({n})", CAT)
        t.region("card", rect(20, 20, 960, 960, 50), "white", label="Card")
        t.region("strip", rect(470, 120, 460, 220, 50), "yellow", label="Word strip")
        digits = str(n)
        h = 300 if n < 10 else 230
        x0 = 255 - text_width(digits, h, h * 0.1) / 2
        if len(digits) == 1:
            t.region("number", glyph_shape(digits, x0, 80, h, 80), _DIGIT_COLOURS[n % 7], label=f"Number {n}")
        else:
            t.region("tens", glyph_shape(digits[0], x0, 110, h, 66), _DIGIT_COLOURS[n % 7], label="Tens")
            t.region("ones", glyph_shape(digits[1], x0 + text_width(digits[0], h) + h * 0.1, 110, h, 66),
                     _DIGIT_COLOURS[(n + 3) % 7], label="Ones")
        write_word(t, word, 700, 230, max_w=380, max_h=100)
        name, shape, colour = THINGS[n]
        rows = [min(5, n - k) for k in range(0, n, 5)]
        if n <= 2:
            r, cell, row_h, top = 140, 340, 0, 670
        elif n <= 5:
            r, cell, row_h, top = 80, 180, 0, 670
        elif n <= 10:
            r, cell, row_h, top = 76, 180, 210, 560
        else:
            r, cell, row_h, top = 47, 175, 125, 470
        for ri, count in enumerate(rows):
            y = top + ri * row_h + (60 if n > 10 and len(rows) <= 2 else 0)
            # Short rows are centred; longer counts line up under each other in fives.
            first = 500 - (count - 1) / 2 * cell if n <= 5 else 500 - 2 * cell
            xs = [first + k * cell for k in range(count)]
            if n <= 10:
                for k, x in enumerate(xs):
                    i = ri * 5 + k + 1
                    t.region(f"thing_{i}", shape(x, y, r), colour, label=f"{name} {i}")
            else:
                t.region(f"row_{ri + 1}", union(*[shape(x, y, r) for x in xs]), colour, label=f"Row {ri + 1} ({count})")
        return t

    make.__name__ = f"number_{n}"
    return make


def number_0():
    t = Template("number_0", "Zero (0)", CAT)
    t.region("card", rect(20, 20, 960, 960, 50), "white", label="Card")
    t.region("strip", rect(470, 120, 460, 220, 50), "yellow", label="Word strip")
    t.region("number", glyph_shape("0", 147, 80, 300, 80), "red", label="Number 0")
    write_word(t, "zero", 700, 230, max_w=380, max_h=100)
    t.region("table", rect(60, 820, 880, 100, 30), "brown")
    t.region("plate", ellipse(500, 700, 330, 110), "skyblue", label="Empty plate")
    t.region("plate_middle", ellipse(500, 700, 220, 64), "white", label="Plate middle")
    for x, y in [(420, 690), (560, 705), (500, 720)]:
        t.dot(x, y, 9)
    return t


def number_train():
    t = Template("number_train", "Number Train", CAT)
    t.region("track", rect(-20, 820, 1040, 50), "brown")
    t.region("engine", union(rect(700, 440, 270, 330, 30), rect(650, 580, 70, 190)), "red")
    t.region("chimney", rect(880, 340, 70, 110, 14), "black")
    for i, (x, c) in enumerate([(20, "yellow"), (230, "green"), (440, "blue")]):
        t.region(f"wagon_{i + 1}", rect(x, 520, 190, 250, 20), c, label=f"Wagon {i + 1}")
        t.region(f"digit_{i + 1}", glyph_shape(str(i + 1), x + 95 - 55, 560, 150, 46), "white", label=f"Number {i + 1}")
    for x in (115, 325, 535, 760, 910):
        t.region(f"wheel_{x}", circle(x, 800, 44), "black", label="Wheel")
    t.region("window", rect(740, 480, 120, 100, 16), "skyblue")
    return t


def ten_frame():
    t = Template("ten_frame", "Ten Frame", CAT)
    t.region("frame", rect(60, 260, 880, 400, 30), "blue", label="Frame")
    for k in range(10):
        x = 80 + (k % 5) * 172
        y = 280 + (k // 5) * 186
        t.region(f"box_{k + 1}", rect(x, y, 152, 166, 16), "white", label=f"Box {k + 1}")
        if k < 7:
            t.dot(x + 76, y + 83, 48, "#FFFFFF")
            t.lines.append((list(circle(x + 76, y + 83, 48).exterior.coords), 9))
    write_word(t, "seven", 500, 820, max_w=500, max_h=120)
    t.region("star", star(500, 130, 80), "yellow")
    return t


def number_cake():
    t = Template("number_cake", "Number Cake", CAT)
    t.region("plate", ellipse(500, 880, 400, 70), "skyblue")
    t.region("cake_bottom", rect(150, 600, 700, 260, 40), "pink", label="Bottom layer")
    t.region("icing", union(rect(150, 560, 700, 80, 30), *[circle(190 + k * 104, 640, 40) for k in range(7)]), "white")
    t.region("candle_5", glyph_shape("5", 400, 240, 280, 70), "yellow", label="Number 5 candle")
    t.region("flame", union(circle(560, 200, 36), poly([(526, 190), (594, 190), (560, 110)], 10)), "orange")
    for i, (x, c) in enumerate([(240, "red"), (760, "blue")]):
        t.region(f"cherry_{i + 1}", circle(x, 520, 50), c, label=f"Cherry {i + 1}")
    return t


def counting_bears():
    t = Template("counting_bears", "Counting Bears", CAT)
    t.region("rug", ellipse(500, 820, 460, 120), "green")
    bears = [(200, 560, "red"), (400, 560, "yellow"), (600, 560, "blue"), (800, 560, "green"), (300, 300, "orange"), (500, 300, "purple"),
             (700, 300, "pink")]
    for i, (x, y, c) in enumerate(bears):
        g = union(circle(x, y - 60, 60), circle(x - 45, y - 110, 24), circle(x + 45, y - 110, 24), ellipse(x, y + 50, 75, 90))
        t.region(f"bear_{i + 1}", g, c, label=f"Bear {i + 1}")
        t.dot(x - 20, y - 65, 8)
        t.dot(x + 20, y - 65, 8)
        t.smile(x, y - 40, 28, 10, 7)
    return t


def number_rocket():
    t = Template("number_rocket", "Countdown Rocket", CAT)
    t.region("smoke", union(circle(380, 900, 90), circle(500, 920, 100), circle(620, 900, 90)), "white")
    t.region("fin_left", poly([(360, 600), (260, 780), (380, 760)], 20), "red", label="Left fin")
    t.region("fin_right", poly([(640, 600), (740, 780), (620, 760)], 20), "red", label="Right fin")
    t.region("flame", poly([(420, 780), (580, 780), (500, 880)], 20), "orange")
    t.region("body", union(rect(370, 260, 260, 540, 60), poly([(370, 300), (500, 80), (630, 300)], 30)), "white")
    for y, d in [(320, "3"), (480, "2"), (640, "1")]:
        t.region(f"window_{d}", circle(500, y + 60, 70), "skyblue", label=f"Window {d}")
        write_word(t, d, 500, y + 60, max_w=60, max_h=80, width=9)
    return t


def number_line():
    t = Template("number_line", "Number Line", CAT)
    t.region("line", rect(40, 560, 920, 40, 20), "black", label="Number line")
    for k in range(6):
        x = 100 + k * 160
        t.region(f"step_{k}", circle(x, 580, 60), ["red", "orange", "yellow", "green", "blue", "purple"][k], label=f"Spot {k}")
        write_word(t, str(k), x, 720, max_w=80, max_h=80)
    t.region("frog", union(ellipse(420, 360, 110, 80), circle(370, 290, 40), circle(470, 290, 40)), "green", label="Hopping frog")
    t.dot(370, 290, 15)
    t.dot(470, 290, 15)
    t.line([(260, 520), (300, 380), (330, 330)], 9)
    t.line([(520, 330), (560, 400), (580, 520)], 9)
    return t


def tally_marks():
    t = Template("tally_marks", "Tally Marks", CAT)
    t.region("board", rect(80, 120, 840, 620, 30), "green", label="Board")
    t.region("frame", rect(60, 100, 880, 660, 40).difference(rect(80, 120, 840, 620, 30)), "brown")
    for g in range(2):
        x0 = 200 + g * 360
        for k in range(4):
            t.region(f"mark_{g * 5 + k + 1}", rect(x0 + k * 60, 260, 30, 300, 14), "white", label=f"Mark {g * 5 + k + 1}")
        t.region(f"cross_{g + 1}", poly([(x0 - 30, 520), (x0 + 220, 280), (x0 + 240, 300), (x0 - 10, 540)], 12), "yellow",
                 label=f"Bundle of five {g + 1}")
    t.region("chalk", rect(400, 780, 200, 50, 20), "white")
    return t


def number_house():
    t = Template("number_house", "Number House", CAT)
    t.region("roof", poly([(140, 380), (500, 100), (860, 380)], 20), "red")
    t.region("house", rect(180, 370, 640, 560, 10), "yellow")
    for i, (x, y) in enumerate([(240, 430), (580, 430), (240, 680)]):
        t.region(f"window_{i + 1}", rect(x, y, 180, 180, 20), "skyblue", label=f"Window {i + 1}")
        write_word(t, str(i + 1), x + 90, y + 90, max_w=80, max_h=110)
    t.region("door", rect(560, 680, 180, 250, 20), "brown")
    t.region("door_number", circle(650, 760, 50), "white", label="Door number")
    write_word(t, "4", 650, 760, max_w=40, max_h=60, width=8)
    return t


def number_balloons():
    t = Template("number_balloons", "Number Balloons", CAT)
    for i, (x, y, d, c) in enumerate([(220, 320, "6", "red"), (500, 260, "7", "blue"), (780, 320, "8", "green")]):
        t.line([(x, y + 210), (x + 20, 600), (500, 880)], 7)
        t.region(f"balloon_{d}", glyph_shape(d, x - 90, y - 120, 250, 90), c, label=f"Balloon {d}")
    t.region("bow", union(poly([(500, 880), (420, 840), (420, 920)], 8), poly([(500, 880), (580, 840), (580, 920)], 8)), "yellow")
    t.region("cloud", union(circle(160, 820, 60), circle(230, 800, 70), circle(300, 830, 55)), "white")
    t.region("sun", circle(860, 820, 70), "yellow")
    return t


TEMPLATES = [number_0] + [_number_page(n) for n in range(1, 21)] + [
    number_train, ten_frame, number_cake, counting_bears, number_rocket, number_line, tally_marks, number_house, number_balloons,
]
