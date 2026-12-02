"""Park & Playground: things to climb, ride, bounce on and enjoy outdoors."""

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
from sketches.kit import hbands, rotated, vbands, wave_strip, wavy

CAT = "park_playground"


def _grass(t, y=860):
    t.region("grass", wave_strip(-10, 1010, y, 1010, 12, 6), "green")


def _sun(t, x=850, y=150, r=80):
    t.region("sun", circle(x, y, r), "yellow")


def _flower(cx, cy, r):
    return union(*[petal((cx, cy), i * 72 - 90, r, r * 0.75) for i in range(5)])


def seesaw():
    t = Template("seesaw", "Seesaw", CAT)
    _grass(t)
    _sun(t)
    t.region("stand", poly([(420, 860), (500, 600), (580, 860)], 20), "red")
    plank = rotated(rect(100, 560, 800, 60, 26), -12, (500, 590))
    t.region("plank", plank, "yellow")
    t.region("seat_left", rotated(rect(130, 520, 140, 50, 16), -12, (500, 590)), "blue", label="Left seat")
    t.region("seat_right", rotated(rect(730, 520, 140, 50, 16), -12, (500, 590)), "blue", label="Right seat")
    t.region("handle_left", rotated(rect(280, 430, 30, 110, 10), -12, (500, 590)), "grey", label="Left handle")
    t.region("handle_right", rotated(rect(690, 430, 30, 110, 10), -12, (500, 590)), "grey", label="Right handle")
    t.region("pivot", circle(500, 595, 40), "grey")
    return t


def sandbox():
    t = Template("sandbox", "Sandpit", CAT)
    t.region("frame", rect(80, 440, 840, 440, 30), "brown")
    t.region("sand", rect(140, 490, 720, 340, 20), "yellow")
    t.region("castle", union(rect(300, 560, 160, 150), rect(290, 520, 50, 60), rect(420, 520, 50, 60)), "orange", label="Sand castle")
    t.region("bucket", poly([(560, 560), (700, 560), (680, 720), (580, 720)], 16), "red")
    t.region("spade", union(rect(740, 320, 30, 240, 10), poly([(720, 560), (790, 560), (790, 660), (755, 700), (720, 660)], 14)), "blue")
    t.region("ball", circle(220, 330, 90), "pink")
    t.region("ball_stripe", circle(220, 330, 90).intersection(rect(130, 300, 180, 60)), "white", label="Ball stripe")
    return t


def monkey_bars():
    t = Template("monkey_bars", "Monkey Bars", CAT)
    _grass(t)
    _sun(t, 150, 140, 70)
    t.region("post_left", rect(150, 300, 50, 580, 16), "red", label="Left post")
    t.region("post_right", rect(800, 300, 50, 580, 16), "red", label="Right post")
    t.region("ladder_rail", rect(250, 300, 40, 580, 14), "red", label="Ladder rail")
    t.region("top", rect(150, 280, 700, 50, 20), "blue", label="Top bar")
    for i, x in enumerate(range(330, 800, 110)):
        t.region(f"rung_{i + 1}", rect(x, 330, 50, 60, 10), "yellow", label=f"Rung {i + 1}")
    for y in (450, 600, 750):
        t.line([(200, y), (250, y)], 14, smooth=False)
    return t


def merry_go_round():
    t = Template("merry_go_round", "Roundabout", CAT)
    _grass(t, 800)
    t.region("base", ellipse(500, 720, 420, 130), "grey")
    top = ellipse(500, 640, 400, 130)
    for i, s in enumerate([poly([(500, 640), (60, 640), (60, 400), (500, 400)]), poly([(500, 640), (500, 400), (940, 400), (940, 640)]),
                           poly([(500, 640), (940, 640), (940, 900), (500, 900)]), poly([(500, 640), (500, 900), (60, 900), (60, 640)])]):
        t.region(f"section_{i + 1}", top.intersection(s), ["red", "yellow", "blue", "green"][i], label=f"Section {i + 1}")
    t.region("pole", rect(480, 330, 40, 300, 14), "grey")
    t.region("handle", ellipse(500, 400, 230, 70).difference(ellipse(500, 400, 190, 40)), "grey", label="Handle ring")
    t.region("cap", circle(500, 320, 50), "red")
    return t


def spring_rider():
    t = Template("spring_rider", "Spring Rider", CAT)
    _grass(t)
    t.region("base", rect(330, 820, 340, 60, 20), "grey")
    for k in range(5):
        t.line([(440, 820 - k * 40), (560, 800 - k * 40)], 16, smooth=False)
    t.region("spring_back", rect(450, 620, 100, 210), "grey", label="Spring")
    t.region("body", ellipse(500, 520, 250, 120), "yellow", label="Duck body")
    t.region("wing", lens((480, 520), 10, 200, 90), "orange")
    t.region("tail", poly([(720, 480), (820, 400), (780, 540)], 20), "yellow")
    t.region("head", circle(300, 360, 110), "yellow")
    t.region("beak", ellipse(180, 390, 70, 34), "orange")
    t.region("handle", rect(320, 260, 120, 40, 16), "red")
    t.region("seat", rect(450, 380, 160, 50, 20), "blue")
    t.eye(310, 340, 18)
    return t


def climbing_frame():
    t = Template("climbing_frame", "Climbing Frame", CAT)
    _grass(t)
    dome = ellipse(500, 860, 400, 520).intersection(rect(100, 340, 800, 520))
    t.region("dome", dome, "blue")
    t.region("window_1", ellipse(500, 700, 120, 120), "skyblue", label="Gap 1")
    t.region("window_2", ellipse(290, 720, 80, 100), "skyblue", label="Gap 2")
    t.region("window_3", ellipse(710, 720, 80, 100), "skyblue", label="Gap 3")
    t.region("window_4", ellipse(500, 470, 100, 70), "skyblue", label="Gap 4")
    t.region("flag", poly([(500, 160), (650, 200), (500, 240)]), "red")
    t.line([(500, 150), (500, 340)], 10, smooth=False)
    _sun(t, 150, 160, 70)
    return t


def tire_swing():
    t = Template("tire_swing", "Tyre Swing", CAT)
    _grass(t)
    t.region("branch", band([(-20, 140), (400, 120), (900, 160)], 80), "brown")
    t.region("leaves", union(circle(150, 80, 120), circle(800, 90, 120)), "green")
    t.region("tyre", annulus(520, 620, 170, 80), "black", label="Tyre")
    t.region("hole", circle(520, 620, 80), "skyblue", label="Middle")
    t.line([(520, 160), (420, 470)], 9, smooth=False)
    t.line([(520, 160), (620, 470)], 9, smooth=False)
    t.region("teddy", union(circle(520, 590, 50), circle(480, 545, 20), circle(560, 545, 20)), "orange", label="Teddy")
    t.eyes(520, 585, 40, 8)
    return t


def spiral_slide():
    t = Template("spiral_slide", "Twisty Slide", CAT)
    _grass(t)
    t.region("tower", rect(560, 200, 120, 680, 20), "red")
    t.region("roof", poly([(530, 210), (620, 80), (710, 210)], 16), "blue")
    t.region("slide_top", band([(560, 280), (360, 360), (300, 450), (420, 520), (560, 560)], 90), "yellow", label="Slide top")
    t.region("slide_bottom", band([(560, 560), (640, 620), (520, 720), (300, 760), (140, 820)], 90), "yellow", label="Slide bottom")
    t.region("ladder", rect(720, 300, 100, 580), "grey")
    for y in range(340, 880, 70):
        t.line([(720, y), (820, y)], 9, smooth=False)
    t.region("window", circle(620, 400, 34), "skyblue")
    return t


def park_bench():
    t = Template("park_bench", "Park Bench", CAT)
    _grass(t)
    t.region("tree", union(circle(160, 300, 160), circle(300, 200, 130)), "green")
    t.region("trunk", rect(180, 430, 70, 450, 20), "brown")
    for i, y in enumerate((400, 480)):
        t.region(f"back_{i + 1}", rect(300, y, 560, 56, 16), "brown", label=f"Back slat {i + 1}")
    for i, y in enumerate((620, 690)):
        t.region(f"seat_{i + 1}", rect(280, y, 600, 56, 16), "brown", label=f"Seat slat {i + 1}")
    t.region("leg_left", rect(320, 740, 50, 140, 14), "black", label="Left leg")
    t.region("leg_right", rect(790, 740, 50, 140, 14), "black", label="Right leg")
    t.region("bird", union(circle(780, 340, 40), ellipse(740, 360, 50, 34)), "skyblue", label="Little bird")
    t.eye(790, 330, 8)
    return t


def duck_pond():
    t = Template("duck_pond", "Duck Pond", CAT)
    t.region("grass", rect(-20, 400, 1040, 620), "green")
    t.region("pond", ellipse(500, 700, 420, 200), "skyblue")
    for i, (x, y, c) in enumerate([(380, 680, "yellow"), (640, 730, "white")]):
        k = i + 1
        t.region(f"duck_{k}", union(ellipse(x, y, 90, 50), circle(x - 60, y - 60, 46)), c, label=f"Duck {k}")
        t.region(f"beak_{k}", ellipse(x - 120, y - 52, 38, 22), "orange", label=f"Duck {k} beak")
        t.eye(x - 65, y - 70, 10)
    t.region("reeds", union(*[rect(x, 440, 26, 160, 12) for x in (820, 860, 900)]), "lightgreen")
    t.region("reed_tops", union(*[ellipse(x + 13, 450, 22, 50) for x in (820, 860, 900)]), "brown", label="Reed tops")
    _sun(t, 160, 150, 90)
    return t


def park_gate():
    t = Template("park_gate", "Park Gate", CAT)
    _grass(t)
    t.region("post_left", rect(120, 300, 100, 580, 10), "grey", label="Left post")
    t.region("post_right", rect(780, 300, 100, 580, 10), "grey", label="Right post")
    t.region("cap_left", circle(170, 290, 60), "grey", label="Left post top")
    t.region("cap_right", circle(830, 290, 60), "grey", label="Right post top")
    t.region("arch", annulus(500, 400, 330, 270).intersection(rect(160, 60, 680, 340)), "black")
    t.region("gate_left", rect(230, 450, 260, 410), "green", label="Left gate")
    t.region("gate_right", rect(510, 450, 260, 410), "green", label="Right gate")
    for x in (290, 360, 430, 570, 640, 710):
        t.line([(x, 470), (x, 840)], 8, smooth=False)
    t.region("sign", rect(370, 160, 260, 90, 20), "yellow", label="Park sign")
    t.region("flower", _flower(500, 205, 34), "red", label="Sign flower")
    return t


def lamp_post():
    t = Template("lamp_post", "Lamp Post", CAT)
    _grass(t)
    t.region("moon", circle(820, 160, 90).difference(circle(860, 140, 80)), "yellow")
    t.region("base", rect(400, 780, 200, 100, 20), "black")
    t.region("post", rect(470, 300, 60, 500), "black")
    t.region("lamp", poly([(390, 160), (610, 160), (570, 320), (430, 320)], 20), "yellow", label="Lamp glass")
    t.region("top", poly([(370, 170), (500, 80), (630, 170)], 16), "black", label="Lamp top")
    t.region("bar", rect(380, 500, 240, 30, 10), "black")
    t.region("moth_1", union(circle(250, 260, 30), circle(290, 260, 30)), "white", label="Moth 1")
    t.region("moth_2", union(circle(720, 330, 30), circle(760, 330, 30)), "white", label="Moth 2")
    return t


def bubble_wand():
    t = Template("bubble_wand", "Bubbles", CAT)
    t.region("handle", rotated(rect(160, 560, 50, 380, 20), 30, (185, 750)), "pink")
    t.region("ring", annulus(380, 450, 120, 85), "pink", label="Wand ring")
    for i, (x, y, r) in enumerate([(640, 300, 140), (780, 600, 100), (520, 700, 80), (850, 200, 70), (330, 180, 70)]):
        t.region(f"bubble_{i + 1}", circle(x, y, r), "skyblue", label=f"Bubble {i + 1}")
        t.arc(x, y, r * 0.65, 200, 250)
    t.region("bottle", rect(700, 780, 140, 180, 30), "purple")
    t.region("cap", rect(730, 740, 80, 60, 14), "yellow")
    return t


def tricycle():
    t = Template("tricycle", "Tricycle", CAT)
    t.region("wheel_front", circle(700, 640, 190), "black", label="Front wheel")
    t.region("hub_front", circle(700, 640, 80), "grey", label="Front hub")
    t.region("frame", band([(240, 740), (500, 600), (660, 380)], 50), "red")
    t.region("step", rect(120, 600, 330, 60, 20), "red", label="Back step")
    t.region("wheel_left", circle(190, 760, 110), "black", label="Back wheel 1")
    t.region("wheel_right", circle(390, 760, 110), "black", label="Back wheel 2")
    t.region("hub_left", circle(190, 760, 44), "grey", label="Back hub 1")
    t.region("hub_right", circle(390, 760, 44), "grey", label="Back hub 2")
    t.region("seat", ellipse(420, 520, 100, 40), "blue")
    t.region("handlebar", band([(580, 300), (660, 360), (760, 300)], 36), "grey")
    t.region("grips", union(circle(580, 300, 36), circle(760, 300, 36)), "blue", label="Handle grips")
    t.region("bell", circle(700, 250, 40), "yellow")
    return t


def wagon():
    t = Template("wagon", "Wagon", CAT)
    _grass(t)
    t.region("handle", band([(780, 640), (900, 380)], 30, smooth=False), "black")
    t.region("grip", rect(860, 330, 100, 60, 24), "black")
    t.region("body", rect(140, 500, 640, 230, 30), "red")
    t.region("stripe", rect(140, 580, 640, 50), "white")
    t.region("teddy", union(circle(300, 420, 80), circle(240, 350, 32), circle(360, 350, 32)), "brown", label="Teddy")
    t.region("ball", circle(560, 430, 80), "yellow")
    for i, x in enumerate((240, 680)):
        t.region(f"wheel_{i + 1}", circle(x, 770, 85), "black", label=f"Wheel {i + 1}")
        t.region(f"hub_{i + 1}", circle(x, 770, 34), "grey", label=f"Hub {i + 1}")
    t.eyes(300, 415, 50, 10)
    return t


def stroller():
    t = Template("stroller", "Pram", CAT)
    t.region("handle", band([(700, 470), (780, 250), (870, 230)], 30), "black")
    t.region("hood", ellipse(400, 470, 280, 260).intersection(rect(100, 200, 300, 280)), "purple")
    t.region("basket", ellipse(480, 470, 300, 200).intersection(rect(150, 460, 660, 220)), "pink")
    t.region("blanket", rect(330, 440, 300, 60, 24), "skyblue")
    t.region("baby", circle(390, 420, 60), "peach", label="Baby")
    t.region("leg_frame", band([(330, 660), (300, 780)], 26, smooth=False).union(band([(640, 660), (680, 780)], 26, smooth=False)),
             "grey", label="Frame")
    for i, x in enumerate((290, 690)):
        t.region(f"wheel_{i + 1}", circle(x, 820, 80), "black", label=f"Wheel {i + 1}")
        t.region(f"hub_{i + 1}", circle(x, 820, 32), "grey", label=f"Hub {i + 1}")
    t.sleepy_eye(370, 420, 26, 6)
    t.sleepy_eye(410, 420, 26, 6)
    return t


def dog_walk():
    t = Template("dog_walk", "Dog Walk", CAT)
    _grass(t)
    t.region("path", poly([(200, 1020), (420, 600), (580, 600), (800, 1020)]), "yellow", label="Path")
    t.region("trunks", union(rect(115, 380, 50, 500, 16), rect(835, 380, 50, 500, 16)), "brown", label="Tree trunks")
    t.region("tree", union(circle(140, 300, 140), circle(860, 300, 140)), "green", label="Trees")
    t.region("tail", band([(640, 560), (720, 480)], 30), "brown")
    t.region("body", ellipse(520, 620, 140, 80), "brown", label="Dog body")
    for i, x in enumerate((430, 600)):
        t.region(f"leg_{i + 1}", rect(x, 650, 40, 120, 16), "brown", label=f"Leg {i + 1}")
    t.region("head", circle(380, 520, 80), "brown", label="Dog head")
    t.region("ear", ellipse(420, 500, 30, 60, 20), "black")
    t.region("collar", rect(370, 580, 80, 30, 10), "red")
    t.line([(420, 590), (520, 440), (620, 300)], 8)
    t.region("ball", circle(240, 780, 50), "red")
    t.eye(360, 510, 12)
    t.dot(310, 540, 12)
    return t


def trampoline():
    t = Template("trampoline", "Trampoline", CAT)
    _grass(t)
    for i, x in enumerate((180, 400, 600, 820)):
        t.region(f"leg_{i + 1}", rect(x - 20, 620, 40, 250, 10), "grey", label=f"Leg {i + 1}")
    t.region("rim", ellipse(500, 600, 400, 110), "blue")
    t.region("mat", ellipse(500, 600, 330, 80), "black")
    t.region("kid", union(circle(500, 230, 70), rect(440, 290, 120, 150, 40)), "orange", label="Jumper")
    t.region("star_1", star(250, 280, 60), "yellow", label="Star 1")
    t.region("star_2", star(750, 280, 60), "yellow", label="Star 2")
    t.eyes(500, 225, 50, 10)
    t.smile(500, 255, 30, 10)
    return t


def playhouse():
    t = Template("playhouse", "Playhouse", CAT)
    _grass(t)
    t.region("roof", poly([(160, 420), (500, 140), (840, 420)], 30), "red")
    t.region("wall", rect(220, 400, 560, 470, 10), "yellow")
    t.region("door", union(rect(430, 620, 140, 250), circle(500, 620, 70)), "blue")
    t.region("window", rect(270, 480, 120, 120, 12), "skyblue")
    t.region("shutter", rect(610, 480, 120, 120, 12), "skyblue", label="Round window")
    t.region("flower_box", rect(260, 600, 140, 40, 10), "brown", label="Flower box")
    t.region("flower", _flower(330, 590, 30), "pink")
    t.region("heart", union(circle(480, 300, 30), circle(520, 300, 30), poly([(455, 310), (545, 310), (500, 360)])), "pink")
    return t


def zip_line():
    t = Template("zip_line", "Zip Line", CAT)
    _grass(t)
    t.region("tower_left", rect(80, 200, 120, 680), "brown", label="High tower")
    t.region("tower_right", rect(820, 560, 100, 320), "brown", label="Low tower")
    t.region("platform", rect(60, 200, 200, 40, 10), "brown")
    t.line([(200, 220), (820, 580)], 9, smooth=False)
    t.region("trolley", rotated(rect(460, 340, 80, 50, 14), 30, (500, 365)), "grey")
    t.line([(500, 380), (500, 520)], 8, smooth=False)
    t.region("seat", circle(500, 560, 60), "red")
    t.region("kid", union(circle(500, 470, 50), rect(470, 500, 60, 70, 20)), "yellow", label="Rider")
    t.region("bush", wavy(620, 830, 100, 0.08, 9), "lightgreen")
    t.eyes(500, 465, 36, 8)
    return t


def drinking_fountain():
    t = Template("drinking_fountain", "Water Fountain", CAT)
    _grass(t)
    t.region("post", rect(420, 450, 160, 420, 20), "grey")
    t.region("basin", ellipse(500, 450, 220, 80), "skyblue")
    t.region("bowl", ellipse(500, 470, 220, 80).intersection(rect(270, 470, 460, 90)), "grey")
    t.region("spout", rect(480, 340, 40, 100, 10), "grey")
    t.region("water", band([(500, 340), (560, 230), (640, 330)], 40), "skyblue")
    t.region("button", rect(560, 520, 60, 50, 14), "red")
    t.region("bird", union(circle(250, 300, 46), ellipse(210, 320, 60, 36)), "yellow", label="Bird")
    t.region("dog_bowl", ellipse(780, 840, 110, 40).union(rect(670, 800, 220, 40, 10)), "blue", label="Dog bowl")
    t.eye(260, 290, 9)
    return t


def picnic_blanket():
    t = Template("picnic_blanket", "Picnic Blanket", CAT)
    t.region("grass", rect(-20, -20, 1040, 1040), "green")
    blanket = poly([(150, 300), (850, 260), (900, 820), (100, 860)], 10)
    for i, part in enumerate(vbands(blanket, [300, 500, 700])):
        t.region(f"stripe_{i + 1}", part, "red" if i % 2 == 0 else "white", label=f"Blanket stripe {i + 1}")
    t.region("plate", circle(360, 520, 90), "white")
    t.region("sandwich", poly([(310, 520), (410, 470), (410, 570)], 10), "yellow")
    t.region("apple", circle(640, 480, 70), "red")
    t.region("cup", rect(600, 620, 100, 130, 20), "blue")
    t.region("ant", union(circle(800, 140, 26), circle(840, 140, 26), circle(880, 140, 26)), "black")
    return t


def hopscotch():
    t = Template("hopscotch", "Hopscotch", CAT)
    t.region("ground", rect(-20, -20, 1040, 1040), "grey", label="Pavement")
    squares = [(410, 780), (410, 620), (330, 460), (490, 460), (410, 300), (330, 140), (490, 140)]
    for i, (x, y) in enumerate(squares):
        t.region(f"square_{i + 1}", rect(x, y, 160 if i not in (2, 3, 5, 6) else 160, 150, 8),
                 ["red", "orange", "yellow", "green", "blue", "purple", "pink"][i], label=f"Square {i + 1}")
    t.region("stone", ellipse(750, 820, 60, 40), "white", label="Stone")
    t.region("chalk", rotated(rect(150, 780, 160, 50, 20), -20, (230, 805)), "pink")
    return t


def toy_sailboat():
    t = Template("toy_sailboat", "Toy Sailboat", CAT)
    t.region("pond", rect(-20, 600, 1040, 420), "skyblue")
    t.region("sail_big", poly([(500, 130), (500, 560), (780, 560)], 10), "white", label="Big sail")
    t.region("sail_small", poly([(480, 220), (480, 560), (280, 560)], 10), "yellow", label="Small sail")
    t.region("hull", poly([(200, 580), (820, 580), (720, 720), (300, 720)], 30), "red")
    t.region("flag", poly([(500, 90), (600, 115), (500, 140)]), "blue")
    t.line([(490, 80), (490, 580)], 10, smooth=False)
    t.region("duck", union(ellipse(840, 850, 70, 40), circle(800, 800, 36)), "yellow", label="Duck")
    t.region("lily", circle(170, 880, 60), "green", label="Lily pad")
    t.eye(795, 790, 8)
    return t


def birdbath():
    t = Template("birdbath", "Bird Bath", CAT)
    _grass(t)
    t.region("base", rect(380, 800, 240, 80, 20), "grey")
    t.region("stem", poly([(450, 520), (550, 520), (580, 810), (420, 810)], 20), "grey")
    t.region("bowl", ellipse(500, 480, 300, 110).intersection(rect(200, 480, 600, 110)), "grey")
    t.region("water", ellipse(500, 480, 270, 50), "skyblue")
    for i, (x, c) in enumerate([(330, "blue"), (660, "red")]):
        k = i + 1
        t.region(f"bird_{k}", union(ellipse(x, 400, 70, 44), circle(x + (-50 if k == 1 else 50), 350, 40)), c, label=f"Bird {k}")
        t.eye(x + (-55 if k == 1 else 55), 345, 9)
    t.region("flower", _flower(140, 760, 50), "pink")
    t.region("flower_middle", circle(140, 760, 24), "yellow", label="Flower middle")
    return t


def flower_bed():
    t = Template("flower_bed", "Flower Bed", CAT)
    t.region("soil", rect(80, 640, 840, 260, 40), "brown")
    t.region("edge", rect(60, 860, 880, 70, 20), "grey", label="Stone edge")
    for i, (x, c) in enumerate([(200, "red"), (380, "yellow"), (560, "purple"), (760, "pink")]):
        k = i + 1
        t.line([(x, 660), (x, 450)], 12, smooth=False)
        t.region(f"flower_{k}", _flower(x, 380, 80), c, label=f"Flower {k}")
        t.region(f"middle_{k}", circle(x, 380, 34), "orange", label=f"Flower {k} middle")
    t.region("butterfly", union(ellipse(470, 160, 50, 40, -20), ellipse(550, 160, 50, 40, 20)), "skyblue")
    return t


def basket_swing():
    t = Template("basket_swing", "Nest Swing", CAT)
    _grass(t)
    t.region("frame", band([(120, 880), (300, 160), (700, 160), (880, 880)], 50, smooth=False), "red")
    t.line([(420, 190), (400, 520)], 8, smooth=False)
    t.line([(580, 190), (600, 520)], 8, smooth=False)
    t.region("nest", ellipse(500, 560, 240, 70), "orange", label="Nest seat")
    t.region("rope_rim", annulus(500, 560, 240, 200).intersection(ellipse(500, 560, 240, 70)), "yellow", label="Rope edge")
    t.region("kid_1", circle(420, 470, 56), "peach", label="Friend 1")
    t.region("kid_2", circle(580, 470, 56), "peach", label="Friend 2")
    for x in (420, 580):
        t.eyes(x, 465, 36, 8)
        t.smile(x, 490, 24, 8)
    return t


def rope_net():
    t = Template("rope_net", "Climbing Net", CAT)
    _grass(t)
    t.region("post_left", rect(100, 160, 70, 720, 20), "brown", label="Left post")
    t.region("post_right", rect(830, 160, 70, 720, 20), "brown", label="Right post")
    t.region("top_bar", rect(100, 140, 800, 60, 20), "brown", label="Top bar")
    for x in range(250, 800, 110):
        t.line([(x, 200), (x - 60, 860)], 10)
    for y in range(300, 860, 110):
        t.line([(170, y), (830, y)], 10, smooth=False)
    t.region("kid", union(circle(520, 420, 56), rect(480, 470, 80, 120, 30)), "yellow", label="Climber")
    t.region("flag", poly([(870, 60), (970, 85), (870, 110)]), "red")
    t.eyes(520, 415, 36, 8)
    return t


def balance_beam():
    t = Template("balance_beam", "Balance Beam", CAT)
    _grass(t)
    t.region("beam", rect(100, 560, 800, 70, 20), "orange")
    t.region("leg_left", rect(170, 630, 60, 240, 14), "brown", label="Left leg")
    t.region("leg_right", rect(770, 630, 60, 240, 14), "brown", label="Right leg")
    t.region("kid", union(circle(500, 270, 70), rect(450, 330, 100, 180, 40)), "pink", label="Kid")
    t.region("arm", rect(300, 360, 400, 40, 20), "pink", label="Arms out")
    t.region("legs", union(rect(455, 490, 36, 80, 14), rect(510, 490, 36, 80, 14)), "blue")
    t.region("star", star(160, 200, 70), "yellow")
    t.eyes(500, 265, 50, 10)
    t.smile(500, 295, 30, 10)
    return t


def play_tunnel():
    t = Template("play_tunnel", "Play Tunnel", CAT)
    _grass(t)
    tunnel = rect(120, 420, 760, 400, 200)
    xs = [270, 420, 580, 730]
    for i, part in enumerate(vbands(tunnel, xs)):
        t.region(f"ring_{i + 1}", part, ["red", "yellow", "blue", "green", "purple"][i], label=f"Tunnel band {i + 1}")
    t.region("opening", ellipse(850, 620, 90, 180), "black", label="Opening")
    t.region("face", circle(850, 640, 60), "peach", label="Peeking face")
    t.eyes(850, 630, 40, 9)
    t.smile(850, 660, 24, 8)
    _sun(t, 160, 160, 80)
    return t


TEMPLATES = [
    seesaw, sandbox, monkey_bars, merry_go_round, spring_rider, climbing_frame, tire_swing, spiral_slide, park_bench, duck_pond,
    park_gate, lamp_post, bubble_wand, tricycle, wagon, stroller, dog_walk, trampoline, playhouse, zip_line,
    drinking_fountain, picnic_blanket, hopscotch, toy_sailboat, birdbath, flower_bed, basket_swing, rope_net, balance_beam,
    play_tunnel,
]
