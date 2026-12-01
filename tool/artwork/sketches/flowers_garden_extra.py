"""Fifty extra Flowers & Garden sketches (31-80)."""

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
    star,
    teardrop,
    union,
)

CAT = "flowers_garden"


def _stem(t, top=(500, 520), bottom=(500, 920), leaves=True, width=36):
    if leaves:
        t.region("left_leaf", lens((bottom[0], 780), -150, 220, 90), "green", label="Left leaf")
        t.region("right_leaf", lens((bottom[0], 700), -30, 220, 90), "green", label="Right leaf")
    t.region("stem", band([bottom, ((top[0] + bottom[0]) / 2 + 10, (top[1] + bottom[1]) / 2), top], width), "green")


def _ground(t, colour="lightgreen"):
    t.region("ground", ellipse(500, 950, 460, 70), colour, label="Grass")


def _ring_flower(t, cx, cy, n, length, width, colour, centre_r, centre_colour, rot=0, alt=None, pfx="petal"):
    for i in range(n):
        a = rot + i * 360 / n
        c = alt if (alt and i % 2) else colour
        t.region(f"{pfx}_{i + 1}", petal((cx, cy), a, length, width), c, label=f"Petal {i + 1}")
    t.region("centre", circle(cx, cy, centre_r), centre_colour, label="Middle")


def orchid():
    t = Template("orchid", "Orchid", CAT)
    t.region("pot", poly([(370, 780), (630, 780), (600, 960), (400, 960)], 20), "skyblue")
    t.region("stem", band([(500, 790), (480, 600), (420, 450)], 26), "green")
    t.region("leaf", lens((500, 790), -160, 260, 90), "green")
    for i, a in enumerate((-90, -20, 160, 200 - 360 + 360)):
        pass
    for i, (a, l, w) in enumerate(((-90, 200, 120), (-20, 190, 110), (200, 190, 110), (60, 170, 120), (120, 170, 120))):
        t.region(f"petal_{i + 1}", petal((430, 360), a, l, w), "pink" if i < 3 else "purple", label=f"Petal {i + 1}")
    t.region("lip", ellipse(430, 430, 60, 50), "yellow")
    t.region("bud", ellipse(560, 560, 40, 55, 20), "pink")
    return t


def hibiscus():
    t = Template("hibiscus", "Hibiscus", CAT)
    t.region("leaf_1", lens((500, 480), 160, 380, 150), "green", label="Left leaf")
    t.region("leaf_2", lens((500, 480), 20, 380, 150), "green", label="Right leaf")
    _ring_flower(t, 500, 450, 5, 270, 230, "red", 70, "pink", rot=-90)
    t.region("stamen", band([(500, 450), (590, 300)], 26), "yellow")
    t.region("tip", circle(600, 285, 40), "orange")
    return t


def iris():
    t = Template("iris", "Iris", CAT)
    _stem(t, (500, 520))
    t.region("fall_left", petal((500, 420), 150, 230, 140), "purple", label="Left petal")
    t.region("fall_right", petal((500, 420), 30, 230, 140), "purple", label="Right petal")
    t.region("standard", petal((500, 470), -90, 320, 170), "blue", label="Top petal")
    t.region("beard", ellipse(500, 470, 50, 60), "yellow")
    return t


def marigold():
    t = Template("marigold", "Marigold", CAT)
    _stem(t, (500, 560))
    flower = union(*[circle(500 + 190 * math.cos(math.radians(a)), 380 + 170 * math.sin(math.radians(a)), 90)
                     for a in range(0, 360, 30)], circle(500, 380, 200))
    t.region("outer", flower, "orange", label="Outer petals")
    t.region("inner", union(*[circle(500 + 110 * math.cos(math.radians(a)), 380 + 100 * math.sin(math.radians(a)), 60)
                              for a in range(15, 375, 45)], circle(500, 380, 110)), "yellow", label="Inner petals")
    t.region("centre", circle(500, 380, 50), "orange", label="Middle")
    return t


def pansy():
    t = Template("pansy", "Pansy", CAT)
    _stem(t, (500, 560))
    t.region("top_left", circle(390, 270, 140), "purple", label="Top left petal")
    t.region("top_right", circle(610, 270, 140), "purple", label="Top right petal")
    t.region("side_left", circle(330, 420, 120), "yellow", label="Left petal")
    t.region("side_right", circle(670, 420, 120), "yellow", label="Right petal")
    t.region("bottom", circle(500, 500, 150), "yellow", label="Bottom petal")
    t.region("face", ellipse(500, 440, 90, 80), "purple", label="Petal face")
    t.region("centre", circle(500, 400, 30), "orange", label="Middle")
    return t


def peony():
    t = Template("peony", "Peony", CAT)
    _stem(t, (500, 580))
    t.region("outer", union(*[circle(500 + 200 * math.cos(math.radians(a)), 380 + 160 * math.sin(math.radians(a)), 120)
                              for a in range(0, 360, 40)]), "pink", label="Outer petals")
    t.region("middle", union(*[circle(500 + 110 * math.cos(math.radians(a)), 380 + 90 * math.sin(math.radians(a)), 90)
                               for a in range(20, 380, 60)]), "pink", label="Middle petals")
    t.region("inner", circle(500, 380, 90), "white", label="Inner petals")
    t.closed_line([(470, 360), (500, 340), (530, 370), (500, 400)], 8)
    return t


def carnation():
    t = Template("carnation", "Carnation", CAT)
    _stem(t, (500, 560))
    def frill(cx, cy, r, n, depth):
        pts = []
        for i in range(n * 2):
            a = math.radians(i * 180 / n)
            rr = r if i % 2 == 0 else r - depth
            pts.append((cx + rr * math.cos(a + math.pi), cy + rr * math.sin(a + math.pi)))
        return poly(pts + [(cx + r - depth, cy + 60), (cx - r + depth, cy + 60)], 6)
    t.region("frill_back", frill(500, 450, 260, 11, 40), "pink", label="Back frill")
    t.region("frill_front", frill(500, 470, 180, 8, 36), "red", label="Front frill")
    t.region("calyx", poly([(420, 520), (580, 520), (540, 620), (460, 620)], 14), "green")
    return t


def daffodil():
    t = Template("daffodil", "Daffodil", CAT)
    _stem(t, (500, 560))
    for i in range(6):
        a = -90 + i * 60
        t.region(f"petal_{i + 1}", lens((500, 380), a, 230, 130), "yellow", label=f"Petal {i + 1}")
    t.region("trumpet", circle(500, 380, 110), "orange")
    t.region("trumpet_inside", circle(500, 380, 60), "yellow", label="Trumpet inside")
    return t


def violet():
    t = Template("violet", "Violets", CAT)
    t.region("leaf_1", ellipse(300, 760, 160, 120, -20), "green", label="Left leaf")
    t.region("leaf_2", ellipse(700, 760, 160, 120, 20), "green", label="Right leaf")
    t.region("stems", union(band([(500, 900), (330, 480)], 24), band([(500, 900), (670, 480)], 24)), "green")
    for side, cx in (("left", 330), ("right", 670)):
        t.region(f"{side}_flower", union(*[circle(cx + 85 * math.cos(math.radians(a)),
                                                  420 + 85 * math.sin(math.radians(a)), 75) for a in range(-90, 270, 72)]),
                 "purple", label=f"{side.capitalize()} flower")
        t.region(f"{side}_centre", circle(cx, 420, 40), "yellow", label=f"{side.capitalize()} middle")
    t.region("grass", ellipse(500, 950, 460, 60), "lightgreen")
    return t


def morning_glory():
    t = Template("morning_glory", "Morning Glory", CAT)
    t.region("vine", band([(100, 900), (300, 700), (200, 500), (400, 300), (900, 200)], 26), "green")
    t.region("leaf_1", lens((300, 700), 0, 200, 120), "green", label="Leaf 1")
    t.region("leaf_2", lens((200, 500), 180, 180, 110), "green", label="Leaf 2")
    t.region("flower", circle(620, 520, 250), "blue")
    t.region("star", star(620, 520, 230, 110, r=30), "skyblue", label="Flower star")
    t.region("centre", circle(620, 520, 70), "white", label="Middle")
    t.region("bud", teardrop(820, 250, 50, 2.0, 60), "purple")
    return t


def lily():
    t = Template("lily", "Lily", CAT)
    _stem(t, (500, 560))
    for i in range(6):
        a = -90 + i * 60
        t.region(f"petal_{i + 1}", lens((500, 400), a, 280, 120), "white" if i % 2 else "pink", label=f"Petal {i + 1}")
    t.region("centre", circle(500, 400, 50), "lightgreen", label="Middle")
    for a in (-120, -90, -60):
        r = math.radians(a)
        t.line([(500, 400), (500 + 130 * math.cos(r), 400 + 130 * math.sin(r))], 7, smooth=False)
        t.dot(500 + 135 * math.cos(r), 400 + 135 * math.sin(r), 14, "#8D6E63")
    return t


def magnolia():
    t = Template("magnolia", "Magnolia", CAT)
    t.region("branch", band([(80, 900), (400, 700), (700, 640), (920, 500)], 40), "brown")
    t.region("leaf", lens((700, 640), 20, 220, 100), "green")
    t.region("petal_back", petal((400, 680), -120, 330, 170), "pink", label="Back petal")
    t.region("petal_back_2", petal((400, 680), -60, 330, 170), "pink", label="Back petal 2")
    t.region("petal_left", petal((400, 680), -150, 280, 150), "white", label="Left petal")
    t.region("petal_right", petal((400, 680), -30, 280, 150), "white", label="Right petal")
    t.region("petal_front", petal((400, 690), -90, 280, 160), "pink", label="Front petal")
    t.region("bud", teardrop(800, 560, 50, 2.0, 60), "pink")
    return t


def zinnia():
    t = Template("zinnia", "Zinnia", CAT)
    _stem(t, (500, 580))
    _ring_flower(t, 500, 380, 12, 190, 80, "red", 70, "yellow", alt="orange")
    return t


def aster():
    t = Template("aster", "Aster", CAT)
    _stem(t, (500, 580))
    for i in range(16):
        a = i * 360 / 16
        pass
    t.region("petals", union(*[lens((500, 380), i * 360 / 16, 220, 50) for i in range(16)]), "purple")
    t.region("inner_petals", union(*[lens((500, 380), 11 + i * 360 / 16, 140, 44) for i in range(16)]), "pink",
             label="Inner petals")
    t.region("centre", circle(500, 380, 60), "yellow", label="Middle")
    return t


def chrysanthemum():
    t = Template("chrysanthemum", "Chrysanthemum", CAT)
    t.region("pot", poly([(330, 760), (670, 760), (620, 960), (380, 960)], 20), "orange")
    t.region("pot_rim", rect(310, 730, 380, 60, 20), "orange", label="Pot rim")
    t.region("stem", band([(500, 740), (500, 560)], 34), "green")
    t.region("petals", union(*[petal((500, 380), i * 360 / 20, 230, 60) for i in range(20)]), "yellow")
    t.region("inner_petals", union(*[petal((500, 380), 9 + i * 360 / 14, 150, 56) for i in range(14)]), "orange",
             label="Inner petals")
    t.region("centre", circle(500, 380, 50), "yellow", label="Middle")
    return t


def petunia():
    t = Template("petunia", "Petunias", CAT)
    t.region("hanging_pot", poly([(260, 620), (740, 620), (660, 860), (340, 860)], 30), "brown", label="Pot")
    t.region("chains", union(band([(280, 620), (500, 120)], 14, smooth=False),
                             band([(720, 620), (500, 120)], 14, smooth=False)), "grey")
    for i, (x, y, c) in enumerate(((300, 560, "pink"), (500, 520, "purple"), (700, 560, "pink"))):
        t.region(f"flower_{i + 1}", union(*[circle(x + 70 * math.cos(math.radians(a)), y + 70 * math.sin(math.radians(a)),
                                                    60) for a in range(-90, 270, 72)]), c, label=f"Flower {i + 1}")
        t.region(f"centre_{i + 1}", circle(x, y, 30), "yellow", label=f"Middle {i + 1}")
    t.region("leaves", union(lens((340, 660), 120, 160, 70), lens((660, 660), 60, 160, 70)), "green")
    return t


def foxglove():
    t = Template("foxglove", "Foxglove", CAT)
    t.region("stem", band([(500, 940), (500, 160)], 30), "green")
    t.region("leaves", union(lens((500, 900), -160, 260, 100), lens((500, 880), -20, 260, 100)), "green")
    for i, y in enumerate((260, 380, 500, 620, 740)):
        side = -1 if i % 2 else 1
        t.region(f"bell_{i + 1}", ellipse(500 + side * 90, y, 90, 55, side * 20), "purple" if i % 2 else "pink",
                 label=f"Bell {i + 1}")
    t.region("bud", teardrop(500, 170, 40, 1.8), "green")
    return t


def camellia():
    t = Template("camellia", "Camellia", CAT)
    t.region("leaf_1", lens((500, 600), 150, 350, 160), "green", label="Left leaf")
    t.region("leaf_2", lens((500, 600), 30, 350, 160), "green", label="Right leaf")
    _ring_flower(t, 500, 440, 6, 240, 200, "red", 150, "red", rot=-90, pfx="outer")
    t.region("inner", union(*[circle(500 + 70 * math.cos(math.radians(a)), 440 + 70 * math.sin(math.radians(a)), 70)
                              for a in range(0, 360, 72)]), "pink", label="Inner petals")
    t.region("bud_centre", circle(500, 440, 45), "yellow", label="Flower middle")
    return t


def buttercup():
    t = Template("buttercup", "Buttercups", CAT)
    _ground(t)
    for k, (x, y) in enumerate(((300, 420), (700, 500))):
        t.region(f"stem_{k + 1}", band([(x, 930), (x, y + 60)], 24), "green", label=f"Stem {k + 1}")
        t.region(f"flower_{k + 1}", union(*[circle(x + 90 * math.cos(math.radians(a)), y + 90 * math.sin(math.radians(a)),
                                                    80) for a in range(-90, 270, 72)]), "yellow", label=f"Flower {k + 1}")
        t.region(f"centre_{k + 1}", circle(x, y, 40), "orange", label=f"Middle {k + 1}")
    t.region("leaf", lens((500, 920), -110, 260, 110), "green")
    return t


def forget_me_not():
    t = Template("forget_me_not", "Forget-me-nots", CAT)
    _ground(t)
    t.region("stems", union(band([(500, 930), (300, 400)], 22), band([(500, 930), (500, 300)], 22),
                            band([(500, 930), (700, 420)], 22)), "green")
    for k, (x, y) in enumerate(((300, 360), (500, 260), (700, 380))):
        t.region(f"flower_{k + 1}", union(*[circle(x + 70 * math.cos(math.radians(a)), y + 70 * math.sin(math.radians(a)),
                                                    58) for a in range(-90, 270, 72)]), "skyblue", label=f"Flower {k + 1}")
        t.region(f"centre_{k + 1}", circle(x, y, 32), "yellow", label=f"Middle {k + 1}")
    return t


def holly():
    t = Template("holly", "Holly", CAT)
    def holly_leaf(base, angle):
        pts = []
        for i in range(9):
            x = i * 40
            w = 70 * math.sin(math.pi * i / 8) + (18 if 0 < i < 8 else 0)
            pts.append((x, -w if i % 2 else -w * 0.6))
        pts += [(x, -y) for x, y in reversed(pts)]
        g = poly(pts, 6)
        g = affinity.rotate(g, angle, origin=(0, 0))
        return affinity.translate(g, *base)
    t.region("leaf_1", holly_leaf((480, 520), -160), "green", label="Left leaf")
    t.region("leaf_2", holly_leaf((520, 520), -20), "green", label="Right leaf")
    t.region("leaf_3", holly_leaf((500, 560), 90), "green", label="Bottom leaf")
    for i, (x, y) in enumerate(((440, 470), (560, 470), (500, 400))):
        t.region(f"berry_{i + 1}", circle(x, y, 70), "red", label=f"Berry {i + 1}")
        t.dot(x - 20, y - 22, 12, "#FFFFFF")
    return t


def fern():
    t = Template("fern", "Fern", CAT)
    t.region("pot", poly([(350, 780), (650, 780), (610, 960), (390, 960)], 20), "orange")
    t.region("stem", band([(500, 790), (520, 500), (480, 160)], 22), "green")
    leaves = []
    for i in range(7):
        y = 700 - i * 75
        size = 220 - i * 22
        leaves.append(lens((500, y), -160, size, 60))
        leaves.append(lens((500, y), -20, size, 60))
    t.region("left_fronds", union(*leaves[0::2]), "green", label="Left fronds")
    t.region("right_fronds", union(*leaves[1::2]), "lightgreen", label="Right fronds")
    t.region("pot_rim", rect(330, 760, 340, 50, 18), "orange", label="Pot rim")
    return t


def bamboo():
    t = Template("bamboo", "Bamboo", CAT)
    for i, (x, top) in enumerate(((300, 120), (500, 200), (700, 140))):
        t.region(f"stalk_{i + 1}", rect(x - 45, top, 90, 940 - top, 30), "lightgreen", label=f"Stalk {i + 1}")
        for y in range(top + 160, 900, 180):
            t.line([(x - 45, y), (x + 45, y)], 10, smooth=False)
    t.region("leaf_1", lens((345, 300), -30, 200, 60), "green", label="Leaf 1")
    t.region("leaf_2", lens((545, 420), -20, 180, 60), "green", label="Leaf 2")
    t.region("leaf_3", lens((655, 330), -160, 200, 60), "green", label="Leaf 3")
    t.region("leaf_4", lens((255, 560), -160, 180, 60), "green", label="Leaf 4")
    t.region("ground", ellipse(500, 960, 460, 50), "brown")
    return t


def bonsai():
    t = Template("bonsai", "Bonsai Tree", CAT)
    t.region("tray", rect(240, 800, 520, 110, 20), "blue", label="Pot")
    t.region("soil", ellipse(500, 800, 240, 30), "brown")
    t.region("trunk", band([(480, 800), (440, 650), (560, 520), (480, 380)], 60), "brown")
    t.region("cloud_1", ellipse(330, 480, 150, 90), "green", label="Leaves 1")
    t.region("cloud_2", ellipse(660, 420, 150, 90), "green", label="Leaves 2")
    t.region("cloud_3", ellipse(480, 280, 170, 100), "lightgreen", label="Leaves 3")
    return t


def maple_leaf():
    t = Template("maple_leaf", "Maple Leaf", CAT)
    pts = [(500, 120), (560, 280), (660, 230), (640, 360), (820, 330), (770, 440), (880, 470), (700, 600),
           (720, 680), (520, 640), (520, 860), (480, 860), (480, 640), (280, 680), (300, 600), (120, 470), (230, 440),
           (180, 330), (360, 360), (340, 230), (440, 280)]
    leaf = poly(pts, 12)
    t.region("leaf", leaf, "red")
    t.region("left_half", leaf.intersection(rect(0, 0, 500, 1000)), "orange", label="Left half")
    t.region("stem", band([(500, 640), (500, 940)], 30), "brown")
    t.region("ladybug", circle(640, 420, 50), "red")
    t.region("ladybug_head", circle(640, 370, 26), "black", label="Ladybug head")
    t.line([(500, 200), (500, 640)], 8)
    t.line([(500, 520), (300, 420)], 7)
    t.line([(500, 520), (700, 420)], 7)
    return t


def _tree(t, crown, crown_colour, trunk_colour="brown", trunk=(450, 560, 100, 340)):
    t.region("trunk", rect(*trunk, 20), trunk_colour)
    t.region("leaves", crown, crown_colour)


def oak_tree():
    t = Template("oak_tree", "Oak Tree", CAT)
    _ground(t)
    crown = union(*[circle(500 + 230 * math.cos(math.radians(a)), 380 + 170 * math.sin(math.radians(a)), 150)
                    for a in range(0, 360, 45)], circle(500, 380, 230))
    _tree(t, crown, "green")
    for i, (x, y) in enumerate(((380, 320), (620, 360), (500, 480))):
        t.region(f"acorn_{i + 1}", union(ellipse(x, y + 20, 34, 40), ellipse(x, y - 10, 42, 24)), "brown",
                 label=f"Acorn {i + 1}")
    t.region("hole", ellipse(500, 700, 30, 44), "black", label="Tree hole")
    return t


def willow_tree():
    t = Template("willow_tree", "Willow Tree", CAT)
    t.region("pond", ellipse(500, 920, 460, 70), "skyblue")
    t.region("trunk", poly([(450, 900), (550, 900), (530, 400), (470, 400)], 20), "brown")
    t.region("top", ellipse(500, 300, 320, 180), "green", label="Treetop")
    for i, x in enumerate((250, 380, 620, 750)):
        t.region(f"branch_{i + 1}", band([(x, 330), (x + (20 if x < 500 else -20), 600), (x, 780)], 70), "lightgreen",
                 label=f"Hanging branch {i + 1}")
    return t


def apple_tree():
    t = Template("apple_tree", "Apple Tree", CAT)
    _ground(t)
    crown = union(*[circle(500 + 220 * math.cos(math.radians(a)), 370 + 170 * math.sin(math.radians(a)), 150)
                    for a in range(0, 360, 60)], circle(500, 370, 220))
    _tree(t, crown, "green")
    for i, (x, y) in enumerate(((360, 300), (640, 300), (500, 420), (380, 470), (620, 480))):
        t.region(f"apple_{i + 1}", circle(x, y, 44), "red", label=f"Apple {i + 1}")
    t.region("basket", poly([(650, 820), (880, 820), (850, 930), (680, 930)], 14), "brown")
    return t


def rake():
    t = Template("rake", "Rake", CAT)
    t.region("handle", band([(500, 80), (500, 650)], 40, smooth=False), "brown")
    t.region("head", rect(250, 640, 500, 60, 20), "grey")
    teeth = union(*[rect(270 + i * 64, 690, 30, 150, 12) for i in range(8)])
    t.region("teeth", teeth, "grey")
    t.region("grip", rect(475, 80, 50, 120, 20), "red")
    for i, (x, y, c) in enumerate(((180, 900, "orange"), (800, 910, "red"), (500, 930, "yellow"))):
        t.region(f"leaf_{i + 1}", lens((x - 70, y), -10, 150, 70), c, label=f"Fallen leaf {i + 1}")
    return t


def trowel():
    t = Template("trowel", "Trowel", CAT)
    t.region("handle", rect(440, 80, 120, 300, 50), "green")
    t.region("neck", rect(480, 370, 40, 100, 10), "grey")
    blade = poly([(340, 460), (660, 460), (500, 900)], 60)
    t.region("blade", blade, "grey")
    t.region("shine", lens((420, 500), 70, 260, 50), "white")
    t.region("soil", ellipse(500, 930, 300, 50), "brown")
    t.region("worm", band([(150, 920), (220, 880), (290, 920)], 34), "pink")
    t.line([(500, 520), (500, 820)], 8)
    return t


def garden_hose():
    t = Template("garden_hose", "Garden Hose", CAT)
    t.region("reel", circle(380, 480, 280), "green", label="Hose reel")
    t.region("reel_middle", circle(380, 480, 120), "lightgreen", label="Reel middle")
    t.region("hub", circle(380, 480, 50), "yellow")
    t.region("hose", band([(600, 640), (720, 780), (860, 740), (880, 600)], 40), "green")
    t.region("nozzle", rect(850, 470, 60, 140, 16), "yellow")
    for a in range(0, 360, 30):
        r = math.radians(a)
        t.arc(380, 480, 200, a, a + 20)
    t.line([(860, 450), (830, 360)], 9)
    t.line([(890, 450), (900, 350)], 9)
    t.line([(920, 450), (960, 370)], 9)
    return t


def flower_basket():
    t = Template("flower_basket", "Flower Basket", CAT)
    t.region("handle", band([(200, 560), (240, 260), (500, 160), (760, 260), (800, 560)], 40), "brown")
    for i, (x, y, c) in enumerate(((300, 470, "pink"), (500, 420, "red"), (700, 470, "purple"))):
        t.region(f"flower_{i + 1}", union(*[circle(x + 70 * math.cos(math.radians(a)), y + 70 * math.sin(math.radians(a)),
                                                    60) for a in range(-90, 270, 72)]), c, label=f"Flower {i + 1}")
        t.region(f"centre_{i + 1}", circle(x, y, 30), "yellow", label=f"Middle {i + 1}")
    t.region("basket", poly([(140, 560), (860, 560), (760, 900), (240, 900)], 30), "brown")
    t.region("bow", union(ellipse(440, 620, 70, 40, 20), ellipse(560, 620, 70, 40, -20), circle(500, 620, 30)), "pink")
    t.line([(260, 720), (740, 720)], 8, smooth=False)
    t.line([(290, 820), (710, 820)], 8, smooth=False)
    return t


def garden_gate():
    t = Template("garden_gate", "Garden Gate", CAT)
    _ground(t)
    t.region("post_left", rect(140, 260, 80, 660, 16), "brown", label="Left post")
    t.region("post_right", rect(780, 260, 80, 660, 16), "brown", label="Right post")
    t.region("arch", annulus(500, 460, 360, 290).intersection(halfplane_above(460)), "white")
    t.region("gate_left", rect(230, 480, 260, 400, 10), "white", label="Left gate")
    t.region("gate_right", rect(510, 480, 260, 400, 10), "white", label="Right gate")
    for i, (x, y) in enumerate(((240, 150), (500, 100), (760, 150))):
        t.region(f"rose_{i + 1}", circle(x, y + 60, 50), "red", label=f"Rose {i + 1}")
    for x in (300, 400, 600, 700):
        t.line([(x, 500), (x, 860)], 8, smooth=False)
    return t


def picket_fence():
    t = Template("picket_fence", "Picket Fence", CAT)
    t.region("sky", rect(0, 100, 1000, 500), "skyblue")
    t.region("rail", rect(60, 520, 880, 50), "white", label="Top rail")
    t.region("rail_2", rect(60, 720, 880, 50), "white", label="Bottom rail")
    for i in range(5):
        x = 90 + i * 175
        t.region(f"picket_{i + 1}", poly([(x, 880), (x, 400), (x + 50, 330), (x + 100, 400), (x + 100, 880)], 6),
                 "white", label=f"Picket {i + 1}")
    _ground(t)
    t.region("sun", circle(820, 200, 70), "yellow")
    return t


def greenhouse():
    t = Template("greenhouse", "Greenhouse", CAT)
    _ground(t)
    t.region("house", poly([(150, 900), (150, 450), (500, 180), (850, 450), (850, 900)], 10), "skyblue")
    t.region("door", rect(420, 640, 160, 260, 10), "white")
    for i, x in enumerate((210, 640)):
        t.region(f"plant_{i + 1}", union(rect(x + 40, 760, 70, 120, 10), circle(x + 75, 720, 70)), "green",
                 label=f"Plant {i + 1}")
    t.region("flower_pot", rect(260, 830, 60, 70, 10), "orange", label="Flower pot")
    t.line([(150, 600), (850, 600)], 9, smooth=False)
    t.line([(330, 310), (330, 900)], 9, smooth=False)
    t.line([(670, 310), (670, 900)], 9, smooth=False)
    t.line([(500, 180), (500, 640)], 9, smooth=False)
    return t


def seed_packet():
    t = Template("seed_packet", "Seed Packet", CAT)
    t.region("packet", rect(240, 140, 420, 600, 20), "white")
    t.region("top_fold", rect(240, 140, 420, 80, 20).intersection(halfplane_below(140)), "green", label="Top fold")
    t.region("flower", union(*[circle(450 + 70 * math.cos(math.radians(a)), 400 + 70 * math.sin(math.radians(a)), 55)
                               for a in range(-90, 270, 60)]), "red")
    t.region("centre", circle(450, 400, 34), "yellow", label="Flower middle")
    t.region("label", rect(290, 560, 320, 120, 16), "yellow")
    t.region("seeds", union(*[ellipse(x, y, 30, 20, 20) for x, y in ((720, 820), (790, 880), (690, 900),
                                                                    (820, 790))]), "brown")
    t.region("soil", ellipse(400, 920, 260, 50), "brown")
    t.line([(330, 600), (570, 600)], 8, smooth=False)
    t.line([(330, 640), (500, 640)], 8, smooth=False)
    return t


def hanging_basket():
    t = Template("hanging_basket", "Hanging Basket", CAT)
    t.region("hook", annulus(500, 100, 50, 24), "grey")
    t.region("chains", union(band([(280, 520), (500, 140)], 14, smooth=False),
                             band([(720, 520), (500, 140)], 14, smooth=False)), "grey")
    t.region("vines", union(band([(300, 600), (260, 780), (300, 900)], 30), band([(700, 600), (740, 780), (700, 900)],
                                                                                30)), "green")
    t.region("basket", circle(500, 520, 260).intersection(halfplane_below(540)), "brown")
    t.region("flower_1", circle(380, 460, 90), "pink", label="Left flower")
    t.region("flower_2", circle(620, 460, 90), "purple", label="Right flower")
    t.region("flower_3", circle(500, 420, 100), "red", label="Middle flower")
    t.region("leaves", union(lens((500, 520), 160, 220, 80), lens((500, 520), 20, 220, 80)), "green")
    return t


def garden_gloves():
    t = Template("garden_gloves", "Garden Gloves", CAT)
    def glove(cx, rot):
        g = union(rect(cx - 110, 380, 220, 330, 60), *[rect(cx - 105 + i * 55, 220 + abs(i - 1.5) * 30, 50, 220, 25)
                                                       for i in range(4)],
                  ellipse(cx - 140, 520, 50, 110, 30))
        return affinity.rotate(g, rot, origin=(cx, 600))
    t.region("left_glove", glove(320, -12), "green", label="Left glove")
    t.region("left_cuff", affinity.rotate(rect(200, 680, 240, 120, 20), -12, origin=(320, 600)), "yellow",
             label="Left cuff")
    t.region("right_glove", glove(680, 12), "pink", label="Right glove")
    t.region("right_cuff", affinity.rotate(rect(560, 680, 240, 120, 20), 12, origin=(680, 600)), "yellow",
             label="Right cuff")
    t.region("flower_pot", poly([(420, 840), (580, 840), (560, 960), (440, 960)], 12), "orange")
    return t


def pinecone():
    t = Template("pinecone", "Pinecone", CAT)
    t.region("needles", union(lens((500, 200), -140, 200, 40), lens((500, 200), -40, 200, 40),
                              lens((500, 200), -90, 180, 40)), "green", label="Pine needles")
    for i in range(6):
        y = 280 + i * 105
        w = 120 + 120 * math.sin(math.pi * (i + 0.6) / 6.6)
        t.region(f"scales_{i + 1}", union(*[ellipse(500 + dx, y, 70, 60) for dx in
                                            [d for d in (-w * 0.6, 0, w * 0.6)]]), "brown" if i % 2 else "orange",
                 label=f"Scales {i + 1}")
    t.region("stem", rect(475, 180, 50, 80, 14), "brown")
    return t


def bird_bath():
    t = Template("bird_bath", "Bird Bath", CAT)
    _ground(t)
    t.region("base", poly([(380, 920), (620, 920), (560, 840), (440, 840)], 10), "grey")
    t.region("pillar", rect(450, 520, 100, 330, 20), "grey")
    t.region("bowl", ellipse(500, 500, 330, 90).intersection(halfplane_below(470)), "grey")
    t.region("water", ellipse(500, 470, 300, 50), "skyblue")
    t.region("bird", union(ellipse(380, 380, 80, 55), circle(330, 320, 45)), "blue")
    t.region("wing", ellipse(400, 380, 50, 30, -15), "skyblue")
    t.region("beak", poly([(300, 295), (220, 325), (300, 350)], 6), "orange")
    t.eye(320, 312, 9)
    return t


def garden_pond():
    t = Template("garden_pond", "Garden Pond", CAT)
    t.region("grass", rect(0, 300, 1000, 650), "lightgreen")
    t.region("rocks", ellipse(500, 640, 440, 260), "grey")
    t.region("pond", ellipse(500, 640, 380, 210), "skyblue")
    t.region("lily_pad", circle(380, 640, 90).difference(poly([(380, 640), (470, 600), (470, 680)])), "green")
    t.region("lily", star(380, 630, 50, 26, n=6, r=8), "pink")
    t.region("fish", union(ellipse(620, 700, 70, 40), poly([(680, 700), (730, 660), (730, 740)])), "orange")
    t.region("reeds", union(band([(800, 470), (820, 220)], 22), band([(840, 470), (880, 260)], 22)), "green")
    t.region("cattail", union(ellipse(820, 240, 24, 60), ellipse(880, 280, 24, 60)), "brown")
    t.eye(600, 690, 10)
    return t


def flower_arch():
    t = Template("flower_arch", "Flower Arch", CAT)
    _ground(t)
    t.region("path", poly([(420, 930), (580, 930), (540, 620), (460, 620)], 10), "peach")
    arch = annulus(500, 520, 360, 290).intersection(halfplane_above(520))
    t.region("arch", union(arch, rect(140, 510, 70, 410), rect(790, 510, 70, 410)), "white")
    flowers = [(160, 520), (200, 360), (300, 240), (500, 170), (700, 240), (800, 360), (840, 520)]
    for i, (x, y) in enumerate(flowers):
        t.region(f"flower_{i + 1}", circle(x, y, 50), "pink" if i % 2 else "red", label=f"Flower {i + 1}")
    return t


def vase():
    t = Template("vase", "Flower Vase", CAT)
    t.region("table", rect(60, 860, 880, 100, 16), "brown")
    t.region("stems", union(band([(500, 640), (360, 340)], 20), band([(500, 640), (500, 280)], 20),
                            band([(500, 640), (640, 340)], 20)), "green")
    t.region("flower_1", union(*[circle(360 + 60 * math.cos(math.radians(a)), 300 + 60 * math.sin(math.radians(a)),
                                        50) for a in range(-90, 270, 72)]), "red", label="Left flower")
    t.region("flower_2", union(*[circle(500 + 65 * math.cos(math.radians(a)), 220 + 65 * math.sin(math.radians(a)),
                                        55) for a in range(-90, 270, 72)]), "yellow", label="Middle flower")
    t.region("flower_3", union(*[circle(640 + 60 * math.cos(math.radians(a)), 300 + 60 * math.sin(math.radians(a)),
                                        50) for a in range(-90, 270, 72)]), "purple", label="Right flower")
    t.region("vase", union(ellipse(500, 730, 170, 150), rect(430, 560, 140, 100, 20)), "skyblue")
    t.region("stripe", rect(320, 700, 360, 60).intersection(ellipse(500, 730, 170, 150)), "blue")
    return t


def aloe():
    t = Template("aloe", "Aloe Plant", CAT)
    t.region("pot", poly([(320, 720), (680, 720), (630, 950), (370, 950)], 20), "orange")
    t.region("pot_rim", rect(300, 690, 400, 60, 20), "orange", label="Pot rim")
    for i, (a, l) in enumerate(((-150, 300), (-120, 380), (-90, 420), (-60, 380), (-30, 300))):
        t.region(f"leaf_{i + 1}", lens((500, 700), a, l, 90), "green" if i % 2 else "lightgreen", label=f"Leaf {i + 1}")
    return t


def succulent():
    t = Template("succulent", "Succulent", CAT)
    t.region("pot", rect(300, 640, 400, 300, 40), "pink")
    t.region("band", rect(300, 700, 400, 50), "white", label="Pot stripe")
    t.region("outer", union(*[petal((500, 560), a, 220, 120) for a in range(-180, 1, 30)]), "green",
             label="Outer leaves")
    t.region("middle", union(*[petal((500, 560), a, 150, 100) for a in range(-165, -14, 30)]), "lightgreen",
             label="Middle leaves")
    t.region("inner", union(*[petal((500, 560), a, 90, 80) for a in (-135, -90, -45)]), "teal", label="Inner leaves")
    t.eyes(500, 790, 100, 18)
    t.smile(500, 840, 50, 16)
    return t


def snowdrop():
    t = Template("snowdrop", "Snowdrops", CAT)
    t.region("snow", ellipse(500, 940, 470, 70), "white")
    for k, x in enumerate((340, 660)):
        t.region(f"stem_{k + 1}", band([(x, 920), (x, 300), (x + 60, 250), (x + 90, 300)], 22), "green",
                 label=f"Stem {k + 1}")
        t.region(f"leaf_{k + 1}", lens((x, 920), -100 if k else -80, 360, 70), "green", label=f"Leaf {k + 1}")
        t.region(f"cap_{k + 1}", ellipse(x + 90, 320, 30, 26), "lightgreen", label=f"Cap {k + 1}")
        t.region(f"flower_{k + 1}", union(petal((x + 90, 340), 100, 180, 80), petal((x + 90, 340), 80, 180, 80),
                                          petal((x + 90, 340), 90, 160, 70)), "white", label=f"Flower {k + 1}")
    return t


def hyacinth():
    t = Template("hyacinth", "Hyacinth", CAT)
    t.region("pot", poly([(330, 760), (670, 760), (620, 960), (380, 960)], 20), "skyblue")
    t.region("leaves", union(lens((500, 780), -120, 300, 80), lens((500, 780), -60, 300, 80)), "green")
    t.region("stem", rect(475, 580, 50, 200, 14), "green")
    t.region("flowers", union(*[star(500 + dx, y, 52, 30, n=6, r=8) for y in range(220, 600, 70)
                                for dx in (-80, 0, 80) if not (y < 260 and dx)]), "purple")
    t.region("pot_rim", rect(310, 730, 380, 60, 20), "skyblue", label="Pot rim")
    return t


def gerbera():
    t = Template("gerbera", "Gerbera", CAT)
    _stem(t, (500, 580))
    _ring_flower(t, 500, 380, 10, 220, 85, "orange", 90, "brown", alt="yellow")
    t.region("ring", annulus(500, 380, 90, 55), "yellow", label="Middle ring")
    return t


def cornflower():
    t = Template("cornflower", "Cornflower", CAT)
    _stem(t, (500, 580))
    t.region("calyx", ellipse(500, 560, 60, 50), "green")
    pts = []
    for i in range(40):
        a = math.radians(i * 9)
        r = 230 if i % 2 == 0 else 170
        pts.append((500 + r * math.cos(a), 380 + r * math.sin(a)))
    t.region("petals", poly(pts, 6), "blue")
    t.region("centre", circle(500, 380, 80), "purple", label="Middle")
    return t


def rose_bush():
    t = Template("rose_bush", "Rose Bush", CAT)
    _ground(t)
    t.region("bush", union(*[circle(500 + 250 * math.cos(math.radians(a)), 560 + 180 * math.sin(math.radians(a)), 170)
                             for a in range(180, 361, 45)], circle(500, 600, 270)), "green")
    for i, (x, y) in enumerate(((330, 450), (500, 380), (670, 450), (400, 640), (600, 640))):
        t.region(f"rose_{i + 1}", circle(x, y, 60), "red" if i % 2 == 0 else "pink", label=f"Rose {i + 1}")
        t.arc(x, y, 30, 180, 450, 7)
    return t


TEMPLATES = [
    orchid, hibiscus, iris, marigold, pansy, peony, carnation, daffodil, violet, morning_glory,
    lily, magnolia, zinnia, aster, chrysanthemum, petunia, foxglove, camellia, buttercup, forget_me_not,
    holly, fern, bamboo, bonsai, maple_leaf, oak_tree, willow_tree, apple_tree, rake, trowel,
    garden_hose, flower_basket, garden_gate, picket_fence, greenhouse, seed_packet, hanging_basket, garden_gloves,
    pinecone, bird_bath, garden_pond, flower_arch, vase, aloe, succulent, snowdrop, hyacinth, gerbera, cornflower,
    rose_bush,
]
