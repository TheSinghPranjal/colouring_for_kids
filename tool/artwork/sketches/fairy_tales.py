"""Fairy Tales: castles, fairies and storybook magic."""

import math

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
    mirror,
    petal,
    poly,
    rect,
    rounded,
    star,
    teardrop,
    union,
)
from sketches.kit import clipped_lines, face, hbands, rot_pts, rotated, sectors, vbands, wave_strip, wavy

CAT = "fairy_tales"


def _heart(cx, cy, s):
    return union(circle(cx - 0.5 * s, cy, 0.55 * s), circle(cx + 0.5 * s, cy, 0.55 * s),
                 poly([(cx - 1.0 * s, cy + 0.2 * s), (cx + 1.0 * s, cy + 0.2 * s), (cx, cy + 1.25 * s)], 6))


def _crown(cx, cy, w):
    h = w * 0.6
    return poly([(cx - w / 2, cy), (cx - w / 2, cy - h), (cx - w / 4, cy - h * 0.45), (cx, cy - h * 1.05), (cx + w / 4, cy - h * 0.45),
                 (cx + w / 2, cy - h), (cx + w / 2, cy)], w * 0.06)


def _cloud(cx, cy, s):
    return union(circle(cx - 0.9 * s, cy + 0.2 * s, 0.6 * s), circle(cx, cy - 0.2 * s, 0.85 * s), circle(cx + 0.9 * s, cy + 0.2 * s, 0.6 * s),
                 rect(cx - 0.9 * s, cy + 0.1 * s, 1.8 * s, 0.7 * s, 0.3 * s))


def fairy():
    t = Template("fairy", "Fairy", CAT)
    for i, (a, l, w) in enumerate([(-150, 290, 160), (-30, 290, 160), (165, 260, 120), (15, 260, 120)]):
        t.region(f"wing_{i + 1}", petal((500, 460), a, l, w), "skyblue" if i < 2 else "purple", label=f"Wing {i + 1}")
    t.region("hair", union(circle(500, 230, 135), ellipse(500, 330, 140, 110)), "yellow")
    t.region("dress", poly([(420, 400), (580, 400), (700, 790), (300, 790)], 30), "pink")
    t.region("arm_left", band([(430, 440), (340, 560)], 44), "peach", label="Left arm")
    t.region("arm_right", band([(570, 440), (660, 360)], 44), "peach", label="Right arm")
    t.region("wand", band([(660, 360), (760, 200)], 24, smooth=False), "brown")
    t.region("wand_star", star(780, 170, 70), "yellow", label="Wand star")
    t.region("leg_left", rect(430, 780, 50, 120, 22), "peach", label="Left leg")
    t.region("leg_right", rect(520, 780, 50, 120, 22), "peach", label="Right leg")
    t.region("face", circle(500, 260, 100), "peach")
    t.region("flower", star(420, 170, 40, n=5, r_in=24), "pink")
    face(t, 500, 250, 0.8)
    return t


def mermaid():
    t = Template("mermaid", "Mermaid", CAT)
    t.region("hair", union(circle(460, 220, 140), ellipse(400, 420, 120, 230)), "red")
    t.region("fin_1", lens((690, 820), -40, 200, 100), "teal", label="Tail fin 1")
    t.region("fin_2", lens((690, 820), 30, 200, 100), "teal", label="Tail fin 2")
    t.region("tail", band([(470, 440), (500, 620), (580, 760), (690, 820)], 150), "teal")
    t.region("scales", band([(490, 600), (520, 680)], 120).intersection(band([(470, 440), (500, 620), (580, 760), (690, 820)], 150)), "lightgreen")
    t.region("body", ellipse(480, 420, 90, 110), "peach")
    t.region("top", union(circle(445, 410, 40), circle(515, 410, 40)), "purple", label="Shell top")
    t.region("arm", band([(540, 400), (620, 470), (660, 420)], 40), "peach")
    t.region("face", circle(480, 240, 95), "peach")
    t.region("starfish", star(390, 150, 45, r_in=22), "yellow")
    t.region("bubble_1", circle(760, 220, 40), "white", label="Bubble 1")
    t.region("bubble_2", circle(820, 330, 30), "white", label="Bubble 2")
    face(t, 490, 230, 0.75)
    return t


def fairy_castle():
    t = Template("fairy_castle", "Fairy Castle", CAT)
    for i, (x, w, top) in enumerate([(130, 160, 400), (710, 160, 400), (400, 200, 250)]):
        k = i + 1
        t.region(f"flag_{k}", poly([(x + w / 2, top - 260), (x + w / 2 + 90, top - 230), (x + w / 2, top - 200)], 8), "pink", label=f"Flag {k}")
        t.region(f"roof_{k}", poly([(x - 20, top), (x + w / 2, top - 210), (x + w + 20, top)], 16), "purple", label=f"Tower {k} roof")
        t.region(f"tower_{k}", rect(x, top - 10, w, 880 - top + 10, 10), "pink", label=f"Tower {k}")
        t.region(f"window_{k}", union(rect(x + w / 2 - 30, top + 60, 60, 80), circle(x + w / 2, top + 60, 30)), "skyblue", label=f"Tower {k} window")
    t.region("wall", rect(260, 560, 480, 320), "pink")
    t.region("door", union(rect(430, 720, 140, 160), circle(500, 720, 70)), "brown")
    t.region("heart", _heart(500, 620, 40), "red")
    return t


def glass_slipper():
    t = Template("glass_slipper", "Glass Slipper", CAT)
    t.region("cushion", rect(120, 700, 760, 160, 70), "red")
    t.region("tassel_1", circle(140, 860, 40), "yellow", label="Tassel 1")
    t.region("tassel_2", circle(860, 860, 40), "yellow", label="Tassel 2")
    t.region("heel", poly([(230, 520), (300, 540), (290, 760), (250, 760)], 12), "skyblue")
    shoe = blob([(230, 470), (320, 430), (420, 540), (600, 600), (790, 630), (830, 690), (760, 720), (560, 700), (380, 640), (250, 580)])
    t.region("shoe", shoe, "skyblue")
    t.region("inside", ellipse(330, 500, 75, 34, 30), "white")
    t.region("bow", union(lens((660, 610), 160, 90, 50), lens((660, 610), 20, 90, 50), circle(660, 610, 24)), "pink")
    for i, (x, y, r) in enumerate([(320, 250, 60), (700, 300, 55), (520, 170, 55)]):
        t.region(f"sparkle_{i + 1}", star(x, y, r, n=4, r_in=r * 0.35), "yellow", label=f"Sparkle {i + 1}")
    return t


def pumpkin_carriage():
    t = Template("pumpkin_carriage", "Pumpkin Coach", CAT)
    for i, x in enumerate((260, 740)):
        t.region(f"wheel_{i + 1}", circle(x, 780, 120), "yellow", label=f"Wheel {i + 1}")
        t.region(f"hub_{i + 1}", circle(x, 780, 40), "orange", label=f"Wheel {i + 1} middle")
    body = ellipse(500, 520, 340, 280)
    for i, part in enumerate(vbands(body, [300, 420, 580, 700])):
        t.region(f"rib_{i + 1}", part, "orange", label=f"Pumpkin part {i + 1}")
    t.region("window", union(rect(420, 400, 160, 140), circle(500, 400, 80)), "skyblue")
    t.region("stem", band([(500, 250), (510, 180), (560, 150)], 50), "green")
    t.region("crown", _crown(500, 250, 160).difference(band([(500, 250), (510, 180), (560, 150)], 50)), "yellow")
    t.region("step", rect(440, 780, 120, 60, 16), "brown")
    return t


def magic_mirror():
    t = Template("magic_mirror", "Magic Mirror", CAT)
    t.region("crown", _crown(500, 190, 220), "yellow")
    t.region("frame", wavy(500, 520, 300, 0.05, 14, ry=360), "yellow")
    t.region("glass", ellipse(500, 520, 230, 290), "skyblue")
    t.region("shine", lens((370, 400), -60, 160, 46), "white")
    t.region("gem_left", circle(200, 520, 40), "red", label="Left gem")
    t.region("gem_right", circle(800, 520, 40), "red", label="Right gem")
    t.region("gem_bottom", circle(500, 890, 40), "purple", label="Bottom gem")
    face(t, 520, 560, 1.4)
    return t


def frog_prince():
    t = Template("frog_prince", "Frog Prince", CAT)
    t.region("lily_pad", ellipse(500, 870, 420, 90).difference(poly([(500, 870), (440, 960), (560, 960)])), "lightgreen")
    t.region("leg_left", ellipse(300, 760, 130, 70), "green", label="Left leg")
    t.region("leg_right", ellipse(700, 760, 130, 70), "green", label="Right leg")
    t.region("body", ellipse(500, 640, 230, 200), "green")
    t.region("belly", ellipse(500, 690, 140, 130), "yellow")
    t.region("eye_left", circle(400, 360, 80), "green", label="Left eye bump")
    t.region("eye_right", circle(600, 360, 80), "green", label="Right eye bump")
    t.region("head", ellipse(500, 470, 230, 140), "green")
    t.region("crown", _crown(500, 300, 150), "yellow")
    t.region("cheek_left", circle(350, 500, 34), "pink", label="Left cheek")
    t.region("cheek_right", circle(650, 500, 34), "pink", label="Right cheek")
    t.eye(400, 360, 26)
    t.eye(600, 360, 26)
    t.smile(500, 500, 140, 40)
    return t


def genie_lamp():
    t = Template("genie_lamp", "Magic Lamp", CAT)
    t.region("smoke", union(circle(760, 280, 90), circle(660, 200, 70), circle(800, 160, 60), band([(700, 500), (760, 380), (740, 300)], 60)), "skyblue")
    t.region("handle", annulus(220, 560, 110, 65).intersection(rect(100, 400, 150, 320)), "yellow")
    t.region("spout", poly([(620, 580), (800, 480), (840, 500), (690, 650)], 24), "yellow")
    t.region("body", ellipse(450, 600, 260, 140), "yellow")
    t.region("lid", ellipse(450, 460, 130, 50), "orange")
    t.region("knob", teardrop(450, 400, 34), "orange")
    t.region("base", rect(340, 720, 220, 70, 24), "orange")
    t.region("gem", circle(450, 600, 50), "red")
    for i, (x, y) in enumerate([(200, 240), (360, 160)]):
        t.region(f"star_{i + 1}", star(x, y, 50), "yellow", label=f"Star {i + 1}")
    return t


def treasure_map():
    t = Template("treasure_map", "Treasure Map", CAT)
    t.region("roll_top", rect(140, 120, 720, 90, 45), "orange", label="Top roll")
    t.region("map", rect(170, 160, 660, 680), "peach")
    t.region("roll_bottom", rect(140, 790, 720, 90, 45), "orange", label="Bottom roll")
    t.region("island", blob([(280, 480), (380, 320), (560, 300), (720, 400), (700, 600), (520, 700), (330, 660)]), "yellow")
    t.region("tree", union(lens((420, 420), -150, 100, 50), lens((420, 420), -30, 100, 50)), "green")
    t.region("compass", star(740, 700, 70, n=4, r_in=24), "red")
    t.line([(330, 600), (390, 560), (450, 560), (500, 520), (560, 500)], 10)
    t.line([(580, 440), (640, 500)], 16, smooth=False)
    t.line([(640, 440), (580, 500)], 16, smooth=False)
    return t


def flying_carpet():
    t = Template("flying_carpet", "Flying Carpet", CAT)
    t.region("cloud_1", _cloud(220, 200, 80), "white", label="Cloud 1")
    t.region("cloud_2", _cloud(780, 260, 70), "white", label="Cloud 2")
    carpet = rounded(wave_strip(120, 880, 500, 740, 45, 1.5), 20)
    t.region("carpet", carpet, "red")
    t.region("border", carpet.difference(carpet.buffer(-40)), "yellow")
    t.region("diamond", poly([(500, 520), (620, 630), (500, 740), (380, 630)], 14), "blue")
    t.region("star", star(500, 630, 50), "yellow")
    for y in (540, 620, 700):
        t.line([(120, y), (70, y + 10)], 10, smooth=False)
        t.line([(880, y + 10), (930, y)], 10, smooth=False)
    return t


def beanstalk():
    t = Template("beanstalk", "Beanstalk", CAT)
    t.region("cloud", _cloud(500, 170, 130), "white")
    t.region("castle", union(rect(440, 50, 120, 120, 10), rect(430, 30, 30, 40), rect(540, 30, 30, 40)), "grey")
    t.region("stalk", band([(480, 950), (560, 760), (430, 560), (560, 380), (500, 240)], 70), "green")
    for i, (x, y, a) in enumerate([(520, 840, -20), (480, 700, 200), (500, 560, -30), (520, 440, 190), (530, 320, -40), (460, 640, -10)]):
        t.region(f"leaf_{i + 1}", lens((x, y), a, 190, 90), "lightgreen", label=f"Leaf {i + 1}")
    t.region("ground", ellipse(500, 950, 400, 60), "brown")
    return t


def gingerbread_house():
    t = Template("gingerbread_house", "Gingerbread House", CAT)
    t.region("chimney", rect(620, 180, 80, 160, 10), "brown")
    t.region("walls", rect(220, 470, 560, 400, 16), "brown")
    roof = poly([(160, 500), (500, 180), (840, 500)], 20)
    t.region("roof", roof, "brown")
    t.region("icing", union(*[circle(180 + 80 * k, 500, 44) for k in range(9)]).intersection(halfplane_below(470)).union(rect(160, 460, 680, 40, 20)), "white")
    t.region("door", union(rect(430, 680, 140, 190), circle(500, 680, 70)), "pink")
    t.region("window_left", rect(270, 560, 120, 110, 20), "yellow", label="Left window")
    t.region("window_right", rect(610, 560, 120, 110, 20), "yellow", label="Right window")
    t.region("gumdrop_1", ellipse(380, 360, 45, 40), "red", label="Sweet 1")
    t.region("gumdrop_2", ellipse(500, 300, 45, 40), "green", label="Sweet 2")
    t.region("gumdrop_3", ellipse(620, 400, 45, 40), "purple", label="Sweet 3")
    t.region("lollipop", union(circle(130, 700, 70), rect(115, 760, 30, 160, 10)), "pink")
    return t


def golden_egg():
    t = Template("golden_egg", "Golden Egg", CAT)
    t.region("nest", ellipse(500, 800, 360, 120), "brown")
    t.region("egg", ellipse(500, 520, 230, 300), "yellow")
    t.region("shine", lens((390, 420), -70, 170, 50), "white")
    t.region("band", band([(270, 560), (730, 560)], 60, smooth=False).intersection(ellipse(500, 520, 230, 300)), "orange")
    t.region("nest_front", ellipse(500, 850, 380, 90).intersection(halfplane_below(790)), "brown", label="Front of nest")
    for i, (x, y, r) in enumerate([(170, 260, 60), (830, 300, 60), (790, 120, 55)]):
        t.region(f"sparkle_{i + 1}", star(x, y, r, n=4, r_in=r * 0.35), "yellow", label=f"Sparkle {i + 1}")
    for x in (250, 370, 500, 630):
        t.line([(x, 860), (x + 80, 840)], 9, smooth=False)
    return t


def spinning_wheel():
    t = Template("spinning_wheel", "Spinning Wheel", CAT)
    t.region("leg_1", band([(360, 640), (240, 920)], 44, smooth=False), "brown", label="Leg 1")
    t.region("leg_2", band([(640, 640), (760, 920)], 44, smooth=False), "brown", label="Leg 2")
    t.region("bench", rect(180, 600, 640, 70, 30), "brown")
    t.region("wheel", annulus(450, 360, 260, 215), "orange")
    for a in range(0, 360, 45):
        r = math.radians(a)
        t.line([(450 + 45 * math.cos(r), 360 + 45 * math.sin(r)), (450 + 215 * math.cos(r), 360 + 215 * math.sin(r))], 12, smooth=False)
    t.region("hub", circle(450, 360, 45), "brown")
    t.region("post", rect(430, 400, 40, 220, 14), "brown")
    t.region("spindle", band([(720, 590), (780, 400)], 30, smooth=False), "brown")
    t.region("wool", circle(790, 380, 70), "pink")
    t.region("thread", band([(720, 380), (560, 380)], 24), "pink")
    return t


def magic_potion():
    t = Template("magic_potion", "Magic Potion", CAT)
    t.region("cork", rect(440, 120, 120, 110, 24), "brown")
    t.region("neck", rect(450, 210, 100, 170, 16), "skyblue")
    bottle = circle(500, 600, 280)
    t.region("bottle", bottle.intersection(halfplane_above(560)), "skyblue")
    t.region("potion", bottle.intersection(halfplane_below(560)), "purple")
    t.region("label", _heart(500, 640, 90), "pink")
    for i, (x, y, r) in enumerate([(380, 470, 30), (620, 440, 40), (560, 380, 25)]):
        t.region(f"bubble_{i + 1}", circle(x, y, r), "white", label=f"Bubble {i + 1}")
    for i, (x, y, r) in enumerate([(240, 220, 50), (760, 200, 60)]):
        t.region(f"sparkle_{i + 1}", star(x, y, r, n=4, r_in=r * 0.35), "yellow", label=f"Sparkle {i + 1}")
    return t


def crystal_ball():
    t = Template("crystal_ball", "Crystal Ball", CAT)
    t.region("base", poly([(300, 840), (700, 840), (640, 690), (360, 690)], 20), "purple")
    t.region("rim", rect(320, 660, 360, 60, 26), "yellow")
    t.region("ball", circle(500, 420, 290), "skyblue")
    t.region("swirl", band([(300, 480), (420, 380), (560, 440), (680, 340)], 50), "pink")
    t.region("star_1", star(420, 270, 50), "yellow", label="Star 1")
    t.region("star_2", star(600, 540, 60), "yellow", label="Star 2")
    t.region("moon", circle(380, 560, 50).difference(circle(400, 540, 42)), "yellow")
    t.region("shine", lens((330, 300), -60, 150, 44), "white")
    return t


def fairy_door():
    t = Template("fairy_door", "Fairy Door", CAT)
    t.region("trunk", union(rect(180, 100, 640, 860, 60), ellipse(500, 920, 420, 80)), "brown")
    t.region("door", union(rect(380, 480, 240, 360, 10), circle(500, 480, 120)), "red")
    t.region("window", circle(500, 470, 55), "yellow")
    t.region("knob", circle(580, 680, 26), "yellow")
    t.region("step", rect(340, 830, 320, 60, 24), "grey")
    t.region("mushroom_cap", ellipse(260, 820, 90, 60).intersection(halfplane_above(830)), "red", label="Mushroom")
    t.region("mushroom_stem", rect(235, 820, 50, 80, 16), "white", label="Mushroom stem")
    t.region("leaf", lens((700, 300), -30, 160, 70), "green")
    t.region("knot", ellipse(300, 320, 60, 80), "orange")
    t.line([(500, 415), (500, 525)], 7, smooth=False)
    t.line([(445, 470), (555, 470)], 7, smooth=False)
    return t


def toadstool_house():
    t = Template("toadstool_house", "Toadstool House", CAT)
    t.region("chimney", rect(620, 120, 70, 140, 10), "grey")
    t.region("stem", union(rect(300, 450, 400, 430, 60)), "white")
    t.region("cap", ellipse(500, 430, 400, 260).intersection(halfplane_above(500)), "red")
    for i, (x, y, r) in enumerate([(320, 360, 50), (500, 260, 60), (680, 380, 50), (420, 450, 35)]):
        t.region(f"spot_{i + 1}", circle(x, y, r), "white", label=f"Spot {i + 1}")
    t.region("door", union(rect(440, 690, 120, 190), circle(500, 690, 60)), "brown")
    t.region("window", circle(380, 600, 50), "yellow")
    t.region("window_2", circle(620, 600, 50), "yellow", label="Window 2")
    t.region("grass", wave_strip(-10, 1010, 860, 1010, 10, 10), "green")
    return t


def pegasus():
    t = Template("pegasus", "Pegasus", CAT)
    t.region("tail", band([(230, 470), (130, 560), (150, 700)], 60), "pink")
    for i, x in enumerate((260, 340, 520, 600)):
        t.region(f"leg_{i + 1}", rect(x, 600, 60, 260, 26), "white", label=f"Leg {i + 1}")
    t.region("body", rect(220, 430, 470, 220, 110), "white")
    t.region("wing", union(petal((420, 450), -150, 300, 130), petal((420, 450), -115, 260, 110)), "skyblue")
    t.region("neck", poly([(560, 500), (650, 250), (760, 280), (690, 540)], 40), "white")
    t.region("mane", band([(650, 210), (610, 300), (580, 450)], 60), "pink")
    t.region("head", ellipse(760, 300, 120, 70, 30), "white")
    t.region("ear", lens((700, 230), -80, 80, 40), "white")
    for i, x in enumerate((260, 340, 520, 600)):
        t.region(f"hoof_{i + 1}", rect(x, 830, 60, 50, 16), "yellow", label=f"Hoof {i + 1}")
    t.eye(750, 280, 16)
    return t


def knight_helmet():
    t = Template("knight_helmet", "Knight Helmet", CAT)
    t.region("plume", union(petal((500, 220), -110, 240, 110), petal((500, 220), -70, 240, 110), petal((500, 220), -90, 280, 120)), "red")
    helmet = union(circle(500, 470, 250).intersection(halfplane_above(560)), rect(250, 460, 500, 340, 40))
    t.region("helmet", helmet, "grey")
    t.region("visor", rect(300, 420, 400, 160, 40), "grey")
    t.region("crest", rect(470, 220, 60, 300, 20), "yellow")
    t.region("collar", rect(220, 780, 560, 90, 40), "yellow")
    for y in (470, 530):
        t.line([(340, y), (660, y)], 14, smooth=False)
    for x, y in [(340, 680), (400, 680), (600, 680), (660, 680)]:
        t.dot(x, y, 14)
    return t


def shield():
    t = Template("shield", "Shield", CAT)
    sh = poly([(200, 150), (800, 150), (800, 450), (700, 700), (500, 880), (300, 700), (200, 450)], 60)
    t.region("border", sh, "yellow")
    inner = sh.buffer(-50)
    for i, part in enumerate([inner.intersection(rect(0, 0, 500, 500)), inner.intersection(rect(500, 0, 500, 500)),
                              inner.intersection(rect(0, 500, 500, 500)), inner.intersection(rect(500, 500, 500, 500))]):
        t.region(f"quarter_{i + 1}", part, "blue" if i in (0, 3) else "red", label=f"Shield part {i + 1}")
    t.region("cross_v", rect(460, 150, 80, 720).intersection(inner), "white", label="Up stripe")
    t.region("cross_h", rect(200, 430, 600, 80).intersection(inner), "white", label="Across stripe")
    t.region("crown", _crown(500, 510, 160), "yellow")
    return t


def spell_book():
    t = Template("spell_book", "Spell Book", CAT)
    t.region("pages", poly([(280, 230), (790, 180), (790, 830), (280, 870)], 10), "white")
    t.region("cover", poly([(200, 200), (730, 150), (730, 800), (200, 850)], 24), "purple")
    t.region("spine", poly([(200, 200), (280, 200), (280, 860), (200, 850)], 10), "darkblue")
    t.region("moon", circle(470, 400, 110).difference(circle(510, 370, 90)), "yellow")
    t.region("star", star(560, 560, 80), "yellow")
    t.region("clasp", rect(690, 440, 110, 90, 20), "yellow")
    t.region("ribbon", poly([(450, 820), (500, 820), (500, 960), (475, 930), (450, 960)], 6), "red")
    for i, (x, y, r) in enumerate([(140, 140, 55), (860, 100, 55)]):
        t.region(f"sparkle_{i + 1}", star(x, y, r, n=4, r_in=r * 0.35), "yellow", label=f"Sparkle {i + 1}")
    return t


def wishing_star():
    t = Template("wishing_star", "Wishing Star", CAT)
    for i, (y, c) in enumerate([(380, "pink"), (520, "skyblue"), (660, "purple")]):
        t.region(f"trail_{i + 1}", band([(100, y + 120), (350, y + 30), (560, y - 40)], 70), c, label=f"Trail {i + 1}")
    t.region("star", star(640, 420, 260, r_in=130, r=30), "yellow")
    t.region("cheek_left", circle(570, 470, 32), "pink", label="Left cheek")
    t.region("cheek_right", circle(720, 470, 32), "pink", label="Right cheek")
    for i, (x, y, r) in enumerate([(200, 180, 50), (880, 800, 50), (300, 880, 40)]):
        t.region(f"small_star_{i + 1}", star(x, y, r), "yellow", label=f"Little star {i + 1}")
    face(t, 645, 420, 1.1)
    return t


def enchanted_tree():
    t = Template("enchanted_tree", "Magic Tree", CAT)
    t.region("trunk", union(poly([(400, 900), (430, 480), (570, 480), (600, 900)], 20), band([(420, 900), (320, 940)], 50), band([(580, 900), (680, 940)], 50)), "brown")
    for i, (x, y, r) in enumerate([(320, 360, 150), (680, 360, 150), (500, 250, 180), (420, 480, 110), (600, 480, 110)]):
        t.region(f"leaves_{i + 1}", circle(x, y, r), ["green", "green", "lightgreen", "teal", "teal"][i], label=f"Leaves {i + 1}")
    t.region("door", union(rect(460, 760, 80, 140, 10), circle(500, 760, 40)), "yellow")
    for i, (x, y) in enumerate([(300, 300), (700, 320), (500, 160)]):
        t.region(f"apple_{i + 1}", circle(x, y, 40), "red", label=f"Apple {i + 1}")
    t.eyes(500, 600, 70, 15)
    t.smile(500, 650, 40, 14)
    return t


def fairy_wings():
    t = Template("fairy_wings", "Fairy Wings", CAT)
    for i, (a, l, w, c) in enumerate([(-150, 360, 220, "skyblue"), (-30, 360, 220, "skyblue"), (140, 270, 160, "pink"), (40, 270, 160, "pink")]):
        t.region(f"wing_{i + 1}", petal((500, 480), a, l, w), c, label=f"Wing {i + 1}")
    for i, (x, y) in enumerate([(300, 330), (700, 330), (330, 620), (670, 620)]):
        t.region(f"spot_{i + 1}", circle(x, y, 50), "purple" if i < 2 else "yellow", label=f"Wing spot {i + 1}")
    t.region("middle", ellipse(500, 480, 50, 120), "purple")
    for i, (x, y, r) in enumerate([(160, 160, 50), (840, 160, 50)]):
        t.region(f"sparkle_{i + 1}", star(x, y, r, n=4, r_in=r * 0.35), "yellow", label=f"Sparkle {i + 1}")
    return t


def throne():
    t = Template("throne", "Throne", CAT)
    t.region("back", union(rect(300, 190, 400, 500, 40), circle(500, 230, 200).intersection(halfplane_above(300))), "red")
    t.region("crown", _crown(500, 140, 200), "yellow")
    t.region("back_panel", rect(360, 260, 280, 360, 40), "purple")
    t.region("heart", _heart(500, 420, 60), "pink")
    t.region("seat", rect(260, 600, 480, 110, 40), "purple")
    t.region("arm_left", rect(200, 480, 110, 300, 40), "red", label="Left arm")
    t.region("arm_right", rect(690, 480, 110, 300, 40), "red", label="Right arm")
    t.region("base", rect(260, 700, 480, 110, 20), "red")
    t.region("leg_left", rect(240, 800, 80, 110, 20), "yellow", label="Left leg")
    t.region("leg_right", rect(680, 800, 80, 110, 20), "yellow", label="Right leg")
    t.region("gem_left", circle(255, 520, 32), "skyblue", label="Left gem")
    t.region("gem_right", circle(745, 520, 32), "skyblue", label="Right gem")
    return t


def magic_key():
    t = Template("magic_key", "Magic Key", CAT)
    a = -35
    t.region("ribbon", rotated(union(lens((130, 500), 150, 160, 80), lens((130, 500), 210, 160, 80)), a), "red")
    t.region("bow", rotated(annulus(280, 500, 170, 0.01).difference(_heart(280, 470, 70)), a), "yellow")
    t.region("heart", rotated(_heart(280, 470, 70), a), "pink")
    t.region("shaft", rotated(rect(430, 470, 420, 60, 20), a), "yellow")
    t.region("tooth_1", rotated(rect(700, 520, 60, 110, 10), a), "yellow", label="Key tooth 1")
    t.region("tooth_2", rotated(rect(790, 520, 60, 80, 10), a), "yellow", label="Key tooth 2")
    t.region("ring", rotated(rect(440, 450, 50, 100, 14), a), "orange")
    t.region("sparkle", star(820, 760, 60, n=4, r_in=22), "yellow")
    return t


def princess():
    t = Template("princess", "Princess", CAT)
    t.region("hair", union(circle(500, 250, 150), rect(350, 250, 300, 240, 60)), "brown")
    t.region("sleeve_left", circle(380, 450, 60), "pink", label="Left sleeve")
    t.region("sleeve_right", circle(620, 450, 60), "pink", label="Right sleeve")
    t.region("arm_left", band([(370, 480), (330, 620)], 46), "peach", label="Left arm")
    t.region("arm_right", band([(630, 480), (670, 620)], 46), "peach", label="Right arm")
    t.region("skirt", union(poly([(420, 560), (580, 560), (780, 900), (220, 900)], 30)), "pink")
    t.region("bodice", poly([(410, 410), (590, 410), (570, 580), (430, 580)], 20), "purple")
    t.region("belt", rect(420, 560, 160, 40, 14), "yellow")
    t.region("frill", rect(220, 840, 560, 60).intersection(poly([(420, 560), (580, 560), (780, 900), (220, 900)], 30)), "purple")
    t.region("face", circle(500, 270, 105), "peach")
    t.region("crown", _crown(500, 165, 130), "yellow")
    face(t, 500, 265, 0.8)
    return t


def rapunzel_tower():
    t = Template("rapunzel_tower", "Tall Tower", CAT)
    t.region("roof", poly([(310, 280), (500, 40), (690, 280)], 20), "purple")
    t.region("tower", rect(340, 260, 320, 640), "grey")
    for y in range(500, 900, 80):
        t.line([(345, y), (655, y)], 7, smooth=False)
        for x in range(380 + (y // 80 % 2) * 50, 650, 100):
            t.line([(x, y), (x, y + 80)], 7, smooth=False)
    t.region("window", union(rect(430, 330, 140, 130), circle(500, 330, 70)), "skyblue")
    t.region("braid", band([(520, 440), (560, 600), (520, 760), (560, 880)], 54), "yellow")
    t.region("bow", union(lens((545, 850), 160, 100, 56), lens((545, 850), 20, 100, 56)), "pink")
    t.region("grass", wave_strip(-10, 1010, 880, 1010, 10, 10), "green")
    t.region("flower_1", star(220, 860, 50, n=5, r_in=30), "pink", label="Flower 1")
    t.region("flower_2", star(800, 870, 50, n=5, r_in=30), "yellow", label="Flower 2")
    return t


def porridge_bowls():
    t = Template("porridge_bowls", "Three Bowls", CAT)
    t.region("table", rect(60, 700, 880, 80, 30), "brown")
    for i, (x, r, c) in enumerate([(230, 170, "blue"), (530, 140, "red"), (790, 110, "yellow")]):
        k = i + 1
        t.region(f"porridge_{k}", ellipse(x, 700 - r * 0.6, r * 0.9, r * 0.25), "white", label=f"Porridge {k}")
        t.region(f"bowl_{k}", circle(x, 700 - r * 0.6, r).intersection(halfplane_below(700 - r * 0.6 + 10)), c, label=f"Bowl {k}")
    t.region("spoon", band([(560, 560), (640, 380)], 30, smooth=False).union(ellipse(650, 360, 34, 50, 25)), "grey")
    for x in (180, 280, 760):
        t.line([(x, 470), (x - 20, 420), (x + 15, 370)], 9)
    return t


TEMPLATES = [
    fairy, mermaid, fairy_castle, glass_slipper, pumpkin_carriage, magic_mirror, frog_prince, genie_lamp, treasure_map, flying_carpet,
    beanstalk, gingerbread_house, golden_egg, spinning_wheel, magic_potion, crystal_ball, fairy_door, toadstool_house, pegasus, knight_helmet,
    shield, spell_book, wishing_star, enchanted_tree, fairy_wings, throne, magic_key, princess, rapunzel_tower, porridge_bowls,
]
