"""Feelings & Faces: friendly faces that show how we feel."""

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
    teardrop,
    union,
)
from sketches.kit import rotated, wavy, wedge

CAT = "feelings_faces"

CX, CY, R = 500, 540, 300


def _heart(cx, cy, s):
    return union(circle(cx - s * 0.5, cy, s * 0.55), circle(cx + s * 0.5, cy, s * 0.55),
                 poly([(cx - s * 1.02, cy + s * 0.2), (cx + s * 1.02, cy + s * 0.2), (cx, cy + s * 1.2)], s * 0.1))


def _head(t, hair="tuft", skin="peach", hair_colour="brown", cheeks=True, ears=True):
    if hair == "pigtails":
        t.region("pigtail_left", wavy(150, 400, 110, 0.1, 9), hair_colour, label="Left pigtail")
        t.region("pigtail_right", wavy(850, 400, 110, 0.1, 9), hair_colour, label="Right pigtail")
    if hair == "bun":
        t.region("bun", circle(500, 200, 100), hair_colour)
    if hair == "curly":
        t.region("hair", wavy(500, 470, 350, 0.06, 18), hair_colour)
    if ears:
        t.region("ear_left", circle(CX - R + 10, CY, 60), skin, label="Left ear")
        t.region("ear_right", circle(CX + R - 10, CY, 60), skin, label="Right ear")
    t.region("face", circle(CX, CY, R), skin)
    if hair == "tuft":
        t.region("hair", union(lens((500, 270), -110, 150, 70), lens((500, 270), -70, 150, 70), lens((500, 270), -90, 170, 70)),
                 hair_colour)
    elif hair in ("bangs", "pigtails", "bun"):
        t.region("hair", circle(CX, CY, R).intersection(union(ellipse(500, 300, 300, 140), rect(180, 160, 640, 140))), hair_colour)
    elif hair == "curly":
        t.region("fringe", circle(CX, CY, R).intersection(wavy(500, 290, 270, 0.08, 12, ry=110)), hair_colour, label="Curly fringe")
    elif hair == "spiky":
        pts = [(220, 380)]
        for k in range(9):
            pts += [(250 + k * 62, 230 if k % 2 == 0 else 300)]
        pts += [(780, 380)]
        t.region("hair", poly(pts + [(780, 420), (220, 420)], 10).intersection(circle(CX, CY - 40, R + 40)), hair_colour)
    if cheeks:
        t.region("cheek_left", circle(330, 640, 50), "pink", label="Left cheek")
        t.region("cheek_right", circle(670, 640, 50), "pink", label="Right cheek")


def _eyes(t, y=520, spacing=200, r=26):
    t.eyes(CX, y, spacing, r)


def _happy_eyes(t, y=520, spacing=200):
    for x in (CX - spacing / 2, CX + spacing / 2):
        t.arc(x, y + 10, 34, 200, 340, width=12)


def _open_mouth(t, y=640, w=150, h=110, tongue=True):
    m = ellipse(CX, y, w, h).intersection(rect(CX - w - 5, y, 2 * w + 10, h + 5))
    t.region("mouth", m, "red")
    if tongue:
        t.region("tongue", ellipse(CX, y + h * 0.75, w * 0.5, h * 0.4).intersection(m), "pink")


def happy_face():
    t = Template("happy_face", "Happy", CAT)
    _head(t, "tuft", "peach")
    _eyes(t)
    _open_mouth(t)
    t.region("sun", circle(860, 140, 80), "yellow")
    return t


def sad_face():
    t = Template("sad_face", "Sad", CAT)
    _head(t, "bangs", "brown", "black", cheeks=False)
    _eyes(t, 540)
    t.line([(400, 450), (460, 430)], 11)
    t.line([(540, 430), (600, 450)], 11)
    t.line([(420, 720), (500, 680), (580, 720)], 12)
    t.region("tear", teardrop(400, 640, 30, 1.8), "skyblue")
    t.region("cloud", wavy(840, 150, 110, 0.1, 8, ry=60), "grey")
    return t


def grumpy_face():
    t = Template("grumpy_face", "Grumpy", CAT)
    _head(t, "spiky", "peach", "orange", cheeks=False)
    _eyes(t, 540)
    t.line([(380, 440), (460, 480)], 14, smooth=False)
    t.line([(620, 440), (540, 480)], 14, smooth=False)
    t.region("mouth", rect(400, 680, 200, 50, 24), "red")
    t.region("cheek_left", circle(320, 640, 50), "red", label="Left cheek")
    t.region("cheek_right", circle(680, 640, 50), "red", label="Right cheek")
    t.region("cloud", wavy(850, 140, 100, 0.1, 8, ry=60), "grey", label="Grumpy cloud")
    return t


def surprised_face():
    t = Template("surprised_face", "Surprised", CAT)
    _head(t, "curly", "brown", "black")
    for side, name in ((-1, "left"), (1, "right")):
        t.region(f"eye_{name}", circle(CX + side * 100, 500, 60), "white", label=f"{name.capitalize()} eye")
        t.dot(CX + side * 100, 505, 28)
    t.region("mouth", ellipse(CX, 700, 60, 75), "red")
    t.region("star_1", star(140, 180, 60), "yellow", label="Star 1")
    t.region("star_2", star(860, 180, 60), "yellow", label="Star 2")
    return t


def sleepy_face():
    t = Template("sleepy_face", "Sleepy", CAT)
    _head(t, "bun", "peach", "brown")
    t.sleepy_eye(400, 530, 80, 12)
    t.sleepy_eye(600, 530, 80, 12)
    t.region("mouth", ellipse(CX, 700, 40, 30), "red")
    t.region("nightcap", poly([(620, 190), (900, 80), (800, 300)], 20), "blue", label="Nightcap")
    t.region("pompom", circle(900, 80, 50), "white")
    t.region("moon", circle(150, 160, 80).difference(circle(185, 140, 70)), "yellow")
    return t


def silly_face():
    t = Template("silly_face", "Silly", CAT)
    _head(t, "pigtails", "peach", "yellow")
    t.region("eye_left", circle(400, 520, 46), "white", label="Left eye")
    t.region("eye_right", circle(600, 500, 60), "white", label="Right eye")
    t.dot(410, 535, 20)
    t.dot(585, 490, 26)
    t.line([(400, 680), (500, 700), (600, 670)], 12)
    t.region("tongue", union(rect(450, 690, 100, 80, 10), circle(500, 770, 50)), "pink")
    return t


def laughing_face():
    t = Template("laughing_face", "Laughing", CAT)
    _head(t, "tuft", "yellow", "orange")
    _happy_eyes(t)
    _open_mouth(t, 620, 190, 150)
    t.region("tear_left", teardrop(300, 520, 28, 1.8, -40), "skyblue", label="Happy tear 1")
    t.region("tear_right", teardrop(700, 520, 28, 1.8, 40), "skyblue", label="Happy tear 2")
    return t


def loving_face():
    t = Template("loving_face", "Loving", CAT)
    _head(t, "bangs", "peach", "red")
    t.region("heart_eye_left", _heart(400, 500, 60), "red", label="Left heart eye")
    t.region("heart_eye_right", _heart(600, 500, 60), "red", label="Right heart eye")
    t.smile(CX, 680, 120, 40, 12)
    t.region("heart_1", _heart(140, 160, 60), "pink", label="Floating heart 1")
    t.region("heart_2", _heart(860, 200, 50), "pink", label="Floating heart 2")
    return t


def shy_face():
    t = Template("shy_face", "Shy", CAT)
    _head(t, "curly", "brown", "brown", cheeks=False)
    t.dot(420, 560, 18)
    t.dot(580, 560, 18)
    t.smile(CX, 690, 60, 16, 11)
    t.region("blush_left", ellipse(330, 640, 70, 44), "pink", label="Left blush")
    t.region("blush_right", ellipse(670, 640, 70, 44), "pink", label="Right blush")
    t.region("hand", union(ellipse(260, 820, 90, 70), ellipse(200, 760, 30, 60, 20)), "brown", label="Hand")
    t.region("flower", star(850, 170, 110, 72, n=6, r=24), "pink")
    t.region("flower_middle", circle(850, 170, 38), "yellow", label="Flower middle")
    return t


def proud_face():
    t = Template("proud_face", "Proud", CAT)
    t.region("ribbon_left", poly([(380, 860), (460, 860), (480, 1000), (360, 1000)]), "blue", label="Ribbon left")
    t.region("ribbon_right", poly([(540, 860), (620, 860), (640, 1000), (520, 1000)]), "red", label="Ribbon right")
    _head(t, "spiky", "peach", "black")
    _happy_eyes(t)
    t.smile(CX, 650, 140, 50, 12)
    t.region("medal", circle(CX, 900, 90), "yellow")
    t.region("medal_star", star(CX, 900, 60, 28), "orange", label="Medal star")
    return t


def worried_face():
    t = Template("worried_face", "Worried", CAT)
    _head(t, "bangs", "peach", "brown", cheeks=False)
    _eyes(t, 540)
    t.line([(380, 450), (450, 420)], 11)
    t.line([(550, 420), (620, 450)], 11)
    t.line([(400, 710), (450, 690), (500, 710), (550, 690), (600, 710)], 11)
    t.region("sweat", teardrop(780, 390, 30, 1.8, 20), "skyblue", label="Sweat drop")
    return t


def excited_face():
    t = Template("excited_face", "Excited", CAT)
    _head(t, "pigtails", "brown", "black")
    t.region("star_eye_left", star(400, 510, 70), "yellow", label="Left star eye")
    t.region("star_eye_right", star(600, 510, 70), "yellow", label="Right star eye")
    _open_mouth(t, 640, 140, 110)
    return t


def cool_face():
    t = Template("cool_face", "Cool", CAT)
    _head(t, "spiky", "brown", "black")
    t.region("glasses", union(rect(300, 450, 180, 110, 40), rect(520, 450, 180, 110, 40), rect(470, 470, 60, 30)), "black", label="Sunglasses")
    t.line([(330, 490), (370, 470)], 9, smooth=False)
    t.line([(550, 490), (590, 470)], 9, smooth=False)
    t.line([(420, 700), (500, 720), (600, 680)], 12)
    t.region("sun", circle(870, 140, 80), "yellow")
    return t


def winking_face():
    t = Template("winking_face", "Winking", CAT)
    _head(t, "bangs", "yellow", "brown")
    t.eye(400, 520, 28)
    t.arc(600, 530, 36, 200, 340, width=12)
    _open_mouth(t, 650, 110, 80, tongue=False)
    t.region("sparkle", star(800, 230, 70, 22, n=4, r=4), "yellow")
    return t


def thinking_face():
    t = Template("thinking_face", "Thinking", CAT)
    t.region("bubble_small", circle(820, 300, 30), "white", label="Small bubble")
    t.region("bubble", wavy(800, 150, 130, 0.08, 9, ry=80), "white", label="Thought bubble")
    t.region("bulb", union(circle(800, 140, 40), rect(785, 175, 30, 30, 6)), "yellow", label="Idea bulb")
    _head(t, "tuft", "peach", "brown")
    t.dot(420, 500, 20)
    t.dot(600, 490, 20)
    t.line([(380, 440), (460, 450)], 11)
    t.line([(560, 420), (640, 430)], 11)
    t.line([(440, 690), (560, 670)], 12)
    t.region("hand", union(circle(400, 820, 70), ellipse(450, 760, 26, 60, 20)), "peach", label="Hand")
    return t


def scared_face():
    t = Template("scared_face", "Scared", CAT)
    _head(t, "curly", "peach", "orange", cheeks=False)
    for side, name in ((-1, "left"), (1, "right")):
        t.region(f"eye_{name}", circle(CX + side * 100, 510, 55), "white", label=f"{name.capitalize()} eye")
        t.dot(CX + side * 100, 515, 18)
    t.region("mouth", ellipse(CX, 700, 90, 50), "black")
    t.region("teddy", union(circle(870, 820, 80), circle(820, 750, 30), circle(920, 750, 30)), "brown", label="Teddy friend")
    t.eyes(870, 815, 50, 9)
    return t


def crying_face():
    t = Template("crying_face", "Crying", CAT)
    _head(t, "bangs", "peach", "yellow", cheeks=False)
    t.line([(360, 520), (400, 500), (440, 520)], 12)
    t.line([(560, 520), (600, 500), (640, 520)], 12)
    t.region("mouth", ellipse(CX, 720, 90, 60).intersection(rect(400, 660, 200, 60)), "red")
    t.region("tears_left", band([(400, 540), (380, 650), (390, 760)], 50), "skyblue", label="Left tears")
    t.region("tears_right", band([(600, 540), (620, 650), (610, 760)], 50), "skyblue", label="Right tears")
    t.region("puddle", ellipse(CX, 930, 260, 40), "skyblue")
    return t


def yawning_face():
    t = Template("yawning_face", "Yawning", CAT)
    _head(t, "bun", "brown", "black")
    t.sleepy_eye(400, 500, 80, 12)
    t.sleepy_eye(600, 500, 80, 12)
    t.region("mouth", ellipse(CX, 680, 90, 110), "black")
    t.region("tongue", ellipse(CX, 750, 60, 36), "pink")
    t.region("hand", ellipse(250, 760, 80, 60, -20), "brown", label="Hand")
    for x, y in [(780, 220), (840, 150), (900, 80)]:
        t.line([(x, y), (x + 40, y), (x, y + 40), (x + 40, y + 40)], 9, smooth=False)
    return t


def confused_face():
    t = Template("confused_face", "Confused", CAT)
    _head(t, "tuft", "peach", "black")
    t.dot(420, 520, 22)
    t.dot(600, 520, 22)
    t.line([(370, 460), (460, 440)], 11)
    t.line([(560, 420), (640, 450)], 11)
    t.line([(420, 700), (480, 680), (540, 710), (590, 690)], 12)
    q = union(annulus(840, 170, 80, 40).difference(rect(760, 170, 80, 100)), band([(840, 250), (840, 300)], 40, smooth=False))
    t.region("question", q, "purple", label="Question mark")
    t.region("question_dot", circle(840, 370, 30), "purple", label="Question dot")
    return t


def poorly_face():
    t = Template("poorly_face", "Feeling Poorly", CAT)
    _head(t, "bangs", "lightgreen", "brown", cheeks=False)
    t.sleepy_eye(400, 520, 70, 12)
    t.sleepy_eye(600, 520, 70, 12)
    t.line([(440, 720), (500, 700), (560, 720)], 11)
    t.region("thermometer", rotated(union(rect(560, 640, 260, 40, 20), circle(560, 660, 30)), -20, (560, 660)), "white", label="Thermometer")
    t.region("bulb", circle(560, 660, 30), "red", label="Thermometer tip")
    t.region("ice_pack", rect(380, 200, 240, 90, 30), "skyblue", label="Cool pack")
    return t


def hungry_face():
    t = Template("hungry_face", "Hungry", CAT)
    _head(t, "curly", "peach", "black")
    _eyes(t, 500)
    t.smile(CX, 650, 160, 40, 12)
    t.region("tongue", union(circle(600, 690, 40), rect(560, 660, 70, 40)), "pink")
    t.region("bowl", ellipse(CX, 920, 220, 120).intersection(rect(280, 880, 440, 120)), "blue")
    t.region("noodles", ellipse(CX, 880, 210, 40), "yellow")
    return t


def bored_face():
    t = Template("bored_face", "Bored", CAT)
    _head(t, "bangs", "brown", "black", cheeks=False)
    for x in (400, 600):
        t.region(f"lid_{'left' if x < 500 else 'right'}", circle(x, 530, 50).intersection(rect(x - 60, 470, 120, 50)), "brown",
                 label="Eyelid" if x < 500 else "Other eyelid")
        t.dot(x, 545, 18)
    t.line([(430, 700), (570, 700)], 12, smooth=False)
    t.region("hand", ellipse(700, 870, 120, 70, 10), "brown", label="Hand")
    return t


def giggly_face():
    t = Template("giggly_face", "Giggly", CAT)
    _head(t, "pigtails", "peach", "orange")
    _happy_eyes(t)
    t.region("hand", union(ellipse(500, 720, 110, 60), ellipse(420, 680, 30, 50)), "peach", label="Hand")
    t.region("note_1", union(circle(140, 200, 40), rect(160, 80, 20, 130)), "purple", label="Giggle note 1")
    t.region("note_2", union(circle(860, 220, 40), rect(880, 100, 20, 130)), "purple", label="Giggle note 2")
    return t


def calm_face():
    t = Template("calm_face", "Calm", CAT)
    _head(t, "bun", "peach", "black")
    _happy_eyes(t, 530)
    t.smile(CX, 680, 70, 20, 11)
    t.region("leaf_left", lens((80, 860), -40, 200, 90), "green", label="Left leaf")
    t.region("leaf_right", lens((920, 860), 220, 200, 90), "green", label="Right leaf")
    t.region("bubble", circle(150, 200, 60), "skyblue")
    return t


def brave_face():
    t = Template("brave_face", "Brave", CAT)
    t.region("cape", poly([(160, 820), (840, 820), (960, 1000), (40, 1000)], 20), "red")
    _head(t, "spiky", "brown", "black", cheeks=False)
    t.region("mask", union(ellipse(400, 510, 110, 70), ellipse(600, 510, 110, 70), rect(400, 480, 200, 50)), "blue")
    t.dot(400, 515, 22, "#FFFFFF")
    t.dot(600, 515, 22, "#FFFFFF")
    t.smile(CX, 680, 120, 40, 12)
    t.region("badge", star(CX, 900, 60), "yellow")
    return t


def kissy_face():
    t = Template("kissy_face", "Kissy", CAT)
    _head(t, "bangs", "peach", "black")
    t.arc(400, 530, 36, 200, 340, width=12)
    t.eye(600, 520, 26)
    t.region("lips", union(circle(480, 690, 34), circle(520, 690, 34), circle(500, 720, 30)), "red")
    t.region("heart_1", _heart(800, 650, 50), "pink", label="Heart 1")
    t.region("heart_2", _heart(880, 500, 40), "pink", label="Heart 2")
    return t


def dizzy_face():
    t = Template("dizzy_face", "Dizzy", CAT)
    _head(t, "curly", "yellow", "purple", cheeks=False)
    for x in (400, 600):
        pts = [(x + (6 + k * 2.6) * math.cos(k * 0.45), 520 + (6 + k * 2.6) * math.sin(k * 0.45)) for k in range(40)]
        t.line(pts, 9)
    t.line([(420, 710), (470, 690), (530, 720), (580, 700)], 12)
    for i, (x, y) in enumerate([(220, 170), (500, 110), (780, 170)]):
        t.region(f"star_{i + 1}", star(x, y, 55), "yellow", label=f"Spinning star {i + 1}")
    return t


def thankful_face():
    t = Template("thankful_face", "Thankful", CAT)
    _head(t, "bun", "brown", "brown")
    _happy_eyes(t)
    t.smile(CX, 660, 110, 36, 12)
    t.region("hand_left", ellipse(420, 900, 70, 110, 20), "brown", label="Left hand")
    t.region("hand_right", ellipse(580, 900, 70, 110, -20), "brown", label="Right hand")
    t.region("heart", _heart(CX, 860, 40), "red")
    return t


def cheeky_face():
    t = Template("cheeky_face", "Cheeky", CAT)
    _head(t, "tuft", "peach", "yellow")
    t.dot(420, 520, 20)
    t.dot(620, 520, 20)
    t.line([(370, 460), (460, 470)], 11)
    t.line([(560, 440), (650, 420)], 11)
    t.line([(420, 680), (520, 690), (620, 650)], 12)
    t.region("tongue", union(circle(560, 710, 40), rect(520, 680, 80, 40)), "pink")
    t.region("cookie", circle(840, 820, 90), "orange")
    for x, y in [(820, 790), (870, 840), (810, 850)]:
        t.dot(x, y, 12)
    return t


def party_face():
    t = Template("party_face", "Party Face", CAT)
    _head(t, "curly", "peach", "brown")
    t.region("hat", poly([(380, 210), (500, -10), (620, 210)], 16).intersection(rect(0, 0, 1000, 1000)), "purple", label="Party hat")
    t.region("hat_stripe", poly([(420, 140), (580, 140), (600, 190), (400, 190)]).intersection(poly([(380, 210), (500, -10), (620, 210)], 16)),
             "yellow", label="Hat stripe")
    _eyes(t)
    _open_mouth(t, 650, 130, 90)
    t.region("party_horn", poly([(640, 700), (900, 640), (900, 760)], 10), "orange", label="Party horn")
    return t


TEMPLATES = [
    happy_face, sad_face, grumpy_face, surprised_face, sleepy_face, silly_face, laughing_face, loving_face, shy_face, proud_face,
    worried_face, excited_face, cool_face, winking_face, thinking_face, scared_face, crying_face, yawning_face, confused_face,
    poorly_face, hungry_face, bored_face, giggly_face, calm_face, brave_face, kissy_face, dizzy_face, thankful_face,
    cheeky_face, party_face,
]
