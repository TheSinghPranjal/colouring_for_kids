"""Monsters & Robots: friendly monsters and helpful robots."""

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
    petal,
    poly,
    rect,
    star,
    teardrop,
    union,
)
from sketches.kit import clipped_lines, face, hbands, rot_pts, rotated, sectors, vbands, wave_strip, wavy

CAT = "monsters_robots"


def _heart(cx, cy, s):
    return union(circle(cx - 0.5 * s, cy, 0.55 * s), circle(cx + 0.5 * s, cy, 0.55 * s),
                 poly([(cx - 1.0 * s, cy + 0.2 * s), (cx + 1.0 * s, cy + 0.2 * s), (cx, cy + 1.25 * s)], 6))


def _big_eye(t, rid, cx, cy, r, label=None):
    t.region(rid, circle(cx, cy, r), "white", label=label)
    t.dot(cx, cy + r * 0.15, r * 0.45)
    t.dot(cx + r * 0.15, cy - r * 0.05, r * 0.15, "#FFFFFF")


def _grin(t, cx, cy, w, teeth=True, colour="red"):
    mouth = ellipse(cx, cy, w / 2, w / 2.4).intersection(halfplane_below(cy))
    t.region("mouth", mouth, colour)
    if teeth:
        t.region("tooth_left", rect(cx - 72, cy - 4, 64, 54, 10), "white", label="Left tooth")
        t.region("tooth_right", rect(cx + 8, cy - 4, 64, 54, 10), "white", label="Right tooth")


# --------------------------------------------------------------------------
# Friendly monsters
# --------------------------------------------------------------------------


def one_eyed_monster():
    t = Template("one_eyed_monster", "One-eyed Monster", CAT)
    t.region("horn_left", lens((360, 260), -120, 140, 60), "yellow", label="Left horn")
    t.region("horn_right", lens((640, 260), -60, 140, 60), "yellow", label="Right horn")
    t.region("arm_left", band([(230, 520), (130, 420)], 70), "green", label="Left arm")
    t.region("arm_right", band([(770, 520), (870, 620)], 70), "green", label="Right arm")
    t.region("foot_left", ellipse(390, 870, 100, 50), "green", label="Left foot")
    t.region("foot_right", ellipse(610, 870, 100, 50), "green", label="Right foot")
    t.region("body", ellipse(500, 560, 290, 320), "green")
    t.region("belly", ellipse(500, 690, 170, 150), "lightgreen")
    _big_eye(t, "eye", 500, 420, 110)
    _grin(t, 500, 590, 260)
    return t


def furry_monster():
    t = Template("furry_monster", "Furry Monster", CAT)
    fur = wavy(500, 520, 330, 0.07, 22)
    t.region("foot_left", ellipse(380, 880, 90, 45), "purple", label="Left foot")
    t.region("foot_right", ellipse(620, 880, 90, 45), "purple", label="Right foot")
    t.region("fur", fur, "purple")
    t.region("face", ellipse(500, 470, 200, 170), "pink")
    _big_eye(t, "eye_left", 430, 420, 55, "Left eye")
    _big_eye(t, "eye_right", 570, 420, 55, "Right eye")
    t.region("nose", ellipse(500, 500, 40, 28), "purple")
    t.region("belly", wavy(500, 730, 130, 0.08, 12, ry=90), "pink")
    t.smile(500, 560, 80, 26)
    return t


def horned_monster():
    t = Template("horned_monster", "Horned Monster", CAT)
    t.region("horn_left", band([(330, 280), (240, 200), (230, 90)], 70), "white", label="Left horn")
    t.region("horn_right", band([(670, 280), (760, 200), (770, 90)], 70), "white", label="Right horn")
    t.region("ear_left", lens((260, 400), 180, 140, 70), "orange", label="Left ear")
    t.region("ear_right", lens((740, 400), 0, 140, 70), "orange", label="Right ear")
    t.region("body", rect(250, 250, 500, 620, 200), "orange")
    t.region("spots", union(circle(330, 700, 40), circle(680, 640, 50), circle(620, 790, 34)), "yellow")
    _big_eye(t, "eye_left", 420, 420, 60, "Left eye")
    _big_eye(t, "eye_right", 580, 420, 60, "Right eye")
    _grin(t, 500, 560, 220)
    return t


def blob_monster():
    t = Template("blob_monster", "Blob Monster", CAT)
    body = blob([(200, 860), (180, 560), (300, 300), (500, 220), (700, 300), (820, 560), (800, 860), (700, 820), (600, 880), (500, 830),
                 (400, 880), (300, 820)])
    t.region("puddle", ellipse(500, 880, 380, 70), "lightgreen")
    t.region("body", body, "teal")
    t.region("drip_1", teardrop(260, 640, 40, rot=180), "lightgreen", label="Drip 1")
    t.region("drip_2", teardrop(760, 560, 40, rot=180), "lightgreen", label="Drip 2")
    _big_eye(t, "eye_left", 410, 440, 60, "Left eye")
    _big_eye(t, "eye_right", 600, 400, 80, "Right eye")
    t.region("tongue", ellipse(500, 640, 70, 50), "pink")
    t.smile(500, 600, 200, 50)
    return t


def tall_monster():
    t = Template("tall_monster", "Tall Monster", CAT)
    t.region("antenna_left", band([(440, 160), (380, 60)], 26), "blue", label="Left feeler")
    t.region("antenna_right", band([(560, 160), (620, 60)], 26), "blue", label="Right feeler")
    t.region("ball_left", circle(380, 60, 38), "yellow", label="Left feeler ball")
    t.region("ball_right", circle(620, 60, 38), "yellow", label="Right feeler ball")
    t.region("leg_left", rect(400, 780, 70, 130, 30), "blue", label="Left leg")
    t.region("leg_right", rect(530, 780, 70, 130, 30), "blue", label="Right leg")
    t.region("arm_left", band([(370, 500), (250, 650)], 50), "blue", label="Left arm")
    t.region("arm_right", band([(630, 500), (750, 650)], 50), "blue", label="Right arm")
    t.region("body", rect(340, 150, 320, 660, 160), "blue")
    t.region("stripe_1", rect(340, 560, 320, 60).intersection(rect(340, 150, 320, 660, 160)), "skyblue", label="Stripe 1")
    t.region("stripe_2", rect(340, 680, 320, 60).intersection(rect(340, 150, 320, 660, 160)), "skyblue", label="Stripe 2")
    _big_eye(t, "eye", 500, 330, 85)
    t.smile(500, 450, 90, 30)
    return t


def tentacle_monster():
    t = Template("tentacle_monster", "Wiggly Monster", CAT)
    for i, x in enumerate((280, 400, 600, 720)):
        t.region(f"leg_{i + 1}", band([(x, 600), (x + (-40 if x < 500 else 40), 760), (x, 880)], 70), "pink", label=f"Wiggly leg {i + 1}")
    t.region("head", union(circle(500, 440, 280).intersection(halfplane_above(620)), rect(220, 440, 560, 180, 60)), "pink")
    for i, (x, y) in enumerate([(320, 330), (680, 300), (380, 220)]):
        t.region(f"spot_{i + 1}", circle(x, y, 40), "purple", label=f"Spot {i + 1}")
    _big_eye(t, "eye_left", 420, 450, 60, "Left eye")
    _big_eye(t, "eye_right", 580, 450, 60, "Right eye")
    t.smile(500, 560, 80, 26)
    return t


def spotty_monster():
    t = Template("spotty_monster", "Spotty Monster", CAT)
    t.region("ear_left", circle(290, 260, 80), "yellow", label="Left ear")
    t.region("ear_right", circle(710, 260, 80), "yellow", label="Right ear")
    t.region("foot_left", ellipse(390, 880, 90, 45), "orange", label="Left foot")
    t.region("foot_right", ellipse(610, 880, 90, 45), "orange", label="Right foot")
    t.region("body", circle(500, 540, 330), "yellow")
    for i, (x, y, r) in enumerate([(280, 560, 50), (700, 560, 45), (360, 740, 40), (640, 740, 50), (500, 810, 34), (500, 240, 40)]):
        t.region(f"spot_{i + 1}", circle(x, y, r), "orange", label=f"Spot {i + 1}")
    _big_eye(t, "eye_left", 420, 450, 55, "Left eye")
    _big_eye(t, "eye_right", 580, 450, 55, "Right eye")
    t.smile(500, 570, 110, 36)
    return t


def three_eyed_monster():
    t = Template("three_eyed_monster", "Three-eyed Monster", CAT)
    t.region("arm_left", band([(240, 580), (130, 680)], 60), "red", label="Left arm")
    t.region("arm_right", band([(760, 580), (870, 480)], 60), "red", label="Right arm")
    t.region("foot_left", ellipse(390, 880, 90, 45), "red", label="Left foot")
    t.region("foot_right", ellipse(610, 880, 90, 45), "red", label="Right foot")
    t.region("body", ellipse(500, 560, 280, 330), "red")
    t.region("belly", ellipse(500, 720, 150, 120), "pink")
    _big_eye(t, "eye_1", 380, 380, 55, "Eye 1")
    _big_eye(t, "eye_2", 500, 320, 60, "Eye 2")
    _big_eye(t, "eye_3", 620, 380, 55, "Eye 3")
    _grin(t, 500, 530, 250)
    return t


def winged_monster():
    t = Template("winged_monster", "Flying Monster", CAT)
    t.region("wing_left", petal((330, 460), 200, 280, 170), "skyblue", label="Left wing")
    t.region("wing_right", petal((670, 460), -20, 280, 170), "skyblue", label="Right wing")
    t.region("body", circle(500, 500, 230), "purple")
    t.region("horn", poly([(470, 290), (500, 180), (530, 290)], 10), "yellow")
    t.region("belly", ellipse(500, 600, 120, 90), "pink")
    t.region("foot_left", ellipse(430, 750, 60, 34), "purple", label="Left foot")
    t.region("foot_right", ellipse(570, 750, 60, 34), "purple", label="Right foot")
    _big_eye(t, "eye_left", 440, 450, 50, "Left eye")
    _big_eye(t, "eye_right", 560, 450, 50, "Right eye")
    t.smile(500, 535, 70, 24)
    for i, (x, y) in enumerate([(200, 200), (800, 200)]):
        t.region(f"cloud_{i + 1}", union(circle(x - 50, y, 50), circle(x + 10, y - 20, 60), circle(x + 70, y, 45)), "white", label=f"Cloud {i + 1}")
    return t


def fluffy_monster():
    t = Template("fluffy_monster", "Fluffy Monster", CAT)
    t.region("tuft", union(lens((500, 230), -120, 120, 60), lens((500, 230), -90, 140, 60), lens((500, 230), -60, 120, 60)), "pink")
    t.region("body", wavy(500, 540, 320, 0.05, 30), "skyblue")
    t.region("cheek_left", circle(340, 560, 45), "pink", label="Left cheek")
    t.region("cheek_right", circle(660, 560, 45), "pink", label="Right cheek")
    t.region("paw_left", circle(360, 760, 60), "white", label="Left paw")
    t.region("paw_right", circle(640, 760, 60), "white", label="Right paw")
    t.eyes(500, 470, 180, 28)
    t.smile(500, 570, 70, 24)
    return t


def square_monster():
    t = Template("square_monster", "Boxy Monster", CAT)
    t.region("ear_left", poly([(270, 250), (250, 120), (370, 200)], 14), "green", label="Left ear")
    t.region("ear_right", poly([(730, 250), (750, 120), (630, 200)], 14), "green", label="Right ear")
    t.region("leg_left", rect(330, 760, 100, 150, 20), "green", label="Left leg")
    t.region("leg_right", rect(570, 760, 100, 150, 20), "green", label="Right leg")
    t.region("body", rect(240, 200, 520, 580, 50), "green")
    t.region("belly", rect(340, 560, 320, 170, 30), "yellow")
    _big_eye(t, "eye_left", 400, 360, 60, "Left eye")
    _big_eye(t, "eye_right", 600, 360, 60, "Right eye")
    t.region("mouth", rect(380, 460, 240, 60, 30), "red")
    t.region("tooth", rect(470, 460, 60, 40, 8), "white")
    return t


def ghost_friend():
    t = Template("ghost_friend", "Friendly Ghost", CAT)
    ghost = union(circle(500, 420, 260), rect(240, 420, 520, 300), *[circle(305 + 130 * k, 720, 65) for k in range(4)])
    t.region("ghost", ghost, "white")
    t.region("arm_left", ellipse(230, 520, 50, 90, 30), "white", label="Left arm")
    t.region("arm_right", ellipse(770, 520, 50, 90, -30), "white", label="Right arm")
    t.region("cheek_left", circle(380, 480, 40), "pink", label="Left cheek")
    t.region("cheek_right", circle(620, 480, 40), "pink", label="Right cheek")
    t.region("bow", union(poly([(500, 220), (420, 180), (420, 260)], 10), poly([(500, 220), (580, 180), (580, 260)], 10)), "red")
    t.region("star", star(850, 200, 60), "yellow")
    t.eyes(500, 410, 170, 30)
    t.smile(500, 500, 60, 22)
    return t


def slime_monster():
    t = Template("slime_monster", "Slime Monster", CAT)
    body = union(ellipse(500, 640, 340, 230), circle(500, 440, 210))
    t.region("body", body, "lightgreen")
    t.region("bubble_1", circle(320, 700, 50), "green", label="Bubble 1")
    t.region("bubble_2", circle(680, 720, 40), "green", label="Bubble 2")
    t.region("bubble_3", circle(560, 800, 30), "green", label="Bubble 3")
    t.region("stalk_left", band([(430, 260), (390, 120)], 30), "lightgreen", label="Left eye stalk")
    t.region("stalk_right", band([(570, 260), (610, 120)], 30), "lightgreen", label="Right eye stalk")
    _big_eye(t, "eye_left", 390, 110, 55, "Left eye")
    _big_eye(t, "eye_right", 610, 110, 55, "Right eye")
    _grin(t, 500, 470, 180, teeth=False, colour="pink")
    return t


def toothy_monster():
    t = Template("toothy_monster", "Toothy Monster", CAT)
    t.region("foot_left", ellipse(370, 880, 100, 45), "blue", label="Left foot")
    t.region("foot_right", ellipse(630, 880, 100, 45), "blue", label="Right foot")
    t.region("body", rect(200, 180, 600, 700, 280), "blue")
    _big_eye(t, "eye_left", 400, 340, 70, "Left eye")
    _big_eye(t, "eye_right", 600, 340, 70, "Right eye")
    mouth = ellipse(500, 520, 230, 200).intersection(halfplane_below(500))
    t.region("mouth", mouth, "red")
    t.region("tongue", ellipse(500, 670, 100, 50).intersection(mouth), "pink")
    t.region("tooth_left", poly([(340, 495), (420, 495), (380, 580)], 10), "white", label="Left tooth")
    t.region("tooth_right", poly([(580, 495), (660, 495), (620, 580)], 10), "white", label="Right tooth")
    t.region("hair", union(lens((500, 190), -120, 120, 50), lens((500, 190), -60, 120, 50)), "skyblue")
    return t


def sock_monster():
    t = Template("sock_monster", "Sock Puppet", CAT)
    t.region("hair", union(lens((500, 160), -125, 130, 60), lens((500, 160), -90, 150, 60), lens((500, 160), -55, 130, 60)), "red")
    t.region("sock", rect(320, 150, 360, 720, 170), "orange")
    t.region("cuff", rect(310, 760, 380, 140, 30), "white")
    clipped_lines(t, rect(310, 760, 380, 140), [((x, 750), (x, 910)) for x in range(350, 690, 50)], 6, 7)
    t.region("mouth", ellipse(500, 480, 150, 90).intersection(halfplane_below(460)), "red")
    t.region("tongue", ellipse(500, 540, 70, 30), "pink")
    t.region("button_eye_left", circle(420, 330, 55), "blue", label="Left button eye")
    t.region("button_eye_right", circle(580, 330, 55), "green", label="Right button eye")
    t.region("patch", rect(560, 600, 100, 100, 20), "yellow")
    for x, y in [(405, 315), (435, 345), (565, 315), (595, 345)]:
        t.dot(x, y, 9)
    return t


# --------------------------------------------------------------------------
# Helpful robots
# --------------------------------------------------------------------------


def robot_classic():
    t = Template("robot_classic", "Robot", CAT)
    t.region("antenna", rect(485, 90, 30, 100, 10), "grey")
    t.region("bulb", circle(500, 80, 40), "red")
    t.region("ear_left", rect(250, 260, 60, 120, 20), "red", label="Left ear")
    t.region("ear_right", rect(690, 260, 60, 120, 20), "red", label="Right ear")
    t.region("head", rect(300, 180, 400, 280, 40), "grey")
    t.region("eye_left", circle(410, 300, 50), "yellow", label="Left eye")
    t.region("eye_right", circle(590, 300, 50), "yellow", label="Right eye")
    t.region("mouth", rect(400, 380, 200, 50, 20), "white")
    t.region("arm_left", rect(170, 500, 100, 260, 40), "grey", label="Left arm")
    t.region("arm_right", rect(730, 500, 100, 260, 40), "grey", label="Right arm")
    t.region("body", rect(280, 480, 440, 330, 40), "blue")
    t.region("panel", rect(370, 540, 260, 160, 20), "skyblue")
    t.region("leg_left", rect(340, 800, 110, 120, 20), "grey", label="Left leg")
    t.region("leg_right", rect(550, 800, 110, 120, 20), "grey", label="Right leg")
    t.dot(410, 300, 18)
    t.dot(590, 300, 18)
    return t


def robot_round():
    t = Template("robot_round", "Round Robot", CAT)
    t.region("antenna_left", band([(420, 240), (360, 120)], 36), "grey", label="Left antenna")
    t.region("antenna_right", band([(580, 240), (640, 120)], 36), "grey", label="Right antenna")
    t.region("tip_left", circle(360, 110, 36), "yellow", label="Left antenna tip")
    t.region("tip_right", circle(640, 110, 36), "yellow", label="Right antenna tip")
    t.region("foot_left", ellipse(400, 880, 90, 45), "grey", label="Left foot")
    t.region("foot_right", ellipse(600, 880, 90, 45), "grey", label="Right foot")
    t.region("body", circle(500, 540, 320), "orange")
    t.region("visor", ellipse(500, 440, 210, 110), "black")
    t.region("heart", _heart(500, 670, 70), "red")
    t.eyes(500, 440, 160, 30)
    t.dot(420, 440, 22, "#4FC3F7")
    t.dot(580, 440, 22, "#4FC3F7")
    return t


def robot_tall():
    t = Template("robot_tall", "Tall Robot", CAT)
    t.region("head", rect(380, 60, 240, 180, 40), "skyblue")
    t.region("eye", rect(420, 120, 160, 50, 24), "yellow")
    t.region("neck", rect(470, 230, 60, 60, 10), "grey")
    t.region("body", rect(340, 280, 320, 420, 40), "teal")
    for i, y in enumerate((340, 440, 540)):
        t.region(f"light_{i + 1}", circle(500, y + 30, 36), ["red", "yellow", "green"][i], label=f"Light {i + 1}")
    t.region("arm_left", band([(340, 320), (240, 480), (260, 620)], 50), "grey", label="Left arm")
    t.region("arm_right", band([(660, 320), (760, 480), (740, 620)], 50), "grey", label="Right arm")
    t.region("leg_left", rect(370, 690, 90, 220, 30), "grey", label="Left leg")
    t.region("leg_right", rect(540, 690, 90, 220, 30), "grey", label="Right leg")
    t.region("hand_left", circle(260, 650, 45), "teal", label="Left hand")
    t.region("hand_right", circle(740, 650, 45), "teal", label="Right hand")
    return t


def robot_wheels():
    t = Template("robot_wheels", "Wheelie Robot", CAT)
    t.region("antenna", band([(500, 200), (545, 70)], 40), "grey")
    t.region("antenna_tip", star(550, 60, 55), "yellow", label="Antenna star")
    t.region("head", ellipse(500, 280, 200, 110), "white")
    t.region("screen", ellipse(500, 280, 150, 70), "skyblue")
    t.region("body", rect(260, 380, 480, 330, 60), "red")
    t.region("arm_left", band([(260, 470), (150, 400), (130, 300)], 44), "grey", label="Left arm")
    t.region("arm_right", band([(740, 470), (850, 540)], 44), "grey", label="Right arm")
    t.region("wheel_left", circle(350, 790, 110), "black", label="Left wheel")
    t.region("wheel_right", circle(650, 790, 110), "black", label="Right wheel")
    t.region("hub_left", circle(350, 790, 45), "yellow", label="Left wheel middle")
    t.region("hub_right", circle(650, 790, 45), "yellow", label="Right wheel middle")
    t.region("badge", star(500, 540, 80), "yellow")
    t.eyes(500, 280, 90, 18)
    return t


def robot_dog():
    t = Template("robot_dog", "Robot Dog", CAT)
    t.region("tail", band([(220, 480), (140, 380)], 30), "grey")
    t.region("tail_tip", circle(140, 370, 34), "red", label="Tail tip")
    for i, x in enumerate((260, 360, 560, 660)):
        t.region(f"leg_{i + 1}", rect(x, 600, 70, 230, 24), "grey", label=f"Leg {i + 1}")
    t.region("paws", union(*[ellipse(x + 35, 840, 60, 30) for x in (260, 360, 560, 660)]), "black")
    t.region("body", rect(210, 440, 540, 200, 60), "skyblue")
    t.region("ear", poly([(640, 250), (600, 130), (700, 200)], 12), "grey")
    t.region("head", rect(600, 220, 260, 200, 50), "skyblue")
    t.region("snout", rect(780, 320, 140, 100, 30), "white")
    t.region("nose", circle(900, 330, 30), "black")
    t.region("collar", rect(600, 410, 160, 50, 16), "red")
    t.region("screen_eye", circle(690, 290, 40), "yellow", label="Eye")
    t.dot(690, 290, 16)
    return t


def robot_cat():
    t = Template("robot_cat", "Robot Cat", CAT)
    t.region("tail", band([(720, 760), (860, 700), (880, 540)], 40), "grey")
    t.region("ear_left", poly([(300, 280), (300, 110), (430, 200)], 16), "grey", label="Left ear")
    t.region("ear_right", poly([(700, 280), (700, 110), (570, 200)], 16), "grey", label="Right ear")
    t.region("body", rect(320, 520, 360, 330, 60), "grey")
    t.region("head", rect(260, 180, 480, 340, 80), "purple")
    t.region("eye_left", rect(340, 280, 110, 70, 30), "yellow", label="Left eye")
    t.region("eye_right", rect(550, 280, 110, 70, 30), "yellow", label="Right eye")
    t.region("nose", poly([(470, 390), (530, 390), (500, 430)], 8).buffer(8), "pink")
    t.region("panel", rect(400, 600, 200, 160, 24), "purple")
    t.region("bolt_left", circle(260, 350, 34), "yellow", label="Left bolt")
    t.region("bolt_right", circle(740, 350, 34), "yellow", label="Right bolt")
    t.region("paws", union(ellipse(400, 860, 70, 34), ellipse(600, 860, 70, 34)), "purple")
    t.dot(395, 315, 14)
    t.dot(605, 315, 14)
    for sgn in (-1, 1):
        t.line([(500 + 70 * sgn, 440), (500 + 180 * sgn, 430)], 8, smooth=False)
    return t


def robot_arm():
    t = Template("robot_arm", "Robot Arm", CAT)
    t.region("base", rect(160, 820, 360, 100, 30), "grey")
    t.region("turntable", ellipse(340, 800, 140, 40), "orange")
    t.region("arm_lower", band([(340, 780), (420, 450)], 90, smooth=False), "yellow", label="Lower arm")
    t.region("arm_upper", band([(420, 450), (700, 330)], 80, smooth=False), "yellow", label="Upper arm")
    t.region("joint_1", circle(340, 780, 60), "orange", label="Bottom joint")
    t.region("joint_2", circle(420, 450, 60), "orange", label="Elbow joint")
    t.region("joint_3", circle(700, 330, 50), "orange", label="Wrist joint")
    t.region("claw_top", band([(720, 300), (800, 250), (850, 300)], 40), "grey", label="Top claw")
    t.region("claw_bottom", band([(720, 360), (800, 410), (850, 360)], 40), "grey", label="Bottom claw")
    t.region("ball", circle(820, 330, 45), "red")
    t.region("box", rect(640, 760, 200, 160, 14), "brown")
    return t


def robot_tracks():
    t = Template("robot_tracks", "Digger Robot", CAT)
    t.region("track", rect(180, 720, 640, 180, 90), "black")
    for i, x in enumerate((280, 420, 580, 720)):
        t.region(f"roller_{i + 1}", circle(x, 810, 50), "grey", label=f"Roller {i + 1}")
    t.region("body", rect(260, 420, 480, 320, 40), "green")
    t.region("head", rect(340, 200, 320, 230, 50), "lightgreen")
    t.region("eye_left", circle(430, 310, 45), "white", label="Left eye")
    t.region("eye_right", circle(570, 310, 45), "white", label="Right eye")
    t.region("scoop_arm", band([(740, 560), (860, 480)], 50, smooth=False), "grey", label="Scoop arm")
    t.region("scoop", poly([(840, 450), (960, 470), (930, 600), (840, 560)], 20), "yellow")
    t.region("panel", rect(360, 500, 280, 150, 20), "yellow")
    t.dot(430, 315, 18)
    t.dot(570, 315, 18)
    return t


def robot_propeller():
    t = Template("robot_propeller", "Flying Robot", CAT)
    t.region("blade_left", ellipse(370, 120, 150, 34), "red", label="Left propeller")
    t.region("blade_right", ellipse(630, 120, 150, 34), "red", label="Right propeller")
    t.region("rotor", rect(475, 110, 50, 130, 14), "grey")
    t.region("body", circle(500, 460, 250), "white")
    t.region("band", band([(250, 560), (750, 560)], 60, smooth=False).intersection(circle(500, 460, 250)), "blue")
    t.region("visor", ellipse(500, 420, 170, 90), "skyblue")
    t.region("thruster_left", poly([(380, 690), (460, 690), (440, 780), (400, 780)], 14), "grey", label="Left thruster")
    t.region("thruster_right", poly([(540, 690), (620, 690), (600, 780), (560, 780)], 14), "grey", label="Right thruster")
    t.region("flame_left", teardrop(420, 830, 30, rot=180), "orange", label="Left flame")
    t.region("flame_right", teardrop(580, 830, 30, rot=180), "orange", label="Right flame")
    t.eyes(500, 420, 140, 24)
    return t


def robot_bug():
    t = Template("robot_bug", "Robot Ladybird", CAT)
    for i, (x, y, dx) in enumerate([(320, 520, -1), (300, 660, -1), (680, 520, 1), (700, 660, 1)]):
        t.region(f"leg_{i + 1}", band([(x, y), (x + 120 * dx, y + 60), (x + 150 * dx, y + 160)], 30), "grey", label=f"Leg {i + 1}")
    t.region("shell_left", ellipse(500, 580, 260, 280).intersection(rect(0, 0, 500, 1000)), "red", label="Left wing case")
    t.region("shell_right", ellipse(500, 580, 260, 280).intersection(rect(500, 0, 500, 1000)), "red", label="Right wing case")
    for i, (x, y) in enumerate([(390, 520), (610, 520), (400, 700), (600, 700)]):
        t.region(f"bolt_{i + 1}", circle(x, y, 45), "grey", label=f"Bolt {i + 1}")
    t.region("head", ellipse(500, 300, 170, 110), "black")
    t.region("eye_left", circle(440, 290, 40), "yellow", label="Left eye")
    t.region("eye_right", circle(560, 290, 40), "yellow", label="Right eye")
    t.region("antenna", union(band([(450, 210), (400, 100)], 32), band([(550, 210), (600, 100)], 32)), "grey")
    return t


def robot_baby():
    t = Template("robot_baby", "Baby Robot", CAT)
    t.region("antenna", band([(500, 180), (500, 60)], 36), "grey")
    t.region("bulb", circle(500, 50, 40), "pink")
    t.region("head", circle(500, 360, 200), "skyblue")
    t.region("face", ellipse(500, 380, 150, 110), "white")
    t.region("cheek_left", circle(410, 420, 30), "pink", label="Left cheek")
    t.region("cheek_right", circle(590, 420, 30), "pink", label="Right cheek")
    t.region("body", rect(360, 540, 280, 250, 60), "skyblue")
    t.region("heart", _heart(500, 640, 50), "red")
    t.region("arm_left", ellipse(320, 640, 50, 90, 20), "grey", label="Left arm")
    t.region("arm_right", ellipse(680, 640, 50, 90, -20), "grey", label="Right arm")
    t.region("foot_left", ellipse(420, 820, 70, 40), "grey", label="Left foot")
    t.region("foot_right", ellipse(580, 820, 70, 40), "grey", label="Right foot")
    face(t, 500, 370, 1.0)
    return t


def robot_chef():
    t = Template("robot_chef", "Chef Robot", CAT)
    t.region("hat", union(circle(420, 130, 70), circle(500, 100, 80), circle(580, 130, 70), rect(410, 130, 180, 100, 10)), "white")
    t.region("head", rect(350, 220, 300, 230, 40), "grey")
    t.region("eye_left", circle(440, 320, 40), "skyblue", label="Left eye")
    t.region("eye_right", circle(560, 320, 40), "skyblue", label="Right eye")
    t.region("body", rect(300, 460, 400, 330, 40), "grey")
    t.region("apron", poly([(360, 480), (640, 480), (660, 790), (340, 790)], 20), "white")
    t.region("pocket", rect(430, 620, 140, 100, 20), "red")
    t.region("arm_left", band([(300, 520), (200, 620), (260, 700)], 50), "grey", label="Left arm")
    t.region("arm_right", band([(700, 520), (800, 450)], 50), "grey", label="Right arm")
    t.region("pan", union(circle(840, 420, 80), band([(840, 420), (920, 330)], 30)), "black")
    t.region("pancake", ellipse(840, 400, 60, 22), "yellow")
    t.region("wheels", rect(330, 780, 340, 90, 45), "black")
    t.smile(500, 400, 60, 20)
    return t


def robot_rocket():
    t = Template("robot_rocket", "Rocket Robot", CAT)
    t.region("fin_left", poly([(340, 600), (220, 800), (360, 780)], 20), "red", label="Left fin")
    t.region("fin_right", poly([(660, 600), (780, 800), (640, 780)], 20), "red", label="Right fin")
    t.region("flame", teardrop(500, 880, 80, 1.8, 180), "orange")
    t.region("body", union(rect(340, 300, 320, 500, 50), ellipse(500, 300, 160, 220).intersection(halfplane_above(320))), "white")
    t.region("nose", ellipse(500, 300, 160, 220).intersection(halfplane_above(200)), "red")
    t.region("window", circle(500, 400, 90), "skyblue")
    t.region("band", rect(340, 600, 320, 60), "blue")
    t.region("star_1", star(150, 200, 50), "yellow", label="Star 1")
    t.region("star_2", star(850, 300, 60), "yellow", label="Star 2")
    t.eyes(500, 390, 80, 18)
    t.smile(500, 430, 40, 14)
    return t


def robot_music():
    t = Template("robot_music", "Music Robot", CAT)
    t.region("headphones", annulus(500, 300, 220, 185).intersection(halfplane_above(300)), "purple")
    t.region("ear_left", rect(250, 250, 80, 140, 30), "purple", label="Left headphone")
    t.region("ear_right", rect(670, 250, 80, 140, 30), "purple", label="Right headphone")
    t.region("head", rect(320, 180, 360, 260, 50), "yellow")
    t.region("body", rect(290, 450, 420, 380, 50), "orange")
    t.region("speaker", circle(500, 620, 120), "black")
    t.region("speaker_middle", circle(500, 620, 50), "grey", label="Speaker middle")
    t.region("arm_left", band([(290, 520), (180, 460)], 50), "grey", label="Left arm")
    t.region("arm_right", band([(710, 520), (820, 460)], 50), "grey", label="Right arm")
    t.region("note", union(ellipse(840, 300, 46, 34, -20), band([(876, 290), (876, 140)], 22, smooth=False)), "blue")
    t.region("feet", rect(330, 820, 340, 70, 30), "grey")
    t.sleepy_eye(430, 300, 60)
    t.sleepy_eye(570, 300, 60)
    t.smile(500, 360, 70, 24)
    return t


def robot_fish():
    t = Template("robot_fish", "Robot Fish", CAT)
    t.region("tail", poly([(250, 500), (90, 360), (90, 640)], 24), "orange")
    t.region("body", ellipse(500, 500, 290, 190), "skyblue")
    t.region("fin_top", poly([(420, 330), (520, 200), (600, 330)], 20), "orange")
    t.region("fin_side", petal((480, 560), 150, 140, 70), "orange")
    for i, x in enumerate((380, 480)):
        t.region(f"plate_{i + 1}", rect(x - 40, 420, 80, 160, 20), "grey", label=f"Panel {i + 1}")
    t.region("eye", circle(660, 460, 60), "yellow")
    t.region("propeller", union(ellipse(70, 500, 30, 70)), "grey")
    for i, (x, y, r) in enumerate([(820, 300, 40), (880, 200, 30)]):
        t.region(f"bubble_{i + 1}", circle(x, y, r), "white", label=f"Bubble {i + 1}")
    t.dot(660, 460, 24)
    t.smile(730, 560, 60, 18)
    return t


TEMPLATES = [
    one_eyed_monster, furry_monster, horned_monster, blob_monster, tall_monster, tentacle_monster, spotty_monster,
    three_eyed_monster, winged_monster, fluffy_monster, square_monster, ghost_friend, slime_monster, toothy_monster, sock_monster,
    robot_classic, robot_round, robot_tall, robot_wheels, robot_dog, robot_cat, robot_arm, robot_tracks, robot_propeller,
    robot_bug, robot_baby, robot_chef, robot_rocket, robot_music, robot_fish,
]
