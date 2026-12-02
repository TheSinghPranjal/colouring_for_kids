"""Construction Site: big busy machines, tools and building things."""

import math

from lib import (
    Template,
    annulus,
    band,
    blob,
    circle,
    ellipse,
    lens,
    poly,
    rect,
    star,
    union,
)
from sketches.kit import hbands, rotated, vbands, wavy

CAT = "construction_site"


def _ground(t, y=860, colour="brown"):
    t.region("ground", blob([(-20, y), (300, y - 20), (700, y + 10), (1020, y - 10), (1020, 1020), (-20, 1020)]), colour)


def _wheel(t, name, x, y, r, label, hub=0.42):
    t.region(name, circle(x, y, r), "black", label=label)
    t.region(f"{name}_hub", circle(x, y, r * hub), "grey", label=f"{label} middle")


def _tracks(t, x, y, w, h):
    t.region("tracks", rect(x, y, w, h, h / 2), "black")
    for i, cx in enumerate((x + h / 2, x + w - h / 2)):
        t.region(f"track_wheel_{i + 1}", circle(cx, y + h / 2, h * 0.32), "grey", label=f"Track wheel {i + 1}")


def crane():
    t = Template("crane", "Crane", CAT)
    _ground(t, 880, "grey")
    t.region("tower", rect(300, 230, 90, 640), "yellow")
    t.region("jib", rect(120, 170, 780, 70, 10), "yellow", label="Long arm")
    t.region("weight", rect(130, 240, 120, 110, 10), "grey", label="Counterweight")
    t.region("cabin", rect(390, 240, 110, 100, 14), "blue")
    t.region("hook_block", rect(700, 520, 80, 60, 14), "black", label="Hook block")
    t.region("beam", rect(600, 640, 280, 60, 10), "red", label="Steel beam")
    t.line([(740, 240), (740, 520)], 7, smooth=False)
    t.line([(700, 580), (640, 640)], 7, smooth=False)
    t.line([(780, 580), (840, 640)], 7, smooth=False)
    for y in range(260, 860, 90):
        t.line([(305, y), (385, y + 80)], 7, smooth=False)
    return t


def bulldozer():
    t = Template("bulldozer", "Bulldozer", CAT)
    _ground(t)
    _tracks(t, 250, 690, 500, 150)
    t.region("body", rect(270, 470, 430, 230, 30), "yellow")
    t.region("cab", rect(420, 260, 230, 220, 20), "yellow")
    t.region("window", rect(450, 290, 170, 140, 16), "skyblue")
    t.region("arm", band([(690, 620), (820, 650)], 40, smooth=False), "grey")
    t.region("blade", poly([(800, 500), (900, 470), (930, 840), (820, 820)], 26), "grey")
    t.region("pipe", rect(320, 380, 40, 100, 10), "black", label="Exhaust pipe")
    return t


def dump_truck():
    t = Template("dump_truck", "Dump Truck", CAT)
    _ground(t, 880)
    t.region("load", wavy(390, 360, 200, 0.06, 9, ry=100).intersection(rect(150, 200, 520, 200)), "brown", label="Dirt load")
    t.region("bed", poly([(120, 340), (640, 340), (600, 620), (160, 620)], 30), "orange", label="Dump bed")
    t.region("cab", poly([(640, 380), (790, 380), (880, 520), (880, 700), (640, 700)], 30), "orange")
    t.region("window", poly([(680, 410), (770, 410), (840, 520), (680, 520)], 16), "skyblue")
    t.region("chassis", rect(130, 600, 770, 100, 20), "grey")
    _wheel(t, "wheel_back", 270, 740, 100, "Back wheel")
    _wheel(t, "wheel_front", 750, 740, 100, "Front wheel")
    return t


def road_roller():
    t = Template("road_roller", "Road Roller", CAT)
    t.region("road", rect(-20, 860, 1040, 160), "black")
    t.region("roller", rect(560, 600, 340, 260, 130), "grey", label="Front roller")
    t.region("roller_middle", ellipse(730, 730, 90, 90), "yellow", label="Roller middle")
    t.region("body", rect(130, 480, 500, 220, 30), "yellow")
    t.region("roof", rect(140, 220, 300, 50, 20), "yellow")
    t.region("post_1", rect(160, 260, 30, 230), "grey", label="Roof post 1")
    t.region("post_2", rect(390, 260, 30, 230), "grey", label="Roof post 2")
    t.region("seat", rect(220, 380, 140, 100, 20), "black")
    _wheel(t, "wheel", 260, 760, 110, "Back wheel")
    for x in range(30, 1000, 120):
        t.line([(x, 940), (x + 60, 940)], 10, smooth=False)
    return t


def forklift():
    t = Template("forklift", "Forklift", CAT)
    _ground(t, 880, "grey")
    t.region("mast", rect(650, 160, 50, 640), "grey")
    t.region("fork", union(rect(700, 700, 240, 34, 8), rect(700, 560, 30, 170)), "black")
    t.region("box", rect(720, 470, 210, 230, 10), "brown", label="Crate")
    t.region("body", poly([(170, 520), (650, 520), (650, 790), (170, 790)], 30), "orange")
    t.region("roof", rect(250, 250, 370, 40, 16), "orange")
    t.region("post_1", rect(260, 280, 30, 250), "black", label="Roof post 1")
    t.region("post_2", rect(580, 280, 30, 250), "black", label="Roof post 2")
    t.region("seat", rect(330, 400, 150, 130, 30), "black")
    _wheel(t, "wheel_back", 290, 800, 85, "Back wheel")
    _wheel(t, "wheel_front", 560, 800, 85, "Front wheel")
    t.line([(720, 585), (930, 585)], 8, smooth=False)
    return t


def cherry_picker():
    t = Template("cherry_picker", "Cherry Picker", CAT)
    _ground(t, 880, "grey")
    t.region("arm_low", band([(380, 600), (560, 380)], 70, smooth=False), "yellow", label="Lower arm")
    t.region("arm_high", band([(560, 380), (720, 240)], 60, smooth=False), "yellow", label="Upper arm")
    t.region("bucket", rect(650, 110, 230, 150, 20), "orange", label="Basket")
    t.region("rail", rect(650, 110, 230, 40, 14), "white")
    t.region("truck", rect(120, 580, 640, 160, 30), "white")
    t.region("cab", poly([(760, 600), (850, 600), (920, 680), (920, 740), (760, 740)], 20), "white")
    t.region("window", poly([(780, 620), (840, 620), (880, 680), (780, 680)], 10), "skyblue")
    t.region("stripe", rect(120, 650, 800, 40), "orange")
    _wheel(t, "wheel_back", 260, 780, 75, "Back wheel")
    _wheel(t, "wheel_front", 760, 780, 75, "Front wheel")
    return t


def wrecking_ball():
    t = Template("wrecking_ball", "Wrecking Ball", CAT)
    t.region("arm", band([(160, 860), (720, 160)], 70, smooth=False), "yellow")
    t.region("base", rect(60, 780, 330, 140, 30), "yellow")
    t.region("tracks", rect(40, 900, 380, 70, 34), "black")
    t.region("ball", circle(760, 640, 140), "grey")
    t.region("shine", lens((710, 590), -60, 90, 40), "white")
    t.line([(720, 170), (760, 500)], 9, smooth=False)
    t.region("wall", rect(820, 380, 160, 500), "red", label="Old wall")
    t.region("brick_1", rect(870, 300, 90, 50, 8), "red", label="Flying brick")
    for y in range(440, 880, 60):
        t.line([(830, y), (970, y)], 7, smooth=False)
    return t


def hard_hat():
    t = Template("hard_hat", "Hard Hat", CAT)
    t.region("brim", ellipse(500, 680, 390, 100), "yellow")
    t.region("dome", ellipse(500, 640, 300, 360).intersection(rect(200, 260, 600, 400)), "yellow")
    t.region("ridge", ellipse(500, 520, 60, 260).intersection(rect(430, 250, 140, 420)), "orange")
    t.region("sticker", star(330, 520, 60), "red")
    t.region("light", rect(450, 400, 100, 70, 20), "white", label="Head torch")
    t.region("strap", band([(260, 720), (500, 850), (740, 720)], 30), "black")
    return t


def traffic_cone():
    t = Template("traffic_cone", "Traffic Cone", CAT)
    t.region("base", rect(220, 790, 560, 90, 30), "orange")
    cone = poly([(440, 140), (560, 140), (720, 800), (280, 800)], 30)
    parts = hbands(cone, [340, 460, 600, 700])
    for i, part in enumerate(parts):
        t.region(f"band_{i + 1}", part, "orange" if i % 2 == 0 else "white", label=f"Cone stripe {i + 1}")
    return t


def toolbox():
    t = Template("toolbox", "Toolbox", CAT)
    t.region("handle", annulus(500, 360, 110, 70).intersection(rect(370, 230, 260, 130)), "black")
    t.region("screwdriver", rotated(union(rect(330, 220, 40, 200, 10), rect(320, 150, 60, 90, 20)), -15, (350, 300)), "blue",
             label="Screwdriver")
    t.region("wrench", rotated(union(rect(640, 200, 40, 220, 14), circle(660, 200, 50)), 15, (660, 300)), "grey", label="Spanner")
    t.region("box", rect(160, 380, 680, 440, 30), "red")
    t.region("lid", rect(140, 360, 720, 110, 30), "red")
    t.region("latch", rect(460, 430, 80, 70, 14), "grey")
    t.region("label", rect(330, 560, 340, 160, 20), "white")
    t.region("label_star", star(500, 640, 60), "yellow", label="Label star")
    return t


def hammer():
    t = Template("hammer", "Hammer", CAT)
    t.region("handle", rotated(rect(460, 300, 80, 610, 36), 30, (500, 500)), "brown")
    t.region("grip", rotated(rect(460, 700, 80, 210, 36), 30, (500, 500)), "red")
    head = union(rect(330, 210, 300, 140, 24), poly([(610, 220), (760, 150), (730, 250), (620, 340)], 14))
    t.region("head", rotated(head, 30, (500, 500)), "grey")
    t.region("nail", union(rect(760, 630, 30, 180), ellipse(775, 630, 60, 18)), "grey")
    t.region("plank", rect(560, 800, 420, 110, 10), "orange", label="Plank")
    return t


def saw():
    t = Template("saw", "Saw", CAT)
    teeth = [(260, 640)]
    for k in range(14):
        x = 260 + k * 45
        teeth += [(x + 22, 690), (x + 45, 650)]
    blade = poly([(260, 430), (900, 560), (900, 640)] + list(reversed(teeth)), 4)
    t.region("blade", blade, "grey")
    t.region("handle", union(rect(80, 380, 230, 300, 70)), "red")
    t.region("hole", ellipse(190, 530, 50, 90), "white", label="Handle hole")
    t.region("log", rect(300, 800, 560, 120, 60), "brown")
    t.region("log_end", ellipse(860, 860, 50, 60), "orange", label="Log end")
    t.dot(290, 470, 14)
    t.dot(290, 590, 14)
    return t


def screwdriver():
    t = Template("screwdriver", "Screwdriver", CAT)
    a = -35
    t.region("handle", rotated(rect(420, 520, 160, 360, 70), a), "yellow")
    t.region("grip_1", rotated(rect(420, 620, 160, 50), a).intersection(rotated(rect(420, 520, 160, 360, 70), a)), "black",
             label="Grip stripe 1")
    t.region("grip_2", rotated(rect(420, 740, 160, 50), a).intersection(rotated(rect(420, 520, 160, 360, 70), a)), "black",
             label="Grip stripe 2")
    t.region("shaft", rotated(rect(470, 160, 60, 380, 10), a), "grey")
    t.region("tip", rotated(poly([(470, 170), (530, 170), (515, 100), (485, 100)]), a), "grey")
    t.region("screw", union(circle(160, 200, 60), rect(140, 240, 40, 140, 10)), "grey")
    t.line([(120, 200), (200, 200)], 9, smooth=False)
    return t


def wrench():
    t = Template("wrench", "Spanner", CAT)
    a = 40
    body = union(rect(440, 260, 120, 500, 50), circle(500, 230, 140), circle(500, 790, 120))
    body = body.difference(rect(460, 60, 80, 170)).difference(circle(500, 790, 55))
    t.region("wrench", rotated(body, a), "grey", label="Spanner")
    t.region("grip", rotated(rect(440, 380, 120, 260, 40), a), "blue")
    t.region("nut", star(820, 220, 80, 70, n=6, r=6), "yellow")
    t.region("nut_hole", circle(820, 220, 32), "white", label="Nut hole")
    t.region("bolt", union(rect(120, 760, 120, 60, 10), rect(155, 810, 50, 150, 10)), "grey")
    return t


def pliers():
    t = Template("pliers", "Pliers", CAT)
    t.region("handle_left", band([(430, 540), (360, 760), (320, 920)], 70), "red", label="Left handle")
    t.region("handle_right", band([(570, 540), (640, 760), (680, 920)], 70), "red", label="Right handle")
    t.region("jaw_left", poly([(470, 560), (420, 300), (460, 120), (510, 140), (520, 540)], 20), "grey", label="Left jaw")
    t.region("jaw_right", poly([(530, 560), (580, 300), (540, 120), (490, 140), (480, 540)], 20).difference(
        poly([(470, 560), (420, 300), (460, 120), (510, 140), (520, 540)], 20)), "grey", label="Right jaw")
    t.region("pivot", circle(500, 520, 50), "black")
    return t


def drill():
    t = Template("drill", "Drill", CAT)
    t.region("bit", poly([(780, 330), (950, 345), (950, 375), (780, 390)], 6), "grey", label="Drill bit")
    t.region("chuck", rect(690, 300, 110, 120, 20), "black")
    t.region("body", rect(180, 240, 540, 240, 100), "green")
    t.region("handle", poly([(300, 440), (480, 440), (450, 760), (300, 760)], 30), "green")
    t.region("battery", rect(240, 740, 300, 130, 30), "black")
    t.region("trigger", rect(460, 480, 60, 90, 20), "red")
    t.region("vent", ellipse(320, 360, 70, 50), "lightgreen")
    for y in (335, 360, 385):
        t.line([(270, y), (370, y)], 6, smooth=False)
    return t


def paint_roller():
    t = Template("paint_roller", "Paint Roller", CAT)
    t.region("wall_paint", band([(140, 840), (140, 180)], 200, smooth=False), "skyblue", label="Painted stripe")
    t.region("handle", rect(560, 600, 70, 330, 30), "red")
    t.region("frame", band([(595, 610), (595, 470), (420, 440), (420, 400)], 26), "grey")
    t.region("roller", rect(240, 220, 380, 180, 80), "skyblue")
    t.region("roller_end", ellipse(620, 310, 40, 90), "white", label="Roller end")
    t.region("drip", union(circle(320, 470, 34), poly([(290, 465), (320, 410), (350, 465)])), "skyblue")
    return t


def paint_tin():
    t = Template("paint_tin", "Paint Tin", CAT)
    t.region("handle", annulus(500, 360, 290, 250).intersection(rect(150, 40, 700, 320)), "grey")
    t.region("tin", rect(230, 360, 540, 520, 40), "grey")
    t.region("paint", ellipse(500, 360, 270, 70), "red", label="Paint")
    t.region("drip_1", union(rect(300, 360, 70, 200, 35), circle(335, 560, 35)), "red", label="Drip 1")
    t.region("drip_2", union(rect(620, 360, 60, 130, 30), circle(650, 490, 30)), "red", label="Drip 2")
    t.region("label", rect(290, 600, 420, 200, 20), "white")
    t.region("label_drop", union(circle(500, 720, 50), poly([(455, 705), (500, 620), (545, 705)])), "blue", label="Paint drop")
    t.region("brush", rotated(union(rect(800, 380, 60, 300, 20), rect(780, 660, 100, 140, 20)), -15, (830, 600)), "brown",
             label="Brush")
    return t


def ladder():
    t = Template("ladder", "Ladder", CAT)
    t.region("rail_left", rotated(rect(300, 100, 60, 820, 20), -6, (500, 500)), "orange", label="Left side")
    t.region("rail_right", rotated(rect(640, 100, 60, 820, 20), 6, (500, 500)), "orange", label="Right side")
    for i, y in enumerate(range(200, 880, 140)):
        w = 270 + (y - 200) * 0.16
        t.region(f"step_{i + 1}", rect(500 - w / 2, y, w, 50, 10), "brown", label=f"Step {i + 1}")
    t.region("paint_pot", rect(700, 780, 150, 140, 20), "blue", label="Paint pot")
    return t


def bricks():
    t = Template("bricks", "Bricks", CAT)
    layout = [(140, 640, 340), (500, 640, 340), (320, 480, 340), (230, 320, 220)]
    for i, (x, y, w) in enumerate(layout):
        t.region(f"brick_{i + 1}", rect(x, y, w, 140, 16), ["red", "orange", "red", "brown"][i], label=f"Brick {i + 1}")
    t.region("trowel", rotated(poly([(560, 200), (820, 260), (700, 430)], 20), 0), "grey")
    t.region("trowel_handle", band([(700, 230), (850, 120)], 40, smooth=False), "brown", label="Trowel handle")
    t.region("mortar", ellipse(500, 860, 380, 60), "grey", label="Cement")
    for x, y in [(230, 690), (410, 690), (590, 690), (770, 690), (410, 530), (590, 530)]:
        t.dot(x, y, 12)
    return t


def brick_wall():
    t = Template("brick_wall", "Brick Wall", CAT)
    k = 0
    for row in range(4):
        y = 230 + row * 150
        off = 0 if row % 2 == 0 else -120
        x = 120 + off
        while x < 880:
            x0, x1 = max(x, 120), min(x + 240, 880)
            if x1 - x0 > 80:
                k += 1
                t.region(f"brick_{k}", rect(x0, y, x1 - x0, 150), "red" if k % 2 else "orange", label=f"Brick {k}")
            x += 240
    return t


def tape_measure():
    t = Template("tape_measure", "Tape Measure", CAT)
    t.region("tape", rect(600, 600, 360, 90), "yellow", label="Tape")
    t.region("tip", rect(940, 580, 30, 130, 8), "grey")
    t.region("case", rect(160, 260, 480, 480, 120), "yellow", label="Case")
    t.region("ring", circle(400, 500, 160), "black")
    t.region("middle", circle(400, 500, 80), "grey")
    t.region("button", rect(250, 200, 120, 70, 20), "red")
    t.region("clip", rect(150, 560, 60, 160, 20), "grey", label="Belt clip")
    for x in range(640, 940, 50):
        t.line([(x, 610), (x, 650)], 7, smooth=False)
    return t


def spirit_level():
    t = Template("spirit_level", "Spirit Level", CAT)
    body = rect(80, 400, 840, 200, 30)
    t.region("body", body, "yellow")
    t.region("end_left", rect(80, 400, 90, 200, 30), "black", label="Left end")
    t.region("end_right", rect(830, 400, 90, 200, 30), "black", label="Right end")
    t.region("window", rect(380, 440, 240, 120, 50), "lightgreen", label="Bubble window")
    t.region("bubble", ellipse(500, 500, 50, 34), "white")
    t.region("hole_left", ellipse(270, 500, 60, 50), "white", label="Left hole")
    t.region("hole_right", ellipse(730, 500, 60, 50), "white", label="Right hole")
    t.line([(440, 450), (440, 550)], 7, smooth=False)
    t.line([(560, 450), (560, 550)], 7, smooth=False)
    return t


def nuts_bolts():
    t = Template("nuts_bolts", "Nuts and Bolts", CAT)
    t.region("bolt_head", star(300, 280, 140, 125, n=6, r=10), "grey", label="Bolt head")
    t.region("bolt", rect(250, 380, 100, 480, 10), "grey", label="Bolt")
    for y in range(420, 860, 50):
        t.line([(255, y), (345, y + 25)], 7, smooth=False)
    for i, (x, y, c) in enumerate([(650, 280, "yellow"), (760, 600, "orange"), (560, 800, "yellow")]):
        t.region(f"nut_{i + 1}", star(x, y, 120, 105, n=6, r=10), c, label=f"Nut {i + 1}")
        t.region(f"hole_{i + 1}", circle(x, y, 50), "white", label=f"Nut {i + 1} hole")
    t.region("washer", annulus(160, 820, 90, 40), "grey")
    return t


def safety_vest():
    t = Template("safety_vest", "Safety Vest", CAT)
    left = poly([(200, 250), (380, 200), (460, 520), (460, 880), (180, 880), (160, 420)], 40)
    right = poly([(800, 250), (620, 200), (540, 520), (540, 880), (820, 880), (840, 420)], 40)
    t.region("left", left, "orange", label="Left side")
    t.region("right", right, "orange", label="Right side")
    for i, y in enumerate((560, 720)):
        t.region(f"stripe_left_{i + 1}", rect(150, y, 320, 60).intersection(left), "grey", label=f"Left shiny stripe {i + 1}")
        t.region(f"stripe_right_{i + 1}", rect(530, y, 320, 60).intersection(right), "grey", label=f"Right shiny stripe {i + 1}")
    t.region("pocket", rect(230, 380, 140, 110, 16), "orange")
    t.region("badge", rect(620, 380, 150, 110, 16), "white", label="Name badge")
    return t


def work_boots():
    t = Template("work_boots", "Work Boots", CAT)
    for i, x in enumerate((100, 520)):
        k = i + 1
        boot = poly([(x + 40, 260), (x + 220, 260), (x + 240, 560), (x + 380, 620), (x + 380, 760), (x + 20, 760)], 40)
        t.region(f"boot_{k}", boot, "brown", label=f"Boot {k}")
        t.region(f"cuff_{k}", rect(x + 30, 230, 220, 80, 30), "orange", label=f"Boot {k} top")
        t.region(f"toe_{k}", ellipse(x + 330, 690, 70, 70).intersection(boot), "grey", label=f"Boot {k} toe cap")
        t.region(f"sole_{k}", rect(x, 760, 400, 70, 26), "black", label=f"Boot {k} sole")
        for y in (380, 450, 520):
            t.line([(x + 120, y), (x + 220, y + 20)], 8, smooth=False)
    return t


def roadwork_sign():
    t = Template("roadwork_sign", "Roadworks Sign", CAT)
    t.region("leg_left", band([(420, 640), (300, 920)], 34, smooth=False), "grey", label="Left leg")
    t.region("leg_right", band([(580, 640), (700, 920)], 34, smooth=False), "grey", label="Right leg")
    t.region("sign", poly([(500, 110), (880, 720), (120, 720)], 50), "red")
    t.region("inner", poly([(500, 250), (760, 670), (240, 670)], 30), "white")
    t.region("worker", union(circle(470, 420, 40), poly([(430, 470), (520, 470), (560, 630), (400, 630)], 16)), "black", label="Worker")
    t.region("pile", ellipse(620, 630, 80, 40).intersection(rect(530, 580, 180, 50)), "black", label="Dirt pile")
    return t


def barrier():
    t = Template("barrier", "Road Barrier", CAT)
    t.region("leg_left", rect(190, 350, 60, 520, 14), "grey", label="Left leg")
    t.region("leg_right", rect(750, 350, 60, 520, 14), "grey", label="Right leg")
    t.region("foot_left", rect(130, 850, 180, 50, 20), "black", label="Left foot")
    t.region("foot_right", rect(690, 850, 180, 50, 20), "black", label="Right foot")
    board = rect(100, 420, 800, 180, 20)
    xs = [260, 420, 580, 740]
    for i, part in enumerate(vbands(board, xs)):
        stripe = part
        t.region(f"stripe_{i + 1}", stripe, "red" if i % 2 == 0 else "white", label=f"Board stripe {i + 1}")
    t.region("lamp_left", circle(220, 330, 60), "yellow", label="Left lamp")
    t.region("lamp_right", circle(780, 330, 60), "yellow", label="Right lamp")
    return t


def scaffold():
    t = Template("scaffold", "Scaffolding", CAT)
    _ground(t, 900, "grey")
    t.region("house", rect(180, 260, 560, 640), "white", label="New house")
    t.region("window_1", rect(260, 350, 150, 150, 10), "skyblue", label="Window 1")
    t.region("window_2", rect(510, 350, 150, 150, 10), "skyblue", label="Window 2")
    t.region("door", rect(390, 680, 140, 220, 20), "brown")
    for x in (120, 800):
        t.region(f"pole_{1 if x < 500 else 2}", rect(x, 200, 40, 700, 10), "yellow", label=f"Pole {1 if x < 500 else 2}")
    t.region("plank_1", rect(100, 540, 860, 40, 10), "orange", label="Plank 1")
    t.region("plank_2", rect(100, 200, 860, 40, 10), "orange", label="Plank 2")
    t.region("bucket", rect(820, 430, 100, 110, 16), "blue")
    return t


def jackhammer():
    t = Template("jackhammer", "Jackhammer", CAT)
    t.region("road", rect(-20, 820, 1040, 200), "grey")
    t.region("crack", poly([(420, 820), (470, 880), (440, 940), (520, 900), (560, 960), (580, 820)]), "black")
    t.region("handle", rect(280, 120, 440, 80, 40), "black")
    t.region("body", rect(400, 180, 200, 380, 40), "yellow")
    t.region("motor", rect(380, 300, 240, 140, 30), "orange")
    t.region("chisel", poly([(470, 560), (530, 560), (520, 800), (500, 840), (480, 800)], 8), "grey")
    t.region("dust_1", circle(330, 780, 55), "white", label="Dust 1")
    t.region("dust_2", circle(680, 780, 60), "white", label="Dust 2")
    t.region("rock_1", circle(240, 870, 40), "brown", label="Rock 1")
    t.region("rock_2", circle(760, 880, 40), "brown", label="Rock 2")
    return t


TEMPLATES = [
    crane, bulldozer, dump_truck, road_roller, forklift, cherry_picker, wrecking_ball, hard_hat, traffic_cone, toolbox,
    hammer, saw, screwdriver, wrench, pliers, drill, paint_roller, paint_tin, ladder, bricks,
    brick_wall, tape_measure, spirit_level, nuts_bolts, safety_vest, work_boots, roadwork_sign, barrier, scaffold, jackhammer,
]
