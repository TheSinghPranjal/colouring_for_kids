"""Shapes & Patterns: friendly shapes to learn and patterns to fill."""

import math

from shapely import affinity

from lib import (
    Template,
    annulus,
    band,
    blob,
    circle,
    ellipse,
    halfplane_above,
    halfplane_below,
    lens,
    petal,
    poly,
    rect,
    rounded,
    star,
    union,
)
from sketches.kit import face, hbands, sectors, vbands, wave_strip, wedge

CAT = "shapes_patterns"


def ngon(cx, cy, r, n, rot=-90, rr=14):
    return poly([(cx + r * math.cos(math.radians(rot + 360 * i / n)), cy + r * math.sin(math.radians(rot + 360 * i / n))) for i in range(n)], rr)


def _heart(cx, cy, s):
    return union(circle(cx - 0.5 * s, cy, 0.55 * s), circle(cx + 0.5 * s, cy, 0.55 * s),
                 poly([(cx - 1.0 * s, cy + 0.2 * s), (cx + 1.0 * s, cy + 0.2 * s), (cx, cy + 1.25 * s)], 6))


# Each base shape is drawn about (0, 0) with a size of roughly 300 units.
BASE = {
    "circle": lambda: circle(0, 0, 300),
    "square": lambda: rect(-280, -280, 560, 560, 30),
    "triangle": lambda: poly([(0, -330), (330, 250), (-330, 250)], 30),
    "rectangle": lambda: rect(-340, -210, 680, 420, 30),
    "oval": lambda: ellipse(0, 0, 340, 230),
    "diamond": lambda: poly([(0, -340), (260, 0), (0, 340), (-260, 0)], 24),
    "heart": lambda: _heart(0, -60, 230),
    "star": lambda: star(0, 20, 340, 150, r=20),
    "hexagon": lambda: ngon(0, 0, 310, 6, 0, 20),
    "pentagon": lambda: ngon(0, 20, 320, 5, -90, 20),
    "octagon": lambda: ngon(0, 0, 310, 8, 22.5, 20),
    "crescent": lambda: circle(0, 0, 310).difference(circle(130, -70, 260)),
    "plus": lambda: union(rect(-100, -300, 200, 600, 24), rect(-300, -100, 600, 200, 24)),
    "arrow": lambda: union(rect(-320, -90, 360, 180, 20), poly([(20, -250), (330, 0), (20, 250)], 24)),
    "semicircle": lambda: rounded(circle(0, 150, 380).intersection(rect(-400, -300, 800, 450)), 20),
    "trapezoid": lambda: poly([(-190, -200), (190, -200), (330, 220), (-330, 220)], 24),
}

TITLES = {
    "circle": "Circle", "square": "Square", "triangle": "Triangle", "rectangle": "Rectangle", "oval": "Oval",
    "diamond": "Diamond", "heart": "Heart", "star": "Star", "hexagon": "Hexagon", "pentagon": "Pentagon",
    "octagon": "Octagon", "crescent": "Crescent", "plus": "Plus", "arrow": "Arrow", "semicircle": "Semicircle",
    "trapezoid": "Trapezium",
}

COLOURS = {
    "circle": "red", "square": "blue", "triangle": "green", "rectangle": "orange", "oval": "purple", "diamond": "skyblue",
    "heart": "pink", "star": "yellow", "hexagon": "teal", "pentagon": "orange", "octagon": "red", "crescent": "yellow",
    "plus": "green", "arrow": "blue", "semicircle": "purple", "trapezoid": "teal",
}


def _place(geom, cx, cy, s):
    return affinity.translate(affinity.scale(geom, s, s, origin=(0, 0)), cx, cy)


def _shape_page(name):
    def factory():
        t = Template(f"shape_{name}", TITLES[name], CAT)
        base = BASE[name]()
        big = _place(base, 500, 420, 1.05)
        t.region("shape", big, COLOURS[name], label=f"Big {TITLES[name].lower()}")
        t.region("middle", _place(base, 500, 420, 0.62), "white", label=f"Middle {TITLES[name].lower()}")
        for i, (x, y, s) in enumerate([(170, 850, 0.3), (500, 860, 0.3), (830, 850, 0.3)]):
            t.region(f"little_{i + 1}", _place(base, x, y, s), ["yellow", "pink", "skyblue"][i], label=f"Little {TITLES[name].lower()} {i + 1}")
        cx, cy = big.centroid.x, big.centroid.y
        if name == "crescent":
            cx, cy = 420, 470
        face(t, cx, cy - 10, 1.1)
        return t

    factory.__name__ = f"shape_{name}"
    return factory


def checkerboard():
    t = Template("checkerboard", "Checkerboard", CAT)
    for r in range(4):
        for c in range(4):
            t.region(f"square_{r * 4 + c + 1}", rect(140 + 180 * c, 140 + 180 * r, 180, 180), "red" if (r + c) % 2 else "white",
                     label=f"Square {r * 4 + c + 1}")
    return t


def polka_dots():
    t = Template("polka_dots", "Polka Dots", CAT)
    t.region("background", rect(120, 120, 760, 760, 60), "pink")
    for r in range(3):
        for c in range(3):
            x = 250 + 250 * c
            y = 250 + 250 * r
            t.region(f"dot_{r * 3 + c + 1}", circle(x, y, 80 if (r + c) % 2 == 0 else 60), "white", label=f"Dot {r * 3 + c + 1}")
    return t


def zigzag():
    t = Template("zigzag", "Zigzag", CAT)
    box_ = rect(120, 120, 760, 760, 40)

    def zig(y):
        return [(80 + 105 * k, y + (60 if k % 2 else -60)) for k in range(9)]

    ys = [260, 400, 540, 680]
    prev = [(80, 80), (920, 80)]
    colours = ["red", "orange", "yellow", "green", "blue"]
    lines = [None] + [zig(y) for y in ys] + [None]
    for i in range(5):
        top = [(80, 80), (920, 80)] if i == 0 else lines[i]
        bottom = [(920, 920), (80, 920)] if i == 4 else lines[i + 1][::-1]
        if i == 0:
            shape = poly(top + lines[1][::-1])
        elif i == 4:
            shape = poly(lines[4] + [(920, 920), (80, 920)])
        else:
            shape = poly(lines[i] + lines[i + 1][::-1])
        t.region(f"stripe_{i + 1}", shape.intersection(box_), colours[i], label=f"Zigzag {i + 1}")
    return t


def mandala_flower():
    t = Template("mandala_flower", "Flower Pattern", CAT)
    t.region("ring", circle(500, 500, 400), "skyblue")
    for i in range(6):
        t.region(f"outer_{i + 1}", petal((500, 500), i * 60 + 30, 380, 170), "purple", label=f"Outer petal {i + 1}")
    for i in range(6):
        t.region(f"inner_{i + 1}", petal((500, 500), i * 60, 280, 140), "pink", label=f"Inner petal {i + 1}")
    t.region("middle", circle(500, 500, 90), "yellow")
    return t


def mandala_star():
    t = Template("mandala_star", "Star Pattern", CAT)
    t.region("big_star", star(500, 500, 420, 300, n=8, rot=-90, r=10), "blue")
    t.region("ring", circle(500, 500, 280), "skyblue")
    t.region("star", star(500, 500, 260, 140, n=8, rot=-67.5, r=10), "yellow")
    t.region("circle", circle(500, 500, 120), "orange")
    t.region("middle", star(500, 500, 90, 45, n=8, r=6), "red")
    for i in range(8):
        a = math.radians(i * 45 - 67.5)
        t.region(f"dot_{i + 1}", circle(500 + 330 * math.cos(a), 500 + 330 * math.sin(a), 34), "pink", label=f"Dot {i + 1}")
    return t


def bullseye():
    t = Template("bullseye", "Target", CAT)
    colours = ["white", "blue", "red", "yellow", "red"]
    for i, r in enumerate((400, 320, 240, 160, 80)):
        t.region(f"ring_{i + 1}", circle(500, 500, r), colours[i], label=f"Ring {i + 1}")
    return t


def quilt():
    t = Template("quilt", "Quilt", CAT)
    colours = [["red", "yellow", "red", "yellow"], ["blue", "skyblue", "blue", "skyblue"], ["green", "lightgreen", "green", "lightgreen"],
               ["purple", "pink", "purple", "pink"]]
    for r in range(2):
        for c in range(2):
            x0, y0 = 130 + 370 * c, 130 + 370 * r
            cx, cy = x0 + 185, y0 + 185
            corners = [(x0, y0), (x0 + 370, y0), (x0 + 370, y0 + 370), (x0, y0 + 370)]
            for k in range(4):
                tri = poly([(cx, cy), corners[k], corners[(k + 1) % 4]])
                n = (r * 2 + c) * 4 + k + 1
                t.region(f"patch_{n}", tri, colours[r * 2 + c][k], label=f"Patch {n}")
    return t


def stained_glass():
    t = Template("stained_glass", "Stained Glass", CAT)
    colours = ["red", "orange", "yellow", "green", "blue", "purple"]
    outer = annulus(500, 500, 400, 240)
    inner = annulus(500, 500, 240, 100)
    for i, s in enumerate(sectors(500, 500, 450, 6)):
        t.region(f"outer_{i + 1}", outer.intersection(s), colours[i], label=f"Outer glass {i + 1}")
    for i, s in enumerate(sectors(500, 500, 450, 6, rot=-60)):
        t.region(f"inner_{i + 1}", inner.intersection(s), colours[(i + 3) % 6], label=f"Inner glass {i + 1}")
    t.region("middle", circle(500, 500, 100), "skyblue")
    return t


def honeycomb():
    t = Template("honeycomb", "Honeycomb", CAT)
    r = 140
    w = r * math.sqrt(3)
    cells = [(500, 500)] + [(500 + w * math.cos(math.radians(a)), 500 + w * math.sin(math.radians(a))) for a in range(30, 390, 60)]
    for i, (x, y) in enumerate(cells):
        t.region(f"cell_{i + 1}", ngon(x, y, r - 4, 6, 0, 12), "yellow" if i else "orange", label=f"Honey cell {i + 1}")
    t.region("bee_body", ellipse(500, 500, 70, 50), "yellow")
    t.region("bee_wing", union(petal((500, 470), -120, 60, 40), petal((500, 470), -60, 60, 40)), "white", label="Bee wings")
    t.line([(480, 455), (480, 545)], 10, smooth=False)
    t.line([(520, 455), (520, 545)], 10, smooth=False)
    return t


def wave_pattern():
    t = Template("wave_pattern", "Wavy Lines", CAT)
    box_ = rect(120, 120, 760, 760, 40)
    ys = [240, 360, 480, 600, 720]
    colours = ["skyblue", "blue", "teal", "skyblue", "blue", "teal"]
    prev = None
    for i in range(6):
        top_y = ys[i - 1] if i > 0 else 60
        bot_y = ys[i] if i < 5 else 940
        top = [(80 + 840 * k / 60, top_y + (40 * math.sin(2 * math.pi * k / 20) if i > 0 else 0)) for k in range(61)]
        bottom = [(80 + 840 * k / 60, bot_y + (40 * math.sin(2 * math.pi * k / 20) if i < 5 else 0)) for k in range(61)]
        t.region(f"wave_{i + 1}", poly(top + bottom[::-1]).intersection(box_), colours[i], label=f"Wave {i + 1}")
    return t


def kaleidoscope():
    t = Template("kaleidoscope", "Kaleidoscope", CAT)
    colours = ["red", "yellow", "blue", "green", "purple", "orange"]
    hexa = ngon(500, 500, 400, 6, 0, 0)
    for i in range(6):
        a0 = math.radians(i * 60)
        a1 = math.radians(i * 60 + 60)
        p0 = (500 + 400 * math.cos(a0), 500 + 400 * math.sin(a0))
        p1 = (500 + 400 * math.cos(a1), 500 + 400 * math.sin(a1))
        mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
        t.region(f"piece_{i + 1}_a", poly([(500, 500), p0, mid]), colours[i], label=f"Piece {2 * i + 1}")
        t.region(f"piece_{i + 1}_b", poly([(500, 500), mid, p1]), colours[(i + 2) % 6], label=f"Piece {2 * i + 2}")
    t.region("middle", ngon(500, 500, 130, 6, 30, 10), "white")
    return t


def tangram_cat():
    t = Template("tangram_cat", "Shape Cat", CAT)
    t.region("tail", band([(640, 820), (820, 760), (860, 600)], 60), "orange")
    t.region("body", poly([(300, 880), (700, 880), (500, 460)], 20), "orange")
    t.region("ear_left", poly([(330, 280), (360, 110), (450, 230)], 14), "orange", label="Left ear")
    t.region("ear_right", poly([(670, 280), (640, 110), (550, 230)], 14), "orange", label="Right ear")
    t.region("head", circle(500, 340, 170), "orange")
    t.region("nose", poly([(470, 370), (530, 370), (500, 410)], 10).buffer(8), "pink")
    t.region("bow", union(poly([(500, 500), (420, 460), (420, 540)], 10), poly([(500, 500), (580, 460), (580, 540)], 10)), "red")
    t.region("belly", rect(440, 620, 120, 160, 20), "white")
    t.eyes(500, 310, 120, 20)
    for sgn in (-1, 1):
        t.line([(500 + 70 * sgn, 395), (500 + 180 * sgn, 375)], 8, smooth=False)
        t.line([(500 + 70 * sgn, 415), (500 + 180 * sgn, 425)], 8, smooth=False)
    return t


def shape_robot():
    t = Template("shape_robot", "Shape Robot", CAT)
    t.region("antenna", poly([(500, 60), (560, 170), (440, 170)], 10), "red")
    t.region("head", rect(340, 160, 320, 230, 30), "skyblue")
    t.region("eye_left", circle(430, 260, 45), "white", label="Left eye")
    t.region("eye_right", circle(570, 260, 45), "white", label="Right eye")
    t.region("mouth", circle(500, 340, 60).intersection(halfplane_below(330)), "red")
    t.region("body", rect(300, 400, 400, 340, 30), "blue")
    t.region("heart", _heart(500, 520, 60), "pink")
    t.region("button_square", rect(380, 640, 70, 70, 10), "yellow", label="Square button")
    t.region("button_triangle", poly([(590, 640), (630, 710), (550, 710)], 8), "green", label="Triangle button")
    t.region("arm_left", rect(200, 430, 90, 220, 30), "grey", label="Left arm")
    t.region("arm_right", rect(710, 430, 90, 220, 30), "grey", label="Right arm")
    t.region("leg_left", rect(350, 740, 100, 170, 20), "grey", label="Left leg")
    t.region("leg_right", rect(550, 740, 100, 170, 20), "grey", label="Right leg")
    t.dot(430, 260, 18)
    t.dot(570, 260, 18)
    return t


def shape_house():
    t = Template("shape_house", "Shape House", CAT)
    t.region("sun", circle(160, 160, 90), "yellow")
    t.region("chimney", poly([(620, 160), (700, 160), (710, 330), (610, 330)], 10), "red")
    t.region("roof", poly([(180, 420), (500, 150), (820, 420)], 20), "red")
    t.region("walls", rect(240, 410, 520, 460, 10), "yellow")
    t.region("door", rect(430, 640, 140, 230, 16), "blue")
    t.region("window_circle", circle(500, 320, 50), "skyblue", label="Round window")
    t.region("window_left", rect(290, 480, 120, 120, 10), "skyblue", label="Square window")
    t.region("window_right", poly([(650, 480), (710, 600), (590, 600)], 10), "skyblue", label="Triangle window")
    t.region("path", poly([(440, 870), (560, 870), (640, 960), (360, 960)], 10), "grey")
    t.region("bush", ellipse(780, 840, 100, 60), "green")
    return t


TEMPLATES = [_shape_page(n) for n in BASE] + [
    checkerboard, polka_dots, zigzag, mandala_flower, mandala_star, bullseye, quilt, stained_glass, honeycomb, wave_pattern,
    kaleidoscope, tangram_cat, shape_robot, shape_house,
]
