"""Baby Animals: cuddly little ones from farms, forests, jungles and seas."""

import math

from lib import (
    Template,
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
from sketches.kit import clipped_lines, rotated, wave_strip, wavy

CAT = "baby_animals"


def _ears(t, kind, colour, inner, cy=250, spread=120, size=1.0):
    """Adds a pair of ears (round, pointy, long or floppy) above a head."""
    s = size
    for side, name in ((-1, "left"), (1, "right")):
        x = 500 + side * spread
        if kind == "round":
            outer = circle(x, cy, 62 * s)
            inside = circle(x, cy + 6, 34 * s)
        elif kind == "pointy":
            outer = poly([(x - 60 * s, cy + 70), (x + side * 20 * s, cy - 120 * s), (x + 60 * s, cy + 70)], 18)
            inside = poly([(x - 30 * s, cy + 50), (x + side * 12 * s, cy - 60 * s), (x + 30 * s, cy + 50)], 10)
        elif kind == "long":
            outer = ellipse(x, cy - 110 * s, 52 * s, 160 * s, side * 12)
            inside = ellipse(x, cy - 100 * s, 26 * s, 115 * s, side * 12)
        else:  # floppy
            outer = ellipse(x + side * 70, cy + 120, 55 * s, 120 * s, -side * 25)
            inside = None
        t.region(f"ear_{name}", outer, colour, label=f"{name.capitalize()} ear")
        if inside is not None and inner:
            t.region(f"inner_ear_{name}", inside, inner, label=f"{name.capitalize()} inner ear")


def _sitting(t, colour, belly=None, feet=None, body=(500, 700, 200, 175), feet_y=870):
    bx, by, rx, ry = body
    t.region("body", ellipse(bx, by, rx, ry), colour)
    if belly:
        t.region("belly", ellipse(bx, by + 30, rx * 0.55, ry * 0.65), belly)
    fc = feet or colour
    t.region("foot_left", ellipse(bx - rx * 0.45, feet_y, 70, 40), fc, label="Left foot")
    t.region("foot_right", ellipse(bx + rx * 0.45, feet_y, 70, 40), fc, label="Right foot")


def _face(t, cx=500, cy=380, spacing=120, nose=True, nose_y=None, r=19):
    t.eyes(cx, cy, spacing, r)
    ny = nose_y if nose_y is not None else cy + 60
    if nose:
        t.dot(cx, ny, 16)
    t.smile(cx, ny + 28, 40, 14)


def lion_cub():
    t = Template("lion_cub", "Lion Cub", CAT)
    t.region("tail", band([(690, 780), (830, 760), (870, 650)], 34), "yellow")
    t.region("tail_tuft", circle(870, 630, 46), "orange", label="Tail tuft")
    _sitting(t, "yellow", "peach")
    t.region("mane", wavy(500, 390, 230, 0.07, 14), "orange")
    _ears(t, "round", "yellow", "peach", cy=230, spread=135)
    t.region("head", circle(500, 400, 165), "yellow")
    t.region("muzzle", ellipse(500, 465, 80, 55), "peach")
    _face(t, cy=375, nose_y=445)
    return t


def tiger_cub():
    t = Template("tiger_cub", "Tiger Cub", CAT)
    t.region("tail", band([(680, 800), (830, 780), (880, 660)], 40), "orange")
    _sitting(t, "orange", "white")
    _ears(t, "round", "orange", "white", cy=240, spread=130)
    head = circle(500, 400, 170)
    t.region("head", head, "orange")
    t.region("muzzle", union(circle(460, 470, 55), circle(540, 470, 55)), "white")
    clipped_lines(t, head, [((420, 230), (440, 300)), ((500, 228), (500, 300)), ((580, 230), (560, 300)),
                            ((330, 380), (390, 400)), ((670, 380), (610, 400))], 4)
    clipped_lines(t, ellipse(500, 700, 200, 175), [((310, 620), (380, 650)), ((690, 620), (620, 650)),
                                                    ((300, 720), (370, 740)), ((700, 720), (630, 740))], 4)
    _face(t, cy=380, nose_y=450)
    return t


def bear_cub():
    t = Template("bear_cub", "Bear Cub", CAT)
    _sitting(t, "brown", "peach")
    t.region("arm_left", ellipse(330, 660, 55, 95, 20), "brown", label="Left arm")
    t.region("arm_right", ellipse(670, 660, 55, 95, -20), "brown", label="Right arm")
    _ears(t, "round", "brown", "peach", cy=240, spread=130)
    t.region("head", circle(500, 400, 165), "brown")
    t.region("muzzle", ellipse(500, 465, 85, 62), "peach")
    t.region("honey", rect(430, 760, 140, 110, 30), "yellow", label="Honey pot")
    t.region("honey_lid", rect(415, 740, 170, 40, 16), "orange", label="Honey pot lid")
    _face(t, cy=380, nose_y=450)
    return t


def fox_cub():
    t = Template("fox_cub", "Fox Cub", CAT)
    t.region("tail", lens((640, 820), -20, 330, 150), "orange")
    t.region("tail_tip", lens((640, 820), -20, 330, 150).intersection(circle(950, 710, 110)), "white", label="Tail tip")
    _sitting(t, "orange", "white", feet="brown")
    _ears(t, "pointy", "orange", "brown", cy=250, spread=120)
    t.region("head", ellipse(500, 400, 170, 150), "orange")
    t.region("cheek_left", ellipse(420, 470, 85, 55, 20), "white", label="Left cheek")
    t.region("cheek_right", ellipse(580, 470, 85, 55, -20), "white", label="Right cheek")
    _face(t, cy=385, nose_y=455)
    return t


def baby_panda():
    t = Template("baby_panda", "Baby Panda", CAT)
    t.region("bamboo", rect(780, 240, 60, 680, 20), "green")
    t.region("leaf", lens((810, 330), -150, 200, 70), "lightgreen")
    _sitting(t, "white", None, feet="black")
    t.region("arm_left", ellipse(330, 650, 55, 100, 25), "black", label="Left arm")
    t.region("arm_right", ellipse(670, 650, 55, 100, -25), "black", label="Right arm")
    _ears(t, "round", "black", None, cy=240, spread=135)
    t.region("head", circle(500, 400, 170), "white")
    t.region("patch_left", ellipse(435, 395, 45, 60, 30), "black", label="Left eye patch")
    t.region("patch_right", ellipse(565, 395, 45, 60, -30), "black", label="Right eye patch")
    t.dot(435, 390, 16, "#FFFFFF")
    t.dot(565, 390, 16, "#FFFFFF")
    t.dot(500, 465, 18)
    t.smile(500, 492, 40, 14)
    return t


def baby_koala():
    t = Template("baby_koala", "Baby Koala", CAT)
    t.region("branch", band([(40, 900), (500, 860), (960, 900)], 70), "brown")
    t.region("leaf_left", lens((150, 880), -120, 160, 70), "green", label="Left leaf")
    t.region("leaf_right", lens((850, 880), -60, 160, 70), "green", label="Right leaf")
    _sitting(t, "grey", "white", body=(500, 680, 190, 170), feet_y=840)
    for side, name in ((-1, "left"), (1, "right")):
        t.region(f"ear_{name}", wavy(500 + side * 170, 280, 95, 0.06, 10), "grey", label=f"{name.capitalize()} ear")
        t.region(f"inner_ear_{name}", circle(500 + side * 170, 285, 55), "pink", label=f"{name.capitalize()} inner ear")
    t.region("head", ellipse(500, 400, 170, 150), "grey")
    t.region("nose", ellipse(500, 430, 45, 60), "black")
    t.eyes(500, 375, 140, 17)
    t.smile(500, 505, 40, 12)
    return t


def baby_elephant():
    t = Template("baby_elephant", "Baby Elephant", CAT)
    _sitting(t, "grey", None, body=(500, 700, 210, 180))
    t.region("ear_left", ellipse(300, 400, 120, 150, 10), "grey", label="Left ear")
    t.region("ear_right", ellipse(700, 400, 120, 150, -10), "grey", label="Right ear")
    t.region("inner_left", ellipse(305, 405, 75, 105, 10), "pink", label="Left inner ear")
    t.region("inner_right", ellipse(695, 405, 75, 105, -10), "pink", label="Right inner ear")
    t.region("head", circle(500, 390, 160), "grey")
    t.region("trunk", band([(500, 450), (510, 600), (580, 660), (640, 620)], 70), "grey")
    t.region("bow", union(lens((500, 230), 200, 90, 60), lens((500, 230), -20, 90, 60), circle(500, 230, 22)), "pink")
    t.eyes(500, 370, 120, 18)
    t.line([(450, 470), (475, 485)], 8, smooth=False)
    return t


def baby_giraffe():
    t = Template("baby_giraffe", "Baby Giraffe", CAT)
    t.region("leg_back", rect(330, 700, 70, 220, 30), "yellow", label="Back leg")
    t.region("leg_front", rect(560, 700, 70, 220, 30), "yellow", label="Front leg")
    t.region("tail", band([(300, 600), (230, 720)], 24), "brown")
    t.region("body", ellipse(470, 620, 200, 120), "yellow")
    t.region("neck", poly([(520, 600), (660, 600), (660, 300), (580, 300)], 30), "yellow")
    t.region("horn_left", union(rect(570, 120, 26, 90, 10), circle(583, 120, 26)), "brown", label="Left horn")
    t.region("horn_right", union(rect(650, 120, 26, 90, 10), circle(663, 120, 26)), "brown", label="Right horn")
    t.region("head", ellipse(630, 260, 130, 95), "yellow")
    t.region("snout", ellipse(700, 300, 80, 55), "peach")
    for i, (x, y, r) in enumerate([(400, 600, 50), (510, 560, 40), (620, 420, 36), (450, 670, 32)]):
        t.region(f"spot_{i + 1}", circle(x, y, r), "orange", label=f"Spot {i + 1}")
    t.eye(600, 240, 18)
    t.dot(735, 290, 10)
    t.smile(700, 320, 36, 12)
    return t


def baby_zebra():
    t = Template("baby_zebra", "Baby Zebra", CAT)
    t.region("leg_back", rect(300, 640, 70, 260, 30), "white", label="Back leg")
    t.region("leg_front", rect(540, 640, 70, 260, 30), "white", label="Front leg")
    t.region("hoof_back", rect(300, 880, 70, 40, 12), "black", label="Back hoof")
    t.region("hoof_front", rect(540, 880, 70, 40, 12), "black", label="Front hoof")
    body = ellipse(450, 590, 210, 130)
    t.region("body", body, "white")
    t.region("neck", poly([(520, 560), (640, 560), (680, 300), (580, 300)], 30), "white")
    t.region("mane", band([(570, 220), (550, 330), (540, 470)], 50), "black")
    t.region("head", ellipse(660, 280, 120, 90, 15), "white")
    t.region("nose", ellipse(740, 330, 70, 55), "grey")
    t.region("ear", poly([(600, 220), (610, 120), (660, 210)], 14), "white")
    clipped_lines(t, body, [((330, 480), (310, 700)), ((410, 470), (390, 720)), ((490, 470), (470, 720))], 6, 14)
    t.eye(650, 260, 18)
    t.smile(730, 355, 30, 10)
    return t


def baby_hippo():
    t = Template("baby_hippo", "Baby Hippo", CAT)
    t.region("water", wave_strip(-10, 1010, 760, 1010, 16, 5), "skyblue")
    t.region("body", ellipse(500, 720, 260, 170), "purple")
    _ears(t, "round", "purple", "pink", cy=230, spread=110, size=0.8)
    t.region("head", ellipse(500, 360, 170, 140), "purple")
    t.region("snout", ellipse(500, 500, 210, 120), "pink")
    t.region("lily", union(*[circle(180 + 40 * math.cos(a), 870 + 40 * math.sin(a), 40) for a in (0, 2.1, 4.2)]), "white",
             label="Water flower")
    t.eyes(500, 330, 130, 18)
    t.dot(450, 480, 14)
    t.dot(550, 480, 14)
    t.smile(500, 540, 90, 26)
    return t


def baby_rhino():
    t = Template("baby_rhino", "Baby Rhino", CAT)
    _sitting(t, "grey", None, body=(500, 710, 220, 170))
    _ears(t, "pointy", "grey", "pink", cy=250, spread=130, size=0.8)
    t.region("head", ellipse(500, 420, 170, 150), "grey")
    t.region("snout", ellipse(500, 500, 120, 80), "grey")
    t.region("horn_big", poly([(450, 440), (500, 270), (550, 440)], 16), "white", label="Big horn")
    t.region("butterfly", union(circle(780, 250, 50), circle(860, 250, 50)), "yellow")
    t.eyes(500, 390, 200, 17)
    t.dot(470, 510, 12)
    t.dot(530, 510, 12)
    t.smile(500, 540, 50, 16)
    return t


def baby_monkey():
    t = Template("baby_monkey", "Baby Monkey", CAT)
    t.region("tail", band([(680, 820), (830, 800), (860, 670), (780, 620)], 36), "brown")
    _sitting(t, "brown", "peach")
    t.region("ear_left", circle(310, 400, 70), "brown", label="Left ear")
    t.region("ear_right", circle(690, 400, 70), "brown", label="Right ear")
    t.region("inner_left", circle(310, 400, 40), "peach", label="Left inner ear")
    t.region("inner_right", circle(690, 400, 40), "peach", label="Right inner ear")
    t.region("head", circle(500, 390, 170), "brown")
    t.region("face", union(circle(450, 380, 70), circle(550, 380, 70), ellipse(500, 470, 110, 75)), "peach")
    t.region("banana", lens((200, 820), -70, 230, 70), "yellow")
    _face(t, cy=375, nose_y=450, r=17)
    return t


def baby_sloth():
    t = Template("baby_sloth", "Baby Sloth", CAT)
    t.region("branch", band([(-20, 190), (500, 160), (1020, 200)], 70), "brown")
    t.region("arm_left", band([(400, 520), (340, 200)], 70), "brown", label="Left arm")
    t.region("arm_right", band([(600, 520), (660, 200)], 70), "brown", label="Right arm")
    t.region("body", ellipse(500, 650, 180, 230), "brown")
    t.region("belly", ellipse(500, 700, 110, 150), "peach")
    t.region("head", circle(500, 430, 140), "peach")
    t.region("mask_left", ellipse(445, 430, 45, 30, 30), "brown", label="Left eye mask")
    t.region("mask_right", ellipse(555, 430, 45, 30, -30), "brown", label="Right eye mask")
    t.region("leaf_1", lens((200, 200), 110, 150, 70), "green", label="Leaf 1")
    t.region("leaf_2", lens((820, 200), 70, 150, 70), "green", label="Leaf 2")
    t.dot(445, 430, 13)
    t.dot(555, 430, 13)
    t.dot(500, 470, 13)
    t.smile(500, 500, 40, 12)
    return t


def joey():
    t = Template("joey", "Joey", CAT)
    t.region("tail", band([(620, 800), (820, 900), (960, 880)], 70), "orange")
    t.region("mum_ear", ellipse(500, 120, 50, 100, 20), "orange", label="Mum's ear")
    t.region("mum", union(ellipse(470, 600, 220, 300), circle(430, 260, 120)), "orange", label="Mum kangaroo")
    t.region("mum_snout", ellipse(340, 290, 70, 50), "peach", label="Mum's nose")
    t.region("foot", ellipse(560, 900, 160, 45), "orange")
    t.region("joey_ear", ellipse(560, 480, 34, 70, 20), "orange", label="Joey ear")
    t.region("joey", circle(510, 560, 80), "yellow", label="Joey head")
    t.region("pouch", ellipse(500, 690, 170, 120).difference(rect(300, 520, 400, 120)), "peach")
    t.region("mum_arm", band([(380, 470), (420, 560)], 50), "orange", label="Mum's arm")
    t.eye(400, 240, 17)
    t.dot(300, 285, 12)
    t.eyes(510, 545, 60, 13)
    t.smile(510, 590, 28, 10)
    return t


def fawn():
    t = Template("fawn", "Fawn", CAT)
    t.region("grass", wave_strip(-10, 1010, 880, 1010, 14, 6), "green")
    for i, x in enumerate((300, 380, 560, 640)):
        t.region(f"leg_{i + 1}", rect(x, 620, 46, 270, 22), "brown", label=f"Leg {i + 1}")
    body = ellipse(470, 590, 240, 120)
    t.region("body", body, "brown")
    t.region("neck", poly([(560, 560), (660, 560), (690, 340), (610, 340)], 30), "brown")
    t.region("ear_back", ellipse(600, 220, 40, 80, -40), "brown", label="Back ear")
    t.region("head", ellipse(680, 300, 110, 85, 20), "brown")
    t.region("ear_front", ellipse(760, 220, 40, 80, 40), "peach", label="Front ear")
    for i, (x, y) in enumerate([(360, 540), (450, 520), (520, 580)]):
        t.region(f"spot_{i + 1}", circle(x, y, 34), "white", label=f"Spot {i + 1}")
    t.region("tail", ellipse(230, 540, 40, 26, -30), "white")
    t.eye(690, 290, 17)
    t.dot(780, 330, 12)
    t.smile(760, 355, 26, 8)
    return t


def foal():
    t = Template("foal", "Foal", CAT)
    t.region("grass", wave_strip(-10, 1010, 880, 1010, 14, 6), "lightgreen")
    for i, x in enumerate((300, 380, 560, 640)):
        t.region(f"leg_{i + 1}", rect(x, 620, 50, 270, 22), "orange", label=f"Leg {i + 1}")
    t.region("tail", band([(250, 560), (180, 650), (210, 760)], 60), "brown")
    t.region("body", ellipse(470, 590, 240, 120), "orange")
    t.region("neck", poly([(550, 560), (670, 560), (700, 320), (610, 320)], 30), "orange")
    t.region("mane", band([(610, 210), (590, 320), (570, 470)], 46), "brown")
    t.region("head", ellipse(690, 290, 120, 85, 25), "orange")
    t.region("ear", poly([(640, 230), (650, 130), (700, 220)], 14), "orange")
    t.region("blaze", ellipse(760, 300, 30, 60, 25), "white", label="White stripe")
    t.eye(680, 275, 17)
    t.smile(760, 360, 30, 10)
    return t


def bunny():
    t = Template("bunny", "Bunny", CAT)
    t.region("tail", circle(700, 800, 60), "white")
    _sitting(t, "white", "pink")
    _ears(t, "long", "white", "pink", cy=260, spread=80)
    t.region("head", circle(500, 410, 155), "white")
    t.region("carrot", union(poly([(250, 800), (330, 640), (370, 660)], 14)), "orange")
    t.region("carrot_top", lens((350, 650), -70, 110, 60), "green", label="Carrot leaves")
    t.eyes(500, 395, 110, 18)
    t.dot(500, 450, 14, "#F48FB1")
    t.smile(500, 475, 36, 12)
    return t


def duckling():
    t = Template("duckling", "Duckling", CAT)
    t.region("water", wave_strip(-10, 1010, 780, 1010, 16, 5), "skyblue")
    t.region("body", ellipse(520, 650, 250, 170), "yellow")
    t.region("wing", lens((440, 650), 10, 230, 120), "yellow")
    t.region("tail", poly([(740, 620), (850, 520), (800, 680)], 20), "yellow")
    t.region("head", circle(360, 400, 140), "yellow")
    t.region("tuft", lens((360, 270), -80, 90, 50), "yellow")
    t.region("beak", ellipse(220, 440, 80, 36), "orange")
    t.region("bubble_1", circle(820, 220, 50), "white", label="Bubble 1")
    t.region("bubble_2", circle(700, 140, 36), "white", label="Bubble 2")
    t.eye(370, 380, 19)
    return t


def gosling():
    t = Template("gosling", "Gosling", CAT)
    t.region("grass", wave_strip(-10, 1010, 850, 1010, 14, 6), "green")
    t.region("leg_left", rect(430, 720, 34, 150, 12), "orange", label="Left leg")
    t.region("leg_right", rect(540, 720, 34, 150, 12), "orange", label="Right leg")
    t.region("foot_left", ellipse(430, 870, 60, 26), "orange", label="Left foot")
    t.region("foot_right", ellipse(570, 870, 60, 26), "orange", label="Right foot")
    t.region("body", ellipse(500, 600, 200, 160), "yellow")
    t.region("wing", lens((520, 580), 15, 200, 110), "lightgreen")
    t.region("neck", rect(380, 330, 90, 280, 40), "yellow")
    t.region("head", circle(420, 300, 110), "lightgreen")
    t.region("beak", poly([(320, 280), (210, 330), (320, 370)], 14), "black")
    t.region("flower", star(800, 300, 80, 50, n=6, r=30), "pink")
    t.region("flower_middle", circle(800, 300, 34), "yellow", label="Flower middle")
    t.eye(400, 280, 17)
    return t


def owlet():
    t = Template("owlet", "Owlet", CAT)
    t.region("branch", band([(40, 820), (500, 790), (960, 830)], 60), "brown")
    t.region("body", ellipse(500, 520, 230, 290), "grey")
    t.region("ear_left", poly([(330, 300), (320, 160), (430, 260)], 20), "grey", label="Left ear tuft")
    t.region("ear_right", poly([(670, 300), (680, 160), (570, 260)], 20), "grey", label="Right ear tuft")
    t.region("belly", ellipse(500, 620, 150, 170), "white")
    t.region("wing_left", lens((300, 470), 80, 290, 110), "grey", label="Left wing")
    t.region("wing_right", lens((700, 470), 100, 290, 110), "grey", label="Right wing")
    t.region("eye_left", circle(420, 380, 75), "white", label="Left eye")
    t.region("eye_right", circle(580, 380, 75), "white", label="Right eye")
    t.region("beak", poly([(460, 435), (540, 435), (500, 515)], 10), "orange")
    t.region("feet", union(ellipse(440, 800, 46, 26), ellipse(560, 800, 46, 26)), "orange")
    t.dot(420, 385, 32)
    t.dot(580, 385, 32)
    t.dot(430, 372, 10, "#FFFFFF")
    t.dot(590, 372, 10, "#FFFFFF")
    for x, y in [(440, 600), (560, 600), (500, 670)]:
        t.line([(x - 20, y), (x, y + 18), (x + 20, y)], 8)
    return t


def baby_penguin():
    t = Template("baby_penguin", "Penguin Chick", CAT)
    t.region("ice", wave_strip(-10, 1010, 850, 1010, 10, 3), "skyblue")
    t.region("flipper_left", lens((340, 520), 120, 220, 80), "grey", label="Left flipper")
    t.region("flipper_right", lens((660, 520), 60, 220, 80), "grey", label="Right flipper")
    t.region("body", ellipse(500, 600, 200, 260), "grey", label="Fluffy body")
    t.region("cap", ellipse(500, 330, 170, 150), "black", label="Head")
    t.region("face", union(circle(450, 360, 70), circle(550, 360, 70)), "white")
    t.region("beak", ellipse(500, 410, 30, 20), "orange")
    t.region("foot_left", ellipse(430, 860, 60, 28), "orange", label="Left foot")
    t.region("foot_right", ellipse(570, 860, 60, 28), "orange", label="Right foot")
    t.eyes(500, 350, 100, 16)
    return t


def seal_pup():
    t = Template("seal_pup", "Seal Pup", CAT)
    t.region("ice", union(rect(-20, 720, 1040, 300), ellipse(500, 720, 520, 60)), "skyblue", label="Ice")
    t.region("tail_flipper", union(lens((780, 700), -30, 150, 70), lens((780, 700), 20, 150, 70)), "white", label="Back flippers")
    t.region("body", union(ellipse(560, 620, 270, 130), circle(330, 500, 150)), "white")
    t.region("flipper", lens((420, 640), 110, 140, 60), "white", label="Front flipper")
    t.region("nose", ellipse(250, 540, 50, 36), "grey")
    t.region("snowflake_1", star(800, 200, 60, 26, n=6, r=4), "white", label="Snowflake 1")
    t.region("snowflake_2", star(600, 300, 46, 20, n=6, r=4), "white", label="Snowflake 2")
    t.eyes(330, 470, 110, 22)
    t.dot(250, 530, 16)
    t.smile(250, 570, 30, 10)
    return t


def baby_whale():
    t = Template("baby_whale", "Baby Whale", CAT)
    t.region("sea", wave_strip(-10, 1010, 700, 1010, 20, 5), "blue")
    t.region("spout_1", teardrop_up(420, 230), "skyblue", label="Splash 1")
    t.region("spout_2", teardrop_up(520, 200), "skyblue", label="Splash 2")
    t.region("tail", union(lens((800, 520), -60, 200, 90), lens((800, 520), -120, 200, 90)), "skyblue")
    t.region("body", union(ellipse(470, 560, 300, 200)), "skyblue")
    t.region("belly", ellipse(470, 560, 300, 200).intersection(rect(150, 610, 640, 200)), "white")
    t.region("fin", lens((470, 640), 120, 150, 60), "skyblue")
    t.eye(330, 520, 20)
    t.smile(300, 590, 60, 18)
    return t


def teardrop_up(cx, cy):
    from lib import teardrop

    return teardrop(cx, cy, 40, 2.0)


def baby_dolphin():
    t = Template("baby_dolphin", "Baby Dolphin", CAT)
    t.region("sea", wave_strip(-10, 1010, 760, 1010, 22, 6), "blue")
    body = band([(180, 700), (330, 420), (560, 330), (780, 430)], 150)
    t.region("tail", union(lens((800, 450), 20, 160, 70), lens((800, 450), 100, 160, 70)), "skyblue")
    t.region("body", body, "skyblue")
    t.region("fin", poly([(500, 340), (520, 210), (600, 350)], 20), "skyblue")
    t.region("belly", band([(220, 720), (330, 500), (500, 440)], 60).intersection(body), "white")
    t.region("ball", circle(150, 220, 90), "red")
    t.region("ball_stripe", circle(150, 220, 90).intersection(rect(50, 190, 200, 60)), "white", label="Ball stripe")
    t.eye(310, 470, 18)
    return t


def baby_turtle():
    t = Template("baby_turtle", "Baby Turtle", CAT)
    t.region("sand", wave_strip(-10, 1010, 760, 1010, 12, 4), "yellow")
    t.region("egg", ellipse(800, 780, 110, 80).difference(wavy(800, 700, 120, 0.12, 8)), "white", label="Egg shell")
    t.region("flipper_front", lens((520, 620), 60, 190, 80), "green", label="Front flipper")
    t.region("flipper_back", lens((240, 640), 160, 140, 70), "green", label="Back flipper")
    t.region("head", circle(640, 500, 95), "lightgreen")
    shell = ellipse(400, 560, 210, 150)
    t.region("shell", shell, "green")
    for i, (x, y) in enumerate([(400, 520), (300, 570), (500, 580)]):
        t.region(f"plate_{i + 1}", poly([(x - 50, y), (x - 25, y - 45), (x + 25, y - 45), (x + 50, y), (x + 25, y + 45), (x - 25, y + 45)], 10),
                 "lightgreen", label=f"Shell plate {i + 1}")
    t.eye(660, 480, 17)
    t.smile(680, 525, 30, 10)
    return t


def baby_otter():
    t = Template("baby_otter", "Baby Otter", CAT)
    t.region("water", wave_strip(-10, 1010, 600, 1010, 18, 5), "blue")
    t.region("tail", lens((720, 640), 10, 200, 70), "brown")
    t.region("body", ellipse(480, 600, 280, 120), "brown")
    t.region("belly", ellipse(480, 580, 180, 70), "peach")
    t.region("head", circle(230, 470, 120), "brown")
    t.region("face", ellipse(200, 500, 70, 55), "peach")
    t.region("shell", union(*[lens((480, 560), a, 90, 45) for a in (-120, -90, -60)]), "pink")
    t.region("paw_left", circle(430, 520, 34), "brown", label="Left paw")
    t.region("paw_right", circle(530, 520, 34), "brown", label="Right paw")
    t.eyes(220, 450, 80, 15)
    t.dot(180, 495, 12)
    t.smile(185, 525, 30, 10)
    return t


def baby_hedgehog():
    t = Template("baby_hedgehog", "Baby Hedgehog", CAT)
    t.region("grass", wave_strip(-10, 1010, 820, 1010, 14, 6), "green")
    pts = []
    for i in range(40):
        a = math.radians(180 + i * 180 / 39)
        rr = 330 if i % 2 == 0 else 270
        pts.append((560 + rr * math.cos(a), 700 + rr * 0.85 * math.sin(a)))
    spikes = poly(pts + [(890, 760), (230, 760)], 6)
    t.region("spikes", spikes, "brown")
    t.region("face", union(ellipse(330, 650, 160, 120), poly([(200, 640), (120, 690), (230, 720)], 10)), "peach")
    t.region("nose", circle(130, 685, 28), "black")
    t.region("foot_left", ellipse(330, 790, 50, 28), "peach", label="Left foot")
    t.region("foot_right", ellipse(560, 790, 50, 28), "peach", label="Right foot")
    t.region("apple", circle(760, 280, 90), "red")
    t.region("apple_leaf", lens((770, 190), -40, 80, 40), "green", label="Apple leaf")
    t.eye(310, 620, 18)
    t.smile(250, 690, 30, 10)
    return t


def baby_llama():
    t = Template("baby_llama", "Baby Llama", CAT)
    for i, x in enumerate((330, 400, 560, 630)):
        t.region(f"leg_{i + 1}", rect(x, 660, 50, 230, 22), "white", label=f"Leg {i + 1}")
    t.region("body", wavy(480, 620, 230, 0.05, 16, ry=120), "white")
    t.region("neck", wavy(600, 430, 80, 0.06, 10, ry=190), "white")
    t.region("ear_left", ellipse(560, 170, 26, 70, -15), "white", label="Left ear")
    t.region("ear_right", ellipse(660, 170, 26, 70, 15), "white", label="Right ear")
    t.region("head", ellipse(610, 270, 90, 80), "white")
    t.region("snout", ellipse(650, 310, 55, 40), "peach")
    t.region("blanket", rect(380, 520, 220, 110, 20), "red")
    t.region("blanket_stripe", rect(380, 560, 220, 32), "yellow", label="Blanket stripe")
    t.eye(600, 255, 16)
    t.smile(655, 325, 26, 8)
    return t


def baby_goat():
    t = Template("baby_goat", "Baby Goat", CAT)
    t.region("hill", blob([(-20, 860), (300, 820), (700, 840), (1020, 820), (1020, 1020), (-20, 1020)]), "green")
    for i, x in enumerate((320, 390, 560, 630)):
        t.region(f"leg_{i + 1}", rect(x, 640, 48, 220, 22), "white", label=f"Leg {i + 1}")
    t.region("body", ellipse(480, 600, 230, 120), "white")
    t.region("ear_left", ellipse(520, 280, 70, 30, -20), "white", label="Left ear")
    t.region("ear_right", ellipse(760, 280, 70, 30, 20), "white", label="Right ear")
    t.region("horn_left", ellipse(600, 220, 22, 40, -20), "grey", label="Left horn")
    t.region("horn_right", ellipse(680, 220, 22, 40, 20), "grey", label="Right horn")
    t.region("head", ellipse(640, 330, 110, 100), "white")
    t.region("collar", rect(560, 420, 160, 40, 18), "red")
    t.region("bell", circle(640, 490, 40), "yellow")
    t.eyes(640, 320, 90, 16)
    t.smile(640, 380, 34, 10)
    return t


def wolf_pup():
    t = Template("wolf_pup", "Wolf Pup", CAT)
    t.region("moon", circle(820, 180, 110), "yellow")
    t.region("tail", lens((660, 840), -30, 260, 110), "grey")
    _sitting(t, "grey", "white")
    _ears(t, "pointy", "grey", "pink", cy=250, spread=120)
    t.region("head", ellipse(500, 400, 170, 150), "grey")
    t.region("muzzle", ellipse(500, 470, 90, 62), "white")
    _face(t, cy=385, nose_y=450)
    return t


TEMPLATES = [
    lion_cub, tiger_cub, bear_cub, fox_cub, baby_panda, baby_koala, baby_elephant, baby_giraffe, baby_zebra, baby_hippo,
    baby_rhino, baby_monkey, baby_sloth, joey, fawn, foal, bunny, duckling, gosling, owlet,
    baby_penguin, seal_pup, baby_whale, baby_dolphin, baby_turtle, baby_otter, baby_hedgehog, baby_llama, baby_goat, wolf_pup,
]
