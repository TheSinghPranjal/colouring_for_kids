"""Sports & Games: balls, bats, prizes and games."""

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
from sketches.kit import clipped_lines, face, hbands, rot_pts, rotated, sectors, vbands, wave_strip, wavy, wedge

CAT = "sports_games"


def _pentagon(cx, cy, r, rot=-90):
    return poly([(cx + r * math.cos(math.radians(rot + 72 * i)), cy + r * math.sin(math.radians(rot + 72 * i))) for i in range(5)], 6)


def soccer_ball():
    t = Template("soccer_ball", "Football", CAT)
    ball = circle(500, 500, 340)
    t.region("ball", ball, "white")
    t.region("middle", _pentagon(500, 500, 105), "black", label="Middle patch")
    for i in range(5):
        a = -90 + 36 + 72 * i
        cx, cy = 500 + 330 * math.cos(math.radians(a)), 500 + 330 * math.sin(math.radians(a))
        t.region(f"patch_{i + 1}", _pentagon(cx, cy, 120, a + 180).intersection(ball), "black", label=f"Patch {i + 1}")
        x0, y0 = 500 + 105 * math.cos(math.radians(a - 36)), 500 + 105 * math.sin(math.radians(a - 36))
        t.line([(x0, y0), (500 + 245 * math.cos(math.radians(a - 36)), 500 + 245 * math.sin(math.radians(a - 36)))], 10, smooth=False)
    return t


def basketball():
    t = Template("basketball", "Basketball", CAT)
    ball = circle(500, 500, 340)
    for i, (x, y) in enumerate([(0, 0), (500, 0), (0, 500), (500, 500)]):
        t.region(f"piece_{i + 1}", ball.intersection(rect(x, y, 500, 500)), "orange", label=f"Piece {i + 1}")
    left = ball.intersection(circle(-60, 500, 440))
    right = ball.intersection(circle(1060, 500, 440))
    for i, part in enumerate([left.intersection(halfplane_above(500)), left.intersection(halfplane_below(500)),
                              right.intersection(halfplane_above(500)), right.intersection(halfplane_below(500))]):
        t.region(f"side_{i + 1}", part, "orange", label=f"Side piece {i + 1}")
    return t


def rugby_ball():
    t = Template("rugby_ball", "Rugby Ball", CAT)
    a = -30
    ball = rotated(ellipse(500, 500, 380, 220), a)
    t.region("ball", ball, "brown")
    t.region("stripe_left", rotated(band([(250, 250), (250, 750)], 50, smooth=False), a).intersection(ball), "white", label="Left stripe")
    t.region("stripe_right", rotated(band([(750, 250), (750, 750)], 50, smooth=False), a).intersection(ball), "white", label="Right stripe")
    t.region("laces", rotated(rect(390, 330, 220, 70, 30), a), "white")
    for x in range(420, 600, 40):
        t.line(rot_pts([(x, 340), (x, 390)], a), 8, smooth=False)
    return t


def tennis_racket():
    t = Template("tennis_racket", "Tennis Racket", CAT)
    a = -30
    t.region("handle", rotated(rect(465, 620, 70, 320, 30), a), "black")
    t.region("grip", rotated(rect(458, 760, 84, 160, 30), a), "red")
    t.region("throat", rotated(poly([(500, 660), (370, 520), (440, 480), (500, 560), (560, 480), (630, 520)], 14), a), "blue")
    t.region("frame", rotated(ellipse(500, 330, 230, 280), a), "blue")
    strings = rotated(ellipse(500, 330, 185, 235), a)
    t.region("strings", strings, "white")
    clipped_lines(t, strings, [(rot_pts([(x, 50)], a)[0], rot_pts([(x, 620)], a)[0]) for x in range(380, 640, 50)]
                  + [(rot_pts([(260, y)], a)[0], rot_pts([(740, y)], a)[0]) for y in range(150, 560, 55)], 8, 6)
    ball = circle(800, 780, 110)
    t.region("ball", ball, "yellow")
    t.region("ball_side", ball.intersection(circle(980, 780, 120)), "lightgreen", label="Ball side")
    return t


def baseball_glove():
    t = Template("baseball_glove", "Baseball Glove", CAT)
    for i, (x, top) in enumerate([(330, 230), (430, 170), (530, 170), (630, 220)]):
        t.region(f"finger_{i + 1}", rect(x - 50, top, 100, 400, 50), "brown", label=f"Finger {i + 1}")
    t.region("thumb", band([(260, 640), (180, 470), (210, 360)], 110), "brown")
    t.region("palm", ellipse(470, 600, 230, 220), "brown")
    t.region("pocket", ellipse(470, 580, 140, 130), "orange")
    t.region("ball", circle(480, 560, 95), "white")
    t.region("cuff", rect(300, 760, 340, 120, 40), "orange")
    t.line([(420, 505), (440, 560), (420, 615)], 7)
    t.line([(540, 505), (520, 560), (540, 615)], 7)
    return t


def baseball_bat():
    t = Template("baseball_bat", "Baseball Bat", CAT)
    a = 40
    t.region("bat", rotated(poly([(430, 60), (570, 60), (535, 640), (465, 640)], 26), a), "orange")
    t.region("grip", rotated(rect(468, 620, 64, 260, 24), a), "black")
    t.region("knob", rotated(ellipse(500, 895, 80, 42), a), "red")
    ball = circle(740, 730, 120)
    t.region("ball", ball, "white")
    t.line([(660, 640), (700, 730), (660, 820)], 9)
    t.line([(820, 640), (780, 730), (820, 820)], 9)
    t.region("cap", union(ellipse(250, 780, 150, 120).intersection(halfplane_above(800)), ellipse(330, 800, 130, 30)), "blue")
    return t


def trophy():
    t = Template("trophy", "Trophy", CAT)
    t.region("handle_left", annulus(280, 330, 110, 60).intersection(rect(150, 200, 150, 300)), "yellow", label="Left handle")
    t.region("handle_right", annulus(720, 330, 110, 60).intersection(rect(700, 200, 150, 300)), "yellow", label="Right handle")
    cup = union(rect(270, 180, 460, 160), circle(500, 340, 230).intersection(halfplane_below(340)))
    t.region("cup", cup, "yellow")
    t.region("rim", rect(250, 160, 500, 60, 25), "orange")
    t.region("star", star(500, 360, 90), "white")
    t.region("stem", poly([(460, 560), (540, 560), (570, 700), (430, 700)], 12), "yellow")
    t.region("base_top", rect(350, 690, 300, 70, 20), "orange", label="Base top")
    t.region("base", rect(290, 750, 420, 120, 26), "brown")
    t.region("plate", rect(390, 780, 220, 60, 14), "yellow", label="Name plate")
    return t


def medal():
    t = Template("medal", "Medal", CAT)
    t.region("ribbon_left", poly([(260, 60), (400, 60), (530, 470), (420, 520)], 14), "blue", label="Left ribbon")
    t.region("ribbon_right", poly([(740, 60), (600, 60), (470, 470), (580, 520)], 14), "red", label="Right ribbon")
    t.region("stripe_left", poly([(305, 60), (355, 60), (480, 450), (450, 470)], 8), "white", label="Left stripe")
    t.region("stripe_right", poly([(695, 60), (645, 60), (520, 450), (550, 470)], 8), "white", label="Right stripe")
    t.region("medal", circle(500, 650, 220), "yellow")
    t.region("inner", circle(500, 650, 160), "orange", label="Inner circle")
    t.region("star", star(500, 655, 110), "yellow")
    t.region("clip", rect(440, 410, 120, 60, 16), "grey")
    return t


def roller_skates():
    t = Template("roller_skates", "Roller Skate", CAT)
    t.region("boot", poly([(240, 160), (520, 160), (540, 520), (800, 590), (830, 700), (220, 700)], 50), "pink")
    t.region("cuff", rect(220, 140, 320, 90, 40), "white")
    t.region("toe_cap", ellipse(760, 650, 100, 70).intersection(poly([(240, 160), (520, 160), (540, 520), (800, 590), (830, 700), (220, 700)], 50)),
             "white", label="Toe cap")
    t.region("stripe", lens((260, 450), 0, 260, 80), "purple")
    t.region("plate", rect(200, 690, 650, 60, 24), "grey")
    t.region("toe_stop", ellipse(860, 750, 50, 46), "red", label="Toe stop")
    for i, x in enumerate((280, 430, 600, 740)):
        t.region(f"wheel_{i + 1}", circle(x, 820, 70), "yellow", label=f"Wheel {i + 1}")
        t.dot(x, 820, 18)
    for y in (280, 350, 420, 490):
        t.line([(470, y), (540, y + 20)], 9, smooth=False)
    return t


def _pin(cx, base, s=1.0):
    return union(ellipse(cx, base - 200 * s, 70 * s, 200 * s), circle(cx, base - 440 * s, 60 * s),
                 rect(cx - 38 * s, base - 420 * s, 76 * s, 100 * s), ellipse(cx, base - 60 * s, 70 * s, 70 * s))


def bowling():
    t = Template("bowling", "Bowling", CAT)
    for i, (x, b, s) in enumerate([(300, 760, 0.95), (700, 760, 0.95), (500, 830, 1.1)]):
        pin = _pin(x, b, s)
        t.region(f"pin_{i + 1}", pin, "white", label=f"Pin {i + 1}")
        t.region(f"stripe_{i + 1}", band([(x - 100, b - 345 * s), (x + 100, b - 345 * s)], 40 * s, smooth=False).intersection(pin),
                 "red", label=f"Pin {i + 1} stripe")
    t.region("ball", circle(260, 820, 140), "blue")
    for x, y in [(220, 770), (280, 760), (250, 820)]:
        t.dot(x, y, 18)
    return t


def golf():
    t = Template("golf", "Golf", CAT)
    t.region("green", ellipse(500, 780, 440, 160), "green")
    t.region("hole", ellipse(560, 760, 80, 30), "black")
    t.region("pole", rect(545, 160, 30, 610, 12), "white")
    t.region("flag", poly([(575, 170), (850, 250), (575, 340)], 16), "red")
    t.region("tee", poly([(250, 780), (310, 780), (290, 870), (270, 870)], 6).union(ellipse(280, 780, 50, 16)), "yellow")
    t.region("ball", circle(280, 720, 60), "white")
    t.region("cloud", union(circle(250, 260, 60), circle(320, 230, 80), circle(400, 260, 60)), "white")
    return t


def hockey_stick():
    t = Template("hockey_stick", "Hockey Stick", CAT)
    t.region("ice", ellipse(500, 850, 450, 110), "skyblue")
    t.region("stick", band([(330, 90), (500, 720)], 60, smooth=False), "brown")
    t.region("tape", band([(310, 90), (350, 240)], 70, smooth=False), "black")
    t.region("blade", poly([(470, 680), (530, 760), (820, 790), (840, 720), (520, 680)], 26), "brown")
    t.region("blade_tape", rect(600, 720, 170, 60, 16).intersection(poly([(470, 680), (530, 760), (820, 790), (840, 720), (520, 680)], 26).buffer(-8)),
             "white", label="Blade tape")
    t.region("puck", ellipse(240, 820, 100, 40), "black")
    t.region("puck_side", rect(140, 820, 200, 40).union(ellipse(240, 860, 100, 40)), "black", label="Puck side")
    return t


def shuttlecock():
    t = Template("shuttlecock", "Shuttlecock", CAT)
    a = 25
    skirt = poly([(330, 140), (670, 140), (560, 620), (440, 620)], 20)
    for i, part in enumerate(vbands(skirt, [400, 465, 535, 600])):
        t.region(f"feather_{i + 1}", rotated(part, a), "white" if i % 2 else "skyblue", label=f"Feather {i + 1}")
    t.region("band", rotated(rect(420, 590, 160, 60, 20), a), "red")
    t.region("cork", rotated(circle(500, 700, 110).intersection(halfplane_below(630)), a), "white")
    for y in (300, 450):
        t.line(rot_pts([(380 + (y - 140) * 0.2, y), (620 - (y - 140) * 0.2, y)], a), 8)
    return t


def ping_pong():
    t = Template("ping_pong", "Table Tennis", CAT)
    for i, (x, ang, c) in enumerate([(360, -25, "red"), (640, 25, "black")]):
        k = i + 1
        t.region(f"handle_{k}", rotated(rect(x - 40, 520, 80, 280, 30), ang, (x, 500)), "brown", label=f"Handle {k}")
        t.region(f"bat_{k}", rotated(circle(x, 380, 200), ang, (x, 500)), c, label=f"Bat {k}")
        t.region(f"edge_{k}", rotated(annulus(x, 380, 200, 170), ang, (x, 500)), "brown", label=f"Bat {k} edge")
    t.region("ball", circle(500, 820, 70), "white")
    t.region("net", rect(150, 870, 700, 90, 10), "white")
    clipped_lines(t, rect(150, 870, 700, 90), [((x, 860), (x, 970)) for x in range(190, 850, 45)], 6, 6)
    return t


def volleyball():
    t = Template("volleyball", "Volleyball", CAT)
    ball = circle(500, 500, 340)
    t.region("ball", ball, "white")
    colours = ["yellow", "blue", "yellow"]
    for i, a in enumerate((-90, 30, 150)):
        cx, cy = 500 + 350 * math.cos(math.radians(a)), 500 + 350 * math.sin(math.radians(a))
        t.region(f"stripe_{i + 1}", ball.intersection(annulus(cx, cy, 280, 190)), colours[i], label=f"Stripe {i + 1}")
        t.region(f"curve_{i + 1}", ball.intersection(annulus(cx, cy, 130, 50)), colours[i], label=f"Curve {i + 1}")
    return t


def frisbee():
    t = Template("frisbee", "Flying Disc", CAT)
    t.region("rim", ellipse(500, 520, 380, 200), "red")
    t.region("top", ellipse(500, 500, 320, 160), "red")
    t.region("ring", annulus(500, 500, 1, 0).union(ellipse(500, 500, 220, 110)).difference(ellipse(500, 500, 150, 72)), "yellow")
    t.region("star", star(500, 500, 75, rot=-90), "white")
    for y in (330, 520, 710):
        t.line([(40, y), (100, y)], 12, smooth=False)
    return t


def jump_rope():
    t = Template("jump_rope", "Skipping Rope", CAT)
    t.region("rope", band([(270, 300), (180, 600), (320, 860), (680, 860), (820, 600), (730, 300)], 34), "red")
    t.region("handle_left", rect(220, 100, 100, 230, 46), "blue", label="Left handle")
    t.region("handle_right", rect(680, 100, 100, 230, 46), "blue", label="Right handle")
    t.region("grip_left", rect(220, 140, 100, 70, 20), "yellow", label="Left grip")
    t.region("grip_right", rect(680, 140, 100, 70, 20), "yellow", label="Right grip")
    t.region("star", star(500, 520, 110), "yellow")
    return t


def hula_hoop():
    t = Template("hula_hoop", "Hula Hoop", CAT)
    hoop = ellipse(500, 520, 400, 250).difference(ellipse(500, 520, 330, 185))
    colours = ["red", "orange", "yellow", "green", "blue", "purple"]
    for i, s in enumerate(sectors(500, 520, 600, 6, rot=-60)):
        t.region(f"band_{i + 1}", hoop.intersection(s), colours[i], label=f"Hoop part {i + 1}")
    t.region("star_1", star(500, 520, 90), "yellow", label="Star 1")
    t.region("star_2", star(150, 160, 60), "pink", label="Star 2")
    t.region("star_3", star(850, 860, 60), "skyblue", label="Star 3")
    return t


def dice():
    t = Template("dice", "Dice", CAT)
    for i, (cx, cy, s) in enumerate([(330, 560, 1.0), (680, 420, 0.85)]):
        k = i + 1
        top = poly([(cx, cy - 200 * s), (cx + 180 * s, cy - 110 * s), (cx, cy - 20 * s), (cx - 180 * s, cy - 110 * s)], 16)
        left = poly([(cx - 180 * s, cy - 110 * s), (cx, cy - 20 * s), (cx, cy + 200 * s), (cx - 180 * s, cy + 110 * s)], 16)
        right = poly([(cx + 180 * s, cy - 110 * s), (cx, cy - 20 * s), (cx, cy + 200 * s), (cx + 180 * s, cy + 110 * s)], 16)
        t.region(f"top_{k}", top, "white", label=f"Dice {k} top")
        t.region(f"left_{k}", left, "red", label=f"Dice {k} left")
        t.region(f"right_{k}", right, "red", label=f"Dice {k} right")
        t.dot(cx, cy - 110 * s, 22 * s)
        for dx, dy in [(-0.6, -0.15), (-0.3, 0.35), (-0.6, 0.65)][: 2 + i]:
            t.dot(cx + 180 * s * dx + 50 * s, cy + 100 * s * dy + 10 * s, 20 * s, "#FFFFFF")
        for dx, dy in [(0.35, -0.1), (0.65, 0.5)]:
            t.dot(cx + 180 * s * dx, cy + 100 * s * dy + 30 * s, 20 * s, "#FFFFFF")
    return t


def chess_piece():
    t = Template("chess_piece", "Chess Pieces", CAT)
    for i in range(4):
        t.region(f"square_{i + 1}", poly([(80 + 210 * i, 800), (290 + 210 * i, 800), (290 + 210 * i - 30, 940), (80 + 210 * i - 30, 940)]),
                 "black" if i % 2 else "white", label=f"Square {i + 1}")
    t.region("pawn_base", rect(170, 690, 240, 90, 30), "white", label="Pawn base")
    t.region("pawn_body", poly([(220, 700), (360, 700), (330, 470), (250, 470)], 30), "white", label="Pawn body")
    t.region("pawn_head", circle(290, 400, 90), "white", label="Pawn head")
    t.region("rook_base", rect(560, 690, 280, 90, 30), "black", label="Castle base")
    t.region("rook_body", rect(600, 380, 200, 330, 20), "black", label="Castle body")
    t.region("rook_top", union(rect(570, 300, 260, 100, 14), *[rect(570 + 95 * k, 230, 70, 100, 12) for k in range(3)]), "black",
             label="Castle top")
    return t


def domino():
    t = Template("domino", "Dominoes", CAT)
    for i, (cx, a) in enumerate([(250, -10), (500, 5), (750, 20)]):
        k = i + 1
        top = rotated(rect(cx - 95, 230, 190, 220, 30), a, (cx, 450))
        bottom = rotated(rect(cx - 95, 450, 190, 220, 30), a, (cx, 450))
        t.region(f"top_{k}", top, "white", label=f"Domino {k} top")
        t.region(f"bottom_{k}", bottom, "white", label=f"Domino {k} bottom")
        pips_top = [[(0, 0)], [(-45, -50), (45, 50)], [(-45, -50), (0, 0), (45, 50)]][i]
        pips_bottom = [[(-45, -50), (45, -50), (-45, 50), (45, 50)], [(0, 0)], [(-45, -50), (45, -50), (-45, 50), (45, 50), (0, 0)]][i]
        for dx, dy in pips_top:
            x, y = rot_pts([(cx + dx, 340 + dy)], a, (cx, 450))[0]
            t.dot(x, y, 20)
        for dx, dy in pips_bottom:
            x, y = rot_pts([(cx + dx, 560 + dy)], a, (cx, 450))[0]
            t.dot(x, y, 20)
    t.region("floor", ellipse(500, 820, 440, 80), "brown")
    return t


def whistle():
    t = Template("whistle", "Whistle", CAT)
    t.region("cord", band([(300, 420), (180, 250), (300, 120), (480, 150), (560, 350)], 30), "red")
    t.region("ring", annulus(560, 380, 55, 28), "grey")
    t.region("mouth", rect(500, 420, 320, 140, 30), "grey")
    t.region("body", circle(420, 600, 200), "grey")
    t.region("hole", rect(650, 420, 90, 60, 14), "black")
    t.region("ball", circle(420, 600, 90), "yellow", label="Inside ball")
    return t


def stopwatch():
    t = Template("stopwatch", "Stopwatch", CAT)
    t.region("button", rect(440, 100, 120, 90, 24), "red")
    t.region("stem", rect(470, 170, 60, 70, 10), "grey")
    t.region("side_button", rotated(rect(730, 230, 80, 60, 16), 40, (770, 260)), "red", label="Side button")
    t.region("case", circle(500, 560, 330), "grey")
    t.region("face", circle(500, 560, 270), "white")
    t.region("middle", circle(500, 560, 40), "red")
    for i in range(12):
        a = math.radians(i * 30)
        t.line([(500 + 235 * math.cos(a), 560 + 235 * math.sin(a)), (500 + 255 * math.cos(a), 560 + 255 * math.sin(a))], 9, smooth=False)
    t.line([(500, 520), (500, 360)], 14, smooth=False)
    t.line([(530, 580), (640, 640)], 14, smooth=False)
    return t


def sneaker():
    t = Template("sneaker", "Sneaker", CAT)
    upper = poly([(180, 330), (420, 300), (520, 470), (820, 560), (860, 700), (170, 700)], 50)
    t.region("upper", upper, "blue")
    t.region("tongue", lens((420, 330), -70, 170, 120), "white")
    t.region("toe", ellipse(800, 650, 110, 80).intersection(upper), "white")
    t.region("swoosh", band([(240, 600), (480, 620), (700, 520)], 50), "yellow")
    t.region("heel", rect(160, 360, 90, 230, 40), "red")
    t.region("sole", rect(150, 690, 740, 90, 40), "white")
    t.region("tread", rect(150, 760, 740, 60, 30), "red")
    for k in range(4):
        x = 440 + 55 * k
        t.line([(x, 420 + 30 * k), (x + 60, 400 + 30 * k)], 9, smooth=False)
    return t


def cricket_bat():
    t = Template("cricket_bat", "Cricket Bat", CAT)
    for i, x in enumerate((640, 720, 800)):
        t.region(f"stump_{i + 1}", rect(x - 22, 300, 44, 560, 18), "white", label=f"Stump {i + 1}")
    t.region("bails", rect(600, 270, 240, 40, 16), "brown")
    t.region("grass", ellipse(500, 880, 460, 80), "green")
    a = -25
    t.region("grip", rotated(rect(310, 120, 70, 260, 30), a, (345, 500)), "red")
    t.region("blade", rotated(rect(270, 360, 150, 480, 60), a, (345, 500)), "orange")
    t.region("sticker", rotated(rect(300, 420, 90, 120, 20), a, (345, 500)), "blue")
    t.region("ball", circle(560, 580, 60), "red")
    return t


def bike_helmet():
    t = Template("bike_helmet", "Bike Helmet", CAT)
    t.region("strap", band([(270, 560), (360, 800), (500, 860), (640, 800), (730, 560)], 36), "black")
    t.region("buckle", rect(450, 820, 100, 80, 20), "grey")
    shell = ellipse(500, 560, 360, 330).intersection(halfplane_above(580))
    t.region("shell", shell, "red")
    t.region("stripe", band([(170, 420), (500, 300), (830, 420)], 70).intersection(shell), "white")
    for i, (x, y) in enumerate([(360, 440), (500, 420), (640, 440)]):
        t.region(f"vent_{i + 1}", ellipse(x, y + 60, 50, 70), "black", label=f"Vent {i + 1}")
    t.region("visor", poly([(130, 580), (380, 560), (330, 640), (150, 640)], 24), "blue")
    t.region("rim", rect(150, 560, 700, 50, 24), "grey")
    return t


def water_bottle():
    t = Template("water_bottle", "Water Bottle", CAT)
    t.region("spout", rect(450, 100, 100, 90, 30), "blue")
    t.region("cap", rect(360, 170, 280, 120, 40), "blue")
    t.region("loop", annulus(680, 230, 60, 30), "blue")
    body = rect(330, 280, 340, 620, 80)
    t.region("bottle", body.intersection(halfplane_above(470)), "skyblue")
    t.region("water", body.intersection(halfplane_below(470)), "skyblue")
    t.region("label", rect(330, 560, 340, 160).intersection(body), "white")
    t.region("drop", union(circle(500, 650, 50), poly([(455, 630), (545, 630), (500, 560)], 8)), "blue")
    return t


def soccer_goal():
    t = Template("soccer_goal", "Football Goal", CAT)
    t.region("grass", wave_strip(-10, 1010, 760, 1010, 10, 10), "green")
    net = rect(140, 240, 720, 540)
    t.region("net", net, "white")
    clipped_lines(t, net, [((x, 220), (x, 800)) for x in range(200, 860, 60)] + [((120, y), (880, y)) for y in range(300, 800, 60)], 6, 6)
    t.region("post_left", rect(100, 200, 60, 600, 20), "white", label="Left post")
    t.region("post_right", rect(840, 200, 60, 600, 20), "white", label="Right post")
    t.region("crossbar", rect(100, 190, 800, 60, 20), "white")
    ball = circle(500, 800, 110)
    t.region("ball", ball, "white")
    t.region("patch", _pentagon(500, 800, 45), "black")
    return t


def podium():
    t = Template("podium", "Winners' Podium", CAT)
    t.region("block_2", rect(110, 560, 260, 320, 16), "grey", label="Second place")
    t.region("block_3", rect(630, 640, 260, 240, 16), "orange", label="Third place")
    t.region("block_1", rect(360, 440, 280, 440, 16), "yellow", label="First place")
    t.region("star_1", star(500, 300, 100), "yellow", label="Big star")
    t.region("star_2", star(240, 440, 70), "white", label="Silver star")
    t.region("star_3", star(760, 520, 70), "orange", label="Bronze star")
    t.line([(470, 560), (510, 530), (510, 700)], 16, smooth=False)
    t.line([(200, 670), (240, 640), (280, 670), (200, 760), (280, 760)], 14, smooth=False)
    t.line([(720, 720), (790, 720), (750, 760), (790, 790), (720, 830)], 14, smooth=False)
    return t


def basketball_hoop():
    t = Template("basketball_hoop", "Basketball Hoop", CAT)
    t.region("pole", rect(470, 560, 60, 380, 20), "grey")
    t.region("board", rect(180, 100, 640, 400, 30), "white")
    t.region("square", rect(380, 260, 240, 170, 10), "red")
    t.region("inside", rect(410, 290, 180, 110, 6), "white", label="Inside square")
    net = poly([(370, 470), (630, 470), (580, 700), (420, 700)], 10)
    t.region("net", net, "white")
    clipped_lines(t, net, [((350 + 60 * k, 450), (450 + 60 * k, 720)) for k in range(-2, 6)]
                  + [((650 - 60 * k, 450), (550 - 60 * k, 720)) for k in range(-2, 6)], 6, 6)
    t.region("rim", rect(340, 450, 320, 50, 24), "orange")
    t.region("ball", circle(780, 760, 120), "orange")
    t.line([(660, 760), (900, 760)], 9, smooth=False)
    t.line([(780, 640), (780, 880)], 9, smooth=False)
    return t


TEMPLATES = [
    soccer_ball, basketball, rugby_ball, tennis_racket, baseball_glove, baseball_bat, trophy, medal, roller_skates,
    bowling, golf, hockey_stick, shuttlecock, ping_pong, volleyball, frisbee, jump_rope, hula_hoop, dice, chess_piece,
    domino, whistle, stopwatch, sneaker, cricket_bat, bike_helmet, water_bottle, soccer_goal, podium, basketball_hoop,
]
