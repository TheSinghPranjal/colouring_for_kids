"""Rainforest: bright jungle animals, giant leaves and tropical flowers."""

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
from sketches.kit import clipped_lines, rotated, vbands, wave_strip, wavy

CAT = "rainforest"


def _branch(t, y=800, colour="brown"):
    t.region("branch", band([(-20, y + 20), (500, y - 10), (1020, y + 30)], 60), colour)


def _leaf(t, name, base, angle, length=260, width=110, colour="green", label=None):
    t.region(name, lens(base, angle, length, width), colour, label=label)


def _flower(cx, cy, r, n=5):
    return union(*[petal((cx, cy), i * 360 / n - 90, r, r * 0.7) for i in range(n)])


def chameleon():
    t = Template("chameleon", "Chameleon", CAT)
    _branch(t, 760)
    t.region("tail", band([(700, 600), (840, 640), (880, 760), (810, 820), (760, 760)], 50), "green")
    t.region("body", ellipse(520, 580, 220, 150), "green")
    t.region("crest", ellipse(520, 470, 180, 60).intersection(rect(340, 400, 360, 80)), "lightgreen", label="Back crest")
    t.region("leg_front", band([(400, 660), (380, 760)], 40), "green", label="Front leg")
    t.region("leg_back", band([(620, 680), (650, 760)], 40), "green", label="Back leg")
    t.region("head", poly([(140, 560), (240, 420), (360, 450), (380, 620), (220, 640)], 40), "lightgreen")
    t.region("eye_ring", circle(280, 520, 50), "yellow", label="Eye")
    t.region("stripe", band([(400, 560), (520, 600), (660, 560)], 40), "yellow")
    t.region("fly", union(circle(100, 300, 28), ellipse(85, 270, 22, 30), ellipse(115, 270, 22, 30)), "black")
    t.dot(285, 520, 18)
    t.smile(200, 600, 50, 14)
    return t


def tree_frog():
    t = Template("tree_frog", "Tree Frog", CAT)
    t.region("leaf", lens((80, 760), -10, 860, 300), "green", label="Big leaf")
    t.region("leg_back_left", ellipse(330, 650, 110, 60, -20), "lightgreen", label="Left back leg")
    t.region("leg_back_right", ellipse(670, 650, 110, 60, 20), "lightgreen", label="Right back leg")
    t.region("body", ellipse(500, 560, 190, 150), "lightgreen")
    t.region("belly", ellipse(500, 610, 100, 80), "yellow")
    for i, (x, y) in enumerate([(300, 520), (700, 520), (240, 720), (760, 720)]):
        t.region(f"toe_{i + 1}", circle(x, y, 36), "orange", label=f"Toe pad {i + 1}")
    t.region("eye_left", circle(410, 360, 75), "red", label="Left eye")
    t.region("eye_right", circle(590, 360, 75), "red", label="Right eye")
    t.dot(410, 360, 30)
    t.dot(590, 360, 30)
    t.smile(500, 470, 120, 30)
    return t


def orangutan():
    t = Template("orangutan", "Orangutan", CAT)
    t.region("vine", band([(160, -20), (180, 400), (140, 1020)], 40), "green")
    t.region("arm", band([(400, 520), (260, 360), (190, 200)], 90), "orange", label="Arm")
    t.region("body", ellipse(500, 650, 230, 230), "orange")
    t.region("belly", ellipse(520, 700, 120, 140), "peach")
    t.region("head", circle(520, 370, 160), "orange")
    t.region("face", union(circle(470, 380, 80), circle(570, 380, 80), ellipse(520, 460, 110, 80)), "peach")
    t.region("hand", circle(190, 190, 50), "peach")
    t.region("foot_left", ellipse(400, 880, 80, 40), "peach", label="Left foot")
    t.region("foot_right", ellipse(640, 880, 80, 40), "peach", label="Right foot")
    t.eyes(520, 370, 100, 17)
    t.dot(500, 430, 9)
    t.dot(540, 430, 9)
    t.smile(520, 470, 60, 20)
    return t


def lemur():
    t = Template("lemur", "Lemur", CAT)
    _branch(t, 620)
    tail = band([(620, 640), (760, 760), (760, 900), (700, 980)], 70)
    t.region("tail", tail, "white")
    for i, y in enumerate((740, 840)):
        t.region(f"tail_ring_{i + 1}", rect(600, y, 300, 50).intersection(tail), "black", label=f"Tail ring {i + 1}")
    t.region("body", ellipse(500, 500, 160, 170), "grey")
    t.region("belly", ellipse(500, 540, 90, 110), "white")
    t.region("ear_left", circle(370, 220, 50), "grey", label="Left ear")
    t.region("ear_right", circle(630, 220, 50), "grey", label="Right ear")
    t.region("head", ellipse(500, 310, 150, 120), "white")
    t.region("mask_left", circle(445, 300, 50), "black", label="Left eye patch")
    t.region("mask_right", circle(555, 300, 50), "black", label="Right eye patch")
    t.region("eye_left", circle(445, 300, 26), "orange", label="Left eye")
    t.region("eye_right", circle(555, 300, 26), "orange", label="Right eye")
    t.dot(445, 300, 11)
    t.dot(555, 300, 11)
    t.dot(500, 370, 15)
    return t


def tapir():
    t = Template("tapir", "Tapir", CAT)
    t.region("ground", wave_strip(-10, 1010, 860, 1010, 12, 5), "green")
    for i, x in enumerate((300, 380, 620, 700)):
        t.region(f"leg_{i + 1}", rect(x, 640, 70, 230, 30), "black", label=f"Leg {i + 1}")
    body = ellipse(520, 560, 300, 170)
    t.region("body", body, "black")
    t.region("saddle", body.intersection(rect(400, 380, 280, 400)), "white", label="White middle")
    t.region("ear", ellipse(250, 380, 40, 60, -20), "black")
    t.region("head", ellipse(230, 500, 130, 110), "black")
    t.region("snout", band([(140, 520), (80, 560), (70, 620)], 60), "grey")
    t.eye(230, 470, 15)
    return t


def macaw():
    t = Template("macaw", "Macaw", CAT)
    _branch(t, 620)
    t.region("tail_1", lens((520, 680), 95, 330, 90), "blue", label="Tail feather 1")
    t.region("tail_2", lens((540, 680), 75, 330, 90), "yellow", label="Tail feather 2")
    t.region("body", ellipse(500, 500, 150, 210), "red")
    t.region("wing", lens((470, 420), 70, 300, 140), "blue")
    t.region("wing_band", lens((470, 420), 70, 300, 140).intersection(rect(380, 400, 200, 80)), "yellow", label="Wing stripe")
    t.region("head", circle(500, 260, 110), "red")
    t.region("face", ellipse(530, 260, 60, 70), "white")
    t.region("beak", union(circle(590, 320, 60), poly([(560, 270), (660, 290), (610, 380)])), "black")
    t.region("feet", union(ellipse(460, 620, 40, 26), ellipse(540, 620, 40, 26)), "grey")
    t.eye(520, 240, 15)
    return t


def okapi():
    t = Template("okapi", "Okapi", CAT)
    t.region("ground", wave_strip(-10, 1010, 880, 1010, 12, 5), "green")
    for i, x in enumerate((300, 380, 600, 680)):
        leg = rect(x, 620, 56, 260, 26)
        t.region(f"leg_{i + 1}", leg, "white", label=f"Leg {i + 1}")
        clipped_lines(t, leg, [((x - 10, 680), (x + 70, 690)), ((x - 10, 740), (x + 70, 750)), ((x - 10, 800), (x + 70, 810))], 4, 9)
    t.region("body", ellipse(490, 560, 250, 120), "brown")
    t.region("neck", poly([(620, 540), (730, 540), (760, 300), (680, 300)], 30), "brown")
    t.region("ear", ellipse(660, 220, 34, 70, -30), "brown")
    t.region("head", ellipse(760, 280, 110, 75, 20), "brown")
    t.region("snout", ellipse(840, 320, 60, 50), "white")
    t.eye(750, 260, 15)
    return t


def anteater():
    t = Template("anteater", "Anteater", CAT)
    t.region("ground", wave_strip(-10, 1010, 860, 1010, 12, 5), "brown")
    t.region("tail", wavy(800, 520, 150, 0.08, 10, ry=180), "brown")
    for i, x in enumerate((360, 620)):
        t.region(f"leg_{i + 1}", rect(x, 620, 90, 240, 40), "white", label=f"Leg {i + 1}")
    body = ellipse(530, 560, 260, 150)
    t.region("body", body, "brown")
    t.region("stripe", band([(260, 520), (500, 600), (700, 560)], 60).intersection(body), "black")
    t.region("head", poly([(320, 470), (90, 640), (110, 680), (340, 620)], 30), "grey")
    t.region("ants", union(circle(60, 780, 22), circle(100, 780, 22), circle(140, 780, 22)), "red")
    t.eye(270, 540, 14)
    return t


def armadillo():
    t = Template("armadillo", "Armadillo", CAT)
    t.region("ground", wave_strip(-10, 1010, 820, 1010, 12, 5), "yellow")
    t.region("tail", band([(760, 700), (900, 780)], 50), "grey")
    t.region("feet", union(ellipse(380, 800, 60, 30), ellipse(640, 800, 60, 30)), "peach")
    shell = ellipse(520, 650, 270, 200).intersection(rect(240, 400, 560, 380))
    for i, part in enumerate(vbands(shell, [380, 460, 540, 620, 700])):
        t.region(f"band_{i + 1}", part, "grey" if i % 2 == 0 else "brown", label=f"Shell band {i + 1}")
    t.region("head", poly([(270, 620), (110, 720), (150, 760), (300, 760)], 30), "peach")
    t.region("ear", ellipse(270, 600, 30, 60, -20), "peach")
    t.eye(220, 690, 14)
    return t


def iguana():
    t = Template("iguana", "Iguana", CAT)
    t.region("rock", ellipse(500, 860, 470, 140), "grey")
    t.region("tail", band([(700, 650), (850, 700), (900, 600), (960, 480)], 60), "green")
    t.region("body", ellipse(520, 650, 220, 110), "green")
    spikes = [(320 + 40 * k, 560 - (10 if k % 2 else 40)) for k in range(10)]
    t.region("spikes", poly([(300, 590)] + spikes + [(720, 590)], 4), "lightgreen", label="Back spikes")
    t.region("leg_front", band([(390, 700), (360, 790)], 50), "green", label="Front leg")
    t.region("leg_back", band([(640, 700), (680, 790)], 50), "green", label="Back leg")
    t.region("head", ellipse(270, 600, 120, 80, -10), "green")
    t.region("dewlap", ellipse(290, 680, 60, 50), "orange", label="Chin flap")
    t.eye(260, 580, 15)
    t.smile(190, 625, 30, 8)
    return t


def capybara():
    t = Template("capybara", "Capybara", CAT)
    t.region("water", wave_strip(-10, 1010, 760, 1010, 16, 5), "skyblue")
    t.region("body", ellipse(520, 620, 300, 190), "brown")
    t.region("ear", circle(330, 370, 40), "brown")
    t.region("head", rect(140, 380, 280, 220, 100), "brown")
    t.region("nose", ellipse(160, 480, 50, 60), "black")
    t.region("bird", union(ellipse(560, 390, 70, 50), circle(610, 360, 40)), "yellow", label="Little bird")
    t.region("bird_beak", poly([(635, 335), (710, 365), (635, 395)], 4), "orange", label="Bird beak")
    t.region("orange", circle(830, 460, 60), "orange", label="Orange on head")
    t.eye(300, 440, 15)
    t.eye(610, 355, 10)
    t.line([(160, 560), (220, 570)], 8, smooth=False)
    return t


def gecko():
    t = Template("gecko", "Gecko", CAT)
    t.region("leaf", lens((60, 520), 0, 880, 520), "green", label="Leaf")
    t.region("tail", band([(500, 640), (520, 780), (600, 860), (700, 840)], 50), "orange")
    for i, (a, b) in enumerate([((420, 420), (320, 340)), ((580, 420), (680, 340)), ((430, 600), (330, 690)), ((570, 600), (670, 690))]):
        t.region(f"leg_{i + 1}", union(band([a, b], 36, smooth=False), circle(b[0], b[1], 34)), "orange", label=f"Leg {i + 1}")
    t.region("body", ellipse(500, 510, 100, 170), "orange")
    t.region("head", ellipse(500, 290, 90, 100), "orange")
    for i, (x, y) in enumerate([(470, 470), (530, 540), (480, 600)]):
        t.region(f"spot_{i + 1}", circle(x, y, 30), "yellow", label=f"Spot {i + 1}")
    t.eyes(500, 270, 100, 16)
    t.smile(500, 330, 40, 12)
    return t


def jaguar():
    t = Template("jaguar", "Jaguar", CAT)
    t.region("ground", wave_strip(-10, 1010, 880, 1010, 12, 5), "green")
    t.region("tail", band([(700, 760), (850, 760), (900, 620)], 50), "yellow")
    t.region("body", ellipse(500, 710, 220, 180), "yellow")
    t.region("belly", ellipse(500, 750, 110, 110), "white")
    t.region("foot_left", ellipse(400, 880, 70, 36), "yellow", label="Left paw")
    t.region("foot_right", ellipse(600, 880, 70, 36), "yellow", label="Right paw")
    t.region("ear_left", circle(380, 260, 50), "yellow", label="Left ear")
    t.region("ear_right", circle(620, 260, 50), "yellow", label="Right ear")
    t.region("head", circle(500, 400, 160), "yellow")
    t.region("muzzle", ellipse(500, 470, 80, 55), "white")
    for x, y in [(360, 640), (640, 640), (330, 750), (670, 750), (420, 330), (580, 330), (500, 290)]:
        t.lines.append((list(circle(x, y, 22).exterior.coords), 7))
    t.eyes(500, 390, 110, 18)
    t.dot(500, 455, 15)
    t.smile(500, 485, 36, 12)
    return t


def red_panda():
    t = Template("red_panda", "Red Panda", CAT)
    _branch(t, 800)
    tail = band([(640, 760), (800, 720), (880, 600)], 110)
    t.region("tail", tail, "orange")
    for i, p in enumerate([(780, 730), (870, 620)]):
        t.region(f"tail_ring_{i + 1}", circle(p[0], p[1], 50).intersection(tail), "brown", label=f"Tail ring {i + 1}")
    t.region("body", ellipse(500, 660, 190, 150), "orange")
    t.region("legs", union(ellipse(400, 780, 60, 40), ellipse(600, 780, 60, 40)), "black")
    t.region("ear_left", poly([(350, 300), (360, 190), (440, 260)], 20), "orange", label="Left ear")
    t.region("ear_right", poly([(650, 300), (640, 190), (560, 260)], 20), "orange", label="Right ear")
    t.region("head", ellipse(500, 400, 170, 140), "orange")
    t.region("face", union(circle(430, 420, 60), circle(570, 420, 60), ellipse(500, 470, 70, 50)), "white")
    t.eyes(500, 400, 130, 17)
    t.dot(500, 455, 14)
    t.smile(500, 480, 30, 10)
    return t


def hornbill():
    t = Template("hornbill", "Hornbill", CAT)
    _branch(t, 760)
    t.region("tail", poly([(560, 640), (720, 900), (620, 920), (500, 680)], 20), "black")
    t.region("body", ellipse(480, 560, 170, 200), "black")
    t.region("belly", ellipse(450, 620, 90, 120), "white")
    t.region("head", circle(400, 330, 110), "black")
    t.region("casque", poly([(360, 240), (180, 260), (210, 300), (380, 290)], 20), "orange", label="Helmet")
    t.region("beak", poly([(330, 320), (110, 360), (160, 410), (350, 390)], 24), "yellow")
    t.region("feet", union(ellipse(440, 760, 40, 26), ellipse(520, 760, 40, 26)), "grey")
    t.eye(410, 320, 17)
    return t


def cockatoo():
    t = Template("cockatoo", "Cockatoo", CAT)
    _branch(t, 780)
    t.region("tail", poly([(460, 760), (540, 760), (580, 940), (420, 940)], 20), "white")
    t.region("crest", union(lens((470, 260), -120, 220, 70), lens((490, 260), -95, 240, 70), lens((510, 260), -70, 220, 70)), "yellow")
    t.region("body", ellipse(500, 560, 170, 230), "white")
    t.region("wing", lens((500, 470), 75, 330, 130), "white")
    t.region("head", circle(500, 330, 120), "white")
    t.region("cheek", circle(440, 370, 40), "pink")
    t.region("beak", union(circle(530, 380, 50), poly([(510, 350), (600, 360), (560, 430)])), "grey")
    t.region("feet", union(ellipse(450, 780, 46, 26), ellipse(550, 780, 46, 26)), "grey")
    t.eye(480, 320, 16)
    return t


def tamarin():
    t = Template("tamarin", "Tamarin", CAT)
    _branch(t, 720)
    t.region("tail", band([(560, 700), (600, 850), (560, 960)], 40), "orange")
    t.region("body", ellipse(500, 580, 140, 150), "orange")
    t.region("mane", wavy(500, 340, 190, 0.08, 14), "yellow")
    t.region("head", circle(500, 360, 120), "orange")
    t.region("face", ellipse(500, 390, 80, 80), "black")
    t.region("arm", band([(400, 560), (380, 700)], 50), "orange")
    t.region("berry", circle(620, 640, 40), "purple")
    t.dot(470, 370, 15, "#FFFFFF")
    t.dot(530, 370, 15, "#FFFFFF")
    t.dot(470, 370, 8)
    t.dot(530, 370, 8)
    t.line([(480, 430), (500, 440), (520, 430)], 6)
    return t


def kinkajou():
    t = Template("kinkajou", "Kinkajou", CAT)
    _branch(t, 300)
    t.region("tail", band([(620, 330), (700, 260), (660, 200), (600, 240)], 50), "brown")
    t.region("body", ellipse(500, 520, 160, 220), "orange")
    t.region("arm_left", band([(420, 400), (380, 300)], 50), "orange", label="Left arm")
    t.region("arm_right", band([(580, 400), (620, 300)], 50), "orange", label="Right arm")
    t.region("ear_left", circle(400, 680, 40), "orange", label="Left ear")
    t.region("ear_right", circle(600, 680, 40), "orange", label="Right ear")
    t.region("head", circle(500, 760, 120), "orange")
    t.region("muzzle", ellipse(500, 810, 60, 40), "peach")
    t.region("flower", _flower(820, 600, 70), "pink")
    t.region("flower_middle", circle(820, 600, 30), "yellow", label="Flower middle")
    t.eyes(500, 750, 90, 18)
    t.dot(500, 800, 12)
    return t


def pangolin():
    t = Template("pangolin", "Pangolin", CAT)
    t.region("ground", wave_strip(-10, 1010, 860, 1010, 12, 5), "green")
    t.region("tail", band([(700, 700), (860, 780), (920, 860)], 90), "brown")
    t.region("body", ellipse(520, 640, 260, 190), "brown")
    k = 0
    for row, y in enumerate((540, 640, 740)):
        for j in range(3 if row != 1 else 4):
            x = 400 + j * 90 + (45 if row != 1 else 0)
            k += 1
            t.region(f"scale_{k}", lens((x, y - 50), 90, 100, 80), "orange" if (j + row) % 2 else "yellow", label=f"Scale {k}")
    t.region("head", ellipse(240, 680, 110, 80, -20), "peach")
    t.region("feet", union(ellipse(380, 830, 50, 30), ellipse(620, 830, 50, 30)), "peach")
    t.eye(230, 660, 14)
    return t


def jungle_butterfly():
    t = Template("jungle_butterfly", "Blue Butterfly", CAT)
    t.region("leaf", lens((100, 880), -15, 800, 160), "green")
    for side, name in ((-1, "left"), (1, "right")):
        t.region(f"top_wing_{name}", ellipse(500 + side * 190, 340, 190, 160, side * 20), "blue", label=f"{name.capitalize()} top wing")
        t.region(f"bottom_wing_{name}", ellipse(500 + side * 150, 590, 130, 120, -side * 20), "blue",
                 label=f"{name.capitalize()} bottom wing")
        t.region(f"spot_{name}", circle(500 + side * 230, 330, 60), "skyblue", label=f"{name.capitalize()} wing spot")
        t.region(f"edge_{name}", ellipse(500 + side * 150, 590, 130, 120, -side * 20).intersection(circle(500 + side * 220, 660, 70)),
                 "black", label=f"{name.capitalize()} wing tip")
    t.region("body", ellipse(500, 470, 36, 200), "black")
    t.line([(490, 280), (440, 160)], 7)
    t.line([(510, 280), (560, 160)], 7)
    return t


def leafcutter_ants():
    t = Template("leafcutter_ants", "Leafcutter Ants", CAT)
    t.region("ground", wave_strip(-10, 1010, 760, 1010, 12, 5), "brown")
    for i, (x, y, c) in enumerate([(220, 640, "green"), (520, 600, "lightgreen"), (800, 640, "green")]):
        k = i + 1
        t.region(f"leaf_{k}", lens((x - 10, y - 20), -75, 240, 130), c, label=f"Leaf piece {k}")
        t.region(f"ant_{k}", union(circle(x - 60, y, 40), circle(x, y, 34), ellipse(x + 70, y, 55, 40)), "red", label=f"Ant {k}")
        t.line([(x, y - 30), (x - 40, y - 140)], 7)
        for dx in (-40, 10, 60):
            t.line([(x + dx - 10, y + 20), (x + dx, y + 80)], 7)
    t.region("anthill", ellipse(500, 900, 200, 110), "orange", label="Ant hill")
    t.region("door", ellipse(500, 880, 50, 30), "black")
    return t


def hibiscus():
    t = Template("hibiscus", "Hibiscus", CAT)
    t.region("leaf_left", lens((450, 650), 150, 380, 160), "green", label="Left leaf")
    t.region("leaf_right", lens((550, 650), 30, 380, 160), "green", label="Right leaf")
    for i in range(5):
        a = i * 72 - 90
        t.region(f"petal_{i + 1}", petal((500, 450), a, 300, 250), "red" if i % 2 == 0 else "pink", label=f"Petal {i + 1}")
    t.region("centre", circle(500, 450, 70), "yellow", label="Flower middle")
    t.region("stamen", band([(520, 430), (620, 300)], 30), "yellow")
    t.region("pollen", circle(630, 290, 40), "orange")
    return t


def orchid():
    t = Template("orchid", "Orchid", CAT)
    t.region("pot", poly([(370, 760), (630, 760), (600, 940), (400, 940)], 20), "white")
    t.region("stem", band([(500, 770), (500, 400), (560, 200)], 26), "green")
    t.region("leaf_left", lens((500, 760), 200, 260, 90), "green", label="Left leaf")
    t.region("leaf_right", lens((500, 760), -20, 260, 90), "green", label="Right leaf")
    for i, (cx, cy) in enumerate([(380, 300), (640, 430)]):
        k = i + 1
        t.region(f"petals_{k}", _flower(cx, cy, 120, 5), "purple" if i == 0 else "pink", label=f"Orchid {k}")
        t.region(f"lip_{k}", ellipse(cx, cy + 60, 50, 60), "yellow", label=f"Orchid {k} middle")
    return t


def monstera_leaf():
    t = Template("monstera_leaf", "Giant Leaf", CAT)
    leaf = ellipse(500, 430, 340, 320)
    for k, y in enumerate((260, 360, 470, 570)):
        leaf = leaf.difference(poly([(130 if k % 2 else 150, y), (380, y + 40), (130, y + 70)]))
        leaf = leaf.difference(poly([(870 if k % 2 else 850, y), (620, y + 40), (870, y + 70)]))
    leaf = leaf.difference(ellipse(320, 420, 36, 60)).difference(ellipse(680, 420, 36, 60))
    t.region("leaf_left", leaf.intersection(rect(0, 0, 500, 1000)), "green", label="Left half")
    t.region("leaf_right", leaf.intersection(rect(500, 0, 500, 1000)), "lightgreen", label="Right half")
    t.region("stem", rect(480, 740, 40, 220, 14), "green")
    t.region("frog", union(ellipse(700, 860, 90, 60), circle(660, 810, 30), circle(740, 810, 30)), "lightgreen", label="Tiny frog")
    t.dot(660, 810, 12)
    t.dot(740, 810, 12)
    return t


def jungle_vines():
    t = Template("jungle_vines", "Jungle Vines", CAT)
    for i, x in enumerate((200, 500, 800)):
        t.region(f"vine_{i + 1}", band([(x, -20), (x + 60, 300), (x - 40, 600), (x + 20, 1020)], 34), "green", label=f"Vine {i + 1}")
    leaves = [(260, 200, 30), (130, 420, 200), (240, 700, 20), (560, 160, 200), (430, 470, 160), (560, 800, -20), (860, 260, 20),
              (720, 560, 200), (860, 820, -10)]
    for i, (x, y, a) in enumerate(leaves):
        t.region(f"leaf_{i + 1}", lens((x, y), a, 150, 70), "lightgreen", label=f"Leaf {i + 1}")
    t.region("monkey", union(circle(640, 400, 70), ellipse(610, 360, 26, 26), ellipse(670, 360, 26, 26)), "brown", label="Little monkey")
    t.eyes(640, 400, 50, 10)
    return t


def bromeliad():
    t = Template("bromeliad", "Bromeliad", CAT)
    t.region("branch", band([(-20, 900), (500, 860), (1020, 900)], 80), "brown")
    for i, a in enumerate((-160, -130, -50, -20)):
        t.region(f"leaf_{i + 1}", lens((500, 840), a, 420, 130), "green" if i % 2 else "lightgreen", label=f"Leaf {i + 1}")
    t.region("flower", poly([(500, 220), (580, 560), (500, 760), (420, 560)], 40), "red")
    for i, y in enumerate((380, 500, 620)):
        t.region(f"bract_{i + 1}", lens((500, y), 0, 120, 50).union(lens((500, y), 180, 120, 50)), "pink", label=f"Flower tip {i + 1}")
    t.region("frog", circle(780, 760, 60), "blue", label="Tiny frog")
    t.eyes(780, 750, 50, 10)
    return t


def cacao_pod():
    t = Template("cacao_pod", "Cocoa Pod", CAT)
    t.region("branch", band([(100, 120), (500, 150), (900, 110)], 50), "brown")
    t.region("stalk", band([(500, 150), (500, 230)], 30, smooth=False), "green")
    pod = ellipse(500, 520, 200, 310)
    t.region("pod", pod, "orange")
    for i, x in enumerate((400, 500, 600)):
        t.region(f"ridge_{i + 1}", ellipse(x, 520, 40, 260).intersection(pod), "yellow", label=f"Ridge {i + 1}")
    t.region("bean_1", ellipse(150, 760, 70, 45, -20), "brown", label="Bean 1")
    t.region("bean_2", ellipse(850, 760, 70, 45, 20), "brown", label="Bean 2")
    t.region("leaf", lens((760, 140), 40, 220, 90), "green")
    return t


def giant_waterlily():
    t = Template("giant_waterlily", "Giant Water Lily", CAT)
    t.region("water", rect(-20, -20, 1040, 1040), "skyblue")
    pad = annulus(430, 520, 330, 0.1).difference(poly([(430, 520), (760, 470), (760, 570)]))
    t.region("pad", pad, "green", label="Lily pad")
    t.region("rim", annulus(430, 520, 330, 290).difference(poly([(430, 520), (780, 450), (780, 590)])), "lightgreen", label="Pad edge")
    t.region("flower", star(820, 220, 120, 60, n=8, r=10), "pink")
    t.region("flower_middle", circle(820, 220, 44), "yellow", label="Flower middle")
    t.region("frog", union(ellipse(400, 520, 110, 80), circle(350, 450, 40), circle(450, 450, 40)), "lightgreen", label="Frog")
    t.dot(350, 450, 15)
    t.dot(450, 450, 15)
    t.smile(400, 520, 60, 18)
    return t


def explorer_hat():
    t = Template("explorer_hat", "Explorer Hat", CAT)
    t.region("brim", ellipse(500, 640, 400, 120), "yellow")
    t.region("crown", ellipse(500, 560, 250, 280).intersection(rect(250, 260, 500, 380)), "yellow")
    t.region("band", rect(250, 540, 500, 70).intersection(ellipse(500, 560, 250, 280)), "brown")
    t.region("feather", lens((660, 560), -60, 260, 70), "green")
    t.region("map", rotated(rect(160, 760, 300, 180, 10), -8), "white", label="Map")
    t.region("compass", circle(760, 840, 90), "orange")
    t.region("compass_face", circle(760, 840, 60), "white", label="Compass face")
    t.line([(760, 800), (760, 880)], 8, smooth=False)
    t.line([(200, 820), (300, 860), (380, 820)], 7)
    return t


def jungle_river():
    t = Template("jungle_river", "Jungle River", CAT)
    t.region("bank", rect(-20, 300, 1040, 720), "green")
    river = band([(200, 280), (420, 500), (300, 700), (520, 1020)], 260)
    t.region("river", river, "skyblue")
    t.region("canoe", rotated(ellipse(380, 600, 160, 45).intersection(rect(200, 600, 360, 60)), -20, (380, 620)), "brown")
    t.region("tree_left", union(circle(120, 180, 150), circle(260, 120, 110)), "green", label="Left tree")
    t.region("tree_right", union(circle(820, 160, 160), circle(940, 260, 120)), "lightgreen", label="Right tree")
    t.region("croc_eyes", union(circle(560, 860, 30), circle(620, 860, 30), ellipse(590, 890, 80, 24)), "green", label="Peeking crocodile")
    t.region("flower", _flower(830, 650, 60), "pink")
    t.region("flower_middle", circle(830, 650, 24), "yellow", label="Flower middle")
    t.dot(560, 860, 10)
    t.dot(620, 860, 10)
    return t


TEMPLATES = [
    chameleon, tree_frog, orangutan, lemur, tapir, macaw, okapi, anteater, armadillo, iguana,
    capybara, gecko, jaguar, red_panda, hornbill, cockatoo, tamarin, kinkajou, pangolin, jungle_butterfly,
    leafcutter_ants, hibiscus, orchid, monstera_leaf, jungle_vines, bromeliad, cacao_pod, giant_waterlily, explorer_hat,
    jungle_river,
]
