"""Around the Home: furniture and everyday things in the house."""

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
    poly,
    rect,
    star,
    union,
)
from sketches.kit import clipped_lines, face, hbands, rot_pts, rotated, sectors, vbands, wave_strip, wavy

CAT = "around_home"


def _heart(cx, cy, s):
    return union(circle(cx - 0.5 * s, cy, 0.55 * s), circle(cx + 0.5 * s, cy, 0.55 * s),
                 poly([(cx - 1.0 * s, cy + 0.2 * s), (cx + 1.0 * s, cy + 0.2 * s), (cx, cy + 1.25 * s)], 6))


def _flower(cx, cy, r):
    return union(*[circle(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)), r * 0.85) for a in range(0, 360, 72)])


def chair():
    t = Template("chair", "Chair", CAT)
    for i, x in enumerate((300, 640)):
        t.region(f"back_leg_{i + 1}", rect(x, 120, 60, 780, 24), "brown", label=f"Back post {i + 1}")
    back = rect(330, 160, 340, 330, 20)
    for i, part in enumerate(vbands(back, [415, 500, 585])):
        t.region(f"slat_{i + 1}", part.buffer(-12), "orange", label=f"Back slat {i + 1}")
    t.region("top_rail", rect(290, 110, 420, 80, 30), "brown", label="Top rail")
    t.region("seat", poly([(250, 540), (750, 540), (800, 640), (200, 640)], 20), "brown")
    t.region("cushion", ellipse(500, 560, 220, 50), "red")
    for i, x in enumerate((220, 730)):
        t.region(f"front_leg_{i + 1}", rect(x, 630, 60, 280, 24), "brown", label=f"Front leg {i + 1}")
    return t


def table():
    t = Template("table", "Table", CAT)
    for i, x in enumerate((180, 760)):
        t.region(f"leg_{i + 1}", rect(x, 560, 60, 350, 24), "brown", label=f"Leg {i + 1}")
    t.region("top", rect(120, 500, 760, 80, 30), "brown")
    t.region("cloth", union(poly([(160, 490), (840, 490), (880, 640), (120, 640)], 20)), "red")
    clipped_lines(t, poly([(160, 490), (840, 490), (880, 640), (120, 640)]), [((x, 480), (x, 650)) for x in range(220, 840, 90)], 8, 6)
    t.region("vase", union(ellipse(500, 420, 80, 90), rect(460, 300, 80, 80, 20)), "skyblue")
    t.region("stem", band([(500, 320), (500, 190)], 34), "green")
    t.region("flower", _flower(500, 160, 50), "pink")
    t.region("flower_middle", circle(500, 160, 35), "yellow", label="Flower middle")
    t.region("plate", ellipse(710, 470, 110, 30), "white")
    return t


def bed():
    t = Template("bed", "Bed", CAT)
    t.region("headboard", union(rect(100, 300, 160, 600, 30), circle(180, 320, 80)), "brown")
    t.region("footboard", rect(760, 520, 140, 380, 30), "brown")
    t.region("mattress", rect(220, 560, 560, 150, 20), "white")
    t.region("pillow", ellipse(330, 520, 120, 65), "skyblue")
    blanket = union(rect(420, 520, 380, 260, 30), *[circle(450 + 70 * k, 780, 36) for k in range(5)])
    t.region("blanket", blanket, "blue")
    t.region("fold", rect(420, 520, 380, 70, 26), "white")
    for i, (x, y) in enumerate([(530, 670), (690, 680)]):
        t.region(f"star_{i + 1}", star(x, y, 50), "yellow", label=f"Star {i + 1}")
    t.region("leg_1", rect(240, 790, 60, 110, 20), "brown", label="Leg 1")
    t.region("leg_2", rect(690, 810, 60, 90, 20), "brown", label="Leg 2")
    return t


def lamp():
    t = Template("lamp", "Lamp", CAT)
    shade = poly([(330, 140), (670, 140), (770, 460), (230, 460)], 24)
    for i, part in enumerate(vbands(shade, [380, 450, 550, 620])):
        t.region(f"shade_{i + 1}", part, "yellow" if i % 2 == 0 else "orange", label=f"Lampshade {i + 1}")
    t.region("bulb", circle(500, 490, 60).intersection(halfplane_below(460)), "white")
    t.region("pole", rect(475, 470, 50, 340, 20), "grey")
    t.region("base", ellipse(500, 840, 200, 60), "grey")
    t.region("switch", rect(530, 600, 60, 40, 12), "red")
    for a in (200, 240, 300, 340):
        r = math.radians(a)
        t.line([(500 + 300 * math.cos(r), 300 + 260 * math.sin(r)), (500 + 360 * math.cos(r), 300 + 310 * math.sin(r))], 10, smooth=False)
    return t


def sofa():
    t = Template("sofa", "Sofa", CAT)
    t.region("back", rect(170, 280, 660, 300, 60), "purple")
    t.region("back_cushion_1", rect(220, 320, 270, 230, 50), "pink", label="Back cushion 1")
    t.region("back_cushion_2", rect(510, 320, 270, 230, 50), "pink", label="Back cushion 2")
    t.region("seat_1", rect(200, 530, 300, 130, 40), "pink", label="Seat cushion 1")
    t.region("seat_2", rect(500, 530, 300, 130, 40), "pink", label="Seat cushion 2")
    t.region("arm_left", rect(90, 420, 150, 320, 60), "purple", label="Left arm")
    t.region("arm_right", rect(760, 420, 150, 320, 60), "purple", label="Right arm")
    t.region("base", rect(150, 640, 700, 120, 30), "purple")
    t.region("leg_1", rect(170, 750, 60, 90, 16), "brown", label="Leg 1")
    t.region("leg_2", rect(770, 750, 60, 90, 16), "brown", label="Leg 2")
    t.region("pillow", rotated(rect(260, 380, 150, 150, 40), 15, (335, 455)), "yellow")
    return t


def wall_clock():
    t = Template("wall_clock", "Clock", CAT)
    t.region("frame", circle(500, 500, 360), "red")
    t.region("face", circle(500, 500, 300), "white")
    for i, a in enumerate((-90, 0, 90, 180)):
        r = math.radians(a)
        t.region(f"mark_{i + 1}", circle(500 + 235 * math.cos(r), 500 + 235 * math.sin(r), 34), "yellow", label=f"Dot {i + 1}")
    for a in range(0, 360, 30):
        if a % 90:
            r = math.radians(a)
            t.dot(500 + 245 * math.cos(r), 500 + 245 * math.sin(r), 13)
    t.region("middle", circle(500, 500, 42), "red")
    t.line([(500, 470), (500, 300)], 18, smooth=False)
    t.line([(530, 515), (650, 580)], 18, smooth=False)
    return t


def teapot():
    t = Template("teapot", "Teapot", CAT)
    t.region("handle", annulus(250, 520, 140, 85).intersection(rect(100, 300, 200, 450)), "pink")
    t.region("spout", poly([(680, 600), (860, 380), (920, 380), (760, 700)], 30), "pink")
    t.region("body", ellipse(500, 570, 270, 230), "pink")
    t.region("lid", ellipse(500, 360, 160, 50), "white")
    t.region("knob", circle(500, 300, 45), "pink")
    t.region("band", band([(230, 650), (770, 650)], 60, smooth=False).intersection(ellipse(500, 570, 270, 230)), "white")
    t.region("flower", _flower(500, 650, 32), "red")
    face(t, 500, 500, 1.1)
    return t


def mug():
    t = Template("mug", "Mug", CAT)
    t.region("handle", annulus(720, 540, 140, 85).intersection(rect(700, 300, 300, 500)), "blue")
    t.region("cup", rect(260, 300, 480, 540, 60), "blue")
    t.region("drink", ellipse(500, 320, 230, 50), "brown")
    t.region("heart", _heart(500, 600, 90), "pink")
    for x in (400, 500, 600):
        t.line([(x, 250), (x - 25, 190), (x + 20, 130), (x - 10, 80)], 10)
    face(t, 500, 470, 1.0)
    return t


def armchair():
    t = Template("armchair", "Armchair", CAT)
    t.region("back", union(rect(250, 200, 500, 500, 60), circle(500, 260, 260).intersection(halfplane_below(130))), "green")
    t.region("back_cushion", rect(320, 260, 360, 360, 60), "lightgreen", label="Back cushion")
    t.region("seat", rect(280, 580, 440, 150, 50), "lightgreen")
    t.region("arm_left", rect(160, 450, 170, 330, 70), "green", label="Left arm")
    t.region("arm_right", rect(670, 450, 170, 330, 70), "green", label="Right arm")
    t.region("base", rect(220, 700, 560, 110, 30), "green")
    t.region("leg_1", rect(240, 800, 60, 90, 16), "brown", label="Leg 1")
    t.region("leg_2", rect(700, 800, 60, 90, 16), "brown", label="Leg 2")
    return t


def bookshelf():
    t = Template("bookshelf", "Bookshelf", CAT)
    t.region("frame", rect(170, 100, 660, 820, 20), "brown")
    t.region("back_top", rect(220, 150, 560, 230), "orange", label="Top shelf")
    t.region("back_bottom", rect(220, 430, 560, 230), "orange", label="Middle shelf")
    t.region("cupboard", rect(220, 710, 560, 160, 10), "brown")
    books = [(240, 190, 70, "red"), (320, 220, 60, "blue"), (390, 170, 80, "green"), (480, 210, 60, "yellow"), (550, 230, 60, "purple")]
    for i, (x, top, w, c) in enumerate(books):
        t.region(f"book_{i + 1}", rect(x, top, w, 380 - top, 10), c, label=f"Book {i + 1}")
    t.region("book_6", rotated(rect(640, 210, 60, 170, 10), 18, (670, 380)), "pink", label="Book 6")
    t.region("ball", circle(330, 600, 60), "red")
    t.region("plant_pot", rect(570, 570, 120, 90, 16), "red")
    t.region("plant", union(lens((630, 570), -60, 120, 60), lens((630, 570), -120, 120, 60)), "green")
    t.dot(470, 790, 16)
    t.dot(530, 790, 16)
    return t


def television():
    t = Template("television", "Television", CAT)
    t.region("antenna_left", band([(480, 220), (330, 60)], 24, smooth=False), "grey", label="Left antenna")
    t.region("antenna_right", band([(520, 220), (670, 60)], 24, smooth=False), "grey", label="Right antenna")
    t.region("top", ellipse(500, 230, 80, 45), "grey")
    t.region("stand", poly([(380, 800), (620, 800), (680, 900), (320, 900)], 16), "brown")
    t.region("body", rect(130, 240, 740, 570, 50), "red")
    t.region("screen", rect(180, 290, 520, 470, 40), "skyblue")
    t.region("sun", circle(330, 420, 60), "yellow")
    t.region("hill", circle(480, 900, 300).intersection(rect(180, 290, 520, 470, 40)), "green")
    t.region("knob_1", circle(785, 400, 40), "white", label="Knob 1")
    t.region("knob_2", circle(785, 520, 40), "white", label="Knob 2")
    for y in (620, 660, 700):
        t.line([(745, y), (825, y)], 8, smooth=False)
    return t


def window():
    t = Template("window", "Window", CAT)
    t.region("frame", rect(220, 150, 560, 600, 20), "white")
    for i, (x, y) in enumerate([(260, 190), (510, 190), (260, 460), (510, 460)]):
        t.region(f"pane_{i + 1}", rect(x, y, 230, 250, 10), "skyblue", label=f"Glass {i + 1}")
    t.region("sun", circle(400, 300, 60), "yellow")
    t.region("curtain_left", poly([(150, 110), (330, 110), (260, 450), (300, 780), (150, 780)], 20), "red", label="Left curtain")
    t.region("curtain_right", poly([(850, 110), (670, 110), (740, 450), (700, 780), (850, 780)], 20), "red", label="Right curtain")
    t.region("rail", rect(120, 80, 760, 50, 24), "brown")
    t.region("sill", rect(180, 740, 640, 60, 20), "brown")
    t.region("pot", poly([(430, 640), (570, 640), (550, 740), (450, 740)], 12), "orange")
    t.region("plant", _flower(500, 580, 40), "pink")
    return t


def door():
    t = Template("door", "Door", CAT)
    t.region("frame", rect(240, 100, 520, 800, 20), "white")
    t.region("door", rect(280, 140, 440, 760, 16), "red")
    t.region("window", circle(500, 270, 90), "skyblue")
    t.region("panel_left", rect(330, 420, 150, 380, 16), "red", label="Left panel")
    t.region("panel_right", rect(520, 420, 150, 380, 16), "red", label="Right panel")
    t.region("knob", circle(650, 560, 34), "yellow")
    t.region("mat", rect(200, 880, 600, 80, 30), "brown")
    t.region("number", rect(450, 380, 100, 0.1).buffer(1).union(rect(440, 370, 120, 30, 10)), "yellow", label="Letterbox")
    t.line([(470, 270), (530, 270)], 8, smooth=False)
    t.line([(500, 190), (500, 350)], 8, smooth=False)
    return t


def fridge():
    t = Template("fridge", "Fridge", CAT)
    t.region("top_door", rect(260, 90, 480, 280, 40), "white", label="Freezer door")
    t.region("bottom_door", rect(260, 380, 480, 520, 40), "white", label="Fridge door")
    t.region("handle_top", rect(660, 160, 40, 150, 16), "grey", label="Top handle")
    t.region("handle_bottom", rect(660, 440, 40, 220, 16), "grey", label="Bottom handle")
    t.region("magnet_heart", _heart(380, 530, 60), "red", label="Heart magnet")
    t.region("magnet_star", star(520, 230, 60), "yellow", label="Star magnet")
    t.region("drawing", rect(330, 650, 200, 160, 10), "skyblue", label="Drawing")
    t.region("drawing_sun", circle(390, 710, 34), "yellow", label="Sun in drawing")
    t.region("feet", rect(280, 890, 440, 40, 16), "grey")
    return t


def oven():
    t = Template("oven", "Cooker", CAT)
    t.region("burner_left", ellipse(330, 200, 110, 35), "black", label="Left burner")
    t.region("burner_right", ellipse(670, 200, 110, 35), "black", label="Right burner")
    t.region("body", rect(150, 220, 700, 660, 30), "white")
    t.region("panel", rect(150, 220, 700, 110, 30), "grey")
    for i, x in enumerate((260, 400, 600, 740)):
        t.region(f"knob_{i + 1}", circle(x, 275, 32), "red", label=f"Knob {i + 1}")
    t.region("door", rect(200, 380, 600, 450, 24), "grey")
    t.region("glass", rect(260, 470, 480, 300, 30), "black")
    t.region("handle", rect(260, 400, 480, 40, 18), "white")
    t.region("cake", union(rect(400, 640, 200, 100, 20), ellipse(500, 640, 100, 30)), "yellow")
    return t


def toaster():
    t = Template("toaster", "Toaster", CAT)
    t.region("toast_1", union(rect(300, 180, 160, 230, 20), circle(330, 200, 50), circle(430, 200, 50)), "peach", label="Toast 1")
    t.region("toast_2", union(rect(540, 220, 160, 200, 20), circle(570, 240, 50), circle(670, 240, 50)), "peach", label="Toast 2")
    t.region("body", rect(200, 340, 600, 440, 110), "skyblue")
    t.region("slot_1", rect(290, 360, 180, 40, 18), "black", label="Slot 1")
    t.region("slot_2", rect(530, 360, 180, 40, 18), "black", label="Slot 2")
    t.region("lever", rect(800, 470, 70, 50, 18), "red")
    t.region("dial", circle(700, 660, 45), "white")
    t.region("feet", rect(230, 770, 540, 60, 24), "grey")
    face(t, 450, 560, 1.2)
    return t


def kettle():
    t = Template("kettle", "Kettle", CAT)
    t.region("handle", band([(320, 330), (360, 180), (640, 180), (680, 330)], 50), "black")
    t.region("spout", poly([(700, 600), (860, 460), (900, 490), (760, 680)], 24), "red")
    t.region("body", union(poly([(280, 330), (720, 330), (800, 820), (200, 820)], 60)), "red")
    t.region("lid", ellipse(500, 330, 180, 40), "white")
    t.region("knob", circle(500, 290, 40), "black")
    t.region("base", rect(180, 790, 640, 80, 30), "black")
    t.region("window", rect(300, 450, 60, 260, 26), "skyblue")
    for x in (820, 880):
        t.line([(x + 30, 420), (x + 10, 360), (x + 40, 300)], 10)
    face(t, 540, 560, 1.1)
    return t


def blender():
    t = Template("blender", "Blender", CAT)
    t.region("lid", rect(320, 100, 360, 80, 30), "black")
    jar = poly([(320, 170), (680, 170), (620, 600), (380, 600)], 20)
    t.region("jar", jar.intersection(halfplane_above(330)), "skyblue", label="Jar")
    t.region("smoothie", jar.intersection(halfplane_below(330)), "pink")
    t.region("strawberry", union(circle(460, 420, 50), poly([(415, 440), (505, 440), (460, 510)], 10)), "red")
    t.region("banana", lens((540, 460), -30, 140, 50), "yellow")
    t.region("handle", band([(660, 220), (760, 260), (740, 500), (650, 520)], 44), "black")
    t.region("base", poly([(330, 590), (670, 590), (720, 880), (280, 880)], 30), "grey")
    for i, x in enumerate((400, 500, 600)):
        t.region(f"button_{i + 1}", circle(x, 760, 36), ["green", "yellow", "red"][i], label=f"Button {i + 1}")
    return t


def cooking_pot():
    t = Template("cooking_pot", "Cooking Pot", CAT)
    t.region("handle_left", rect(100, 450, 160, 70, 30), "black", label="Left handle")
    t.region("handle_right", rect(740, 450, 160, 70, 30), "black", label="Right handle")
    t.region("pot", rect(200, 380, 600, 450, 60), "red")
    t.region("stripe", rect(200, 620, 600, 70), "white")
    t.region("lid", ellipse(500, 380, 330, 70), "grey")
    t.region("knob", ellipse(500, 300, 70, 40), "black")
    for x in (330, 670):
        t.line([(x, 260), (x - 25, 200), (x + 20, 140), (x - 10, 90)], 10)
    face(t, 500, 520, 1.0)
    return t


def fork_spoon():
    t = Template("fork_spoon", "Fork and Spoon", CAT)
    t.region("plate", circle(500, 500, 350), "white")
    t.region("plate_middle", circle(500, 500, 250), "skyblue", label="Middle of plate")
    t.region("fork_handle", rotated(rect(470, 430, 60, 460, 30), -30), "grey", label="Fork handle")
    tines = union(rect(420, 160, 160, 120, 40), *[rect(425 + 45 * k, 60, 30, 160, 14) for k in range(4)])
    t.region("fork", rotated(union(tines, rect(470, 260, 60, 200)), -30), "grey")
    t.region("spoon_handle", rotated(rect(470, 430, 60, 460, 30), 30), "grey", label="Spoon handle")
    t.region("spoon", rotated(ellipse(500, 260, 110, 160), 30), "grey")
    return t


def rocking_chair():
    t = Template("rocking_chair", "Rocking Chair", CAT)
    t.region("rocker", band([(150, 790), (450, 870), (800, 820)], 50), "brown")
    t.region("back_post", rotated(rect(220, 120, 60, 700, 26), -8, (250, 800)), "brown", label="Back post")
    t.region("leg_front", rect(620, 560, 56, 270, 24), "brown", label="Front leg")
    back = rotated(rect(270, 170, 220, 420, 30), -8, (250, 800))
    for i, part in enumerate(vbands(back, [375])):
        t.region(f"slat_{i + 1}", part.buffer(-10), "orange", label=f"Back slat {i + 1}")
    t.region("seat", poly([(250, 560), (720, 560), (720, 630), (250, 630)], 20), "brown")
    t.region("cushion", rect(290, 510, 400, 70, 30), "red")
    t.region("arm", band([(300, 420), (650, 420), (680, 470)], 44), "brown")
    t.region("arm_post", rect(625, 440, 50, 130, 20), "brown", label="Arm post")
    return t


def wardrobe():
    t = Template("wardrobe", "Wardrobe", CAT)
    t.region("crown", rect(180, 100, 640, 80, 30), "brown")
    t.region("body", rect(210, 160, 580, 700, 20), "brown")
    t.region("door_left", rect(240, 190, 250, 470, 16), "orange", label="Left door")
    t.region("door_right", rect(510, 190, 250, 470, 16), "orange", label="Right door")
    t.region("drawer", rect(240, 690, 520, 140, 16), "orange")
    t.region("handle_left", circle(460, 430, 26), "yellow", label="Left handle")
    t.region("handle_right", circle(540, 430, 26), "yellow", label="Right handle")
    t.region("drawer_handle", rect(450, 745, 100, 30, 14), "yellow", label="Drawer handle")
    t.region("star", star(365, 330, 70), "yellow")
    t.region("moon", circle(635, 330, 70).difference(circle(665, 305, 60)), "yellow")
    t.region("feet", rect(230, 850, 540, 50, 16), "brown")
    return t


def washing_machine():
    t = Template("washing_machine", "Washing Machine", CAT)
    t.region("body", rect(200, 110, 600, 790, 40), "white")
    t.region("panel", rect(200, 110, 600, 160, 40), "grey")
    t.region("knob", circle(320, 190, 45), "white")
    t.region("screen", rect(450, 160, 160, 60, 14), "skyblue")
    t.region("button", circle(700, 190, 30), "red")
    t.region("door", circle(500, 570, 240), "grey")
    t.region("glass", circle(500, 570, 180), "skyblue")
    t.region("sock", band([(410, 640), (470, 560), (540, 560)], 60), "red")
    t.region("shirt", poly([(520, 450), (600, 450), (640, 500), (610, 530), (600, 610), (520, 610), (520, 530), (490, 500)], 12), "yellow")
    for x, y in [(420, 470), (600, 680)]:
        t.closed_line([(x - 20, y), (x, y - 20), (x + 20, y), (x, y + 20)], 7)
    return t


def vacuum_cleaner():
    t = Template("vacuum_cleaner", "Vacuum Cleaner", CAT)
    t.region("hose", band([(370, 620), (330, 480), (480, 380), (640, 300)], 50), "grey")
    t.region("wand", band([(640, 300), (760, 760)], 44, smooth=False), "grey")
    t.region("nozzle", rect(650, 750, 260, 70, 30), "black")
    t.region("body", ellipse(320, 690, 230, 160), "red")
    t.region("top", ellipse(320, 640, 130, 60), "yellow")
    t.region("wheel_1", circle(200, 830, 60), "black", label="Wheel 1")
    t.region("wheel_2", circle(440, 830, 60), "black", label="Wheel 2")
    t.region("handle", rect(590, 230, 110, 60, 26), "black")
    face(t, 320, 720, 0.9)
    return t


def telephone():
    t = Template("telephone", "Telephone", CAT)
    t.region("cord", band([(220, 560), (120, 660), (180, 780), (110, 880)], 24), "black")
    t.region("base", poly([(220, 470), (780, 470), (850, 820), (150, 820)], 50), "red")
    t.region("handset", union(rect(180, 280, 640, 90, 45), ellipse(220, 400, 90, 70), ellipse(780, 400, 90, 70)), "red")
    t.region("dial", circle(500, 640, 150), "white")
    for i in range(10):
        a = math.radians(-60 + i * 30)
        if i < 9:
            t.dot(500 + 105 * math.cos(a), 640 + 105 * math.sin(a), 18)
    t.region("middle", circle(500, 640, 50), "red")
    return t


def picture_frame():
    t = Template("picture_frame", "Picture Frame", CAT)
    t.line([(500, 80), (300, 180)], 8, smooth=False)
    t.line([(500, 80), (700, 180)], 8, smooth=False)
    t.region("nail", circle(500, 80, 34), "grey")
    t.region("frame", rect(160, 160, 680, 700, 24), "orange")
    pic = rect(240, 240, 520, 540, 10)
    t.region("sky", pic, "skyblue")
    t.region("sun", circle(650, 340, 60), "yellow")
    t.region("mountain", poly([(240, 700), (420, 380), (600, 700)], 10).intersection(pic), "grey")
    t.region("hill", circle(620, 900, 280).intersection(pic), "green")
    t.region("cloud", union(circle(330, 320, 40), circle(380, 300, 50), circle(430, 320, 40)), "white")
    return t


def house_plant():
    t = Template("house_plant", "House Plant", CAT)
    for i, a in enumerate((-150, -115, -85, -60, -30)):
        t.region(f"leaf_{i + 1}", lens((500, 560), a, 360 if i in (1, 3) else 300, 130), "green", label=f"Leaf {i + 1}")
    t.region("saucer", ellipse(500, 880, 230, 45), "brown")
    t.region("pot", poly([(320, 560), (680, 560), (630, 870), (370, 870)], 26), "orange")
    t.region("rim", rect(300, 540, 400, 80, 26), "orange")
    t.region("stripe", band([(300, 720), (700, 720)], 50, smooth=False).intersection(poly([(320, 560), (680, 560), (630, 870), (370, 870)], 26)),
             "white")
    face(t, 500, 640, 0.8)
    return t


def stool():
    t = Template("stool", "Stool", CAT)
    t.region("leg_back", rect(475, 400, 50, 420, 20), "brown", label="Back leg")
    t.region("leg_left", band([(380, 410), (260, 880)], 56, smooth=False), "brown", label="Left leg")
    t.region("leg_right", band([(620, 410), (740, 880)], 56, smooth=False), "brown", label="Right leg")
    t.region("rung", rect(300, 640, 400, 40, 18), "brown")
    t.region("seat_side", rect(220, 330, 560, 90, 40), "red", label="Seat edge")
    t.region("seat", ellipse(500, 330, 280, 80), "red")
    t.region("cushion", ellipse(500, 320, 180, 45), "yellow")
    return t


def laundry_basket():
    t = Template("laundry_basket", "Laundry Basket", CAT)
    t.region("shirt", poly([(260, 420), (350, 280), (440, 280), (480, 340), (440, 380), (430, 460)], 20), "red")
    t.region("sock", band([(560, 430), (600, 260), (690, 250)], 70), "yellow")
    t.region("towel", rect(430, 330, 160, 160, 30), "skyblue")
    basket = poly([(180, 420), (820, 420), (740, 880), (260, 880)], 30)
    t.region("basket", basket, "brown")
    t.region("rim", rect(160, 400, 680, 70, 30), "orange")
    clipped_lines(t, basket.difference(rect(160, 400, 680, 70)), [((x, 450), (x + (500 - x) * 0.12, 900)) for x in range(260, 760, 80)]
                  + [((150, y), (850, y)) for y in (560, 660, 760)], 10, 8)
    t.region("handle_left", rect(230, 500, 100, 50, 24), "orange", label="Left handle")
    t.region("handle_right", rect(670, 500, 100, 50, 24), "orange", label="Right handle")
    return t


def mailbox():
    t = Template("mailbox", "Postbox", CAT)
    t.region("grass", wave_strip(-10, 1010, 860, 1010, 10, 10), "green")
    t.region("post", rect(450, 520, 100, 380, 20), "brown")
    t.region("letter", rotated(rect(150, 300, 220, 140, 10), -15, (260, 370)), "white")
    t.region("box", union(rect(260, 300, 480, 260, 20), ellipse(500, 300, 240, 110).intersection(halfplane_above(320))), "blue")
    t.region("door", union(rect(660, 310, 80, 240, 10), ellipse(700, 310, 40, 100).intersection(halfplane_above(320))), "skyblue")
    t.region("flag_pole", rect(280, 280, 36, 160, 14), "red", label="Flag pole")
    t.region("flag", rect(280, 200, 120, 90, 14), "red")
    t.region("heart", _heart(500, 400, 60), "pink")
    t.line(rot_pts([(150, 300), (260, 380), (370, 300)], -15, (260, 370)), 8, smooth=False)
    return t


TEMPLATES = [
    chair, table, bed, lamp, sofa, wall_clock, teapot, mug, armchair, bookshelf,
    television, window, door, fridge, oven, toaster, kettle, blender, cooking_pot, fork_spoon,
    rocking_chair, wardrobe, washing_machine, vacuum_cleaner, telephone, picture_frame, house_plant, stool, laundry_basket,
    mailbox,
]
