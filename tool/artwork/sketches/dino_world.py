"""Dino World: friendly dinosaurs and other prehistoric things."""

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
from sketches.kit import clipped_lines, face, hbands, sectors, vbands, wave_strip, wavy, wedge

CAT = "dino_world"


def _legs(t, xs, y, w, h, colour="green", prefix="leg"):
    for i, x in enumerate(xs):
        t.region(f"{prefix}_{i + 1}", rect(x, y, w, h, w * 0.42), colour, label=f"Leg {i + 1}")


def _head_face(t, ex, ey, mx, my, r=18, w=50):
    t.eye(ex, ey, r)
    t.smile(mx, my, w, w * 0.3)


def t_rex():
    t = Template("t_rex", "T. rex", CAT)
    t.region("tail", poly([(330, 540), (50, 760), (90, 790), (390, 660)], 30), "green")
    t.region("leg_back", union(rect(380, 640, 95, 230, 40), ellipse(430, 875, 85, 32)), "green", label="Back leg")
    t.region("body", union(ellipse(470, 540, 230, 175, -25), band([(600, 440), (670, 300)], 160)), "green")
    t.region("belly", ellipse(530, 600, 120, 95, -25), "yellow")
    t.region("leg_front", union(ellipse(520, 660, 105, 120), rect(505, 700, 100, 180, 40), ellipse(575, 878, 88, 32)),
             "green", label="Front leg")
    t.region("arm", band([(640, 470), (705, 500), (725, 465)], 38), "green")
    t.region("jaw", rect(610, 290, 250, 90, 40), "green")
    t.region("head", rect(560, 150, 320, 175, 80), "green")
    t.region("cheek", circle(700, 270, 32), "pink")
    for i, x in enumerate((420, 500, 580)):
        t.region(f"spike_{i + 1}", poly([(x - 40, 380 - (x - 420) * 0.5), (x, 300 - (x - 420) * 0.5), (x + 40, 380 - (x - 420) * 0.5)], 12),
                 "orange", label=f"Back spike {i + 1}")
    t.eye(770, 215, 20)
    t.dot(850, 200, 9)
    t.line([(760, 320), (810, 335), (860, 320)], 10)
    return t


def triceratops():
    t = Template("triceratops", "Triceratops", CAT)
    t.region("tail", poly([(250, 500), (50, 610), (270, 620)], 25), "green")
    _legs(t, (260, 360, 540, 640), 610, 92, 250)
    t.region("body", ellipse(450, 520, 270, 175), "green")
    t.region("frill", circle(690, 380, 175), "orange")
    t.region("frill_edge", annulus(690, 380, 175, 130).intersection(halfplane_above(470)), "yellow", label="Frill edge")
    t.region("head", ellipse(790, 480, 145, 105, -20), "green")
    t.region("beak", poly([(890, 430), (975, 505), (885, 555)], 22), "yellow")
    t.region("horn_1", lens((760, 395), -85, 150, 48), "white", label="Horn 1")
    t.region("horn_2", lens((830, 405), -65, 150, 48), "white", label="Horn 2")
    t.region("horn_3", lens((900, 440), -60, 90, 40), "white", label="Nose horn")
    t.eye(810, 460, 19)
    t.smile(860, 520, 50, 16)
    return t


def stegosaurus():
    t = Template("stegosaurus", "Stegosaurus", CAT)
    for i in range(5):
        a = math.radians(200 + i * 32)
        x, y = 460 + 255 * math.cos(a), 560 + 170 * math.sin(a)
        t.region(f"plate_{i + 1}", poly([(x - 60, y + 30), (x, y - 90), (x + 60, y + 30), (x, y + 70)], 20), "orange",
                 label=f"Plate {i + 1}")
    t.region("tail", poly([(240, 560), (40, 660), (60, 700), (260, 650)], 25), "green")
    t.region("spike_1", lens((90, 650), -120, 110, 40), "white", label="Tail spike 1")
    t.region("spike_2", lens((150, 630), -75, 110, 40), "white", label="Tail spike 2")
    _legs(t, (270, 370, 530, 620), 640, 90, 230)
    t.region("body", ellipse(460, 580, 255, 165), "green")
    t.region("belly", ellipse(470, 660, 170, 60).intersection(ellipse(460, 580, 255, 165).buffer(-14)), "yellow")
    t.region("neck", band([(660, 600), (790, 600)], 110), "green")
    t.region("head", ellipse(840, 590, 100, 70), "green")
    t.eye(860, 570, 16)
    t.smile(895, 615, 36, 12)
    return t


def brachiosaurus():
    t = Template("brachiosaurus", "Brachiosaurus", CAT)
    t.region("tail", poly([(230, 560), (40, 690), (70, 720), (260, 640)], 25), "teal")
    for i, (x, y, h) in enumerate([(260, 650, 230), (350, 660, 220), (520, 600, 290), (610, 600, 290)]):
        t.region(f"leg_{i + 1}", rect(x, y, 88, h, 36), "teal", label=f"Leg {i + 1}")
    t.region("body", ellipse(440, 580, 240, 150, -8), "teal")
    t.region("neck", band([(580, 500), (680, 260), (720, 130)], 115), "teal")
    t.region("head", union(ellipse(770, 120, 105, 62), circle(735, 85, 42)), "teal")
    for i, (x, y, r) in enumerate([(360, 540, 45), (480, 520, 50), (420, 640, 38)]):
        t.region(f"spot_{i + 1}", circle(x, y, r), "lightgreen", label=f"Spot {i + 1}")
    t.eye(770, 105, 15)
    t.smile(830, 140, 36, 10)
    return t


def pterodactyl():
    t = Template("pterodactyl", "Pterodactyl", CAT)
    left_wing = poly([(470, 420), (90, 300), (150, 470), (250, 590), (470, 580)], 24)
    t.region("wing_left", left_wing.intersection(halfplane_below(0).union(poly([(0, 0), (300, 0), (300, 1000), (0, 1000)]))),
             "orange", label="Left wing tip")
    t.region("wing_left_inner", left_wing.difference(poly([(0, 0), (300, 0), (300, 1000), (0, 1000)])), "orange",
             label="Left wing")
    right_wing = mirror(left_wing)
    t.region("wing_right", right_wing.intersection(poly([(700, 0), (1000, 0), (1000, 1000), (700, 1000)])), "orange",
             label="Right wing tip")
    t.region("wing_right_inner", right_wing.difference(poly([(700, 0), (1000, 0), (1000, 1000), (700, 1000)])), "orange",
             label="Right wing")
    t.region("leg_left", band([(470, 640), (440, 760)], 40), "orange", label="Left leg")
    t.region("leg_right", band([(530, 640), (560, 760)], 40), "orange", label="Right leg")
    t.region("body", ellipse(500, 530, 85, 150), "orange")
    t.region("belly", ellipse(500, 570, 50, 95), "yellow")
    t.region("crest", poly([(470, 300), (310, 210), (500, 260)], 16), "red")
    t.region("beak", poly([(540, 320), (780, 380), (540, 380)], 16), "yellow")
    t.region("head", ellipse(500, 340, 80, 65), "orange")
    t.eye(510, 330, 16)
    return t


def ankylosaurus():
    t = Template("ankylosaurus", "Ankylosaurus", CAT)
    t.region("tail", band([(220, 600), (70, 560)], 60), "brown")
    t.region("club", circle(80, 555, 60), "grey")
    _legs(t, (260, 350, 560, 650), 620, 95, 200, "brown")
    t.region("body", ellipse(470, 590, 300, 190).intersection(halfplane_above(680)), "brown")
    for i in range(5):
        a = math.radians(205 + i * 32)
        t.region(f"bump_{i + 1}", circle(470 + 230 * math.cos(a), 600 + 140 * math.sin(a), 48), "yellow", label=f"Armour {i + 1}")
    t.region("head", ellipse(810, 620, 110, 75), "brown")
    t.eye(830, 600, 17)
    t.smile(870, 645, 40, 12)
    return t


def parasaurolophus():
    t = Template("parasaurolophus", "Parasaurolophus", CAT)
    t.region("tail", poly([(260, 520), (40, 600), (60, 640), (280, 620)], 25), "purple")
    t.region("leg_back", union(rect(360, 620, 100, 250, 42), ellipse(415, 870, 80, 30)), "purple", label="Back leg")
    t.region("body", union(ellipse(450, 530, 230, 155, -12), band([(600, 470), (690, 330)], 130)), "purple")
    t.region("belly", ellipse(500, 590, 140, 80, -12), "pink")
    t.region("leg_front", union(rect(470, 630, 100, 240, 42), ellipse(530, 872, 80, 30)), "purple", label="Front leg")
    t.region("arm", band([(640, 500), (700, 560)], 40), "purple")
    t.region("crest", band([(700, 300), (560, 180)], 60), "orange")
    t.region("head", ellipse(745, 320, 115, 68, 15), "purple")
    t.region("bill", ellipse(850, 360, 66, 40, 15), "yellow")
    t.eye(740, 300, 17)
    return t


def velociraptor():
    t = Template("velociraptor", "Raptor", CAT)
    t.region("tail", poly([(330, 500), (40, 400), (60, 450), (340, 580)], 25), "orange")
    t.region("leg_back", band([(430, 560), (380, 700), (430, 860), (490, 870)], 54), "orange", label="Back leg")
    t.region("body", union(ellipse(470, 520, 170, 105, -20), band([(560, 470), (650, 330)], 100)), "orange")
    t.region("leg_front", band([(510, 570), (480, 720), (540, 870), (600, 875)], 54), "orange", label="Front leg")
    t.region("arm", band([(600, 450), (680, 520), (720, 500)], 34), "orange")
    t.region("arm_feather", lens((610, 470), 50, 120, 46), "red", label="Arm feathers")
    t.region("stripe_1", lens((380, 470), 70, 90, 34), "brown", label="Stripe 1")
    t.region("stripe_2", lens((450, 440), 70, 90, 34), "brown", label="Stripe 2")
    for i, a in enumerate((-150, -120, -90)):
        t.region(f"feather_{i + 1}", lens((650, 270), a, 110, 44), "red", label=f"Head feather {i + 1}")
    t.region("head", ellipse(710, 300, 120, 62, 8), "orange")
    t.eye(720, 285, 16)
    t.smile(790, 320, 40, 10)
    return t


def diplodocus():
    t = Template("diplodocus", "Diplodocus", CAT)
    t.region("tail", poly([(330, 540), (40, 660), (40, 690), (330, 640)], 25), "skyblue")
    _legs(t, (360, 430, 560, 630), 620, 80, 240, "skyblue")
    t.region("body", ellipse(500, 560, 220, 135), "skyblue")
    t.region("neck", band([(650, 520), (790, 380), (890, 260)], 90), "skyblue")
    t.region("head", ellipse(910, 240, 70, 48, -10), "skyblue")
    for i in range(4):
        x = 360 + 85 * i
        t.region(f"spike_{i + 1}", poly([(x - 35, 450 + abs(i - 1.5) * 18), (x, 380 + abs(i - 1.5) * 18), (x + 35, 450 + abs(i - 1.5) * 18)], 10),
                 "purple", label=f"Back spike {i + 1}")
    t.region("belly", ellipse(500, 630, 160, 55).intersection(ellipse(500, 560, 220, 135).buffer(-14)), "white")
    t.eye(915, 230, 14)
    return t


def spinosaurus():
    t = Template("spinosaurus", "Spinosaurus", CAT)
    sail = ellipse(440, 470, 230, 260).intersection(halfplane_above(470))
    for i, part in enumerate(vbands(sail, [325, 440, 555])):
        t.region(f"sail_{i + 1}", part, ["red", "orange", "red", "orange"][i], label=f"Sail {i + 1}")
    t.region("tail", poly([(260, 540), (40, 690), (70, 720), (300, 640)], 25), "teal")
    t.region("leg_back", union(rect(350, 620, 100, 250, 42), ellipse(405, 870, 80, 30)), "teal", label="Back leg")
    t.region("body", ellipse(450, 550, 240, 135, -8), "teal")
    t.region("leg_front", union(rect(470, 630, 100, 240, 42), ellipse(530, 872, 80, 30)), "teal", label="Front leg")
    t.region("neck", band([(620, 500), (700, 420)], 120), "teal")
    t.region("head", ellipse(790, 400, 170, 62, 12), "teal")
    t.region("arm", band([(640, 560), (700, 610)], 40), "teal")
    t.eye(740, 370, 17)
    t.smile(860, 430, 50, 12)
    return t


def plesiosaur():
    t = Template("plesiosaur", "Plesiosaur", CAT)
    t.region("water", wave_strip(-10, 1010, 760, 1010, 18, 5), "skyblue")
    t.region("flipper_back", lens((300, 620), 140, 190, 70), "teal", label="Back flipper")
    t.region("flipper_front", lens((560, 650), 120, 200, 74), "teal", label="Front flipper")
    t.region("tail", poly([(280, 560), (70, 660), (290, 650)], 20), "teal")
    t.region("body", ellipse(440, 590, 220, 120), "teal")
    t.region("belly", ellipse(450, 650, 150, 50).intersection(ellipse(440, 590, 220, 120).buffer(-14)), "yellow")
    t.region("flipper_front_2", lens((520, 660), 60, 200, 74), "teal", label="Near flipper")
    t.region("neck", band([(600, 540), (720, 400), (760, 270)], 90), "teal")
    t.region("head", ellipse(800, 240, 90, 56, 10), "teal")
    t.eye(805, 225, 15)
    t.smile(860, 260, 34, 10)
    return t


def pachycephalosaurus():
    t = Template("pachycephalosaurus", "Pachycephalosaurus", CAT)
    t.region("tail", poly([(260, 530), (40, 620), (60, 660), (280, 620)], 25), "lightgreen")
    t.region("leg_back", union(rect(350, 610, 100, 260, 42), ellipse(405, 870, 80, 30)), "lightgreen", label="Back leg")
    t.region("body", union(ellipse(440, 540, 220, 150, -15), band([(560, 480), (660, 400)], 140)), "lightgreen")
    t.region("leg_front", union(rect(460, 620, 100, 250, 42), ellipse(520, 872, 80, 30)), "lightgreen", label="Front leg")
    t.region("arm", band([(620, 500), (680, 560)], 40), "lightgreen")
    t.region("face", ellipse(760, 390, 110, 75), "lightgreen")
    t.region("dome", ellipse(720, 300, 115, 95).intersection(halfplane_above(350)), "orange")
    for i, a in enumerate((165, 205, 245)):
        r = math.radians(a)
        t.region(f"knob_{i + 1}", circle(720 + 120 * math.cos(r), 320 + 100 * math.sin(r), 40), "yellow", label=f"Knob {i + 1}")
    t.eye(780, 375, 17)
    t.smile(830, 420, 40, 12)
    return t


def iguanodon():
    t = Template("iguanodon", "Iguanodon", CAT)
    t.region("tail", poly([(330, 640), (60, 820), (110, 850), (380, 730)], 25), "green")
    t.region("leg_back", union(rect(380, 680, 100, 200, 42), ellipse(430, 880, 80, 30)), "green", label="Back leg")
    t.region("body", ellipse(470, 540, 170, 230, 20), "green")
    t.region("belly", ellipse(510, 570, 90, 150, 20), "yellow")
    t.region("leg_front", union(rect(490, 690, 100, 190, 42), ellipse(545, 880, 80, 30)), "green", label="Front leg")
    t.region("arm", band([(560, 450), (650, 540)], 50), "green")
    t.region("thumb", lens((650, 530), -60, 80, 36), "white", label="Thumb spike")
    t.region("neck", band([(540, 380), (600, 270)], 120), "green")
    t.region("head", ellipse(660, 240, 130, 72, 10), "green")
    t.eye(660, 220, 17)
    t.smile(740, 270, 46, 12)
    return t


def dimetrodon():
    t = Template("dimetrodon", "Dimetrodon", CAT)
    sail = ellipse(470, 610, 240, 300).intersection(halfplane_above(600))
    for i, part in enumerate(vbands(sail, [330, 425, 515, 610])):
        t.region(f"sail_{i + 1}", part, ["purple", "pink", "purple", "pink", "purple"][i], label=f"Sail {i + 1}")
    t.region("tail", poly([(230, 640), (30, 700), (40, 730), (250, 690)], 20), "brown")
    _legs(t, (260, 350, 580, 670), 650, 80, 170, "brown")
    t.region("body", ellipse(480, 640, 290, 100), "brown")
    t.region("head", ellipse(800, 620, 120, 65), "brown")
    t.eye(810, 600, 16)
    t.smile(880, 640, 40, 10)
    return t


def mosasaur():
    t = Template("mosasaur", "Mosasaur", CAT)
    t.region("tail_top", lens((200, 480), -150, 190, 70), "blue", label="Tail fin top")
    t.region("tail_bottom", lens((200, 480), 150, 190, 70), "blue", label="Tail fin bottom")
    t.region("flipper_back", lens((560, 540), 120, 170, 64), "blue", label="Back flipper")
    t.region("body", ellipse(480, 470, 300, 110), "blue")
    t.region("belly", ellipse(500, 530, 230, 50).intersection(ellipse(480, 470, 300, 110).buffer(-12)), "skyblue")
    t.region("flipper_front", lens((640, 540), 70, 160, 64), "blue", label="Front flipper")
    t.region("head", ellipse(800, 460, 150, 72, 5), "blue")
    for i, (x, y, r) in enumerate([(870, 290, 40), (920, 210, 30), (500, 760, 45)]):
        t.region(f"bubble_{i + 1}", circle(x, y, r), "white", label=f"Bubble {i + 1}")
    t.eye(820, 440, 17)
    t.smile(890, 490, 50, 12)
    return t


def archaeopteryx():
    t = Template("archaeopteryx", "Archaeopteryx", CAT)
    t.region("branch", band([(60, 770), (500, 750), (940, 790)], 60), "brown")
    t.region("leaf", lens((780, 770), 60, 130, 60), "green")
    for i, a in enumerate((150, 165, 180)):
        t.region(f"tail_{i + 1}", lens((370, 560), a, 290, 76), ["blue", "skyblue", "blue"][i], label=f"Tail feather {i + 1}")
    t.region("leg_1", band([(470, 640), (460, 760)], 32), "orange", label="Leg 1")
    t.region("leg_2", band([(540, 640), (560, 760)], 32), "orange", label="Leg 2")
    t.region("body", ellipse(510, 540, 150, 120, -20), "blue")
    t.region("wing", lens((420, 470), 25, 240, 110), "skyblue")
    t.region("head", circle(640, 370, 85), "blue")
    t.region("beak", poly([(700, 360), (810, 395), (700, 420)], 14), "yellow")
    t.eye(650, 350, 17)
    return t


def dino_egg():
    t = Template("dino_egg", "Dino Egg", CAT)
    t.region("nest", ellipse(500, 820, 360, 110), "brown")
    egg = ellipse(500, 480, 245, 320)
    t.region("egg", egg, "lightgreen")
    for i, (x, y, rx, ry) in enumerate([(400, 330, 50, 40), (610, 380, 45, 55), (370, 560, 40, 52), (620, 610, 55, 42),
                                         (500, 230, 40, 30)]):
        t.region(f"spot_{i + 1}", ellipse(x, y, rx, ry), "green", label=f"Spot {i + 1}")
    t.region("nest_front", ellipse(500, 860, 380, 85).intersection(halfplane_below(800)), "brown", label="Front of nest")
    for x in (260, 380, 520, 650):
        t.line([(x, 860), (x + 70, 830)], 9)
    face(t, 500, 470, 1.2)
    return t


def hatching_dino():
    t = Template("hatching_dino", "Hatching Dino", CAT)
    t.region("arm_left", band([(330, 560), (270, 500)], 60), "green", label="Left arm")
    t.region("arm_right", band([(670, 560), (730, 500)], 60), "green", label="Right arm")
    t.region("head", circle(500, 400, 180), "green")
    zig = [(250, 560)] + [(250 + 50 * k, 560 + (40 if k % 2 else -10)) for k in range(1, 10)] + [(750, 560), (760, 900), (240, 900)]
    t.region("shell_bottom", ellipse(500, 640, 250, 260).intersection(poly(zig)), "white", label="Bottom shell")
    hat = poly([(360, 270), (390, 160), (500, 110), (610, 160), (640, 270), (590, 230), (550, 280), (500, 230), (450, 280), (410, 230)], 8)
    t.region("shell_top", hat, "white", label="Shell hat")
    t.region("cheek_left", circle(400, 470, 32), "pink", label="Left cheek")
    t.region("cheek_right", circle(600, 470, 32), "pink", label="Right cheek")
    for i, (x, y) in enumerate([(380, 700), (580, 760)]):
        t.region(f"spot_{i + 1}", ellipse(x, y, 50, 36), "skyblue", label=f"Shell spot {i + 1}")
    face(t, 500, 400, 1.2)
    return t


def baby_dino():
    t = Template("baby_dino", "Baby Dino", CAT)
    t.region("tail", lens((300, 760), 170, 260, 120), "lightgreen")
    for i, (x, y) in enumerate([(320, 260), (290, 380), (300, 500)]):
        t.region(f"spike_{i + 1}", poly([(x + 40, y - 40), (x - 50, y), (x + 40, y + 50)], 14), "orange", label=f"Spike {i + 1}")
    t.region("body", ellipse(500, 660, 210, 220), "lightgreen")
    t.region("belly", ellipse(500, 700, 130, 150), "yellow")
    t.region("arm_left", ellipse(330, 620, 45, 80, 30), "lightgreen", label="Left arm")
    t.region("arm_right", ellipse(670, 620, 45, 80, -30), "lightgreen", label="Right arm")
    t.region("head", circle(500, 360, 190), "lightgreen")
    t.region("foot_left", ellipse(390, 880, 95, 50), "lightgreen", label="Left foot")
    t.region("foot_right", ellipse(610, 880, 95, 50), "lightgreen", label="Right foot")
    t.region("cheek_left", circle(400, 420, 32), "pink", label="Left cheek")
    t.region("cheek_right", circle(600, 420, 32), "pink", label="Right cheek")
    face(t, 500, 350, 1.3)
    return t


def dino_footprint():
    t = Template("dino_footprint", "Dino Footprint", CAT)

    def foot(prefix, cx, cy, s, label):
        t.region(f"{prefix}_pad", ellipse(cx, cy, 120 * s, 110 * s), "brown", label=f"{label} pad")
        for i, a in enumerate((-125, -90, -55)):
            t.region(f"{prefix}_toe_{i + 1}", lens((cx + 70 * s * math.cos(math.radians(a)), cy + 70 * s * math.sin(math.radians(a))),
                                                   a, 190 * s, 80 * s), "brown", label=f"{label} toe {i + 1}")

    foot("big", 430, 600, 1.4, "Big")
    foot("small", 790, 330, 0.75, "Small")
    t.region("pebble_1", ellipse(170, 230, 70, 45), "grey", label="Pebble 1")
    t.region("pebble_2", ellipse(820, 820, 80, 50), "grey", label="Pebble 2")
    return t


def fossil():
    t = Template("fossil", "Fossil", CAT)
    stone = blob([(150, 450), (280, 220), (560, 170), (820, 260), (880, 520), (760, 800), (450, 850), (200, 720)])
    for i, part in enumerate(hbands(stone, [400, 620])):
        t.region(f"layer_{i + 1}", part, ["grey", "brown", "grey"][i], label=f"Rock layer {i + 1}")
    t.region("shell", circle(330, 330, 75), "white")
    t.line([(330, 330), (360, 320), (365, 350), (325, 370), (290, 330), (320, 280), (380, 290), (400, 350)], 8)
    t.line([(330, 560), (700, 560)], 10, smooth=False)
    for x in range(380, 680, 60):
        t.line([(x, 490), (x + 15, 560), (x, 630)], 8)
    t.closed_line([(700, 560), (760, 510), (820, 560), (760, 610)], 10)
    t.line([(330, 560), (260, 510), (270, 610), (330, 560)], 10, smooth=False)
    t.region("pebble", ellipse(620, 760, 70, 40), "white")
    return t


def dino_bone():
    t = Template("dino_bone", "Dino Bone", CAT)
    t.region("sand", ellipse(500, 860, 450, 130), "yellow")
    bone = union(band([(280, 640), (720, 340)], 110), circle(230, 620, 80), circle(300, 710, 80), circle(700, 260, 80),
                 circle(770, 350, 80))
    t.region("bone", bone, "white")
    t.region("brush_handle", band([(160, 300), (330, 160)], 44), "brown", label="Brush handle")
    t.region("brush", poly([(330, 160), (420, 90), (470, 180), (380, 240)], 16), "orange")
    t.region("pebble_1", ellipse(640, 820, 60, 34), "grey", label="Pebble 1")
    t.region("pebble_2", ellipse(820, 760, 50, 30), "grey", label="Pebble 2")
    clipped_lines(t, poly([(330, 160), (420, 90), (470, 180), (380, 240)]), [((360 + 25 * k, 135 + 25 * k - 40), (390 + 25 * k, 200 + 25 * k - 30)) for k in range(3)], 8, 7)
    return t


def ammonite():
    t = Template("ammonite", "Ammonite", CAT)
    for k in range(12):
        r = 360 * 0.915 ** k
        t.region(f"chamber_{k + 1}", wedge(500, 500, r, -90 + 30 * k, -60 + 30 * k), "orange" if k % 2 else "peach",
                 label=f"Chamber {k + 1}")
    t.region("middle", circle(500, 500, 70), "orange")
    return t


def trilobite():
    t = Template("trilobite", "Trilobite", CAT)
    t.region("head", ellipse(500, 280, 260, 150).intersection(halfplane_below(150)), "brown")
    t.region("eye_left", ellipse(400, 270, 50, 36), "yellow", label="Left eye")
    t.region("eye_right", ellipse(600, 270, 50, 36), "yellow", label="Right eye")
    body = ellipse(500, 560, 220, 300).intersection(halfplane_below(360))
    for i, part in enumerate(hbands(body, [440, 520, 600, 680, 760])):
        t.region(f"segment_{i + 1}", part, "orange" if i % 2 else "peach", label=f"Segment {i + 1}")
    t.region("tail", ellipse(500, 860, 110, 70), "brown")
    t.dot(400, 270, 14)
    t.dot(600, 270, 14)
    return t


def dino_nest():
    t = Template("dino_nest", "Dino Nest", CAT)
    for i, (x, y, c) in enumerate([(360, 470, "skyblue"), (640, 470, "pink"), (500, 420, "yellow")]):
        t.region(f"egg_{i + 1}", ellipse(x, y, 130, 170), c, label=f"Egg {i + 1}")
    t.region("spots", union(ellipse(470, 340, 30, 24), ellipse(540, 400, 30, 40), ellipse(470, 470, 36, 26)), "orange",
             label="Egg spots")
    nest = ellipse(500, 640, 400, 230).intersection(halfplane_below(560))
    t.region("nest", nest, "brown")
    t.region("leaf_1", lens((140, 600), 200, 160, 70), "green", label="Leaf 1")
    t.region("leaf_2", lens((860, 600), -20, 160, 70), "green", label="Leaf 2")
    for k in range(6):
        x = 190 + 110 * k
        t.line([(x, 640 + (k % 2) * 60), (x + 120, 600 + (k % 2) * 70)], 9)
    return t


def mammoth():
    t = Template("mammoth", "Mammoth", CAT)
    t.region("tail", band([(200, 470), (150, 560)], 30), "brown")
    _legs(t, (250, 350, 520, 610), 600, 105, 280, "brown")
    t.region("body", union(ellipse(440, 480, 270, 210), circle(530, 330, 130)), "brown")
    t.region("trunk", band([(770, 470), (810, 640), (770, 760), (710, 760)], 82), "brown")
    t.region("head", circle(700, 380, 160), "brown")
    t.region("ear", ellipse(640, 410, 80, 110), "peach")
    t.region("tusk", band([(760, 520), (840, 630), (920, 590)], 46), "white")
    for i, x in enumerate((265, 365, 535, 625)):
        t.region(f"toe_{i + 1}", rect(x, 830, 75, 50, 20), "peach", label=f"Toes {i + 1}")
    t.eye(740, 360, 17)
    return t


def sabre_tooth_cat():
    t = Template("sabre_tooth_cat", "Sabre-tooth Cat", CAT)
    t.region("ear_left", poly([(270, 360), (290, 160), (450, 270)], 30), "orange", label="Left ear")
    t.region("ear_right", poly([(730, 360), (710, 160), (550, 270)], 30), "orange", label="Right ear")
    t.region("inner_left", poly([(310, 320), (320, 220), (400, 280)], 14), "pink", label="Left inner ear")
    t.region("inner_right", poly([(690, 320), (680, 220), (600, 280)], 14), "pink", label="Right inner ear")
    t.region("head", ellipse(500, 490, 280, 240), "orange")
    t.region("stripe_left", lens((240, 470), 0, 110, 44), "brown", label="Left stripe")
    t.region("stripe_right", lens((760, 470), 180, 110, 44), "brown", label="Right stripe")
    t.region("stripe_top", lens((500, 260), 90, 110, 44), "brown", label="Top stripe")
    t.region("tooth_left", lens((455, 600), 90, 200, 60), "white", label="Left tooth")
    t.region("tooth_right", lens((545, 600), 90, 200, 60), "white", label="Right tooth")
    t.region("muzzle_left", circle(445, 570, 70), "white", label="Left muzzle")
    t.region("muzzle_right", circle(555, 570, 70), "white", label="Right muzzle")
    t.region("nose", poly([(450, 500), (550, 500), (500, 550)], 18), "pink")
    t.eyes(500, 420, 200, 24)
    return t


def dodo():
    t = Template("dodo", "Dodo", CAT)
    t.region("leg_1", band([(440, 720), (430, 880), (380, 890)], 36), "yellow", label="Leg 1")
    t.region("leg_2", band([(540, 720), (550, 880), (600, 890)], 36), "yellow", label="Leg 2")
    for i, a in enumerate((-160, -140)):
        t.region(f"tail_{i + 1}", lens((280, 520), a, 170, 74), "white", label=f"Tail feather {i + 1}")
    t.region("body", ellipse(480, 560, 230, 200), "grey")
    t.region("wing", lens((370, 520), 20, 220, 110), "white")
    t.region("neck", band([(600, 420), (650, 300)], 130), "grey")
    t.region("head", circle(660, 260, 110), "grey")
    t.region("beak", union(ellipse(800, 290, 110, 50, 15), circle(880, 320, 40)), "yellow")
    t.eye(680, 240, 18)
    return t


def cave():
    t = Template("cave", "Cave", CAT)
    t.region("sun", circle(840, 160, 80), "yellow")
    rock = blob([(80, 820), (140, 450), (320, 260), (560, 230), (780, 360), (900, 600), (920, 820)])
    t.region("rock", rock.intersection(halfplane_above(830)), "grey")
    t.region("opening", ellipse(500, 760, 200, 260).intersection(halfplane_above(830)), "black", label="Cave opening")
    t.region("grass", wave_strip(-10, 1010, 820, 1010, 10, 12), "green")
    t.region("stone_1", ellipse(180, 860, 80, 50), "grey", label="Stone 1")
    t.region("stone_2", ellipse(820, 880, 90, 55), "grey", label="Stone 2")
    t.region("moss", ellipse(330, 400, 90, 50), "lightgreen")
    return t


def cycad():
    t = Template("cycad", "Cycad Plant", CAT)
    t.region("ground", ellipse(500, 900, 380, 80), "brown")
    for i, a in enumerate((-170, -135, -100, -80, -45, -10)):
        t.region(f"frond_{i + 1}", lens((500, 420), a, 370, 110), "green", label=f"Frond {i + 1}")
    trunk = rect(400, 420, 200, 460, 60)
    t.region("trunk", trunk, "brown")
    clipped_lines(t, trunk, [((380, 380 + 80 * k), (620, 500 + 80 * k)) for k in range(6)]
                  + [((620, 380 + 80 * k), (380, 500 + 80 * k)) for k in range(6)], 10, 8)
    t.region("cone", ellipse(500, 400, 70, 60), "orange")
    return t


TEMPLATES = [
    t_rex, triceratops, stegosaurus, brachiosaurus, pterodactyl, ankylosaurus, parasaurolophus, velociraptor,
    diplodocus, spinosaurus, plesiosaur, pachycephalosaurus, iguanodon, dimetrodon, mosasaur, archaeopteryx,
    dino_egg, hatching_dino, baby_dino, dino_footprint, fossil, dino_bone, ammonite, trilobite, dino_nest,
    mammoth, sabre_tooth_cat, dodo, cave, cycad,
]
