"""Camping & Outdoors: tents, trails and adventures outside."""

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
    star,
    teardrop,
    union,
)
from sketches.kit import clipped_lines, face, hbands, rot_pts, rotated, sectors, vbands, wave_strip, wavy

CAT = "camping_outdoors"


def _grass(t, y=860):
    t.region("grass", wave_strip(-10, 1010, y, 1010, 10, 10), "green")


def _pine(cx, base, s):
    return union(poly([(cx - 110 * s, base - 150 * s), (cx, base - 400 * s), (cx + 110 * s, base - 150 * s)], 10),
                 poly([(cx - 150 * s, base), (cx, base - 280 * s), (cx + 150 * s, base)], 10))


def camp_tent():
    t = Template("camp_tent", "Camping Tent", CAT)
    _grass(t)
    t.region("tree_left", _pine(140, 870, 1.0), "green", label="Tree")
    t.region("moon", circle(830, 160, 70).difference(circle(860, 140, 60)), "yellow")
    tent = poly([(200, 860), (500, 280), (800, 860)], 20)
    t.region("tent_left", tent.intersection(rect(0, 0, 500, 1000)), "orange", label="Tent left")
    t.region("tent_right", tent.intersection(rect(500, 0, 500, 1000)), "orange", label="Tent right")
    t.region("door", poly([(380, 860), (500, 520), (620, 860)], 14), "black")
    t.region("flap_left", poly([(500, 520), (380, 860), (330, 860)], 10), "yellow", label="Left flap")
    t.region("flap_right", poly([(500, 520), (620, 860), (670, 860)], 10), "yellow", label="Right flap")
    t.region("flag", poly([(500, 160), (600, 190), (500, 230)], 8), "red")
    t.line([(500, 160), (500, 290)], 10, smooth=False)
    return t


def campfire():
    t = Template("campfire", "Campfire", CAT)
    for i, (x, y) in enumerate([(220, 830), (380, 870), (620, 870), (780, 830)]):
        t.region(f"stone_{i + 1}", ellipse(x, y, 90, 55), "grey", label=f"Stone {i + 1}")
    t.region("log_1", rotated(rect(220, 730, 560, 90, 45), 12, (500, 775)), "brown", label="Log 1")
    t.region("log_2", rotated(rect(220, 730, 560, 90, 45), -12, (500, 775)), "brown", label="Log 2")
    t.region("flame_big", teardrop(500, 600, 160, 2.3), "red", label="Big flame")
    t.region("flame_left", teardrop(360, 640, 80, 2.2, -15), "orange", label="Left flame")
    t.region("flame_right", teardrop(640, 640, 80, 2.2, 15), "orange", label="Right flame")
    t.region("flame_middle", teardrop(500, 640, 90, 2.0), "yellow", label="Middle flame")
    for i, (x, y) in enumerate([(300, 260), (720, 300)]):
        t.region(f"spark_{i + 1}", star(x, y, 58, n=4, r_in=22), "yellow", label=f"Spark {i + 1}")
    return t


def lantern():
    t = Template("lantern", "Lantern", CAT)
    t.region("handle", annulus(500, 230, 130, 95).intersection(halfplane_above(250)), "black")
    t.region("cap", poly([(330, 330), (670, 330), (600, 230), (400, 230)], 20), "red")
    t.region("glass", rect(350, 320, 300, 380, 30), "yellow")
    t.region("flame", teardrop(500, 560, 60, 2.2), "orange")
    t.region("bar_left", rect(340, 320, 40, 390, 14), "red", label="Left bar")
    t.region("bar_right", rect(620, 320, 40, 390, 14), "red", label="Right bar")
    t.region("base", rect(310, 690, 380, 110, 30), "red")
    t.region("knob", circle(690, 745, 34), "grey")
    for a in (200, 230, 310, 340):
        r = math.radians(a)
        t.line([(500 + 270 * math.cos(r), 520 + 270 * math.sin(r) * 0.8), (500 + 330 * math.cos(r), 520 + 330 * math.sin(r) * 0.8)], 10, smooth=False)
    return t


def compass():
    t = Template("compass", "Compass", CAT)
    t.region("ring", circle(500, 500, 330), "yellow")
    t.region("loop", annulus(500, 140, 55, 26), "yellow")
    t.region("face", circle(500, 500, 270), "white")
    t.region("needle_north", poly([(500, 270), (560, 500), (440, 500)], 10), "red", label="North needle")
    t.region("needle_south", poly([(500, 730), (560, 500), (440, 500)], 10), "blue", label="South needle")
    t.region("middle", circle(500, 500, 34), "yellow")
    for a in range(0, 360, 45):
        r = math.radians(a)
        l = 40 if a % 90 == 0 else 20
        t.line([(500 + 245 * math.cos(r), 500 + 245 * math.sin(r)), (500 + (245 - l) * math.cos(r), 500 + (245 - l) * math.sin(r))], 10, smooth=False)
    return t


def hiking_backpack():
    t = Template("hiking_backpack", "Rucksack", CAT)
    t.region("bedroll", rect(240, 800, 520, 120, 60), "blue")
    t.region("bag", rect(260, 220, 480, 600, 110), "green")
    t.region("flap", union(rect(260, 220, 480, 220, 110).intersection(halfplane_above(380)), ellipse(500, 380, 240, 60)), "lightgreen")
    t.region("pocket", rect(330, 540, 340, 200, 50), "lightgreen")
    t.region("strap_left", rect(360, 380, 40, 140, 14), "brown", label="Left strap")
    t.region("strap_right", rect(600, 380, 40, 140, 14), "brown", label="Right strap")
    t.region("bottle", union(rect(740, 420, 110, 250, 40), rect(765, 380, 60, 60, 14)), "skyblue")
    t.region("handle", annulus(500, 220, 70, 40).intersection(halfplane_above(230)), "brown")
    return t


def binoculars():
    t = Template("binoculars", "Binoculars", CAT)
    t.region("strap", band([(260, 340), (200, 150), (500, 100), (800, 150), (740, 340)], 30), "brown")
    for i, x in enumerate((320, 680)):
        k = i + 1
        t.region(f"tube_{k}", rect(x - 120, 300, 240, 340, 60), "black", label=f"Tube {k}")
        t.region(f"lens_ring_{k}", circle(x, 700, 150), "black", label=f"Lens ring {k}")
        t.region(f"lens_{k}", circle(x, 700, 105), "skyblue", label=f"Lens {k}")
        t.region(f"shine_{k}", lens((x - 60, 660), -45, 80, 34), "white", label=f"Shine {k}")
    t.region("bridge", rect(430, 380, 140, 120, 24), "grey")
    t.region("wheel", circle(500, 340, 46), "grey")
    return t


def trail_map():
    t = Template("trail_map", "Trail Map", CAT)
    panels = [poly([(120, 220), (360, 160), (360, 820), (120, 880)]), poly([(360, 160), (640, 220), (640, 880), (360, 820)]),
              poly([(640, 220), (880, 160), (880, 820), (640, 880)])]
    for i, p in enumerate(panels):
        t.region(f"panel_{i + 1}", p, "peach" if i % 2 == 0 else "yellow", label=f"Map part {i + 1}")
    t.region("lake", blob([(180, 600), (260, 520), (340, 560), (320, 680), (220, 700)]), "skyblue")
    t.region("mountain", poly([(420, 520), (520, 330), (620, 520)], 10), "grey")
    t.region("tree", _pine(760, 520, 0.6), "green")
    t.line([(200, 380), (300, 450), (420, 420), (500, 600), (650, 650), (760, 700)], 10)
    t.line([(730, 670), (790, 730)], 14, smooth=False)
    t.line([(790, 670), (730, 730)], 14, smooth=False)
    return t


def flashlight():
    t = Template("flashlight", "Torch", CAT)
    a = -25
    t.region("beam", poly([(560, 340), (980, 140), (980, 640)], 10).intersection(rect(0, 0, 1000, 1000)), "yellow")
    t.region("head", rotated(poly([(470, 380), (560, 330), (560, 570), (470, 520)], 16), a, (400, 450)), "blue")
    t.region("body", rotated(rect(100, 380, 380, 140, 50), a, (400, 450)), "blue")
    t.region("grip", rotated(rect(180, 380, 160, 140, 20), a, (400, 450)), "black")
    t.region("button", rotated(rect(390, 350, 60, 40, 14), a, (400, 450)), "red")
    t.region("star", star(800, 420, 60), "white")
    return t


def sleeping_bag():
    t = Template("sleeping_bag", "Sleeping Bag", CAT)
    t.region("pillow", ellipse(270, 500, 150, 110), "white")
    t.region("bag", rect(220, 360, 700, 300, 150), "purple")
    t.region("fold", rect(320, 360, 160, 300, 30).intersection(rect(220, 360, 700, 300, 150)), "pink")
    t.region("head", circle(240, 470, 110), "peach")
    t.region("hat", union(ellipse(230, 400, 120, 70).intersection(halfplane_above(420)), circle(130, 380, 40)), "red")
    t.region("star_1", star(640, 450, 60), "yellow", label="Star 1")
    t.region("star_2", star(800, 560, 50), "yellow", label="Star 2")
    t.region("moon", circle(820, 160, 70).difference(circle(850, 140, 60)), "yellow")
    t.sleepy_eye(205, 480, 40)
    t.sleepy_eye(280, 480, 40)
    for i, (x, y) in enumerate([(380, 240), (450, 180)]):
        t.line([(x, y), (x + 40, y), (x, y + 40), (x + 40, y + 40)], 9, smooth=False)
    return t


def smores():
    t = Template("smores", "S'mores", CAT)
    t.region("stick", band([(560, 520), (900, 150)], 30, smooth=False), "brown")
    t.region("cracker_bottom", rect(180, 600, 420, 140, 20), "orange", label="Bottom biscuit")
    t.region("chocolate", rect(200, 560, 380, 60, 10), "brown")
    t.region("marshmallow", union(rect(210, 480, 360, 100, 40)), "white")
    t.region("cracker_top", rect(180, 380, 420, 120, 20), "orange", label="Top biscuit")
    t.region("roasting", rect(600, 420, 120, 140, 50), "white", label="Roasting marshmallow")
    t.region("toast", rect(600, 420, 120, 60, 20).intersection(rect(600, 420, 120, 140, 50)), "orange", label="Toasty top")
    for x, y in [(260, 420), (390, 440), (520, 420), (260, 690), (390, 670), (520, 690)]:
        t.dot(x, y, 11)
    face(t, 390, 520, 0.8)
    return t


def kayak():
    t = Template("kayak", "Kayak", CAT)
    t.region("water", wave_strip(-10, 1010, 680, 1010, 18, 4), "skyblue")
    t.region("paddle", band([(150, 300), (850, 600)], 30, smooth=False), "grey")
    t.region("blade_1", rotated(ellipse(140, 290, 90, 45), 23, (140, 290)), "yellow", label="Paddle end 1")
    t.region("blade_2", rotated(ellipse(860, 605, 90, 45), 23, (860, 605)), "yellow", label="Paddle end 2")
    t.region("kayak", union(poly([(50, 610), (500, 500), (950, 610), (500, 730)], 40)), "red")
    t.region("seat", ellipse(500, 590, 140, 50), "black")
    t.region("stripe", band([(150, 620), (850, 620)], 30, smooth=False).intersection(poly([(50, 610), (500, 500), (950, 610), (500, 730)], 40)), "white")
    return t


def fishing_rod():
    t = Template("fishing_rod", "Fishing Rod", CAT)
    t.region("water", wave_strip(-10, 1010, 700, 1010, 16, 4), "blue")
    t.region("rod", band([(150, 880), (720, 160)], 34, smooth=False), "brown")
    t.region("handle", band([(130, 900), (260, 740)], 60, smooth=False), "black")
    t.region("reel", circle(300, 690, 70), "grey")
    t.line([(720, 160), (780, 400), (790, 640)], 7)
    t.region("float", union(circle(790, 690, 45).intersection(halfplane_above(690)), circle(790, 690, 45).intersection(halfplane_below(690))), "red")
    t.region("float_bottom", circle(790, 690, 45).intersection(halfplane_below(690)), "white", label="Float bottom")
    t.region("fish", union(ellipse(500, 860, 100, 55), poly([(400, 860), (330, 800), (330, 920)], 10)), "orange")
    t.eye(550, 845, 13)
    return t


def canteen():
    t = Template("canteen", "Water Canteen", CAT)
    t.region("strap", band([(260, 560), (200, 250), (500, 120), (800, 250), (740, 560)], 40), "brown")
    t.region("cap", rect(440, 160, 120, 100, 24), "black")
    t.region("neck", rect(460, 240, 80, 70, 10), "grey")
    t.region("body", circle(500, 590, 290), "green")
    t.region("cover", circle(500, 590, 220), "lightgreen")
    t.region("star", star(500, 590, 100), "yellow")
    return t


def camp_chair():
    t = Template("camp_chair", "Camping Chair", CAT)
    _grass(t, 870)
    t.region("leg_1", band([(260, 880), (720, 520)], 30, smooth=False), "grey", label="Leg 1")
    t.region("leg_2", band([(740, 880), (280, 520)], 30, smooth=False), "grey", label="Leg 2")
    t.region("back", rect(290, 200, 420, 340, 30), "blue")
    t.region("seat", poly([(260, 520), (740, 520), (700, 640), (300, 640)], 20), "blue")
    t.region("stripe", rect(290, 300, 420, 80), "yellow")
    t.region("arm_left", rect(200, 450, 120, 50, 20), "grey", label="Left arm")
    t.region("arm_right", rect(680, 450, 120, 50, 20), "grey", label="Right arm")
    t.region("cup", rect(720, 380, 70, 80, 14), "red")
    return t


def hiking_boot():
    t = Template("hiking_boot", "Hiking Boot", CAT)
    boot = union(poly([(220, 160), (520, 160), (540, 520), (820, 590), (860, 760), (200, 760)], 50))
    t.region("boot", boot, "brown")
    t.region("collar", rect(200, 130, 340, 100, 40), "red")
    t.region("toe", ellipse(780, 700, 120, 80).intersection(boot), "orange")
    t.region("heel", rect(180, 520, 120, 240, 40).intersection(boot.buffer(20)), "orange")
    t.region("sole", rect(170, 740, 720, 80, 30), "black")
    t.region("tongue", lens((430, 200), -80, 220, 100), "orange")
    for y in (300, 370, 440, 510):
        t.line([(460, y), (560, y + 20)], 10, smooth=False)
        t.dot(460, y, 12)
    clipped_lines(t, rect(170, 740, 720, 80), [((x, 790), (x + 30, 830)) for x in range(220, 880, 60)], 0, 9)
    return t


def log_pile():
    t = Template("log_pile", "Log Pile", CAT)
    _grass(t, 860)
    positions = [(250, 760), (450, 760), (650, 760), (350, 590), (550, 590), (450, 420)]
    for i, (x, y) in enumerate(positions):
        t.region(f"log_{i + 1}", circle(x, y, 100), "brown", label=f"Log {i + 1}")
        t.region(f"ring_{i + 1}", circle(x, y, 62), "peach", label=f"Log {i + 1} middle")
        t.arc(x, y, 30, 0, 300, 8)
    t.region("axe_handle", band([(760, 640), (880, 380)], 34, smooth=False), "brown", label="Axe handle")
    t.region("axe_head", rotated(rect(820, 330, 120, 70, 14), -65, (870, 380)), "grey", label="Axe head")
    return t


def trail_sign():
    t = Template("trail_sign", "Trail Sign", CAT)
    _grass(t)
    t.region("post", rect(460, 180, 80, 720, 20), "brown")
    t.region("sign_1", poly([(200, 240), (700, 240), (800, 320), (700, 400), (200, 400)], 20), "orange", label="Top sign")
    t.region("sign_2", poly([(800, 460), (300, 460), (200, 540), (300, 620), (800, 620)], 20), "yellow", label="Bottom sign")
    t.region("tree", _pine(250, 840, 0.45), "green")
    t.region("mountain", poly([(560, 380), (620, 280), (680, 380)], 8), "grey")
    t.line([(260, 320), (480, 320)], 12, smooth=False)
    t.line([(420, 540), (720, 540)], 12, smooth=False)
    t.region("flower", star(720, 820, 50, n=5, r_in=30), "pink")
    return t


def camper_van():
    t = Template("camper_van", "Camper Van", CAT)
    t.region("roof", rect(200, 200, 560, 100, 40), "white")
    t.region("body", rect(100, 280, 800, 420, 80), "skyblue")
    t.region("bottom", rect(100, 520, 800, 180).intersection(rect(100, 280, 800, 420, 80)), "white")
    t.region("windscreen", poly([(720, 320), (860, 320), (890, 480), (720, 480)], 20), "white")
    t.region("window_1", rect(170, 330, 200, 140, 24), "white", label="Window 1")
    t.region("window_2", rect(420, 330, 200, 140, 24), "white", label="Window 2")
    t.region("door", rect(620, 330, 90, 340, 14), "skyblue")
    t.region("wheel_1", circle(260, 710, 90), "black", label="Wheel 1")
    t.region("wheel_2", circle(740, 710, 90), "black", label="Wheel 2")
    t.region("hub_1", circle(260, 710, 40), "grey", label="Wheel 1 middle")
    t.region("hub_2", circle(740, 710, 40), "grey", label="Wheel 2 middle")
    t.region("light", circle(900, 560, 32), "yellow")
    t.region("flower", star(370, 600, 50, n=5, r_in=30), "pink")
    return t


def picnic_table():
    t = Template("picnic_table", "Picnic Table", CAT)
    _grass(t, 870)
    t.region("leg_left", band([(240, 880), (400, 520)], 50, smooth=False).union(band([(400, 880), (240, 520)], 50, smooth=False)), "brown",
             label="Left legs")
    t.region("leg_right", band([(600, 880), (760, 520)], 50, smooth=False).union(band([(760, 880), (600, 520)], 50, smooth=False)), "brown",
             label="Right legs")
    t.region("bench", rect(100, 690, 800, 50, 20), "brown")
    t.region("top", rect(140, 480, 720, 70, 20), "brown")
    t.region("cloth", poly([(220, 470), (780, 470), (820, 600), (180, 600)], 14), "red")
    t.region("basket", union(rect(260, 360, 200, 120, 20)), "orange")
    t.region("basket_handle", annulus(360, 360, 80, 55).intersection(halfplane_above(370)), "orange", label="Basket handle")
    t.region("juice", rect(560, 340, 100, 140, 20), "yellow")
    t.region("apple", union(circle(720, 430, 45), circle(750, 430, 45)), "green")
    clipped_lines(t, poly([(220, 470), (780, 470), (820, 600), (180, 600)]), [((x, 460), (x, 610)) for x in range(280, 780, 90)], 8, 7)
    return t


def bird_nest():
    t = Template("bird_nest", "Bird's Nest", CAT)
    t.region("branch", band([(40, 760), (500, 720), (960, 780)], 60), "brown")
    t.region("leaf_1", lens((180, 740), -120, 150, 70), "green", label="Leaf 1")
    t.region("leaf_2", lens((840, 760), -60, 150, 70), "green", label="Leaf 2")
    for i, (x, y) in enumerate([(400, 520), (500, 500), (600, 520)]):
        t.region(f"egg_{i + 1}", ellipse(x, y, 60, 80), "skyblue", label=f"Egg {i + 1}")
    t.region("nest", ellipse(500, 590, 280, 150).intersection(halfplane_below(540)), "brown")
    t.region("bird", union(ellipse(500, 280, 120, 90), circle(590, 220, 70)), "red")
    t.region("wing", lens((440, 280), 10, 140, 60), "orange")
    t.region("beak", poly([(650, 210), (720, 230), (650, 250)], 8).buffer(8), "yellow")
    t.eye(605, 205, 13)
    for x in range(290, 720, 70):
        t.line([(x, 590), (x + 60, 650)], 8, smooth=False)
    return t


def firefly_jar():
    t = Template("firefly_jar", "Firefly Jar", CAT)
    t.region("lid", rect(330, 160, 340, 90, 24), "grey")
    t.region("jar", rect(280, 240, 440, 620, 90), "skyblue")
    t.region("glow", circle(500, 560, 170), "yellow")
    for i, (x, y) in enumerate([(420, 480), (580, 520), (480, 650), (380, 760), (600, 740)]):
        t.region(f"firefly_{i + 1}", union(ellipse(x, y + 10, 40, 30), petal((x, y), -150, 60, 40), petal((x, y), -30, 60, 40)), "yellow",
                 label=f"Firefly {i + 1}")
    t.region("tag", rotated(rect(640, 260, 120, 80, 14), 15, (700, 300)), "white")
    return t


def hammock():
    t = Template("hammock", "Hammock", CAT)
    _grass(t, 880)
    t.region("tree_left", rect(80, 200, 90, 700, 20), "brown", label="Left tree")
    t.region("tree_right", rect(830, 200, 90, 700, 20), "brown", label="Right tree")
    t.region("leaves_left", circle(125, 170, 140), "green", label="Left leaves")
    t.region("leaves_right", circle(875, 170, 140), "green", label="Right leaves")
    ham = band([(170, 420), (350, 620), (650, 620), (830, 420)], 120)
    for i, part in enumerate(vbands(ham, [330, 500, 670])):
        t.region(f"stripe_{i + 1}", part, "red" if i % 2 == 0 else "yellow", label=f"Hammock stripe {i + 1}")
    t.region("pillow", ellipse(330, 540, 80, 50, 30), "white")
    return t


def camp_kettle():
    t = Template("camp_kettle", "Camp Kettle", CAT)
    t.region("handle", annulus(500, 380, 220, 190).intersection(halfplane_above(380)), "black")
    t.region("spout", poly([(680, 560), (840, 420), (880, 440), (740, 640)], 20), "grey")
    t.region("kettle", union(rect(280, 360, 440, 380, 80)), "grey")
    t.region("lid", ellipse(500, 360, 200, 40), "black")
    t.region("knob", circle(500, 320, 30), "black")
    t.region("flame_1", teardrop(380, 860, 50), "orange", label="Flame 1")
    t.region("flame_2", teardrop(500, 860, 60), "red", label="Flame 2")
    t.region("flame_3", teardrop(620, 860, 50), "orange", label="Flame 3")
    t.region("logs", rect(300, 870, 400, 60, 30), "brown")
    for x in (870, 920):
        t.line([(x, 380), (x - 20, 320), (x + 15, 260)], 9)
    return t


def rope_bridge():
    t = Template("rope_bridge", "Rope Bridge", CAT)
    t.region("river", wave_strip(-10, 1010, 820, 1010, 12, 5), "blue")
    t.region("cliff_left", poly([(0, 400), (180, 420), (220, 1000), (0, 1000)], 20), "brown", label="Left cliff")
    t.region("cliff_right", poly([(1000, 400), (820, 420), (780, 1000), (1000, 1000)], 20), "brown", label="Right cliff")
    t.region("post_left", rect(160, 260, 40, 180, 12), "brown", label="Left post")
    t.region("post_right", rect(800, 260, 40, 180, 12), "brown", label="Right post")
    for k in range(7):
        x = 210 + 85 * k
        y = 430 + 120 * math.sin(math.pi * (k + 0.5) / 7)
        t.region(f"plank_{k + 1}", rect(x, y - 20, 70, 50, 10), "orange", label=f"Plank {k + 1}")
    t.line([(180, 270)] + [(200 + 600 * k / 10, 300 + 120 * math.sin(math.pi * k / 10)) for k in range(11)] + [(820, 270)], 10)
    t.region("tree", _pine(100, 400, 0.55), "green")
    return t


def waterfall():
    t = Template("waterfall", "Waterfall", CAT)
    t.region("rock_left", poly([(0, 150), (330, 200), (330, 900), (0, 900)], 30), "grey", label="Left rock")
    t.region("rock_right", poly([(1000, 150), (670, 200), (670, 900), (1000, 900)], 30), "grey", label="Right rock")
    falls = rect(330, 180, 340, 660)
    for i, part in enumerate(vbands(falls, [440, 560])):
        t.region(f"water_{i + 1}", part, "skyblue" if i % 2 == 0 else "blue", label=f"Waterfall {i + 1}")
    t.region("pool", ellipse(500, 880, 480, 120), "blue")
    t.region("splash", union(circle(400, 820, 60), circle(500, 800, 70), circle(600, 820, 60)), "white")
    t.region("tree", _pine(830, 200, 0.5), "green")
    t.region("bush", union(circle(120, 900, 80), circle(200, 920, 70)), "green")
    return t


def telescope():
    t = Template("telescope", "Telescope", CAT)
    t.region("leg_1", band([(500, 560), (300, 900)], 30, smooth=False), "brown", label="Leg 1")
    t.region("leg_2", band([(500, 560), (700, 900)], 30, smooth=False), "brown", label="Leg 2")
    t.region("leg_3", band([(500, 560), (500, 920)], 30, smooth=False), "brown", label="Leg 3")
    a = -30
    t.region("tube", rotated(rect(260, 440, 460, 120, 30), a), "blue")
    t.region("band", rotated(rect(440, 430, 70, 140, 10), a), "yellow")
    t.region("lens_end", rotated(rect(700, 420, 70, 160, 20), a), "blue")
    t.region("eyepiece", rotated(rect(180, 460, 90, 80, 14), a), "black")
    t.region("moon", circle(840, 160, 80).difference(circle(870, 140, 70)), "yellow")
    for i, (x, y) in enumerate([(160, 160), (520, 120), (880, 380)]):
        t.region(f"star_{i + 1}", star(x, y, 50), "yellow", label=f"Star {i + 1}")
    return t


def walking_stick():
    t = Template("walking_stick", "Walking Stick", CAT)
    _grass(t, 880)
    t.region("stick", band([(420, 900), (500, 400), (560, 120)], 50), "brown")
    t.region("grip", band([(490, 420), (530, 250)], 70, smooth=False), "red")
    t.region("leaf", lens((520, 600), -20, 140, 60), "green")
    t.region("mushroom_cap", ellipse(220, 820, 110, 70).intersection(halfplane_above(830)), "red", label="Mushroom")
    t.region("mushroom_stem", rect(190, 820, 60, 80, 20), "white", label="Mushroom stem")
    t.region("butterfly", union(petal((760, 300), -150, 120, 90), petal((760, 300), -30, 120, 90)), "purple")
    t.region("butterfly_body", ellipse(760, 300, 18, 50), "black", label="Butterfly body")
    return t


def tree_stump():
    t = Template("tree_stump", "Tree Stump", CAT)
    _grass(t, 860)
    t.region("roots", union(band([(280, 860), (180, 900)], 60), band([(720, 860), (820, 900)], 60)), "brown")
    t.region("bark", union(rect(260, 420, 480, 470, 30)), "brown")
    t.region("top", ellipse(500, 420, 240, 90), "peach")
    t.arc(500, 420, 150, 0, 360, 9, ry=55)
    t.arc(500, 420, 70, 0, 360, 9, ry=26)
    t.region("mushroom_cap", ellipse(660, 720, 90, 60).intersection(halfplane_above(730)), "red", label="Mushroom")
    t.region("mushroom_stem", rect(635, 720, 50, 90, 16), "white", label="Mushroom stem")
    t.region("snail_shell", circle(380, 300, 70), "orange", label="Snail shell")
    t.region("snail", union(rect(300, 340, 200, 50, 24), band([(480, 340), (520, 280)], 30)), "yellow")
    t.region("moss", ellipse(380, 650, 80, 40), "lightgreen")
    for x in (330, 420, 580, 680):
        t.line([(x, 520), (x + 10, 620), (x - 5, 720)], 8)
    return t


def life_jacket():
    t = Template("life_jacket", "Life Jacket", CAT)
    t.region("left", poly([(250, 200), (420, 200), (480, 300), (480, 800), (220, 800), (220, 380)], 40), "orange", label="Left side")
    t.region("right", poly([(750, 200), (580, 200), (520, 300), (520, 800), (780, 800), (780, 380)], 40), "orange", label="Right side")
    for i, y in enumerate((460, 620)):
        t.region(f"strap_{i + 1}", rect(200, y, 600, 60, 20), "black", label=f"Strap {i + 1}")
        t.region(f"buckle_{i + 1}", rect(460, y - 15, 80, 90, 16), "grey", label=f"Buckle {i + 1}")
    t.region("stripe_left", rect(240, 720, 220, 50, 10), "white", label="Left stripe")
    t.region("stripe_right", rect(540, 720, 220, 50, 10), "white", label="Right stripe")
    return t


def raft():
    t = Template("raft", "Raft", CAT)
    t.region("water", wave_strip(-10, 1010, 700, 1010, 16, 4), "skyblue")
    t.region("mast", rect(480, 150, 40, 560, 14), "brown")
    t.region("sail", poly([(520, 170), (800, 450), (520, 520)], 20), "white")
    t.region("flag", poly([(480, 150), (380, 180), (480, 210)], 6).buffer(6), "red")
    for i in range(6):
        t.region(f"log_{i + 1}", rect(170 + 110 * i, 640, 100, 140, 40), "brown", label=f"Log {i + 1}")
    t.region("rope", rect(150, 690, 700, 40, 14), "yellow")
    return t


TEMPLATES = [
    camp_tent, campfire, lantern, compass, hiking_backpack, binoculars, trail_map, flashlight, sleeping_bag, smores,
    kayak, fishing_rod, canteen, camp_chair, hiking_boot, log_pile, trail_sign, camper_van, picnic_table, bird_nest,
    firefly_jar, hammock, camp_kettle, rope_bridge, waterfall, telescope, walking_stick, tree_stump, life_jacket, raft,
]
