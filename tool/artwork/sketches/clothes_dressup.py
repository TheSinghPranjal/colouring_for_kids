"""Clothes & Dress-up: things to wear."""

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

CAT = "clothes_dressup"


def _heart(cx, cy, s):
    return union(circle(cx - 0.5 * s, cy, 0.55 * s), circle(cx + 0.5 * s, cy, 0.55 * s),
                 poly([(cx - 1.0 * s, cy + 0.2 * s), (cx + 1.0 * s, cy + 0.2 * s), (cx, cy + 1.25 * s)], 6))


def t_shirt():
    t = Template("t_shirt", "T-Shirt", CAT)
    t.region("sleeve_left", poly([(330, 200), (110, 330), (190, 480), (330, 420)], 24), "red", label="Left sleeve")
    t.region("sleeve_right", poly([(670, 200), (890, 330), (810, 480), (670, 420)], 24), "red", label="Right sleeve")
    t.region("body", poly([(320, 190), (680, 190), (700, 860), (300, 860)], 30), "red")
    t.region("collar", annulus(500, 170, 110, 70).intersection(halfplane_below(170)), "white")
    t.region("star", star(500, 520, 140), "yellow")
    t.region("hem", rect(300, 800, 400, 60, 20), "white")
    return t


def dress():
    t = Template("dress", "Dress", CAT)
    t.region("sleeve_left", circle(330, 250, 80), "pink", label="Left sleeve")
    t.region("sleeve_right", circle(670, 250, 80), "pink", label="Right sleeve")
    t.region("top", poly([(350, 170), (650, 170), (620, 450), (380, 450)], 30), "pink", label="Top")
    skirt = union(poly([(380, 440), (620, 440), (820, 820), (180, 820)], 20), *[circle(220 + 80 * k, 830, 45) for k in range(8)])
    t.region("skirt", skirt, "purple")
    t.region("hem", rect(150, 760, 700, 60).intersection(skirt), "white")
    t.region("belt", rect(360, 420, 280, 60, 20), "white")
    t.region("bow", union(poly([(500, 450), (420, 400), (420, 500)], 10), poly([(500, 450), (580, 400), (580, 500)], 10)), "red")
    for i, (x, y) in enumerate([(380, 580), (560, 620), (300, 700), (680, 700), (470, 700)]):
        t.region(f"dot_{i + 1}", circle(x, y, 32), "pink", label=f"Spot {i + 1}")
    t.region("neck", annulus(500, 160, 90, 55).intersection(halfplane_below(160)), "white")
    return t


def skirt():
    t = Template("skirt", "Skirt", CAT)
    body = poly([(330, 300), (670, 300), (860, 800), (140, 800)], 24)
    xs = [300, 410, 500, 590, 700]
    for i, part in enumerate(vbands(body, xs)):
        t.region(f"pleat_{i + 1}", part, "blue" if i % 2 else "skyblue", label=f"Pleat {i + 1}")
    t.region("waistband", rect(310, 230, 380, 100, 30), "red")
    t.region("button", circle(500, 280, 32), "yellow")
    t.region("flower", union(*[circle(250 + 40 * math.cos(math.radians(a)), 680 + 40 * math.sin(math.radians(a)), 32) for a in range(0, 360, 72)]),
             "pink")
    return t


def shorts():
    t = Template("shorts", "Shorts", CAT)
    t.region("leg_left", poly([(250, 300), (500, 300), (490, 520), (420, 780), (190, 760)], 24), "blue", label="Left leg")
    t.region("leg_right", poly([(750, 300), (500, 300), (510, 520), (580, 780), (810, 760)], 24), "blue", label="Right leg")
    t.region("waistband", rect(240, 220, 520, 100, 30), "yellow")
    t.region("pocket_left", poly([(270, 330), (380, 330), (290, 450)], 12), "skyblue", label="Left pocket")
    t.region("pocket_right", poly([(730, 330), (620, 330), (710, 450)], 12), "skyblue", label="Right pocket")
    t.region("cuff_left", poly([(200, 700), (430, 720), (420, 780), (190, 760)], 12), "white", label="Left cuff")
    t.region("cuff_right", poly([(800, 700), (570, 720), (580, 780), (810, 760)], 12), "white", label="Right cuff")
    t.line([(470, 300), (440, 380), (460, 420)], 9)
    t.line([(530, 300), (560, 380), (540, 420)], 9)
    return t


def trousers():
    t = Template("trousers", "Trousers", CAT)
    t.region("leg_left", poly([(290, 210), (500, 210), (490, 400), (460, 900), (280, 900)], 20), "brown", label="Left leg")
    t.region("leg_right", poly([(710, 210), (500, 210), (510, 400), (540, 900), (720, 900)], 20), "brown", label="Right leg")
    t.region("waistband", rect(280, 150, 440, 90, 24), "orange")
    t.region("cuff_left", rect(270, 830, 200, 70, 16), "orange", label="Left cuff")
    t.region("cuff_right", rect(530, 830, 200, 70, 16), "orange", label="Right cuff")
    t.region("patch_left", rect(320, 540, 110, 110, 24), "yellow", label="Left patch")
    t.region("patch_right", circle(620, 600, 60), "red", label="Right patch")
    t.region("button", circle(500, 195, 26), "white")
    return t


def jacket():
    t = Template("jacket", "Jacket", CAT)
    t.region("sleeve_left", poly([(320, 220), (150, 380), (150, 800), (260, 800), (320, 460)], 30), "green", label="Left sleeve")
    t.region("sleeve_right", poly([(680, 220), (850, 380), (850, 800), (740, 800), (680, 460)], 30), "green", label="Right sleeve")
    t.region("side_left", poly([(320, 200), (500, 260), (500, 840), (300, 840)], 24), "green", label="Left side")
    t.region("side_right", poly([(680, 200), (500, 260), (500, 840), (700, 840)], 24), "green", label="Right side")
    t.region("collar_left", poly([(320, 190), (500, 260), (420, 360)], 16), "lightgreen", label="Left collar")
    t.region("collar_right", poly([(680, 190), (500, 260), (580, 360)], 16), "lightgreen", label="Right collar")
    t.region("pocket_left", rect(330, 600, 130, 110, 20), "lightgreen", label="Left pocket")
    t.region("pocket_right", rect(540, 600, 130, 110, 20), "lightgreen", label="Right pocket")
    t.region("cuff_left", rect(145, 750, 120, 70, 20), "yellow", label="Left cuff")
    t.region("cuff_right", rect(735, 750, 120, 70, 20), "yellow", label="Right cuff")
    t.line([(500, 270), (500, 830)], 9, smooth=False)
    for y in (380, 470, 560):
        t.dot(470, y, 14)
    return t


def sweater():
    t = Template("sweater", "Jumper", CAT)
    t.region("sleeve_left", poly([(320, 210), (150, 360), (140, 760), (270, 760), (320, 450)], 30), "skyblue", label="Left sleeve")
    t.region("sleeve_right", poly([(680, 210), (850, 360), (860, 760), (730, 760), (680, 450)], 30), "skyblue", label="Right sleeve")
    t.region("body", poly([(320, 190), (680, 190), (700, 820), (300, 820)], 30), "skyblue")
    t.region("neck", annulus(500, 180, 120, 75).intersection(halfplane_below(180)), "blue")
    t.region("cuff_left", rect(135, 730, 140, 70, 24), "blue", label="Left cuff")
    t.region("cuff_right", rect(725, 730, 140, 70, 24), "blue", label="Right cuff")
    t.region("hem", rect(295, 770, 410, 80, 24), "blue")
    t.region("heart", _heart(500, 480, 110), "red")
    clipped_lines(t, rect(295, 770, 410, 80), [((x, 760), (x, 860)) for x in range(330, 700, 40)], 8, 6)
    return t


def hoodie():
    t = Template("hoodie", "Hoodie", CAT)
    t.region("hood", ellipse(500, 230, 200, 160), "orange")
    t.region("hood_inside", ellipse(500, 260, 130, 110), "black", label="Inside of hood")
    t.region("sleeve_left", poly([(320, 290), (150, 420), (140, 820), (270, 820), (320, 500)], 30), "orange", label="Left sleeve")
    t.region("sleeve_right", poly([(680, 290), (850, 420), (860, 820), (730, 820), (680, 500)], 30), "orange", label="Right sleeve")
    t.region("body", poly([(320, 300), (680, 300), (700, 870), (300, 870)], 30), "orange")
    t.region("pocket", poly([(360, 630), (640, 630), (680, 790), (320, 790)], 24), "yellow")
    t.region("cuff_left", rect(135, 790, 140, 60, 20), "yellow", label="Left cuff")
    t.region("cuff_right", rect(725, 790, 140, 60, 20), "yellow", label="Right cuff")
    t.line([(450, 330), (440, 480)], 10)
    t.line([(550, 330), (560, 480)], 10)
    t.dot(440, 490, 14)
    t.dot(560, 490, 14)
    return t


def socks():
    t = Template("socks", "Socks", CAT)
    for i, (x, flip) in enumerate([(320, 1), (660, -1)]):
        k = i + 1
        shape = union(rect(x - 90, 120, 180, 520, 30), band([(x, 600), (x + 120 * flip, 760)], 180))
        if flip < 0:
            shape = union(rect(x - 90, 180, 180, 520, 30), band([(x, 660), (x + 120 * flip, 800)], 180))
        y0 = 120 if flip > 0 else 180
        t.region(f"sock_{k}", shape, "white", label=f"Sock {k}")
        t.region(f"cuff_{k}", rect(x - 95, y0 - 10, 190, 100, 30), "red", label=f"Sock {k} top")
        t.region(f"stripe_{k}", rect(x - 100, y0 + 160, 200, 60).intersection(shape), "blue", label=f"Sock {k} stripe")
        t.region(f"heel_{k}", circle(x - 85 * flip, y0 + 500, 80).intersection(shape), "red", label=f"Sock {k} heel")
        t.region(f"toe_{k}", circle(x + 160 * flip, y0 + 670, 90).intersection(shape), "red", label=f"Sock {k} toe")
    return t


def boots():
    t = Template("boots", "Boots", CAT)
    for i, (x, flip) in enumerate([(300, 1), (640, 1)]):
        k = i + 1
        top = 160 + 60 * i
        boot = union(rect(x - 100, top, 200, 560, 30), rect(x - 100, top + 440, 330, 200, 90))
        t.region(f"boot_{k}", boot, "brown", label=f"Boot {k}")
        t.region(f"top_{k}", rect(x - 110, top - 20, 220, 90, 30), "orange", label=f"Boot {k} top")
        t.region(f"buckle_{k}", rect(x - 40, top + 220, 80, 70, 14), "yellow", label=f"Boot {k} buckle")
        t.region(f"sole_{k}", rect(x - 110, top + 610, 350, 60, 26), "black", label=f"Boot {k} sole")
    return t


def sandals():
    t = Template("sandals", "Sandals", CAT)
    for i, x in enumerate((320, 680)):
        k = i + 1
        sole = union(ellipse(x, 340, 130, 170), ellipse(x, 640, 110, 190))
        t.region(f"sole_{k}", sole, "brown", label=f"Sandal {k}")
        t.region(f"strap_top_{k}", rect(x - 140, 280, 280, 80, 30).intersection(sole.buffer(15)), "pink", label=f"Sandal {k} front strap")
        t.region(f"strap_back_{k}", rect(x - 130, 600, 260, 70, 30).intersection(sole.buffer(15)), "pink", label=f"Sandal {k} back strap")
        t.region(f"flower_{k}", union(*[circle(x + 34 * math.cos(math.radians(a)), 320 + 34 * math.sin(math.radians(a)), 30)
                                        for a in range(0, 360, 72)]), "yellow", label=f"Sandal {k} flower")
    return t


def ballet_shoes():
    t = Template("ballet_shoes", "Ballet Shoes", CAT)
    for i, (x, a) in enumerate([(360, -15), (640, 15)]):
        k = i + 1
        t.region(f"ribbon_{k}", rotated(band([(x - 70, 360), (x - 150, 200), (x - 60, 80)], 34), a, (x, 500)), "pink",
                 label=f"Ribbon {k}")
        t.region(f"ribbon_b_{k}", rotated(band([(x + 70, 360), (x + 150, 200), (x + 90, 70)], 34), a, (x, 500)), "pink",
                 label=f"Ribbon {k} back")
        t.region(f"shoe_{k}", rotated(ellipse(x, 560, 120, 300), a, (x, 500)), "pink", label=f"Shoe {k}")
        t.region(f"inside_{k}", rotated(ellipse(x, 600, 70, 170), a, (x, 500)), "white", label=f"Inside shoe {k}")
        t.region(f"bow_{k}", rotated(union(lens((x, 440), 160, 90, 50), lens((x, 440), 20, 90, 50)), a, (x, 500)), "red",
                 label=f"Bow {k}")
    return t


def cap():
    t = Template("cap", "Cap", CAT)
    t.region("brim", poly([(560, 560), (920, 600), (900, 690), (520, 660)], 40), "blue")
    crown = ellipse(450, 560, 330, 300).intersection(halfplane_above(640))
    left, mid, right = vbands(crown, [360, 560])
    t.region("panel_left", left, "red", label="Left panel")
    t.region("panel_middle", mid, "white", label="Middle panel")
    t.region("panel_right", right, "red", label="Right panel")
    t.region("band", rect(120, 600, 520, 60, 20), "blue")
    t.region("button", ellipse(450, 265, 50, 26), "blue")
    t.region("star", star(460, 460, 80), "yellow")
    return t


def sun_hat():
    t = Template("sun_hat", "Sun Hat", CAT)
    t.region("brim", ellipse(500, 600, 430, 170), "yellow")
    t.region("crown", union(ellipse(500, 470, 230, 200).intersection(halfplane_above(560)), rect(270, 470, 460, 90)), "yellow")
    t.region("ribbon", rect(270, 480, 460, 80), "pink")
    t.region("tail", band([(680, 540), (740, 680), (700, 760)], 50), "pink")
    for i in range(5):
        a = math.radians(i * 72 - 90)
        t.region(f"petal_{i + 1}", circle(330 + 50 * math.cos(a), 510 + 50 * math.sin(a), 38), "white", label=f"Petal {i + 1}")
    t.region("flower_middle", circle(330, 510, 32), "orange", label="Flower middle")
    return t


def scarf():
    t = Template("scarf", "Scarf", CAT)
    loop = band([(200, 300), (350, 200), (650, 200), (800, 300), (700, 420), (500, 440), (300, 420), (200, 300)], 120)
    t.region("loop", loop, "red")
    hang = poly([(560, 380), (690, 380), (720, 840), (590, 840)], 24)
    for i, part in enumerate(hbands(hang, [480, 580, 680, 780])):
        t.region(f"stripe_{i + 1}", part, "red" if i % 2 == 0 else "white", label=f"Stripe {i + 1}")
    t.region("knot", ellipse(600, 380, 90, 70), "red")
    for x in range(600, 720, 30):
        t.line([(x, 840), (x + 4, 920)], 9, smooth=False)
    for x in range(230, 330, 30):
        t.line([(x, 380), (x - 20, 450)], 9, smooth=False)
    return t


def bow_tie():
    t = Template("bow_tie", "Bow Tie", CAT)
    left = poly([(500, 500), (140, 300), (100, 500), (140, 700)], 50)
    right = mirror(left)
    t.region("left", left, "red")
    t.region("right", right, "red")
    t.region("knot", rect(420, 400, 160, 200, 40), "red")
    for i, (x, y) in enumerate([(230, 420), (300, 560), (200, 600), (770, 420), (700, 560), (800, 600)]):
        t.region(f"dot_{i + 1}", circle(x, y, 38), "white", label=f"Spot {i + 1}")
    return t


def necktie():
    t = Template("necktie", "Tie", CAT)
    blade = poly([(440, 260), (560, 260), (640, 760), (500, 900), (360, 760)], 24)
    t.region("collar_left", poly([(300, 120), (490, 200), (400, 330)], 20), "white", label="Left collar")
    t.region("collar_right", poly([(700, 120), (510, 200), (600, 330)], 20), "white", label="Right collar")
    t.region("tie", blade, "blue")
    for i, y in enumerate((380, 540, 700)):
        t.region(f"stripe_{i + 1}", band([(330, y + 60), (670, y - 60)], 50, smooth=False).intersection(blade), "yellow",
                 label=f"Stripe {i + 1}")
    t.region("knot", poly([(420, 180), (580, 180), (550, 290), (450, 290)], 20), "blue")
    return t


def gloves():
    t = Template("gloves", "Gloves", CAT)
    for i, (x, flip) in enumerate([(320, 1), (680, -1)]):
        k = i + 1
        fingers = [rect(x - 120 + 62 * j, 200 + abs(j - 1.5) * 25, 56, 260, 28) for j in range(4)]
        hand = union(rect(x - 125, 380, 250, 300, 70), *fingers, band([(x - 110 * flip, 560), (x - 190 * flip, 420)], 70))
        t.region(f"glove_{k}", hand, "purple", label=f"Glove {k}")
        t.region(f"cuff_{k}", rect(x - 120, 650, 240, 160, 30), "pink", label=f"Glove {k} cuff")
        t.region(f"heart_{k}", _heart(x, 520, 50), "pink", label=f"Glove {k} heart")
        clipped_lines(t, rect(x - 120, 650, 240, 160), [((xx, 640), (xx, 820)) for xx in range(x - 90, x + 100, 45)], 8, 6)
    return t


def handbag():
    t = Template("handbag", "Handbag", CAT)
    t.region("handle", annulus(500, 360, 200, 150).intersection(halfplane_above(380)), "brown")
    body = poly([(220, 360), (780, 360), (850, 820), (150, 820)], 40)
    t.region("bag", body, "pink")
    t.region("flap", poly([(220, 360), (780, 360), (740, 520), (500, 580), (260, 520)], 30), "purple")
    t.region("clasp", circle(500, 560, 45), "yellow")
    t.region("heart", _heart(500, 680, 70), "red")
    t.region("strip", rect(150, 760, 700, 60).intersection(body), "purple", label="Bottom stripe")
    return t


def hair_bow():
    t = Template("hair_bow", "Hair Bow", CAT)
    t.region("tail_left", poly([(470, 520), (300, 860), (380, 820), (420, 900), (530, 540)], 20), "red", label="Left tail")
    t.region("tail_right", poly([(530, 520), (700, 860), (620, 820), (580, 900), (470, 540)], 20), "red", label="Right tail")
    t.region("loop_left", blob([(500, 460), (300, 280), (130, 330), (130, 600), (300, 640)]), "red", label="Left loop")
    t.region("loop_right", blob([(500, 460), (700, 280), (870, 330), (870, 600), (700, 640)]), "red", label="Right loop")
    t.region("knot", ellipse(500, 460, 90, 110), "red")
    for i, (x, y) in enumerate([(270, 420), (220, 540), (730, 420), (780, 540), (360, 520), (640, 520)]):
        t.region(f"dot_{i + 1}", circle(x, y, 34), "white", label=f"Spot {i + 1}")
    return t


def tiara():
    t = Template("tiara", "Tiara", CAT)
    peaks = poly([(170, 620), (230, 400), (340, 520), (500, 230), (660, 520), (770, 400), (830, 620), (500, 470)], 20)
    t.region("peaks", peaks.difference(circle(500, 900, 400)), "yellow")
    t.region("band", annulus(500, 900, 470, 400).intersection(halfplane_above(760)), "orange")
    t.region("gem_middle", union(poly([(500, 330), (560, 420), (500, 500), (440, 420)], 10)), "pink", label="Middle gem")
    t.region("gem_left", circle(270, 560, 40), "skyblue", label="Left gem")
    t.region("gem_right", circle(730, 560, 40), "skyblue", label="Right gem")
    for i, x in enumerate((380, 500, 620)):
        t.region(f"jewel_{i + 1}", circle(x, 900 - math.sqrt(435 ** 2 - (x - 500) ** 2), 32), "purple", label=f"Jewel {i + 1}")
    return t


def superhero_cape():
    t = Template("superhero_cape", "Superhero Cape", CAT)
    cape = union(poly([(380, 180), (620, 180), (840, 860), (160, 860)], 30), *[circle(220 + 112 * k, 860, 60) for k in range(6)])
    t.region("cape", cape, "red")
    t.region("lining", poly([(390, 200), (430, 200), (230, 840), (190, 840)], 10), "yellow")
    t.region("collar", union(lens((500, 170), 200, 180, 80), lens((500, 170), -20, 180, 80)), "yellow")
    t.region("clasp", circle(500, 180, 45), "yellow")
    t.region("badge", circle(530, 520, 130), "yellow")
    t.region("star", star(530, 525, 95), "red")
    return t


def swimsuit():
    t = Template("swimsuit", "Swimsuit", CAT)
    suit = poly([(320, 180), (390, 180), (420, 320), (580, 320), (610, 180), (680, 180), (700, 420), (650, 600), (720, 820), (580, 840), (500, 760), (420, 840), (280, 820), (350, 600), (300, 420)], 30)
    for i, part in enumerate(hbands(suit, [440, 560, 680])):
        t.region(f"stripe_{i + 1}", part, ["skyblue", "white", "skyblue", "white"][i], label=f"Stripe {i + 1}")
    t.region("bow", union(lens((500, 340), 160, 90, 50), lens((500, 340), 20, 90, 50), circle(500, 340, 22)), "pink")
    t.region("star", star(500, 500, 55), "yellow")
    return t


def apron():
    t = Template("apron", "Apron", CAT)
    t.region("neck_strap", annulus(500, 230, 140, 100).intersection(halfplane_above(260)), "red", label="Neck strap")
    t.region("tie_left", band([(320, 430), (180, 480), (120, 560)], 40), "red", label="Left tie")
    t.region("tie_right", band([(680, 430), (820, 480), (880, 560)], 40), "red", label="Right tie")
    t.region("bib", rect(360, 230, 280, 230, 20), "white")
    t.region("skirt", poly([(310, 420), (690, 420), (750, 880), (250, 880)], 30), "white")
    t.region("pocket", rect(400, 620, 200, 150, 30), "red")
    t.region("heart", _heart(500, 310, 55), "red")
    t.region("frill", rect(250, 830, 500, 50).intersection(poly([(310, 420), (690, 420), (750, 880), (250, 880)], 30)), "red")
    return t


def overalls():
    t = Template("overalls", "Dungarees", CAT)
    t.region("strap_left", band([(380, 380), (330, 140)], 50, smooth=False), "blue", label="Left strap")
    t.region("strap_right", band([(620, 380), (670, 140)], 50, smooth=False), "blue", label="Right strap")
    t.region("leg_left", poly([(290, 520), (500, 520), (490, 880), (290, 880)], 20), "blue", label="Left leg")
    t.region("leg_right", poly([(710, 520), (500, 520), (510, 880), (710, 880)], 20), "blue", label="Right leg")
    t.region("bib", rect(340, 330, 320, 230, 26), "blue")
    t.region("pocket", rect(420, 390, 160, 110, 20), "skyblue")
    t.region("button_left", circle(370, 360, 30), "yellow", label="Left button")
    t.region("button_right", circle(630, 360, 30), "yellow", label="Right button")
    t.region("cuff_left", rect(285, 820, 210, 60, 16), "skyblue", label="Left cuff")
    t.region("cuff_right", rect(505, 820, 210, 60, 16), "skyblue", label="Right cuff")
    return t


def cowboy_hat():
    t = Template("cowboy_hat", "Cowboy Hat", CAT)
    brim = union(ellipse(500, 640, 420, 110), band([(80, 520), (130, 620), (300, 680)], 70), band([(920, 520), (870, 620), (700, 680)], 70))
    t.region("brim", brim, "brown")
    crown = union(poly([(300, 650), (330, 330), (450, 300), (500, 340), (550, 300), (670, 330), (700, 650)], 40))
    t.region("crown", crown, "brown")
    t.region("band", rect(300, 540, 400, 70).intersection(crown.buffer(2)), "red")
    t.region("star", star(500, 440, 70), "yellow")
    return t


def bib():
    t = Template("bib", "Baby Bib", CAT)
    shape = ellipse(500, 560, 330, 340).difference(circle(500, 230, 140))
    t.region("trim", shape, "skyblue")
    inner = shape.buffer(-40)
    t.region("bib", inner, "white")
    t.region("duck_body", ellipse(500, 650, 150, 100), "yellow", label="Duck")
    t.region("duck_head", circle(580, 540, 70), "yellow", label="Duck head")
    t.region("duck_beak", ellipse(660, 560, 55, 26), "orange", label="Duck beak")
    t.region("wing", lens((460, 640), -10, 120, 60), "orange")
    t.region("strap_left", rect(250, 230, 110, 70, 30), "skyblue", label="Left strap")
    t.region("strap_right", rect(640, 230, 110, 70, 30), "skyblue", label="Right strap")
    t.eye(590, 525, 13)
    return t


def flip_flops():
    t = Template("flip_flops", "Flip-flops", CAT)
    for i, (x, c) in enumerate([(330, "orange"), (670, "green")]):
        k = i + 1
        sole = union(ellipse(x, 340, 140, 190), ellipse(x, 650, 120, 210))
        t.region(f"sole_{k}", sole, c, label=f"Flip-flop {k}")
        t.region(f"strap_{k}", band([(x - 110, 470), (x, 260), (x + 110, 470)], 40, smooth=False), "blue", label=f"Strap {k}")
        t.region(f"flower_{k}", union(*[circle(x + 34 * math.cos(math.radians(a)), 280 + 34 * math.sin(math.radians(a)), 30)
                                        for a in range(0, 360, 72)]), "pink", label=f"Flower {k}")
    return t


def earmuffs():
    t = Template("earmuffs", "Earmuffs", CAT)
    t.region("band", annulus(500, 520, 330, 280).intersection(halfplane_above(520)), "purple")
    for i, x in enumerate((190, 810)):
        k = i + 1
        t.region(f"muff_{k}", wavy(x, 560, 150, 0.08, 10), "pink", label=f"Muff {k}")
        t.region(f"middle_{k}", circle(x, 560, 70), "white", label=f"Muff {k} middle")
    t.region("snowflake", star(500, 760, 70, n=6, r_in=40), "skyblue")
    return t


def tutu():
    t = Template("tutu", "Tutu", CAT)
    t.region("layer_back", union(*[circle(140 + 90 * k, 560 + (k % 2) * 30, 80) for k in range(9)], rect(160, 420, 680, 150)), "pink",
             label="Back layer")
    t.region("layer_front", union(*[circle(210 + 83 * k, 520 + (k % 2) * 30, 70) for k in range(8)], rect(230, 400, 540, 120)), "pink",
             label="Front layer")
    t.region("waistband", rect(260, 330, 480, 100, 30), "purple")
    t.region("bow", union(lens((500, 380), 160, 120, 70), lens((500, 380), 20, 120, 70), circle(500, 380, 30)), "white")
    t.region("star_1", star(320, 200, 60), "yellow", label="Star 1")
    t.region("star_2", star(690, 200, 60), "yellow", label="Star 2")
    return t


TEMPLATES = [
    t_shirt, dress, skirt, shorts, trousers, jacket, sweater, hoodie, socks, boots,
    sandals, ballet_shoes, cap, sun_hat, scarf, bow_tie, necktie, gloves, handbag, hair_bow,
    tiara, superhero_cape, swimsuit, apron, overalls, cowboy_hat, bib, flip_flops, earmuffs, tutu,
]
