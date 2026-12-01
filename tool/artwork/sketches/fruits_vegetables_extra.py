"""Fifty extra Fruits & Vegetables sketches (31-80)."""

import math

from lib import (
    Template,
    band,
    blob,
    circle,
    ellipse,
    halfplane_above,
    halfplane_below,
    lens,
    mirror,
    poly,
    rect,
    star,
    teardrop,
    union,
)

CAT = "fruits_vegetables"


def _face(t, x, y, spacing=120, r=22, cheeks=True):
    t.eyes(x, y, spacing, r)
    t.smile(x, y + 55, spacing * 0.55, spacing * 0.2)
    if cheeks:
        t.dot(x - spacing * 0.85, y + 45, r * 1.2, "#F48FB1")
        t.dot(x + spacing * 0.85, y + 45, r * 1.2, "#F48FB1")


def _slice_lines(t, cx, cy, r, a0=200, a1=340, n=5, w=7):
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n - 1))
        t.line([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a))], w, smooth=False)


def _round_fruit(tid, title, colour, inner, r=280, leaf=True, shine=True):
    t = Template(tid, title, CAT)
    if leaf:
        t.region("leaf", lens((510, 250), -35, 210, 95), "green")
    t.region("stalk", band([(500, 280), (495, 540 - r - 70)], 34), "brown")
    t.region("fruit", circle(500, 540, r), colour)
    if shine:
        t.region("shine", ellipse(390, 420, 60, 28, -30), "white")
    t.region("slice", circle(790, 830, 130).intersection(halfplane_above(830)), colour, label=f"{title} slice")
    t.region("slice_inside", circle(790, 830, 100).intersection(halfplane_above(818)), inner, label="Slice inside")
    _face(t, 500, 540)
    return t


def apricot():
    t = _round_fruit("apricot", "Apricot", "orange", "yellow", r=270)
    t.line([(500, 290), (470, 540), (500, 800)], 9)
    return t


def fig():
    t = Template("fig", "Fig", CAT)
    t.region("stalk", band([(500, 250), (500, 170)], 34), "brown")
    t.region("fruit", teardrop(500, 600, 250, 1.6), "purple")
    t.region("shine", ellipse(400, 520, 50, 30, -40), "white")
    t.region("half", circle(780, 830, 140).intersection(halfplane_above(830)), "purple", label="Fig half")
    t.region("half_inside", circle(780, 830, 108).intersection(halfplane_above(818)), "pink", label="Fig inside")
    t.region("leaf", lens((300, 230), 200, 220, 110), "green")
    _face(t, 500, 620)
    for x in (740, 780, 820):
        t.dot(x, 790, 7)
    return t


def pomegranate():
    t = Template("pomegranate", "Pomegranate", CAT)
    t.region("crown", poly([(430, 260), (450, 170), (480, 230), (500, 150), (520, 230), (550, 170), (570, 260)], 8),
             "red")
    t.region("fruit", circle(500, 540, 290), "red")
    t.region("shine", ellipse(380, 420, 60, 30, -30), "white")
    t.region("half", circle(790, 840, 130).intersection(halfplane_above(840)), "red", label="Open half")
    t.region("seeds", circle(790, 840, 100).intersection(halfplane_above(826)), "pink", label="Seeds")
    _face(t, 500, 560)
    for x, y in ((750, 800), (790, 780), (830, 800), (770, 760), (810, 760)):
        t.dot(x, y, 10)
    return t


def papaya():
    t = Template("papaya", "Papaya", CAT)
    outer = ellipse(500, 520, 230, 380, 0)
    t.region("skin", outer, "lightgreen")
    t.region("flesh", ellipse(500, 520, 185, 330), "orange")
    t.region("seed_pocket", ellipse(500, 540, 80, 170), "black", label="Seed pocket")
    t.region("stalk", rect(470, 120, 60, 40, 12), "brown")
    t.region("leaf", lens((530, 150), -20, 200, 90), "green")
    t.eyes(500, 380, 110, 20)
    t.smile(500, 430, 60, 20)
    return t


def guava():
    t = _round_fruit("guava", "Guava", "lightgreen", "pink", r=260)
    t.dot(790, 790, 9, "#FFFFFF")
    return t


def lime():
    t = Template("lime", "Lime", CAT)
    t.region("leaf", lens((620, 270), -40, 200, 90), "green")
    t.region("lime", union(ellipse(500, 520, 300, 240, -10), ellipse(780, 470, 60, 50, -10)), "green")
    t.region("shine", ellipse(380, 420, 70, 28, -20), "white")
    t.region("wedge", circle(200, 830, 140).intersection(halfplane_above(830)), "green", label="Lime wedge")
    t.region("wedge_inside", circle(200, 830, 110).intersection(halfplane_above(818)), "lightgreen",
             label="Wedge inside")
    _face(t, 500, 520)
    _slice_lines(t, 200, 818, 100)
    return t


def grapefruit():
    t = _round_fruit("grapefruit", "Grapefruit", "yellow", "pink", r=300)
    _slice_lines(t, 790, 818, 92)
    return t


def tangerine():
    t = Template("tangerine", "Tangerine", CAT)
    t.region("leaf_1", lens((500, 290), -150, 200, 90), "green", label="Left leaf")
    t.region("leaf_2", lens((500, 290), -30, 200, 90), "green", label="Right leaf")
    t.region("fruit", ellipse(500, 560, 290, 250), "orange")
    t.region("shine", ellipse(380, 450, 60, 26, -30), "white")
    for i, x in enumerate((210, 330, 670, 790)):
        t.region(f"segment_{i + 1}", lens((x, 900), -90, 120, 70), "orange", label=f"Segment {i + 1}")
    _face(t, 500, 560)
    return t


def _berry(tid, title, colour, cluster):
    t = Template(tid, title, CAT)
    t.region("leaf_1", lens((500, 250), -150, 190, 90), "green", label="Left leaf")
    t.region("leaf_2", lens((500, 250), -30, 190, 90), "green", label="Right leaf")
    t.region("stalk", band([(500, 270), (500, 200)], 30), "green")
    t.region("berry", blob([(500, 260), (720, 320), (760, 560), (620, 800), (500, 850), (380, 800), (240, 560),
                            (280, 320)]), colour)
    t.region("shine", ellipse(400, 420, 50, 26, -40), "white")
    for x, y in cluster:
        t.closed_line([(x - 40, y), (x, y - 40), (x + 40, y), (x, y + 40)], 8)
    t.eyes(500, 540, 120, 22)
    t.smile(500, 600, 70, 24)
    return t


def raspberry():
    pts = [(380, 380), (620, 380), (330, 680), (670, 680), (500, 760), (500, 340)]
    return _berry("raspberry", "Raspberry", "pink", pts)


def blackberry():
    pts = [(380, 380), (620, 380), (330, 680), (670, 680), (500, 760), (500, 340)]
    return _berry("blackberry", "Blackberry", "purple", pts)


def cranberry():
    t = Template("cranberry", "Cranberries", CAT)
    t.region("leaf", lens((520, 200), -20, 240, 100), "green")
    t.region("stem", band([(510, 210), (380, 400), (300, 520)], 22), "brown")
    t.region("stem_2", band([(510, 210), (600, 420), (680, 520)], 22), "brown", label="Stem 2")
    t.region("berry_1", circle(300, 640, 150), "red", label="Left berry")
    t.region("berry_2", circle(690, 640, 150), "red", label="Right berry")
    t.region("berry_3", circle(500, 800, 140), "red", label="Bottom berry")
    t.region("bowl", poly([(100, 900), (900, 900), (820, 990), (180, 990)], 20), "skyblue")
    _face(t, 300, 640, 80, 16, cheeks=False)
    _face(t, 690, 640, 80, 16, cheeks=False)
    _face(t, 500, 790, 80, 16, cheeks=False)
    return t


def gooseberry():
    t = Template("gooseberry", "Gooseberry", CAT)
    t.region("stalk", band([(500, 230), (520, 150)], 28), "brown")
    t.region("berry", ellipse(500, 540, 270, 310), "lightgreen")
    t.region("shine", ellipse(390, 400, 60, 28, -40), "white")
    t.region("leaf", lens((520, 170), -10, 230, 100), "green")
    t.region("small_berry", circle(830, 840, 110), "lightgreen", label="Small berry")
    for dx in (-150, -75, 0, 75, 150):
        t.line([(500 + dx * 0.4, 240), (500 + dx, 540), (500 + dx * 0.4, 840)], 7)
    t.eyes(500, 520, 140, 22)
    t.smile(500, 590, 70, 24)
    return t


def dragon_fruit():
    t = Template("dragon_fruit", "Dragon Fruit", CAT)
    body = ellipse(500, 560, 270, 330)
    for i, (x, y, a) in enumerate([(300, 380, -130), (700, 380, -50), (240, 620, 180), (760, 620, 0),
                                   (380, 840, 120), (620, 840, 60)]):
        t.region(f"scale_{i + 1}", lens((x, y), a, 170, 80), "green", label=f"Scale {i + 1}")
    t.region("fruit", body, "pink")
    t.region("top", poly([(420, 260), (450, 140), (500, 230), (550, 140), (580, 260)], 12), "green")
    t.region("inside", ellipse(500, 560, 160, 220), "white")
    for x, y in ((450, 470), (550, 480), (480, 650), (560, 640), (420, 580), (520, 560)):
        t.dot(x, y, 9)
    return t


def star_fruit():
    t = Template("star_fruit", "Star Fruit", CAT)
    t.region("whole", ellipse(250, 260, 190, 110, -20), "yellow", label="Whole fruit")
    t.region("slice", star(560, 600, 330, 170, r=40), "yellow", label="Star slice")
    t.region("middle", star(560, 600, 140, 70, r=12), "lightgreen", label="Star middle")
    t.region("leaf", lens((330, 180), -60, 160, 70), "green")
    t.line([(100, 260), (430, 270)], 8)
    t.eyes(560, 610, 90, 18)
    t.smile(560, 660, 70, 20)
    return t


def lychee():
    t = Template("lychee", "Lychee", CAT)
    t.region("branch", band([(120, 160), (500, 200), (850, 160)], 26), "brown")
    t.region("left_stem", band([(330, 190), (300, 380)], 18), "brown", label="Left stem")
    t.region("right_stem", band([(660, 190), (700, 380)], 18), "brown", label="Right stem")
    t.region("left_lychee", circle(300, 540, 180), "red", label="Left lychee")
    t.region("right_lychee", circle(700, 540, 180), "red", label="Right lychee")
    t.region("peeled", circle(500, 820, 140), "white", label="Peeled lychee")
    for x0 in (300, 700):
        for dy in (-90, 0, 90):
            for dx in (-90, 0, 90):
                if dx or dy:
                    t.dot(x0 + dx * 0.9, 540 + dy * 0.9, 9)
    t.eyes(500, 810, 80, 16)
    t.smile(500, 850, 50, 16)
    return t


def passion_fruit():
    t = Template("passion_fruit", "Passion Fruit", CAT)
    t.region("whole", circle(330, 420, 230), "purple", label="Whole fruit")
    t.region("shine", ellipse(250, 330, 50, 26, -30), "white")
    t.region("half", circle(680, 700, 230), "purple", label="Cut half")
    t.region("pulp", circle(680, 700, 180), "yellow")
    t.region("leaf", lens((330, 190), -50, 180, 80), "green")
    for x, y in ((620, 640), (700, 620), (750, 690), (640, 740), (720, 770), (600, 700)):
        t.dot(x, y, 13)
    _face(t, 330, 430, 100, 18, cheeks=False)
    return t


def persimmon():
    t = Template("persimmon", "Persimmon", CAT)
    t.region("fruit", ellipse(500, 580, 320, 270), "orange")
    t.region("shine", ellipse(370, 470, 60, 28, -30), "white")
    t.region("cap", star(500, 330, 170, 70, n=4, rot=-45, r=20), "green")
    t.region("stalk", rect(475, 250, 50, 70, 14), "brown")
    _face(t, 500, 600)
    return t


def _melon_slice(t, rid, cx, cy, r, rind, flesh, label):
    t.region(f"{rid}_rind", circle(cx, cy, r).intersection(halfplane_below(cy)), rind, label=f"{label} rind")
    t.region(f"{rid}_flesh", circle(cx, cy, r - 40).intersection(halfplane_below(cy)), flesh, label=f"{label} flesh")


def cantaloupe():
    t = Template("cantaloupe", "Cantaloupe", CAT)
    t.region("melon", circle(500, 400, 280), "orange")
    t.region("stalk", band([(500, 130), (520, 80)], 30), "brown")
    _melon_slice(t, "slice", 500, 720, 260, "lightgreen", "orange", "Slice")
    for k in range(-2, 3):
        t.line([(300 + 30 * abs(k), 220 + 30 * abs(k)), (500 + 90 * k, 400), (500 + 70 * k, 600)], 7)
    t.eyes(500, 380, 140, 22)
    t.smile(500, 450, 70, 24)
    for x in (420, 500, 580):
        t.dot(x, 800, 12)
    return t


def honeydew():
    t = Template("honeydew", "Honeydew", CAT)
    t.region("melon", ellipse(500, 420, 320, 270), "lightgreen")
    t.region("shine", ellipse(370, 300, 70, 30, -30), "white")
    _melon_slice(t, "slice", 500, 720, 260, "green", "lightgreen", "Slice")
    t.region("seeds", ellipse(500, 760, 120, 40).intersection(halfplane_below(722)), "yellow")
    t.eyes(500, 410, 140, 22)
    t.smile(500, 480, 70, 24)
    return t


def date():
    t = Template("date", "Dates", CAT)
    t.region("plate", ellipse(500, 800, 400, 120), "skyblue")
    t.region("plate_middle", ellipse(500, 790, 300, 80), "white")
    t.region("date_1", ellipse(320, 640, 110, 190, -20), "brown", label="Date 1")
    t.region("date_2", ellipse(680, 640, 110, 190, 20), "brown", label="Date 2")
    t.region("date_3", ellipse(500, 560, 120, 220), "brown", label="Date 3")
    t.region("palm_leaf", lens((500, 330), -90, 300, 110), "green")
    t.eyes(500, 540, 90, 18)
    t.smile(500, 590, 50, 18)
    return t


def olive():
    t = Template("olive", "Olives", CAT)
    t.region("branch", band([(100, 200), (500, 300), (900, 260)], 26), "brown")
    for i, (x, a) in enumerate(((250, -150), (420, -40), (620, -140), (780, -30))):
        t.region(f"leaf_{i + 1}", lens((x, 260 if i % 2 else 250), a, 200, 70), "lightgreen", label=f"Leaf {i + 1}")
    t.region("olive_1", ellipse(330, 560, 140, 180, 10), "green", label="Green olive")
    t.region("olive_2", ellipse(680, 560, 140, 180, -10), "black", label="Black olive")
    t.region("olive_3", ellipse(500, 820, 130, 110), "green", label="Little olive")
    t.region("pimento", circle(500, 820, 40), "red")
    t.eyes(330, 560, 90, 18)
    t.smile(330, 610, 50, 18)
    return t


def jackfruit():
    t = Template("jackfruit", "Jackfruit", CAT)
    t.region("stalk", band([(500, 180), (500, 100)], 40), "brown")
    t.region("fruit", ellipse(500, 540, 280, 370), "lightgreen")
    t.region("shine", ellipse(380, 380, 50, 26, -40), "white")
    t.region("piece_1", ellipse(170, 860, 90, 60), "yellow", label="Fruit piece 1")
    t.region("piece_2", ellipse(830, 860, 90, 60), "yellow", label="Fruit piece 2")
    for y in range(260, 860, 90):
        for x in range(320, 700, 90):
            if ellipse(500, 540, 240, 330).contains(circle(x + (45 if (y // 90) % 2 else 0), y, 1)):
                t.line([(x - 18 + (45 if (y // 90) % 2 else 0), y + 10), (x + (45 if (y // 90) % 2 else 0), y - 12),
                        (x + 18 + (45 if (y // 90) % 2 else 0), y + 10)], 6, smooth=False)
    t.eyes(500, 520, 140, 22)
    t.smile(500, 590, 70, 24)
    return t


def durian():
    t = Template("durian", "Durian", CAT)
    pts = []
    for i in range(28):
        a = math.radians(i * 360 / 28)
        r = 330 if i % 2 == 0 else 285
        pts.append((500 + r * math.cos(a), 560 + r * 0.9 * math.sin(a)))
    t.region("shell", poly(pts, 6), "green")
    t.region("face_patch", ellipse(500, 580, 200, 160), "lightgreen", label="Face patch")
    t.region("stalk", rect(470, 160, 60, 110, 16), "brown")
    t.region("leaf", lens((520, 190), -20, 200, 90), "lightgreen")
    t.region("piece", ellipse(830, 880, 110, 70), "yellow", label="Fruit piece")
    t.eyes(500, 560, 120, 22)
    t.smile(500, 620, 70, 24)
    return t


def rambutan():
    t = Template("rambutan", "Rambutan", CAT)
    hairs = []
    for i in range(20):
        a = math.radians(i * 18)
        hairs.append(band([(500 + 230 * math.cos(a), 540 + 230 * math.sin(a)),
                           (500 + 330 * math.cos(a + 0.15), 540 + 330 * math.sin(a + 0.15))], 30))
    t.region("hairs", union(*hairs), "green")
    t.region("fruit", circle(500, 540, 250), "red")
    t.region("peeled", circle(830, 870, 100), "white", label="Peeled fruit")
    t.region("shine", ellipse(400, 440, 50, 26, -30), "white")
    _face(t, 500, 550)
    return t


def quince():
    t = Template("quince", "Quince", CAT)
    t.region("leaf", lens((520, 220), -20, 230, 100), "green")
    t.region("stalk", band([(500, 260), (500, 190)], 30), "brown")
    t.region("fruit", blob([(500, 250), (640, 300), (760, 520), (720, 780), (500, 860), (280, 780), (240, 520),
                            (360, 300)]), "yellow")
    t.region("shine", ellipse(380, 440, 50, 26, -40), "white")
    t.region("bottom", circle(500, 840, 34), "brown", label="Bottom")
    _face(t, 500, 570)
    return t


def cabbage():
    t = Template("cabbage", "Cabbage", CAT)
    t.region("outer_left", ellipse(330, 560, 200, 280, 20), "green", label="Left leaf")
    t.region("outer_right", ellipse(670, 560, 200, 280, -20), "green", label="Right leaf")
    t.region("head", circle(500, 560, 260), "lightgreen")
    t.region("inner", circle(500, 520, 160), "lightgreen", label="Inner leaves")
    t.line([(500, 360), (480, 560), (500, 800)], 9)
    t.line([(400, 420), (360, 600)], 8)
    t.line([(600, 420), (640, 600)], 8)
    t.eyes(500, 560, 130, 22)
    t.smile(500, 620, 70, 24)
    return t


def cauliflower():
    t = Template("cauliflower", "Cauliflower", CAT)
    t.region("leaf_left", lens((500, 860), -150, 400, 170), "green", label="Left leaf")
    t.region("leaf_right", lens((500, 860), -30, 400, 170), "green", label="Right leaf")
    t.region("stem", rect(430, 640, 140, 240, 30), "lightgreen")
    t.region("head", union(*[circle(500 + 190 * math.cos(math.radians(a)), 450 + 150 * math.sin(math.radians(a)), 130)
                              for a in range(0, 360, 45)], circle(500, 450, 200)), "white")
    t.eyes(500, 470, 130, 22)
    t.smile(500, 540, 70, 24)
    return t


def spinach():
    t = Template("spinach", "Spinach", CAT)
    t.region("leaf_1", lens((500, 880), -125, 560, 260), "green", label="Left leaf")
    t.region("leaf_2", lens((500, 880), -55, 560, 260), "green", label="Right leaf")
    t.region("leaf_3", lens((500, 880), -90, 650, 280), "lightgreen", label="Middle leaf")
    t.region("band", rect(420, 780, 160, 60, 16), "red", label="Rubber band")
    t.line([(500, 790), (500, 300)], 9)
    t.eyes(500, 520, 100, 20)
    t.smile(500, 570, 60, 20)
    return t


def celery():
    t = Template("celery", "Celery", CAT)
    for i, (x, a) in enumerate(((350, -120), (500, -90), (650, -60))):
        t.region(f"leaves_{i + 1}", union(*[circle(x + 80 * math.cos(math.radians(a + d)),
                                                     220 + 80 * math.sin(math.radians(a + d)), 70) for d in (-40, 0, 40)]),
                 "green", label=f"Leaves {i + 1}")
    for i, x in enumerate((330, 430, 530, 630)):
        t.region(f"stalk_{i + 1}", rect(x, 240, 100, 660, 40), "lightgreen", label=f"Stalk {i + 1}")
    t.eyes(530, 560, 120, 22)
    t.smile(530, 620, 60, 22)
    return t


def asparagus():
    t = Template("asparagus", "Asparagus", CAT)
    for i, x in enumerate((300, 400, 500, 600, 700)):
        top = 220 + abs(i - 2) * 50
        t.region(f"spear_{i + 1}", union(rect(x - 30, top + 60, 60, 760 - top, 26), teardrop(x, top + 60, 40, 1.8)),
                 "green", label=f"Spear {i + 1}")
    t.region("ribbon", rect(240, 640, 520, 90, 30), "red")
    t.region("bow", union(ellipse(430, 685, 70, 40, 20), ellipse(570, 685, 70, 40, -20)), "yellow")
    t.eyes(500, 450, 140, 20)
    t.smile(500, 510, 60, 20)
    return t


def zucchini():
    t = Template("zucchini", "Zucchini", CAT)
    t.region("zucchini", band([(200, 780), (500, 560), (820, 270)], 210), "green")
    t.region("stem", band([(880, 210), (950, 140)], 50), "lightgreen")
    t.region("stripe", band([(260, 700), (520, 520), (760, 300)], 40).intersection(
        band([(200, 780), (500, 560), (820, 270)], 210).buffer(-10)), "lightgreen")
    t.region("flower", star(160, 830, 110, 60, n=5, r=20), "yellow")
    t.eyes(470, 600, 120, 22)
    t.smile(480, 660, 60, 22)
    return t


def squash():
    t = Template("squash", "Butternut Squash", CAT)
    t.region("stem", rect(470, 120, 60, 90, 18), "brown")
    t.region("neck", ellipse(500, 360, 130, 200), "orange")
    t.region("bottom", circle(500, 680, 250), "orange")
    t.region("seeds_cut", circle(820, 880, 90), "yellow", label="Cut piece")
    t.region("leaf", lens((530, 150), -20, 180, 80), "green")
    _face(t, 500, 680)
    return t


def sweet_potato():
    t = Template("sweet_potato", "Sweet Potato", CAT)
    body = blob([(140, 520), (300, 360), (560, 330), (820, 400), (900, 520), (780, 650), (500, 700), (250, 660)])
    t.region("potato", body, "pink")
    t.region("root_left", band([(150, 520), (60, 560)], 24), "brown", label="Left root")
    t.region("root_right", band([(890, 520), (960, 470)], 24), "brown", label="Right root")
    t.region("piece", ellipse(500, 850, 160, 90), "orange", label="Cut piece")
    t.line([(380, 400), (420, 420)], 8, smooth=False)
    t.line([(700, 600), (740, 620)], 8, smooth=False)
    _face(t, 520, 500)
    return t


def beetroot():
    t = Template("beetroot", "Beetroot", CAT)
    t.region("leaf_1", lens((480, 330), -120, 260, 120), "green", label="Left leaf")
    t.region("leaf_2", lens((520, 330), -60, 260, 120), "green", label="Right leaf")
    t.region("stems", union(band([(480, 330), (420, 160)], 24), band([(520, 330), (580, 160)], 24)), "red")
    t.region("beet", teardrop(500, 560, 240, 1.0, 180), "purple")
    t.region("tail", band([(500, 860), (520, 950)], 18), "purple")
    t.region("shine", ellipse(400, 480, 50, 26, -30), "white")
    _face(t, 500, 560)
    return t


def turnip():
    t = Template("turnip", "Turnip", CAT)
    t.region("leaf_1", lens((480, 300), -120, 250, 110), "green", label="Left leaf")
    t.region("leaf_2", lens((520, 300), -60, 250, 110), "green", label="Right leaf")
    body = teardrop(500, 540, 250, 1.1, 180)
    t.region("bottom", body, "white")
    t.region("top", body.intersection(halfplane_above(440)), "purple")
    t.region("tail", band([(500, 800), (520, 930)], 18), "white")
    _face(t, 500, 550)
    return t


def parsnip():
    t = Template("parsnip", "Parsnip", CAT)
    t.region("leaf_left", lens((500, 240), -125, 200, 90), "green", label="Left leaf")
    t.region("leaf_right", lens((500, 240), -55, 200, 90), "green", label="Right leaf")
    t.region("leaf_middle", lens((500, 240), -90, 220, 90), "lightgreen", label="Middle leaf")
    t.region("root", poly([(340, 260), (660, 260), (520, 930), (480, 930)], 60), "yellow")
    t.region("band", rect(320, 260, 360, 60, 20).intersection(poly([(340, 250), (660, 250), (520, 930), (480, 930)])),
             "peach")
    for y in (500, 620, 740):
        t.line([(500 - (930 - y) * 0.2, y), (470, y + 10)], 7, smooth=False)
    t.eyes(500, 380, 120, 20)
    t.smile(500, 430, 60, 20)
    return t


def garlic():
    t = Template("garlic", "Garlic", CAT)
    t.region("top", poly([(440, 300), (470, 140), (530, 140), (560, 300)], 20), "white")
    t.region("bulb", union(circle(500, 560, 270), ellipse(500, 360, 140, 90)), "white")
    t.region("clove_left", ellipse(350, 580, 110, 230, 15).intersection(circle(500, 560, 270)), "peach",
             label="Left clove")
    t.region("clove_right", ellipse(650, 580, 110, 230, -15).intersection(circle(500, 560, 270)), "peach",
             label="Right clove")
    t.region("roots", poly([(400, 820), (600, 820), (560, 900), (440, 900)], 20), "brown")
    t.eyes(500, 560, 100, 20)
    t.smile(500, 610, 50, 18)
    return t


def ginger():
    t = Template("ginger", "Ginger Root", CAT)
    body = union(ellipse(440, 560, 280, 140, -10), ellipse(240, 420, 90, 140, -30), ellipse(560, 380, 90, 150, 15),
                 ellipse(760, 520, 140, 90, 30))
    t.region("root", body, "peach")
    t.region("slice", circle(720, 830, 110), "yellow")
    t.region("knob", circle(240, 300, 50), "brown")
    t.region("slice_2", circle(230, 840, 80), "yellow", label="Small slice")
    t.eyes(440, 560, 120, 20)
    t.smile(440, 610, 60, 20)
    for x in (300, 600):
        t.line([(x - 30, 520), (x + 30, 530)], 7, smooth=False)
    return t


def leek():
    t = Template("leek", "Leek", CAT)
    t.region("leaves_left", lens((480, 420), -120, 360, 140), "green", label="Left leaves")
    t.region("leaves_right", lens((520, 420), -60, 360, 140), "green", label="Right leaves")
    t.region("leaves_middle", lens((500, 420), -90, 380, 130), "green", label="Middle leaves")
    t.region("light", rect(400, 400, 200, 220, 30), "lightgreen", label="Light green part")
    t.region("stalk", rect(400, 600, 200, 280, 60), "white")
    t.region("roots", poly([(420, 860), (580, 860), (560, 960), (440, 960)], 16), "brown")
    t.eyes(500, 700, 100, 20)
    t.smile(500, 750, 50, 18)
    return t


def artichoke():
    t = Template("artichoke", "Artichoke", CAT)
    t.region("stem", rect(460, 780, 80, 160, 24), "green")
    for i, (y, w) in enumerate(((760, 300), (620, 340), (480, 300), (340, 220))):
        t.region(f"leaves_{i + 1}", union(lens((500, y), -90 - 35, 230 - i * 20, w * 0.45),
                                          lens((500, y), -90 + 35, 230 - i * 20, w * 0.45),
                                          lens((500, y), -90, 250 - i * 20, w * 0.5)), "green" if i % 2 == 0 else
                 "lightgreen", label=f"Leaves {i + 1}")
    t.region("tip", teardrop(500, 300, 50, 1.6), "green")
    t.eyes(500, 600, 100, 18)
    t.smile(500, 650, 50, 16)
    return t


def brussels_sprouts():
    t = Template("brussels_sprouts", "Brussels Sprouts", CAT)
    t.region("bowl", poly([(100, 640), (900, 640), (780, 920), (220, 920)], 40), "skyblue")
    t.region("bowl_band", rect(100, 640, 800, 60).intersection(poly([(100, 640), (900, 640), (780, 920),
                                                                       (220, 920)], 40)), "white", label="Bowl rim")
    for i, (x, y) in enumerate(((330, 520), (670, 520), (500, 420))):
        t.region(f"sprout_{i + 1}", circle(x, y, 150), "lightgreen", label=f"Sprout {i + 1}")
        t.line([(x, y - 140), (x - 40, y), (x, y + 120)], 7)
    t.eyes(500, 430, 80, 16)
    t.smile(500, 470, 40, 14)
    return t


def green_beans():
    t = Template("green_beans", "Green Beans", CAT)
    for i, (x, rot) in enumerate(((330, 20), (500, 0), (670, -20))):
        pts = [(x + 60 * math.sin(math.radians(rot)) * k, 180 + 160 * k) for k in range(5)]
        t.region(f"bean_{i + 1}", band([(p[0] + 30 * math.sin(k), p[1]) for k, p in enumerate(pts)], 110), "green",
                 label=f"Bean {i + 1}")
    t.region("leaf", lens((500, 120), -20, 220, 90), "lightgreen")
    t.eyes(500, 470, 70, 16)
    t.smile(500, 510, 40, 14)
    return t


def chili_pepper():
    t = Template("chili_pepper", "Chili Pepper", CAT)
    t.region("cap", ellipse(300, 280, 110, 80, -30), "green")
    t.region("stem", band([(280, 220), (230, 120), (280, 80)], 30), "green")
    t.region("chili", band([(330, 300), (520, 420), (700, 620), (860, 900)], 170), "red")
    t.region("chili_2", band([(150, 500), (200, 700), (300, 900)], 120), "green", label="Green chili")
    t.region("shine", ellipse(450, 400, 60, 24, 35), "white")
    t.eyes(540, 470, 110, 20)
    t.smile(560, 540, 60, 20)
    return t


def okra():
    t = Template("okra", "Okra", CAT)
    t.region("cap", rect(420, 140, 160, 90, 30), "green")
    t.region("stem", rect(470, 80, 60, 80, 16), "green")
    pod = poly([(380, 220), (620, 220), (520, 920), (480, 920)], 60)
    t.region("pod", pod, "lightgreen")
    t.region("slice_1", star(200, 780, 100, 70, n=5, r=16), "lightgreen", label="Slice 1")
    t.region("slice_2", star(810, 780, 100, 70, n=5, r=16), "lightgreen", label="Slice 2")
    t.line([(450, 250), (490, 880)], 7)
    t.line([(550, 250), (510, 880)], 7)
    t.eyes(500, 380, 90, 18)
    t.smile(500, 430, 50, 18)
    return t


def kale():
    t = Template("kale", "Kale", CAT)
    def curly(cx, cy, a):
        pts = []
        for i in range(24):
            ang = math.radians(i * 15)
            r = 160 + (30 if i % 2 else 0)
            pts.append((cx + r * 0.7 * math.cos(ang), cy + r * 1.3 * math.sin(ang)))
        from shapely import affinity
        return affinity.rotate(poly(pts, 10), a, origin=(cx, cy))
    t.region("leaf_left", curly(320, 450, -25), "green", label="Left leaf")
    t.region("leaf_right", curly(680, 450, 25), "green", label="Right leaf")
    t.region("leaf_middle", curly(500, 400, 0), "lightgreen", label="Middle leaf")
    t.region("stalks", union(band([(500, 900), (500, 560)], 40), band([(500, 900), (360, 620)], 30),
                             band([(500, 900), (640, 620)], 30)), "lightgreen")
    t.line([(500, 230), (500, 560)], 8)
    t.eyes(500, 400, 90, 18)
    t.smile(500, 450, 50, 18)
    return t


def bok_choy():
    t = Template("bok_choy", "Bok Choy", CAT)
    t.region("leaf_left", ellipse(320, 330, 150, 250, -20), "green", label="Left leaf")
    t.region("leaf_right", ellipse(680, 330, 150, 250, 20), "green", label="Right leaf")
    t.region("leaf_middle", ellipse(500, 280, 160, 240), "green", label="Middle leaf")
    t.region("stalk_left", poly([(320, 500), (440, 500), (460, 900), (380, 900)], 40), "white", label="Left stalk")
    t.region("stalk_right", poly([(560, 500), (680, 500), (620, 900), (540, 900)], 40), "white",
             label="Right stalk")
    t.region("stalk_middle", rect(430, 480, 140, 440, 50), "lightgreen", label="Middle stalk")
    t.line([(500, 100), (500, 480)], 8)
    t.eyes(500, 650, 80, 18)
    t.smile(500, 700, 50, 16)
    return t


def peanut():
    t = Template("peanut", "Peanuts", CAT)
    shell = union(ellipse(500, 330, 170, 200), ellipse(500, 650, 180, 210))
    t.region("shell", shell, "peach")
    t.region("nut_1", ellipse(220, 860, 90, 70), "brown", label="Nut 1")
    t.region("nut_2", ellipse(780, 860, 90, 70), "brown", label="Nut 2")
    t.region("open_shell", ellipse(500, 880, 120, 70), "peach", label="Open shell")
    for y in (250, 360, 560, 680):
        t.line([(380, y), (500, y + 20), (620, y)], 6)
    t.eyes(500, 600, 110, 20)
    t.smile(500, 660, 60, 20)
    return t


def walnut():
    t = Template("walnut", "Walnut", CAT)
    t.region("shell", ellipse(500, 500, 300, 330), "brown")
    t.region("left_half", ellipse(500, 500, 300, 330).intersection(rect(150, 150, 340, 700)), "brown",
             label="Left half")
    t.region("kernel", circle(830, 860, 100), "peach", label="Walnut piece")
    t.region("kernel_2", circle(170, 860, 90), "peach", label="Small piece")
    t.line([(500, 170), (480, 330), (520, 500), (480, 670), (500, 830)], 9)
    for y in (300, 450, 600, 720):
        t.line([(330, y), (380, y - 20), (420, y + 10)], 6)
        t.line([(580, y), (620, y + 20), (670, y - 10)], 6)
    t.eyes(500, 470, 160, 22)
    t.smile(500, 540, 70, 24)
    return t


def chestnut():
    t = Template("chestnut", "Chestnut", CAT)
    spikes = []
    for i in range(18):
        a = math.radians(180 + i * 10)
        spikes.append(band([(300 + 170 * math.cos(a), 480 + 170 * math.sin(a)),
                            (300 + 240 * math.cos(a), 480 + 240 * math.sin(a))], 18, smooth=False))
    t.region("husk_spikes", union(*spikes), "lightgreen", label="Spikes")
    t.region("husk", circle(300, 480, 190), "green")
    t.region("chestnut", union(circle(640, 640, 220), poly([(500, 490), (640, 360), (780, 490)], 30)), "brown")
    t.region("base", circle(640, 640, 220).intersection(halfplane_below(760)), "peach", label="Bottom")
    t.region("shine", ellipse(570, 540, 50, 26, -30), "white")
    t.eyes(640, 650, 120, 20)
    t.smile(640, 700, 60, 18)
    return t


def fruit_basket():
    t = Template("fruit_basket", "Fruit Basket", CAT)
    t.region("handle", band([(200, 560), (240, 260), (500, 160), (760, 260), (800, 560)], 40), "brown")
    t.region("banana", band([(260, 480), (420, 560), (620, 520)], 90), "yellow")
    t.region("apple", circle(360, 500, 110), "red")
    t.region("orange", circle(620, 480, 120), "orange")
    t.region("grapes", union(*[circle(480 + dx, 440 + dy, 45) for dx, dy in ((0, 0), (60, 20), (-60, 20), (0, 60),
                                                                            (30, 100), (-30, 100))]), "purple")
    t.region("basket", poly([(120, 560), (880, 560), (780, 900), (220, 900)], 30), "brown")
    t.region("rim", rect(100, 540, 800, 60, 26), "orange", label="Basket rim")
    for x in (300, 420, 540, 660):
        t.line([(x, 620), (x + 20, 880)], 8, smooth=False)
    t.line([(220, 750), (780, 750)], 8, smooth=False)
    return t


TEMPLATES = [
    apricot, fig, pomegranate, papaya, guava, lime, grapefruit, tangerine, raspberry, blackberry,
    cranberry, gooseberry, dragon_fruit, star_fruit, lychee, passion_fruit, persimmon, cantaloupe, honeydew, date,
    olive, jackfruit, durian, rambutan, quince, cabbage, cauliflower, spinach, celery, asparagus,
    zucchini, squash, sweet_potato, beetroot, turnip, parsnip, garlic, ginger, leek, artichoke,
    brussels_sprouts, green_beans, chili_pepper, okra, kale, bok_choy, peanut, walnut, chestnut, fruit_basket,
]
