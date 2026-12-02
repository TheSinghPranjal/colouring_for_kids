"""Woodland Friends: forest animals, trees, leaves and cosy hidey-holes."""

import math

from lib import (
    Template,
    annulus,
    band,
    blob,
    circle,
    ellipse,
    lens,
    petal,
    poly,
    rect,
    star,
    union,
)
from sketches.kit import clipped_lines, hbands, rotated, wave_strip, wavy

CAT = "woodland_forest"


def _floor(t, y=860, colour="green"):
    t.region("forest_floor", wave_strip(-10, 1010, y, 1010, 12, 5), colour, label="Forest floor")


def _sitter(t, colour, belly, head=(500, 400, 150), body=(500, 700, 190, 170), feet=True):
    bx, by, rx, ry = body
    t.region("body", ellipse(bx, by, rx, ry), colour)
    if belly:
        t.region("belly", ellipse(bx, by + 30, rx * 0.55, ry * 0.62), belly)
    if feet:
        t.region("foot_left", ellipse(bx - rx * 0.45, by + ry - 10, 65, 36), colour, label="Left foot")
        t.region("foot_right", ellipse(bx + rx * 0.45, by + ry - 10, 65, 36), colour, label="Right foot")


def badger():
    t = Template("badger", "Badger", CAT)
    _floor(t)
    t.region("body", ellipse(560, 650, 300, 170), "grey")
    t.region("leg_front", rect(330, 700, 90, 180, 40), "black", label="Front leg")
    t.region("leg_back", rect(700, 700, 90, 180, 40), "black", label="Back leg")
    t.region("ear", circle(330, 400, 50), "black")
    head = poly([(150, 560), (250, 380), (420, 380), (460, 560), (300, 620)], 60)
    t.region("head", head, "white")
    t.region("stripe_1", band([(390, 400), (260, 560)], 60).intersection(head), "black", label="Head stripe 1")
    t.region("stripe_2", band([(300, 400), (190, 520)], 50).intersection(head), "black", label="Head stripe 2")
    t.region("nose", circle(165, 565, 32), "black")
    t.eye(290, 470, 15)
    t.smile(230, 590, 40, 12)
    return t


def chipmunk():
    t = Template("chipmunk", "Chipmunk", CAT)
    _floor(t)
    t.region("tail", lens((640, 800), -70, 420, 150), "brown")
    _sitter(t, "orange", "white", body=(480, 680, 170, 170))
    t.region("ear_left", circle(390, 260, 45), "orange", label="Left ear")
    t.region("ear_right", circle(570, 260, 45), "orange", label="Right ear")
    t.region("head", circle(480, 400, 140), "orange")
    t.region("cheek_left", circle(410, 460, 55), "white", label="Left cheek")
    t.region("cheek_right", circle(550, 460, 55), "white", label="Right cheek")
    t.region("acorn", union(ellipse(480, 640, 55, 65), ellipse(480, 590, 65, 30)), "brown")
    t.eyes(480, 380, 110, 17)
    t.dot(480, 440, 14)
    return t


def mole():
    t = Template("mole", "Mole", CAT)
    t.region("soil", rect(-20, 600, 1040, 420), "brown")
    t.region("hill", ellipse(500, 620, 320, 160).intersection(rect(150, 440, 700, 180)), "brown", label="Mole hill")
    t.region("body", ellipse(500, 470, 200, 170).intersection(rect(250, 250, 500, 360)), "black")
    t.region("paw_left", union(*[circle(330 + 30 * math.cos(a), 560 + 30 * math.sin(a), 34) for a in (3.6, 4.4, 5.2)]),
             "pink", label="Left paw")
    t.region("paw_right", union(*[circle(670 + 30 * math.cos(a), 560 + 30 * math.sin(a), 34) for a in (4.2, 5.0, 5.8)]),
             "pink", label="Right paw")
    t.region("nose", ellipse(500, 470, 70, 50), "pink")
    t.region("worm", band([(150, 800), (220, 760), (290, 800), (360, 760)], 40), "pink")
    t.region("stone", ellipse(780, 820, 80, 50), "grey")
    t.sleepy_eye(440, 400, 40)
    t.sleepy_eye(560, 400, 40)
    t.smile(500, 525, 30, 10)
    return t


def porcupine():
    t = Template("porcupine", "Porcupine", CAT)
    _floor(t)
    pts = []
    for i in range(31):
        a = math.radians(180 + i * 6)
        rr = 360 if i % 2 == 0 else 300
        pts.append((560 + rr * math.cos(a), 700 + rr * 0.8 * math.sin(a)))
    t.region("quills", poly(pts + [(900, 760), (220, 760)], 6), "brown")
    t.region("quill_tips", ellipse(580, 700, 230, 150).intersection(rect(300, 520, 600, 200)), "white", label="Quill stripe")
    t.region("face", ellipse(300, 660, 150, 120), "peach")
    t.region("nose", circle(170, 680, 36), "black")
    t.region("foot_left", ellipse(330, 790, 60, 30), "peach", label="Front foot")
    t.region("foot_right", ellipse(640, 790, 60, 30), "peach", label="Back foot")
    t.region("apple", circle(800, 300, 90), "red")
    t.eye(290, 630, 18)
    t.smile(230, 700, 30, 10)
    return t


def bat():
    t = Template("bat", "Bat", CAT)
    t.region("moon", circle(800, 180, 120), "yellow")
    for side, name in ((-1, "left"), (1, "right")):
        pts = [(500 + side * 120, 420), (500 + side * 430, 300), (500 + side * 400, 520), (500 + side * 320, 470),
               (500 + side * 270, 590), (500 + side * 190, 520), (500 + side * 120, 620)]
        t.region(f"wing_{name}", poly(pts, 20), "purple", label=f"{name.capitalize()} wing")
    t.region("ear_left", poly([(420, 380), (410, 230), (490, 340)], 14), "purple", label="Left ear")
    t.region("ear_right", poly([(580, 380), (590, 230), (510, 340)], 14), "purple", label="Right ear")
    t.region("body", ellipse(500, 560, 130, 170), "purple")
    t.region("face", ellipse(500, 440, 120, 100), "purple")
    t.region("belly", ellipse(500, 610, 75, 100), "pink")
    t.eyes(500, 430, 90, 17)
    t.smile(500, 475, 36, 12)
    return t


def dormouse():
    t = Template("dormouse", "Dormouse", CAT)
    t.region("leaf_bed", lens((120, 700), 0, 760, 330), "green", label="Leaf bed")
    t.region("tail", band([(700, 650), (820, 520), (760, 400), (650, 430)], 60), "orange")
    t.region("body", circle(480, 560, 220), "orange")
    t.region("ear", circle(330, 380, 60), "orange")
    t.region("inner_ear", circle(330, 385, 32), "pink", label="Inner ear")
    t.region("head", circle(380, 520, 140), "orange")
    t.region("belly", ellipse(520, 650, 120, 80), "white")
    t.region("nose", circle(260, 560, 26), "pink")
    t.sleepy_eye(350, 500, 50)
    t.smile(300, 590, 30, 10)
    for x, y in [(700, 200), (780, 140), (860, 90)]:
        t.line([(x, y), (x + 40, y), (x, y + 40), (x + 40, y + 40)], 8, smooth=False)
    return t


def lynx():
    t = Template("lynx", "Lynx", CAT)
    _floor(t)
    _sitter(t, "peach", "white")
    for side, name in ((-1, "left"), (1, "right")):
        t.region(f"ear_{name}", poly([(500 + side * 70, 300), (500 + side * 140, 120), (500 + side * 160, 290)], 14), "peach",
                 label=f"{name.capitalize()} ear")
    t.region("head", circle(500, 400, 150), "peach")
    t.region("cheek_left", poly([(380, 420), (300, 560), (420, 500)], 14), "white", label="Left whisker fluff")
    t.region("cheek_right", poly([(620, 420), (700, 560), (580, 500)], 14), "white", label="Right whisker fluff")
    t.region("muzzle", ellipse(500, 460, 70, 50), "white")
    t.eyes(500, 380, 110, 18)
    t.dot(500, 440, 14)
    t.smile(500, 470, 36, 12)
    for x, y in [(380, 620), (620, 620), (360, 740), (640, 740)]:
        t.dot(x, y, 14)
    return t


def brown_hare():
    t = Template("brown_hare", "Hare", CAT)
    _floor(t)
    t.region("ear_back", ellipse(560, 210, 45, 150, 25), "brown", label="Back ear")
    t.region("body", ellipse(560, 640, 260, 190), "brown")
    t.region("leg", ellipse(700, 760, 140, 80), "brown", label="Back leg")
    t.region("tail", circle(820, 560, 50), "white")
    t.region("head", ellipse(400, 400, 140, 110, -20), "brown")
    t.region("ear_front", ellipse(470, 210, 45, 150, 15), "brown", label="Front ear")
    t.region("ear_tip", ellipse(470, 210, 45, 150, 15).intersection(rect(380, 40, 200, 100)), "black", label="Ear tip")
    t.region("paw", ellipse(370, 830, 70, 36), "brown", label="Front paw")
    t.eye(400, 380, 18)
    t.dot(280, 430, 13)
    t.smile(300, 460, 30, 10)
    return t


def robin():
    t = Template("robin", "Robin", CAT)
    t.region("branch", band([(40, 780), (500, 760), (960, 800)], 50), "brown")
    t.region("tail", poly([(660, 560), (900, 640), (860, 720), (640, 640)], 20), "brown")
    t.region("body", ellipse(480, 540, 240, 210), "brown")
    t.region("breast", circle(380, 560, 160).intersection(ellipse(480, 540, 240, 210)), "red", label="Red tummy")
    t.region("wing", lens((480, 500), 20, 260, 130), "brown")
    t.region("beak", poly([(250, 430), (160, 455), (250, 480)], 8), "yellow")
    t.region("feet", union(rect(420, 720, 40, 80, 12), rect(510, 720, 40, 80, 12)), "orange")
    t.region("berries", union(circle(800, 280, 46), circle(880, 300, 46), circle(840, 360, 46)), "red")
    t.eye(320, 430, 18)
    return t


def blue_jay():
    t = Template("blue_jay", "Blue Jay", CAT)
    t.region("branch", band([(40, 800), (500, 780), (960, 820)], 50), "brown")
    t.region("tail", poly([(620, 600), (920, 760), (880, 830), (600, 690)], 20), "blue")
    t.region("body", ellipse(470, 560, 220, 210), "blue")
    t.region("crest", poly([(380, 330), (500, 150), (520, 330)], 20), "blue")
    t.region("head", circle(400, 400, 130), "blue")
    t.region("face", ellipse(370, 460, 90, 70), "white")
    t.region("breast", ellipse(420, 640, 130, 120), "white", label="Tummy")
    t.region("wing", lens((480, 540), 30, 260, 120), "skyblue")
    t.region("beak", poly([(280, 410), (180, 440), (280, 470)], 8), "black")
    clipped_lines(t, lens((480, 540), 30, 260, 120), [((520, 520), (500, 620)), ((600, 560), (580, 650))], 4, 8)
    t.eye(360, 390, 18)
    return t


def pine_marten():
    t = Template("pine_marten", "Pine Marten", CAT)
    t.region("branch", band([(40, 700), (500, 680), (960, 720)], 70), "brown")
    t.region("tail", band([(700, 620), (860, 700), (900, 850)], 80), "brown")
    t.region("body", band([(300, 560), (500, 600), (720, 600)], 160), "brown")
    t.region("bib", ellipse(330, 560, 90, 70), "yellow")
    t.region("ear_left", circle(220, 340, 40), "brown", label="Left ear")
    t.region("ear_right", circle(360, 330, 40), "brown", label="Right ear")
    t.region("head", ellipse(290, 440, 130, 110), "brown")
    t.region("muzzle", ellipse(270, 490, 70, 50), "yellow")
    t.eyes(290, 420, 90, 15)
    t.dot(270, 485, 13)
    t.smile(270, 515, 28, 8)
    return t


def stag_beetle():
    t = Template("stag_beetle", "Stag Beetle", CAT)
    for side in (-1, 1):
        for k, y in enumerate((440, 560, 680)):
            t.line([(500 + side * 150, y), (500 + side * 300, y + 40 * (k - 1)), (500 + side * 330, y + 60 * (k - 1) + 60)], 14)
    t.region("jaw_left", band([(450, 260), (360, 180), (370, 80), (430, 60)], 50), "brown", label="Left antler")
    t.region("jaw_right", band([(550, 260), (640, 180), (630, 80), (570, 60)], 50), "brown", label="Right antler")
    t.region("head", ellipse(500, 300, 130, 90), "black")
    t.region("wing_left", ellipse(430, 590, 100, 230).intersection(rect(320, 340, 180, 500)), "brown", label="Left wing case")
    t.region("wing_right", ellipse(570, 590, 100, 230).intersection(rect(500, 340, 180, 500)), "brown", label="Right wing case")
    t.region("neck", ellipse(500, 380, 150, 60), "black")
    t.eyes(500, 300, 110, 15)
    return t


def wild_boar():
    t = Template("wild_boar", "Wild Boar", CAT)
    _floor(t)
    for i, x in enumerate((360, 450, 640, 730)):
        t.region(f"leg_{i + 1}", rect(x, 640, 60, 230, 26), "brown", label=f"Leg {i + 1}")
    t.region("body", ellipse(560, 580, 290, 180), "brown")
    t.region("mane", band([(370, 430), (560, 400), (760, 440)], 50), "black")
    t.region("ear", poly([(320, 360), (300, 250), (390, 330)], 12), "brown")
    t.region("head", ellipse(290, 500, 150, 120, 15), "brown")
    t.region("snout", ellipse(170, 560, 60, 70), "pink")
    t.region("tusk", lens((210, 600), -110, 80, 34), "white")
    t.dot(155, 545, 10)
    t.dot(185, 575, 10)
    t.eye(290, 460, 17)
    return t


def opossum():
    t = Template("opossum", "Opossum", CAT)
    t.region("branch", band([(40, 300), (500, 280), (960, 310)], 60), "brown")
    t.region("tail", band([(620, 330), (650, 480), (600, 560)], 36), "pink")
    t.region("body", ellipse(540, 600, 170, 220), "grey")
    t.region("ear_left", circle(430, 690, 45), "black", label="Left ear")
    t.region("ear_right", circle(650, 690, 45), "black", label="Right ear")
    t.region("head", ellipse(540, 760, 120, 110), "white")
    t.region("nose", circle(540, 860, 30), "pink")
    t.region("leaf", lens((200, 600), 0, 200, 90), "green")
    t.eyes(540, 760, 80, 15)
    t.smile(540, 820, 30, -10)
    return t


def tree_hole():
    t = Template("tree_hole", "Owl in a Tree", CAT)
    trunk = rect(300, 100, 400, 820)
    t.region("trunk", trunk, "brown")
    t.region("leaves", union(circle(200, 140, 160), circle(500, 70, 180), circle(800, 140, 160)), "green")
    t.region("hole", ellipse(500, 480, 150, 190), "black")
    t.region("owl", ellipse(500, 520, 110, 130), "orange")
    t.region("owl_face", ellipse(500, 480, 90, 60), "peach", label="Owl face")
    t.region("owl_beak", poly([(460, 490), (540, 490), (500, 575)], 6), "yellow", label="Owl beak")
    t.region("branch", band([(700, 700), (880, 640)], 50), "brown")
    t.region("leaf", lens((870, 640), -30, 110, 60), "green")
    t.eyes(500, 475, 80, 18)
    for y in (760, 840):
        t.arc(400, y, 40, 200, 340)
    return t


def pinecone():
    t = Template("pinecone", "Pinecone", CAT)
    t.region("twig", band([(500, 160), (520, 80), (600, 40)], 30), "brown")
    k = 0
    for row, (y, n, w) in enumerate([(220, 2, 90), (330, 3, 85), (440, 4, 80), (560, 3, 85), (680, 2, 80)]):
        for j in range(n):
            x = 500 + (j - (n - 1) / 2) * w * 1.25
            k += 1
            t.region(f"scale_{k}", ellipse(x, y, w * 0.65, 70), "brown" if (row + j) % 2 == 0 else "orange", label=f"Scale {k}")
    t.region("needles", union(lens((300, 850), -20, 300, 40), lens((700, 850), 200, 300, 40), lens((500, 850), 0, 200, 50)), "green",
             label="Pine needles")
    return t


def maple_leaf():
    t = Template("maple_leaf", "Maple Leaf", CAT)
    pts = [(500, 90), (560, 260), (700, 200), (660, 360), (860, 330), (760, 480), (820, 540), (600, 600), (620, 720),
           (520, 640), (520, 900), (480, 900), (480, 640), (380, 720), (400, 600), (180, 540), (240, 480), (140, 330),
           (340, 360), (300, 200), (440, 260)]
    leaf = poly(pts, 10)
    t.region("leaf_left", leaf.intersection(rect(0, 0, 500, 1000)), "red", label="Left half")
    t.region("leaf_right", leaf.intersection(rect(500, 0, 500, 1000)), "orange", label="Right half")
    t.region("ladybird", circle(640, 450, 55), "red")
    t.region("ladybird_head", circle(640, 390, 28), "black", label="Ladybird head")
    for x, y in [(310, 430), (700, 400), (420, 300)]:
        t.line([(500, 560), (x, y)], 7, smooth=False)
    t.dot(620, 440, 10)
    t.dot(660, 470, 10)
    return t


def oak_tree():
    t = Template("oak_tree", "Oak Tree", CAT)
    _floor(t, 860)
    t.region("trunk", poly([(430, 880), (450, 520), (550, 520), (570, 880)], 20), "brown")
    t.region("crown_left", circle(300, 400, 190), "green", label="Left leaves")
    t.region("crown_right", circle(700, 400, 190), "green", label="Right leaves")
    t.region("crown_top", circle(500, 260, 210), "lightgreen", label="Top leaves")
    for i, (x, y) in enumerate([(300, 470), (650, 480), (500, 220), (420, 340)]):
        t.region(f"acorn_{i + 1}", union(ellipse(x, y + 10, 30, 40), ellipse(x, y - 20, 38, 20)), "brown", label=f"Acorn {i + 1}")
    t.region("swing_seat", rect(640, 720, 140, 30, 10), "red", label="Swing")
    t.line([(650, 520), (650, 720)], 7, smooth=False)
    t.line([(770, 520), (770, 720)], 7, smooth=False)
    return t


def birch_tree():
    t = Template("birch_tree", "Birch Tree", CAT)
    _floor(t, 870)
    trunk = rect(430, 200, 140, 700, 20)
    t.region("trunk", trunk, "white")
    t.region("leaves", union(circle(360, 220, 150), circle(640, 220, 150), circle(500, 130, 140)), "yellow")
    for i, (x, y) in enumerate([(430, 400), (520, 520), (440, 650), (510, 780)]):
        t.region(f"mark_{i + 1}", rect(x, y, 60, 30, 12), "black", label=f"Bark mark {i + 1}")
    t.region("mushroom_cap", ellipse(700, 800, 80, 50).intersection(rect(600, 740, 200, 60)), "red", label="Mushroom top")
    t.region("mushroom_stem", rect(680, 800, 40, 70, 10), "white", label="Mushroom stem")
    return t


def fern():
    t = Template("fern", "Fern", CAT)
    _floor(t, 860, "brown")
    for k, (bx, top, a) in enumerate([(380, 140, -12), (500, 100, 0), (620, 140, 12)]):
        frond = []
        for j in range(7):
            y = top + 90 + j * 95
            w = 60 + j * 14
            frond.append(lens((bx + (y - 860) * math.tan(math.radians(a)) * -0.1, y), 180 + 30, w * 1.6, 44))
            frond.append(lens((bx + (y - 860) * math.tan(math.radians(a)) * -0.1, y), -30, w * 1.6, 44))
        t.region(f"frond_{k + 1}", rotated(union(*frond, band([(bx, top), (bx, 870)], 20, smooth=False)), a, (500, 870)),
                 ["green", "lightgreen", "green"][k], label=f"Frond {k + 1}")
    t.region("snail", circle(830, 800, 60), "orange")
    t.region("snail_body", rect(760, 830, 150, 30, 14), "peach", label="Snail body")
    return t


def berry_bush():
    t = Template("berry_bush", "Berry Bush", CAT)
    _floor(t, 860)
    t.region("bush", wavy(500, 560, 340, 0.06, 14, ry=280), "green")
    spots = [(330, 420), (480, 360), (640, 430), (380, 600), (560, 560), (700, 640), (460, 720)]
    for i, (x, y) in enumerate(spots):
        t.region(f"berry_{i + 1}", union(circle(x - 20, y, 30), circle(x + 20, y, 30), circle(x, y - 28, 30), circle(x, y + 22, 30)),
                 "purple" if i % 2 else "red", label=f"Berry {i + 1}")
    t.region("basket", rect(720, 760, 200, 140, 30), "brown")
    return t


def toadstools():
    t = Template("toadstools", "Toadstools", CAT)
    _floor(t, 860)
    shrooms = [(300, 560, 200, "red"), (650, 470, 240, "orange"), (820, 700, 120, "red")]
    for i, (x, y, r, c) in enumerate(shrooms):
        k = i + 1
        t.region(f"stem_{k}", rect(x - r * 0.3, y, r * 0.6, 870 - y, r * 0.15), "white", label=f"Stem {k}")
        t.region(f"cap_{k}", ellipse(x, y, r, r * 0.7).intersection(rect(x - r - 5, y - r, 2 * r + 10, r + 20)), c, label=f"Cap {k}")
    for x, y, r in [(250, 470, 30), (340, 440, 26), (600, 390, 34), (700, 360, 28)]:
        t.dot(x, y, r, "#FFFFFF")
    t.eyes(650, 560, 70, 13)
    t.smile(650, 600, 30, 10)
    return t


def hollow_log():
    t = Template("hollow_log", "Hollow Log", CAT)
    _floor(t, 820)
    t.region("log", rect(120, 420, 700, 340, 60), "brown")
    t.region("end", ellipse(800, 590, 120, 170), "orange", label="Log end")
    t.region("hole", ellipse(800, 590, 75, 115), "black")
    t.region("rabbit", union(circle(800, 640, 60), ellipse(775, 560, 18, 50), ellipse(825, 560, 18, 50)), "white", label="Bunny")
    t.region("moss", wave_strip(160, 700, 410, 460, 10, 6), "lightgreen")
    t.region("mushroom", union(ellipse(300, 400, 60, 40).intersection(rect(230, 350, 140, 50)), rect(285, 400, 30, 30)), "red")
    t.eyes(800, 640, 40, 9)
    for y in (520, 620, 700):
        t.line([(180, y), (600, y + 10)], 7)
    return t


def spider_web():
    t = Template("spider_web", "Spider Web", CAT)
    t.region("branch", band([(-20, 90), (500, 70), (1020, 110)], 60), "brown")
    for a in range(0, 360, 45):
        r = math.radians(a)
        t.line([(500, 480), (500 + 360 * math.cos(r), 480 + 360 * math.sin(r))], 7, smooth=False)
    for rr in (110, 200, 290):
        pts = [(500 + rr * math.cos(math.radians(a)), 480 + rr * math.sin(math.radians(a))) for a in range(0, 361, 45)]
        t.line(pts, 7, smooth=False)
    t.line([(500, 120), (500, 330)], 6, smooth=False)
    t.region("spider", circle(500, 400, 70), "black")
    t.region("dew_1", circle(330, 640, 34), "skyblue", label="Dewdrop 1")
    t.region("dew_2", circle(700, 330, 34), "skyblue", label="Dewdrop 2")
    t.region("dew_3", circle(650, 700, 34), "skyblue", label="Dewdrop 3")
    t.region("leaf_1", lens((160, 870), -30, 220, 100), "green", label="Leaf 1")
    t.region("leaf_2", lens((840, 870), 210, 220, 100), "orange", label="Leaf 2")
    t.eyes(500, 395, 50, 12)
    return t


def hazelnuts():
    t = Template("hazelnuts", "Hazelnuts", CAT)
    for i, (x, y, rot) in enumerate([(330, 560, -20), (640, 520, 15), (480, 760, 0)]):
        k = i + 1
        t.region(f"husk_{k}", rotated(wavy(x, y - 130, 120, 0.12, 9, ry=70), rot, (x, y)), "lightgreen", label=f"Leafy cap {k}")
        t.region(f"nut_{k}", rotated(ellipse(x, y, 120, 130), rot, (x, y)), "brown", label=f"Hazelnut {k}")
        t.region(f"top_{k}", rotated(ellipse(x, y - 90, 70, 40), rot, (x, y)), "orange", label=f"Nut {k} top")
    t.region("leaf", lens((150, 250), -30, 300, 140), "green")
    return t


def leaf_pile():
    t = Template("leaf_pile", "Leaf Pile", CAT)
    t.region("pile", wavy(500, 760, 380, 0.05, 16, ry=200).intersection(rect(0, 500, 1000, 400)), "orange", label="Leaf pile")
    leaves = [((230, 610), -30, "red"), ((420, 560), -80, "yellow"), ((600, 590), -120, "red"), ((750, 680), 200, "brown"),
              ((330, 750), 10, "yellow"), ((570, 760), 180, "brown")]
    for i, (p, a, c) in enumerate(leaves):
        t.region(f"leaf_{i + 1}", lens(p, a, 170, 80), c, label=f"Leaf {i + 1}")
    for i, (x, y, a) in enumerate([(250, 220, 20), (520, 150, -30), (760, 280, 60)]):
        t.region(f"falling_{i + 1}", lens((x, y), a, 150, 70), "orange", label=f"Falling leaf {i + 1}")
    return t


def forest_stream():
    t = Template("forest_stream", "Forest Stream", CAT)
    t.region("bank_left", rect(-20, 400, 1040, 620), "green", label="Grass")
    stream = band([(600, 380), (450, 560), (620, 720), (480, 1020)], 220)
    t.region("stream", stream, "skyblue")
    t.region("tree_left", union(circle(180, 250, 140), circle(300, 180, 120)), "green", label="Tree on the left")
    t.region("tree_right", union(circle(800, 220, 150), circle(900, 300, 110)), "lightgreen", label="Tree on the right")
    t.region("stone_1", ellipse(470, 600, 60, 36), "grey", label="Stepping stone 1")
    t.region("stone_2", ellipse(590, 720, 60, 36), "grey", label="Stepping stone 2")
    t.region("fish", union(ellipse(540, 870, 60, 30), poly([(590, 870), (640, 830), (640, 910)])), "orange")
    t.region("flower", star(200, 700, 95, 62, n=6, r=24), "pink")
    t.region("flower_middle", circle(200, 700, 34), "yellow", label="Flower middle")
    return t


def woodland_cottage():
    t = Template("woodland_cottage", "Woodland Cottage", CAT)
    _floor(t, 860)
    t.region("chimney", rect(640, 170, 80, 160, 10), "red")
    t.region("smoke", union(circle(690, 120, 40), circle(740, 70, 34)), "white")
    t.region("roof", poly([(160, 430), (500, 160), (840, 430)], 30), "brown")
    t.region("wall", rect(220, 410, 560, 460, 10), "yellow")
    t.region("door", union(rect(430, 640, 140, 230), circle(500, 640, 70)), "red")
    t.region("window_left", circle(320, 560, 60), "skyblue", label="Left window")
    t.region("window_right", circle(680, 560, 60), "skyblue", label="Right window")
    t.region("bush", wavy(120, 820, 100, 0.08, 8), "green")
    t.region("mushroom", union(ellipse(870, 800, 70, 45).intersection(rect(800, 740, 140, 60)), rect(850, 800, 40, 60)), "red")
    return t


def rabbit_burrow():
    t = Template("rabbit_burrow", "Rabbit Burrow", CAT)
    t.region("hill", ellipse(500, 900, 560, 420), "green")
    t.region("hole", ellipse(500, 700, 200, 150), "black")
    t.region("bunny_ears", union(ellipse(450, 470, 40, 110, -10), ellipse(550, 470, 40, 110, 10)), "grey", label="Bunny ears")
    t.region("bunny", circle(500, 640, 110), "grey", label="Bunny head")
    t.region("paw_left", ellipse(440, 750, 40, 26), "white", label="Left paw")
    t.region("paw_right", ellipse(560, 750, 40, 26), "white", label="Right paw")
    t.region("carrot", union(poly([(820, 860), (760, 640), (830, 640)], 10)), "orange")
    t.region("carrot_top", lens((800, 640), -80, 100, 50), "lightgreen", label="Carrot leaves")
    t.region("sun", circle(160, 160, 90), "yellow")
    t.eyes(500, 630, 80, 15)
    t.dot(500, 670, 12, "#F48FB1")
    return t


def autumn_tree():
    t = Template("autumn_tree", "Autumn Tree", CAT)
    _floor(t, 860, "brown")
    t.region("trunk", poly([(440, 880), (460, 480), (540, 480), (560, 880)], 20), "brown")
    t.region("crown", union(circle(500, 330, 230), circle(330, 420, 160), circle(670, 420, 160)), "orange")
    for i, (x, y, c) in enumerate([(400, 300, "red"), (580, 260, "yellow"), (330, 460, "yellow"), (660, 460, "red"),
                                    (500, 420, "red")]):
        t.region(f"patch_{i + 1}", circle(x, y, 60), c, label=f"Leaf patch {i + 1}")
    for i, (x, y, a) in enumerate([(200, 750, 30), (780, 700, -40)]):
        t.region(f"falling_{i + 1}", lens((x, y), a, 120, 60), "red", label=f"Falling leaf {i + 1}")
    t.region("squirrel", union(circle(700, 830, 40), ellipse(760, 780, 40, 70)), "orange", label="Little squirrel")
    return t


TEMPLATES = [
    badger, chipmunk, mole, porcupine, bat, dormouse, lynx, brown_hare, robin, blue_jay,
    pine_marten, stag_beetle, wild_boar, opossum, tree_hole, pinecone, maple_leaf, oak_tree, birch_tree, fern,
    berry_bush, toadstools, hollow_log, spider_web, hazelnuts, leaf_pile, forest_stream, woodland_cottage, rabbit_burrow,
    autumn_tree,
]
