"""Pond & River: water creatures, waterside birds and riverbank fun."""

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
from sketches.kit import clipped_lines, rotated, wave_strip, wavy

CAT = "pond_river"


def _water(t, y=600, colour="skyblue"):
    t.region("water", wave_strip(-10, 1010, y, 1010, 16, 5), colour)


def _pond(t, colour="skyblue"):
    t.region("pond", rect(-20, -20, 1040, 1040), colour, label="Pond water")


def _fish(cx, cy, rx, ry, tail_dir=1):
    tail = poly([(cx + tail_dir * rx * 0.85, cy), (cx + tail_dir * (rx + 90), cy - ry * 0.9), (cx + tail_dir * (rx + 90), cy + ry * 0.9)], 12)
    return ellipse(cx, cy, rx, ry), tail


def _reeds(t, xs, y_top=380, y_bottom=700, name="reeds", colour="green"):
    t.region(name, union(*[rect(x, y_top, 26, y_bottom - y_top, 12) for x in xs]), colour, label="Reeds")


def tadpole():
    t = Template("tadpole", "Tadpole", CAT)
    _pond(t)
    for i, (x, y, s) in enumerate([(380, 420, 1.0), (680, 640, 0.8), (260, 760, 0.7)]):
        k = i + 1
        t.region(f"tail_{k}", band([(x + 80 * s, y), (x + 180 * s, y - 40 * s), (x + 280 * s, y + 20 * s)], 50 * s), "lightgreen",
                 label=f"Tadpole {k} tail")
        t.region(f"body_{k}", ellipse(x, y, 110 * s, 90 * s), "green", label=f"Tadpole {k}")
        t.eye(x - 40 * s, y - 20 * s, 16 * s)
    t.region("lily_pad", circle(820, 180, 120).difference(poly([(820, 180), (960, 120), (960, 220)])), "green", label="Lily pad")
    return t


def newt():
    t = Template("newt", "Newt", CAT)
    t.region("log", rect(-20, 620, 1040, 200, 80), "brown")
    t.region("tail", band([(620, 560), (780, 580), (900, 520)], 60), "orange")
    t.region("body", ellipse(480, 550, 200, 70), "orange")
    for i, (a, b) in enumerate([((360, 580), (320, 650)), ((420, 590), (460, 650)), ((560, 590), (520, 650)), ((620, 580), (660, 650))]):
        t.region(f"leg_{i + 1}", union(band([a, b], 30, smooth=False), circle(b[0], b[1], 26)), "orange", label=f"Leg {i + 1}")
    t.region("head", ellipse(260, 520, 100, 70), "orange")
    t.region("belly_spot", ellipse(480, 580, 120, 30), "yellow", label="Belly")
    for x in (420, 500, 580):
        t.dot(x, 520, 14)
    t.eye(240, 495, 15)
    t.smile(200, 540, 40, 10)
    return t


def toad():
    t = Template("toad", "Toad", CAT)
    t.region("stone", ellipse(500, 860, 380, 110), "grey")
    t.region("leg_left", ellipse(270, 720, 120, 80), "brown", label="Left leg")
    t.region("leg_right", ellipse(730, 720, 120, 80), "brown", label="Right leg")
    t.region("body", ellipse(500, 600, 260, 220), "brown")
    t.region("belly", ellipse(500, 700, 150, 100), "peach")
    t.region("eye_left", circle(380, 420, 60), "yellow", label="Left eye")
    t.region("eye_right", circle(620, 420, 60), "yellow", label="Right eye")
    for x, y in [(300, 560), (700, 560), (420, 520), (580, 520), (500, 470)]:
        t.lines.append((list(circle(x, y, 20).exterior.coords), 7))
    t.dot(380, 425, 24)
    t.dot(620, 425, 24)
    t.smile(500, 580, 160, 30)
    return t


def heron():
    t = Template("heron", "Heron", CAT)
    _water(t, 760)
    t.region("leg_left", rect(450, 600, 26, 280, 10), "yellow", label="Left leg")
    t.region("leg_right", rect(520, 600, 26, 280, 10), "yellow", label="Right leg")
    t.region("body", ellipse(540, 520, 200, 120, -15), "grey")
    t.region("wing", lens((520, 500), -10, 260, 110), "grey")
    t.region("neck", band([(400, 470), (330, 360), (380, 240)], 50), "white")
    t.region("head", ellipse(400, 220, 70, 50), "white")
    t.region("crest", lens((430, 200), -15, 150, 46), "black")
    t.region("beak", poly([(340, 210), (180, 235), (340, 245)], 8), "yellow")
    t.eye(390, 210, 12)
    _reeds(t, [820, 860, 900], 420, 820)
    return t


def kingfisher():
    t = Template("kingfisher", "Kingfisher", CAT)
    t.region("branch", band([(-20, 640), (500, 620), (1020, 660)], 50), "brown")
    t.region("tail", poly([(600, 560), (720, 700), (660, 720), (560, 600)], 10), "blue")
    t.region("body", ellipse(500, 500, 140, 130), "blue")
    t.region("belly", ellipse(470, 560, 100, 80), "orange")
    t.region("wing", lens((500, 470), 20, 200, 90), "skyblue")
    t.region("head", circle(400, 360, 100), "blue")
    t.region("cheek", ellipse(380, 400, 50, 34), "orange")
    t.region("beak", poly([(320, 340), (100, 370), (320, 390)], 8), "black")
    t.region("fish", union(ellipse(800, 300, 80, 40), poly([(870, 300), (930, 260), (930, 340)])), "grey", label="Little fish")
    t.eye(400, 340, 14)
    return t


def moorhen():
    t = Template("moorhen", "Moorhen", CAT)
    _water(t, 620)
    t.region("tail", poly([(700, 520), (820, 440), (780, 560)], 14), "white")
    t.region("body", ellipse(520, 560, 230, 130), "black")
    t.region("wing", lens((520, 540), 0, 260, 90), "brown")
    t.region("head", circle(320, 420, 90), "black")
    t.region("beak", poly([(250, 390), (170, 430), (250, 460)], 10), "red")
    t.region("beak_tip", poly([(200, 415), (170, 430), (200, 445)], 4).buffer(12), "yellow", label="Beak tip")
    t.region("lily", circle(150, 800, 100), "green", label="Lily pad")
    t.region("flower", star(820, 820, 70, 40, n=8, r=10), "pink")
    t.eye(320, 400, 14)
    return t


def koi():
    t = Template("koi", "Koi Fish", CAT)
    _pond(t)
    body, tail = _fish(460, 460, 240, 130, 1)
    t.region("tail", tail, "orange")
    t.region("fin_top", lens((460, 340), -60, 120, 60), "orange", label="Top fin")
    t.region("body", body, "white")
    for i, (x, y, r) in enumerate([(420, 420, 60), (560, 500, 50)]):
        t.region(f"patch_{i + 1}", circle(x, y, r).intersection(body), "orange", label=f"Patch {i + 1}")
    t.region("lily_pad", circle(800, 820, 130).difference(poly([(800, 820), (950, 760), (950, 880)])), "green", label="Lily pad")
    t.region("flower", star(250, 820, 70, 40, n=8, r=10), "pink")
    t.eye(290, 440, 16)
    return t


def goldfish():
    t = Template("goldfish", "Goldfish", CAT)
    t.region("bowl", circle(500, 520, 360).intersection(rect(100, 220, 800, 700)), "skyblue", label="Fish bowl")
    t.region("rim", rect(280, 190, 440, 60, 26), "skyblue", label="Bowl rim")
    t.region("gravel", circle(500, 520, 360).intersection(rect(100, 780, 800, 200)), "brown")
    body, tail = _fish(480, 500, 140, 100, 1)
    t.region("tail", union(lens((600, 500), -30, 180, 90), lens((600, 500), 30, 180, 90)), "orange")
    t.region("body", body, "orange")
    t.region("fin", lens((480, 560), 110, 90, 50), "yellow")
    t.region("weed", band([(260, 800), (230, 680), (270, 560)], 40), "green")
    t.region("bubble_1", circle(330, 360, 30), "white", label="Bubble 1")
    t.region("bubble_2", circle(300, 280, 22).buffer(10), "white", label="Bubble 2")
    t.eye(410, 480, 16)
    t.smile(380, 530, 30, 10)
    return t


def frogspawn():
    t = Template("frogspawn", "Frogspawn", CAT)
    _pond(t)
    spots = [(300, 300), (420, 260), (540, 300), (360, 420), (480, 400), (600, 420), (420, 540), (540, 540), (300, 520)]
    for i, (x, y) in enumerate(spots):
        t.region(f"egg_{i + 1}", circle(x, y, 62), "white", label=f"Egg {i + 1}")
        t.dot(x, y, 16)
    t.region("frog", union(ellipse(760, 760, 140, 100), circle(700, 670, 46), circle(820, 670, 46)), "green", label="Mummy frog")
    t.dot(700, 670, 18)
    t.dot(820, 670, 18)
    t.smile(760, 760, 80, 20)
    return t


def river_otter():
    t = Template("river_otter", "Otter", CAT)
    t.region("bank", blob([(-20, 560), (400, 520), (700, 600), (1020, 560), (1020, 1020), (-20, 1020)]), "green", label="River bank")
    _water(t, 760)
    t.region("tail", band([(640, 700), (800, 720), (900, 680)], 70), "brown")
    t.region("body", ellipse(480, 600, 170, 200), "brown")
    t.region("belly", ellipse(480, 640, 100, 140), "peach")
    t.region("head", circle(480, 360, 120), "brown")
    t.region("face", ellipse(480, 410, 80, 60), "peach")
    t.region("ear_left", circle(380, 270, 30).buffer(6), "brown", label="Left ear")
    t.region("ear_right", circle(580, 270, 30).buffer(6), "brown", label="Right ear")
    t.region("fish", union(ellipse(480, 560, 90, 36), poly([(560, 560), (620, 520), (620, 600)])), "skyblue", label="Fish snack")
    t.eyes(480, 340, 90, 15)
    t.dot(480, 400, 13)
    t.smile(480, 430, 30, 10)
    return t


def water_vole():
    t = Template("water_vole", "Water Vole", CAT)
    _water(t, 640)
    t.region("hole", ellipse(800, 520, 110, 80), "black", label="Burrow")
    t.region("bank", blob([(-20, 500), (300, 470), (600, 520), (1020, 480), (1020, 640), (-20, 640)]).difference(ellipse(800, 520, 110, 80)),
             "green", label="River bank")
    t.region("body", ellipse(420, 600, 200, 140), "brown")
    t.region("ear", circle(320, 420, 50), "brown")
    t.region("head", circle(280, 520, 110), "brown")
    t.region("nose", circle(180, 540, 26), "pink")
    t.region("grass", lens((200, 640), -60, 140, 40), "lightgreen", label="Grass snack")
    t.eye(270, 500, 15)
    return t


def crayfish():
    t = Template("crayfish", "Crayfish", CAT)
    t.region("sand", wave_strip(-10, 1010, 800, 1010, 12, 4), "yellow")
    t.region("tail", union(*[ellipse(500, 560 + k * 60, 90 - k * 10, 40) for k in range(4)]), "red")
    t.region("fan", union(lens((500, 790), 60, 110, 50), lens((500, 790), 90, 110, 50), lens((500, 790), 120, 110, 50)), "red", label="Tail fan")
    t.region("body", ellipse(500, 430, 110, 150), "red")
    t.region("claw_left", union(band([(420, 380), (280, 300)], 40), ellipse(240, 220, 70, 100, -20)), "orange", label="Left claw")
    t.region("claw_right", union(band([(580, 380), (720, 300)], 40), ellipse(760, 220, 70, 100, 20)), "orange", label="Right claw")
    t.line([(460, 300), (380, 120)], 6)
    t.line([(540, 300), (620, 120)], 6)
    t.eyes(500, 320, 70, 14)
    t.smile(500, 360, 30, 10)
    return t


def trout():
    t = Template("trout", "Trout", CAT)
    _water(t, 300, "blue")
    body, tail = _fish(480, 560, 280, 120, 1)
    t.region("tail", tail, "green")
    t.region("fin_top", lens((480, 440), -70, 120, 60), "green", label="Top fin")
    t.region("body", body, "lightgreen")
    t.region("stripe", band([(220, 570), (480, 590), (740, 570)], 50).intersection(body), "pink")
    t.region("belly", body.intersection(rect(200, 620, 600, 100)), "white")
    for x, y in [(400, 500), (520, 480), (620, 510), (460, 520)]:
        t.dot(x, y, 12)
    t.eye(290, 540, 18)
    t.region("bubble", circle(150, 360, 40), "white")
    return t


def salmon():
    t = Template("salmon", "Leaping Salmon", CAT)
    t.region("waterfall", rect(600, -20, 420, 640), "skyblue")
    t.region("rocks", union(ellipse(800, 640, 260, 80), ellipse(140, 860, 200, 80)), "grey")
    _water(t, 700, "blue")
    body = rotated(ellipse(420, 430, 220, 90), -35, (420, 430))
    t.region("tail", rotated(poly([(220, 430), (120, 360), (120, 500)], 12), -35, (420, 430)), "pink")
    t.region("body", body, "pink")
    t.region("back", rotated(ellipse(420, 400, 200, 50), -35, (420, 430)).intersection(body), "grey")
    t.region("splash", union(circle(260, 720, 50), circle(340, 690, 40), circle(200, 690, 36)), "white")
    t.eye(560, 320, 16)
    return t


def pond_snail():
    t = Template("pond_snail", "Pond Snail", CAT)
    t.region("leaf", lens((40, 760), -5, 920, 260), "green", label="Lily leaf")
    t.region("body", union(ellipse(500, 700, 300, 60), ellipse(250, 620, 70, 90)), "peach")
    shell = ellipse(560, 520, 220, 200).union(poly([(460, 360), (760, 180), (700, 420)], 40))
    t.region("shell", shell, "brown")
    t.region("swirl", circle(540, 560, 110), "orange")
    pts = [(540 + (10 + k * 2.4) * math.cos(k * 0.38), 560 + (10 + k * 2.4) * math.sin(k * 0.38)) for k in range(40)]
    t.line(pts, 8)
    t.line([(230, 540), (200, 440)], 8)
    t.line([(270, 540), (290, 440)], 8)
    t.eye(240, 610, 15)
    t.smile(220, 650, 30, 10)
    return t


def damselfly():
    t = Template("damselfly", "Damselfly", CAT)
    t.region("reed", band([(200, 1000), (220, 600), (300, 200)], 40), "green")
    for i, (a, c) in enumerate([(-150, "skyblue"), (-120, "skyblue"), (-60, "skyblue"), (-30, "skyblue")]):
        t.region(f"wing_{i + 1}", lens((520, 420), a, 300, 80), c, label=f"Wing {i + 1}")
    t.region("body", band([(520, 420), (620, 540), (760, 700), (860, 860)], 34), "blue")
    t.region("thorax", ellipse(520, 420, 60, 46), "blue")
    t.region("head", circle(460, 380, 50), "blue")
    t.region("flower", star(160, 220, 80, 50, n=6, r=20), "pink")
    t.eyes(460, 370, 50, 12)
    return t


def pond_skater():
    t = Template("pond_skater", "Pond Skater", CAT)
    _pond(t)
    for side in (-1, 1):
        t.line([(500, 480), (500 + side * 250, 380), (500 + side * 380, 340)], 10)
        t.line([(500, 520), (500 + side * 260, 620), (500 + side * 400, 700)], 10)
        t.line([(500, 440), (500 + side * 100, 330)], 10)
    for x, y in [(120, 340), (880, 340), (100, 700), (900, 700)]:
        t.lines.append((list(ellipse(x, y, 60, 20).exterior.coords), 7))
    t.region("body", ellipse(500, 500, 60, 160), "brown")
    t.region("head", circle(500, 330, 50), "brown")
    t.region("lily", circle(180, 160, 100), "green", label="Lily pad")
    t.region("flower", star(820, 860, 80, 50, n=8, r=10), "pink")
    t.eyes(500, 320, 50, 12)
    return t


def bulrushes():
    t = Template("bulrushes", "Bulrushes", CAT)
    _water(t, 780)
    for i, (x, h) in enumerate([(260, 480), (420, 380), (580, 440), (740, 480)]):
        k = i + 1
        t.region(f"stalk_{k}", rect(x - 14, h, 28, 800 - h, 12), "green", label=f"Stalk {k}")
        t.region(f"head_{k}", rect(x - 40, h - 20, 80, 200, 40), "brown", label=f"Bulrush {k}")
    t.region("leaf_1", lens((330, 800), -100, 400, 60), "lightgreen", label="Leaf 1")
    t.region("leaf_2", lens((660, 800), -80, 400, 60), "lightgreen", label="Leaf 2")
    t.region("dragonfly", union(lens((820, 200), -20, 120, 40), lens((820, 200), 200, 120, 40), ellipse(820, 200, 20, 60)), "blue")
    return t


def water_lily():
    t = Template("water_lily", "Water Lily", CAT)
    _pond(t)
    t.region("pad_left", circle(250, 700, 200).difference(poly([(250, 700), (460, 640), (460, 760)])), "green", label="Left lily pad")
    t.region("pad_right", circle(780, 760, 160).difference(poly([(780, 760), (600, 700), (600, 820)])), "green", label="Right lily pad")
    for i in range(6):
        t.region(f"petal_{i + 1}", petal((500, 460), -90 + i * 60, 220, 130), "pink" if i % 2 == 0 else "white", label=f"Petal {i + 1}")
    t.region("inner", union(*[petal((500, 460), -60 + i * 60, 120, 80) for i in range(6)]), "pink", label="Inner petals")
    t.region("centre", circle(500, 460, 50), "yellow", label="Flower middle")
    return t


def duck_family():
    t = Template("duck_family", "Duck Family", CAT)
    _water(t, 560)
    t.region("mum", union(ellipse(260, 560, 170, 100), circle(150, 440, 80)), "white", label="Mummy duck")
    t.region("mum_beak", ellipse(70, 460, 60, 28), "orange", label="Mummy beak")
    t.region("mum_wing", lens((260, 550), 10, 200, 80), "white", label="Mummy wing")
    for i, x in enumerate((520, 700, 870)):
        k = i + 1
        t.region(f"duckling_{k}", union(ellipse(x, 600, 80, 50), circle(x - 50, 540, 44)), "yellow", label=f"Duckling {k}")
        t.region(f"beak_{k}", ellipse(x - 100, 548, 30, 16).buffer(6), "orange", label=f"Duckling {k} beak")
        t.eye(x - 55, 530, 9)
    t.eye(150, 430, 13)
    return t


def stepping_stones():
    t = Template("stepping_stones", "Stepping Stones", CAT)
    t.region("bank_top", rect(-20, -20, 1040, 260), "green", label="Far bank")
    t.region("bank_bottom", rect(-20, 800, 1040, 240), "green", label="Near bank")
    t.region("river", rect(-20, 240, 1040, 560), "skyblue")
    for i, (x, y, rx) in enumerate([(220, 700, 110), (420, 560, 100), (600, 430, 100), (780, 320, 90)]):
        t.region(f"stone_{i + 1}", ellipse(x, y, rx, rx * 0.55), "grey", label=f"Stone {i + 1}")
    t.region("frog", union(ellipse(420, 520, 60, 40), circle(395, 485, 22), circle(445, 485, 22)), "green", label="Frog")
    t.region("flower", star(140, 140, 70, 46, n=6, r=20), "yellow")
    t.dot(395, 485, 9)
    t.dot(445, 485, 9)
    return t


def wooden_bridge():
    t = Template("wooden_bridge", "Wooden Bridge", CAT)
    t.region("bank", rect(-20, 600, 1040, 420), "green")
    t.region("river", band([(500, 1020), (520, 800), (480, 600)], 300), "skyblue")
    t.region("deck", annulus(500, 900, 480, 400).intersection(rect(0, 0, 1000, 700)), "brown", label="Bridge")
    t.region("rail", annulus(500, 900, 560, 530).intersection(rect(0, 0, 1000, 640)), "brown", label="Hand rail")
    for x in (150, 300, 500, 700, 850):
        h = 900 - math.sqrt(max(0, 480 ** 2 - (x - 500) ** 2))
        t.line([(x, h - 20), (x, h - 80)], 12, smooth=False)
    t.region("sun", circle(860, 140, 80), "yellow")
    t.region("bush", wavy(120, 740, 90, 0.08, 9), "lightgreen")
    return t


def pond_net():
    t = Template("pond_net", "Pond Net", CAT)
    t.region("pole", rotated(rect(460, 80, 40, 520, 14), 30, (480, 600)), "brown", label="Net pole")
    t.region("rim", annulus(320, 640, 160, 130), "red", label="Net rim")
    t.region("net", circle(320, 640, 130), "white")
    t.region("fish", union(ellipse(310, 650, 70, 36), poly([(370, 650), (420, 620), (420, 680)])), "orange", label="Little fish")
    t.region("bucket", poly([(620, 640), (880, 640), (850, 900), (650, 900)], 20), "yellow")
    t.region("water", ellipse(750, 640, 130, 30), "skyblue", label="Bucket water")
    t.region("handle", annulus(750, 640, 150, 120).intersection(rect(590, 480, 320, 160)), "grey")
    for x in range(220, 440, 40):
        t.line([(x, 540), (x, 740)], 5, smooth=False)
    return t


def water_wheel():
    t = Template("water_wheel", "Water Wheel", CAT)
    t.region("mill", rect(560, 220, 400, 700, 10), "white", label="Mill house")
    t.region("roof", poly([(520, 240), (760, 80), (1000, 240)], 16), "red")
    t.region("window", rect(700, 360, 120, 120, 14), "skyblue")
    t.region("wheel", circle(380, 600, 280), "brown")
    t.region("inner", circle(380, 600, 200), "orange", label="Wheel middle")
    t.region("hub", circle(380, 600, 60), "black")
    _water(t, 820)
    for a in range(0, 360, 45):
        r = math.radians(a)
        t.line([(380 + 60 * math.cos(r), 600 + 60 * math.sin(r)), (380 + 200 * math.cos(r), 600 + 200 * math.sin(r))], 12, smooth=False)
    return t


def river_rocks():
    t = Template("river_rocks", "River Rocks", CAT)
    _pond(t, "skyblue")
    rocks = [(250, 300, 150, 100), (650, 260, 130, 90), (480, 560, 190, 120), (200, 760, 140, 90), (780, 720, 160, 100)]
    for i, (x, y, rx, ry) in enumerate(rocks):
        t.region(f"rock_{i + 1}", ellipse(x, y, rx, ry), "grey" if i % 2 == 0 else "brown", label=f"Rock {i + 1}")
    t.region("moss", ellipse(480, 470, 120, 40).intersection(ellipse(480, 560, 190, 120)), "green")
    t.region("crab", union(ellipse(650, 230, 60, 40), circle(600, 190, 20).buffer(6), circle(700, 190, 20).buffer(6)), "red", label="Little crab")
    for x, y in [(380, 420), (800, 450), (360, 900)]:
        t.arc(x, y, 50, 200, 340)
    return t


def paper_boat():
    t = Template("paper_boat", "Paper Boat", CAT)
    _water(t, 640, "blue")
    t.region("sail", poly([(500, 200), (700, 520), (500, 520)]), "white")
    t.region("sail_back", poly([(500, 200), (300, 520), (500, 520)]), "yellow", label="Sail back")
    t.region("hull", poly([(180, 500), (820, 500), (700, 680), (300, 680)]), "red")
    t.region("cloud", wavy(200, 160, 120, 0.08, 9, ry=60), "white")
    t.region("sun", circle(830, 150, 80), "yellow")
    t.region("leaf", lens((760, 820), -20, 160, 60), "green")
    return t


def rain_ripples():
    t = Template("rain_ripples", "Rain on the Pond", CAT)
    t.region("cloud", wavy(500, 140, 330, 0.05, 12, ry=110), "grey")
    _water(t, 520)
    for i, (x, y) in enumerate([(240, 330), (520, 300), (780, 340)]):
        t.region(f"drop_{i + 1}", union(circle(x, y, 34), poly([(x - 30, y - 12), (x, y - 90), (x + 30, y - 12)])), "skyblue", label=f"Raindrop {i + 1}")
    for x, y in [(240, 700), (560, 820), (800, 660)]:
        t.lines.append((list(ellipse(x, y, 110, 30).exterior.coords), 8))
        t.lines.append((list(ellipse(x, y, 60, 16).exterior.coords), 8))
    t.region("duck", union(ellipse(460, 600, 90, 50), circle(400, 540, 44)), "yellow")
    t.region("umbrella", union(*[circle(380 + 30 * k, 440, 40) for k in range(4)]).intersection(rect(300, 400, 200, 40)).union(
        poly([(330, 440), (430, 360), (530, 440)])), "red")
    t.eye(395, 530, 9)
    return t


def willow_tree():
    t = Template("willow_tree", "Willow Tree", CAT)
    _water(t, 780)
    t.region("trunk", poly([(440, 820), (460, 420), (540, 420), (560, 820)], 20), "brown")
    t.region("crown", ellipse(500, 300, 300, 200), "green")
    for i, x in enumerate((240, 340, 660, 760)):
        t.region(f"branch_{i + 1}", band([(x, 330), (x - 10 if x < 500 else x + 10, 560), (x, 720)], 70), "lightgreen", label=f"Hanging branch {i + 1}")
    t.region("swan", union(ellipse(820, 880, 90, 50), band([(760, 880), (750, 800), (790, 780)], 30)), "white")
    return t


def beaver_dam():
    t = Template("beaver_dam", "Beaver Dam", CAT)
    t.region("water_back", rect(-20, -20, 1040, 520), "skyblue", label="Pond")
    t.region("dam", union(*[rotated(rect(80 + 120 * k, 470 + (k % 2) * 30, 220, 60, 28), (k % 3 - 1) * 10, (190 + 120 * k, 500)) for k in range(7)]),
             "brown", label="Log dam")
    _water(t, 640, "blue")
    t.region("beaver", union(circle(300, 360, 90), ellipse(380, 440, 110, 80)), "brown", label="Beaver")
    t.region("teeth", rect(250, 400, 56, 50, 8), "white")
    t.region("tail", ellipse(520, 460, 80, 40, -10), "black")
    t.region("lily", circle(780, 220, 90), "green", label="Lily pad")
    t.eye(290, 340, 13)
    t.dot(250, 380, 13)
    return t


def river_bear():
    t = Template("river_bear", "Bear at the River", CAT)
    _water(t, 760)
    t.region("rock", ellipse(500, 880, 330, 90), "grey")
    t.region("body", ellipse(500, 640, 220, 200), "brown")
    t.region("ear_left", circle(380, 260, 50), "brown", label="Left ear")
    t.region("ear_right", circle(620, 260, 50), "brown", label="Right ear")
    t.region("head", circle(500, 380, 150), "brown")
    t.region("muzzle", ellipse(500, 440, 70, 50), "peach")
    t.region("fish", union(ellipse(720, 520, 90, 40, -30), rotated(poly([(800, 520), (860, 470), (860, 570)]), -30, (720, 520))), "pink",
             label="Splashy fish")
    t.region("paw", circle(660, 580, 50), "brown")
    t.eyes(500, 360, 100, 17)
    t.dot(500, 430, 14)
    t.smile(500, 460, 34, 10)
    return t


TEMPLATES = [
    tadpole, newt, toad, heron, kingfisher, moorhen, koi, goldfish, frogspawn, river_otter,
    water_vole, crayfish, trout, salmon, pond_snail, damselfly, pond_skater, bulrushes, water_lily, duck_family,
    stepping_stones, wooden_bridge, pond_net, water_wheel, river_rocks, paper_boat, rain_ripples, willow_tree, beaver_dam,
    river_bear,
]
