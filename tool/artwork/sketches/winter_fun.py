"""Winter Fun: snow days, cosy things and snowy animals."""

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
    petal,
    poly,
    rect,
    star,
    teardrop,
    union,
)
from sketches.kit import clipped_lines, face, hbands, rot_pts, rotated, sectors, vbands, wave_strip, wavy

CAT = "winter_fun"


def _snow(t, y=860):
    t.region("snow", wave_strip(-10, 1010, y, 1010, 14, 4), "white")


def _flake(cx, cy, r):
    return star(cx, cy, r, r * 0.45, n=6, r=4)


def _tree(cx, base, s):
    return union(poly([(cx - 150 * s, base - 120 * s), (cx, base - 420 * s), (cx + 150 * s, base - 120 * s)], 12),
                 poly([(cx - 190 * s, base), (cx, base - 300 * s), (cx + 190 * s, base)], 12))


def sled():
    t = Template("sled", "Sledge", CAT)
    _snow(t, 820)
    t.region("rope", band([(820, 560), (900, 480), (940, 380)], 24), "brown")
    t.region("runner", band([(150, 760), (750, 760), (850, 700), (870, 620)], 40), "grey")
    t.region("leg_1", rect(260, 640, 40, 120, 10), "grey", label="Leg 1")
    t.region("leg_2", rect(620, 640, 40, 120, 10), "grey", label="Leg 2")
    seat = poly([(160, 560), (820, 560), (840, 650), (180, 650)], 24)
    for i, part in enumerate(vbands(seat, [330, 500, 670])):
        t.region(f"slat_{i + 1}", part, "red", label=f"Seat slat {i + 1}")
    for i, (x, y) in enumerate([(200, 220), (500, 160), (780, 260)]):
        t.region(f"flake_{i + 1}", _flake(x, y, 60), "skyblue", label=f"Snowflake {i + 1}")
    return t


def ice_skates():
    t = Template("ice_skates", "Ice Skates", CAT)
    for i, (x, c) in enumerate([(130, "white"), (520, "pink")]):
        k = i + 1
        boot = poly([(x + 20, 200), (x + 220, 200), (x + 230, 470), (x + 360, 520), (x + 370, 620), (x, 620)], 40)
        t.region(f"boot_{k}", boot, c, label=f"Skate {k}")
        t.region(f"cuff_{k}", rect(x, 180, 250, 80, 30), "skyblue", label=f"Skate {k} top")
        t.region(f"sole_{k}", rect(x - 10, 600, 390, 50, 20), "grey", label=f"Skate {k} sole")
        t.region(f"blade_{k}", union(band([(x + 20, 720), (x + 340, 720), (x + 380, 680)], 30), rect(x + 60, 640, 30, 80), rect(x + 280, 640, 30, 80)), "grey",
                 label=f"Skate {k} blade")
        t.region(f"pompom_{k}", circle(x + 230, 270, 40), "red", label=f"Skate {k} pompom")
        for y in (300, 360, 420):
            t.line([(x + 140, y), (x + 210, y + 20)], 9, smooth=False)
    return t


def skis():
    t = Template("skis", "Skis", CAT)
    _snow(t, 880)
    for i, (x, a, c) in enumerate([(400, -12, "red"), (600, 12, "blue")]):
        k = i + 1
        t.region(f"ski_{k}", rotated(union(rect(x - 40, 160, 80, 700, 40), ellipse(x, 160, 40, 60)), a, (x, 520)), c, label=f"Ski {k}")
        t.region(f"stripe_{k}", rotated(rect(x - 40, 300, 80, 60), a, (x, 520)), "white", label=f"Ski {k} stripe")
        t.region(f"binding_{k}", rotated(rect(x - 55, 480, 110, 120, 20), a, (x, 520)), "black", label=f"Ski {k} binding")
    for i, x in enumerate((180, 820)):
        t.region(f"pole_{i + 1}", band([(x, 150), (x + (40 if i == 0 else -40), 860)], 26, smooth=False), "grey", label=f"Pole {i + 1}")
        t.region(f"grip_{i + 1}", rect(x - 30, 130, 60, 120, 24), "black", label=f"Pole grip {i + 1}")
        t.region(f"basket_{i + 1}", annulus(x + (36 if i == 0 else -36), 790, 50, 22), "black", label=f"Pole ring {i + 1}")
    return t


def snowboard():
    t = Template("snowboard", "Snowboard", CAT)
    a = -30
    board = rotated(rect(130, 400, 740, 200, 100), a)
    t.region("board", board, "purple")
    t.region("stripe", rotated(rect(130, 470, 740, 60), a).intersection(board), "yellow")
    t.region("binding_1", rotated(rect(300, 420, 110, 160, 30), a), "black", label="Binding 1")
    t.region("binding_2", rotated(rect(590, 420, 110, 160, 30), a), "black", label="Binding 2")
    t.region("star", rotated(star(500, 500, 70), a), "yellow")
    for i, (x, y) in enumerate([(200, 200), (800, 760)]):
        t.region(f"flake_{i + 1}", _flake(x, y, 70), "skyblue", label=f"Snowflake {i + 1}")
    return t


def hot_cocoa():
    t = Template("hot_cocoa", "Hot Cocoa", CAT)
    t.region("handle", annulus(720, 560, 140, 85).intersection(rect(700, 300, 300, 500)), "red")
    t.region("mug", rect(260, 320, 480, 540, 70), "red")
    t.region("cocoa", ellipse(500, 340, 230, 50), "brown")
    for i, (x, y) in enumerate([(400, 320), (500, 290), (590, 320)]):
        t.region(f"marshmallow_{i + 1}", rotated(rect(x - 45, y - 35, 90, 70, 18), 15 * (i - 1), (x, y)), "pink" if i == 1 else "white",
                 label=f"Marshmallow {i + 1}")
    t.region("stripe", rect(260, 700, 480, 70), "white")
    t.region("flake", _flake(500, 560, 80), "white")
    for x in (400, 520):
        t.line([(x, 230), (x - 25, 170), (x + 20, 110), (x - 10, 60)], 10)
    return t


def snow_globe():
    t = Template("snow_globe", "Snow Globe", CAT)
    t.region("base", poly([(260, 880), (740, 880), (680, 700), (320, 700)], 30), "brown")
    t.region("plate", rect(300, 680, 400, 50, 20), "yellow")
    globe = circle(500, 420, 300)
    t.region("globe", globe, "skyblue")
    t.region("snow", ellipse(500, 680, 280, 80).intersection(globe), "white")
    t.region("tree", _tree(380, 640, 0.6), "green")
    t.region("snowman_body", circle(600, 590, 70), "white", label="Snowman body")
    t.region("snowman_head", circle(600, 490, 50), "white", label="Snowman head")
    t.region("hat", rect(565, 420, 70, 40, 8), "black")
    for x, y in [(400, 230), (550, 200), (680, 300), (330, 400), (480, 360)]:
        t.dot(x, y, 14, "#FFFFFF")
    t.dot(585, 485, 7)
    t.dot(615, 485, 7)
    return t


def snow_fort():
    t = Template("snow_fort", "Snow Fort", CAT)
    _snow(t, 860)
    for r in range(3):
        for c in range(5 - r):
            x = 170 + 140 * c + 70 * r
            y = 740 - 130 * r
            t.region(f"block_{r * 5 + c + 1}", rect(x, y, 130, 120, 30), "white", label=f"Snow block {r * 5 + c + 1}")
    t.region("flag_pole", rect(484, 200, 32, 300, 12), "brown", label="Flag pole")
    t.region("flag", poly([(516, 200), (660, 245), (516, 295)], 10), "red")
    return t


def snowballs():
    t = Template("snowballs", "Snowballs", CAT)
    _snow(t, 820)
    for i, (x, y, r) in enumerate([(300, 720, 140), (560, 740, 120), (430, 560, 110), (760, 760, 90), (620, 590, 80)]):
        t.region(f"snowball_{i + 1}", circle(x, y, r), "white", label=f"Snowball {i + 1}")
    t.region("mitten", union(rect(700, 180, 180, 220, 80), ellipse(690, 300, 50, 70, -30)), "red")
    t.region("cuff", rect(700, 380, 180, 70, 24), "white")
    t.region("flake", _flake(200, 220, 80), "skyblue")
    return t


def icicles():
    t = Template("icicles", "Icicles", CAT)
    t.region("roof", poly([(0, 100), (1000, 100), (1000, 240), (0, 240)], 0), "red")
    t.region("snow_top", union(rect(0, 60, 1000, 70), *[circle(60 + 110 * k, 110, 60) for k in range(10)]), "white")
    for i, (x, l) in enumerate([(120, 380), (250, 260), (380, 460), (520, 300), (650, 520), (790, 340), (900, 240)]):
        t.region(f"icicle_{i + 1}", poly([(x - 50, 230), (x + 50, 230), (x, 230 + l)], 18), "skyblue", label=f"Icicle {i + 1}")
    t.region("drop", teardrop(650, 860, 34, rot=180), "skyblue")
    return t


def snowy_tree():
    t = Template("snowy_tree", "Snowy Tree", CAT)
    _snow(t, 860)
    t.region("trunk", rect(450, 760, 100, 130, 10), "brown")
    t.region("tree_bottom", poly([(200, 790), (500, 440), (800, 790)], 20), "green", label="Bottom of tree")
    t.region("tree_middle", poly([(270, 560), (500, 280), (730, 560)], 20), "green", label="Middle of tree")
    t.region("tree_top", poly([(340, 340), (500, 130), (660, 340)], 20), "green", label="Top of tree")
    t.region("snow_1", band([(230, 770), (380, 740), (500, 760), (630, 730), (770, 770)], 40), "white", label="Snow 1")
    t.region("snow_2", band([(300, 545), (420, 515), (580, 530), (700, 545)], 36), "white", label="Snow 2")
    t.region("snow_3", band([(370, 325), (500, 300), (630, 325)], 34), "white", label="Snow 3")
    t.region("star", star(500, 120, 70), "yellow")
    return t


def snow_shovel():
    t = Template("snow_shovel", "Snow Shovel", CAT)
    _snow(t, 820)
    t.region("snow_pile", union(circle(300, 820, 160), circle(450, 830, 130)), "white")
    t.region("handle", band([(640, 130), (560, 640)], 40, smooth=False), "brown")
    t.region("grip", union(rect(580, 100, 140, 50, 24)), "black")
    t.region("blade", poly([(440, 620), (680, 640), (660, 850), (400, 830)], 30), "red")
    t.region("blade_snow", ellipse(540, 640, 120, 40), "white", label="Snow on shovel")
    for i, (x, y) in enumerate([(200, 300), (820, 400)]):
        t.region(f"flake_{i + 1}", _flake(x, y, 70), "skyblue", label=f"Snowflake {i + 1}")
    return t


def fireplace():
    t = Template("fireplace", "Fireplace", CAT)
    t.region("mantel", rect(120, 200, 760, 90, 20), "brown")
    t.region("chimney", rect(170, 280, 660, 620, 10), "red")
    for y in range(340, 900, 70):
        for x in range(170 + (y // 70 % 2) * 55, 830, 110):
            if not (300 < x < 700 and y > 420):
                t.line([(x, y), (x, y + 70)], 6, smooth=False)
        t.line([(170, y), (300, y)], 6, smooth=False)
        t.line([(700, y), (830, y)], 6, smooth=False)
    t.region("opening", union(rect(300, 520, 400, 380), circle(500, 520, 200).intersection(halfplane_above(520))), "black")
    t.region("logs", union(rotated(rect(340, 800, 320, 60, 30), 8, (500, 830)), rotated(rect(340, 800, 320, 60, 30), -8, (500, 830))), "brown")
    t.region("flame_big", teardrop(500, 720, 80, 2.4), "orange", label="Big flame")
    t.region("flame_small", teardrop(500, 760, 45, 2.2), "yellow", label="Small flame")
    t.region("stocking", union(rect(220, 280, 80, 150, 10), ellipse(240, 430, 70, 45)), "white")
    t.region("clock", circle(700, 140, 60), "yellow")
    return t


def arctic_fox():
    t = Template("arctic_fox", "Arctic Fox", CAT)
    _snow(t, 860)
    t.region("tail", lens((330, 760), 190, 340, 150), "white")
    t.region("body", ellipse(500, 700, 190, 170), "white")
    t.region("ear_left", poly([(360, 330), (330, 160), (460, 270)], 20), "white", label="Left ear")
    t.region("ear_right", poly([(640, 330), (670, 160), (540, 270)], 20), "white", label="Right ear")
    t.region("inner_left", poly([(380, 300), (360, 210), (430, 270)], 10), "pink", label="Left inner ear")
    t.region("inner_right", poly([(620, 300), (640, 210), (570, 270)], 10), "pink", label="Right inner ear")
    t.region("head", ellipse(500, 400, 170, 140), "white")
    t.region("muzzle", ellipse(500, 470, 80, 60), "white")
    t.region("paw_left", ellipse(430, 860, 60, 34), "white", label="Left paw")
    t.region("paw_right", ellipse(570, 860, 60, 34), "white", label="Right paw")
    t.eyes(500, 390, 120, 18)
    t.dot(500, 450, 16)
    t.smile(500, 480, 40, 14)
    return t


def snowy_owl():
    t = Template("snowy_owl", "Snowy Owl", CAT)
    t.region("branch", band([(80, 820), (500, 790), (920, 830)], 60), "brown")
    t.region("body", ellipse(500, 560, 230, 280), "white")
    t.region("wing_left", lens((300, 470), 80, 320, 120), "white", label="Left wing")
    t.region("wing_right", lens((700, 470), 100, 320, 120), "white", label="Right wing")
    t.region("face", ellipse(500, 380, 170, 130), "white")
    t.region("eye_left", circle(430, 380, 60), "yellow", label="Left eye")
    t.region("eye_right", circle(570, 380, 60), "yellow", label="Right eye")
    t.region("beak", poly([(455, 425), (545, 425), (500, 510)], 10), "orange")
    t.region("feet", union(ellipse(440, 800, 50, 30), ellipse(560, 800, 50, 30)), "yellow")
    for x, y in [(420, 600), (580, 600), (500, 680), (440, 720), (560, 720)]:
        t.line([(x - 20, y), (x, y + 18), (x + 20, y)], 8)
    t.dot(430, 380, 24)
    t.dot(570, 380, 24)
    return t


def reindeer():
    t = Template("reindeer", "Reindeer", CAT)
    t.region("antler_left", band([(420, 250), (350, 130), (280, 90)], 30).union(band([(370, 170), (420, 90)], 26)), "brown", label="Left antler")
    t.region("antler_right", band([(580, 250), (650, 130), (720, 90)], 30).union(band([(630, 170), (580, 90)], 26)), "brown", label="Right antler")
    t.region("ear_left", lens((390, 300), 200, 110, 50), "brown", label="Left ear")
    t.region("ear_right", lens((610, 300), -20, 110, 50), "brown", label="Right ear")
    t.region("body", ellipse(500, 740, 200, 180), "brown")
    t.region("chest", ellipse(500, 760, 110, 120), "peach")
    t.region("head", ellipse(500, 400, 150, 160), "brown")
    t.region("muzzle", ellipse(500, 490, 100, 70), "peach")
    t.region("nose", circle(500, 460, 50), "red")
    t.region("scarf", band([(360, 580), (500, 610), (640, 580)], 60), "green")
    t.eyes(500, 370, 110, 18)
    t.smile(500, 520, 40, 12)
    return t


def husky():
    t = Template("husky", "Husky Puppy", CAT)
    t.region("tail", band([(680, 760), (790, 650), (760, 540)], 70), "grey")
    t.region("body", ellipse(500, 740, 200, 170), "grey")
    t.region("chest", ellipse(500, 760, 110, 130), "white")
    t.region("ear_left", poly([(340, 300), (330, 140), (450, 230)], 20), "grey", label="Left ear")
    t.region("ear_right", poly([(660, 300), (670, 140), (550, 230)], 20), "grey", label="Right ear")
    t.region("head", circle(500, 400, 180), "grey")
    t.region("mask", union(circle(430, 430, 90), circle(570, 430, 90), ellipse(500, 500, 110, 80)), "white")
    t.region("nose", ellipse(500, 470, 36, 26), "black")
    t.region("paw_left", ellipse(420, 890, 60, 34), "white", label="Left paw")
    t.region("paw_right", ellipse(580, 890, 60, 34), "white", label="Right paw")
    t.eye(440, 410, 20)
    t.eye(560, 410, 20)
    t.smile(500, 510, 40, 14)
    return t


def sleigh():
    t = Template("sleigh", "Sleigh", CAT)
    _snow(t, 860)
    t.region("runner", band([(150, 800), (700, 800), (820, 760), (860, 680), (820, 640)], 40), "yellow")
    t.region("struts", union(rect(260, 680, 30, 120), rect(560, 680, 30, 120)), "yellow")
    body = poly([(140, 420), (300, 460), (640, 460), (760, 360), (820, 420), (720, 700), (180, 700)], 40)
    t.region("body", body, "red")
    t.region("trim", band([(180, 640), (700, 640)], 40, smooth=False).intersection(body), "yellow")
    t.region("seat", rect(200, 380, 140, 120, 30), "purple")
    t.region("gift_1", rect(380, 320, 130, 150, 10), "green", label="Present 1")
    t.region("gift_2", rect(520, 360, 110, 110, 10), "blue", label="Present 2")
    t.region("bow", star(445, 310, 56, n=4, r_in=24), "yellow")
    return t


def candy_cane():
    t = Template("candy_cane", "Candy Cane", CAT)
    cane = band([(500, 900), (500, 300), (430, 180), (330, 180), (280, 280)], 110)
    stripes = [band([(380, y + 60), (620, y - 60)], 60, smooth=False) for y in range(330, 950, 150)]
    t.region("cane", cane, "white")
    for i, s in enumerate(stripes):
        t.region(f"stripe_{i + 1}", s.intersection(cane), "red", label=f"Stripe {i + 1}")
    t.region("hook_stripe", band([(420, 140), (400, 240)], 60, smooth=False).intersection(cane), "red", label="Top stripe")
    t.region("bow", union(lens((540, 430), -15, 170, 90), lens((460, 430), 195, 170, 90)).difference(cane), "green")
    t.region("knot", circle(500, 430, 50), "green")
    return t


def snow_boots():
    t = Template("snow_boots", "Snow Boots", CAT)
    for i, (x, c) in enumerate([(140, "blue"), (530, "purple")]):
        k = i + 1
        boot = union(rect(x, 260, 220, 480, 40), rect(x, 600, 350, 160, 70))
        t.region(f"boot_{k}", boot, c, label=f"Boot {k}")
        t.region(f"fur_{k}", wavy(x + 110, 260, 140, 0.06, 10, ry=60), "white", label=f"Boot {k} fur")
        t.region(f"sole_{k}", rect(x - 10, 730, 370, 70, 30), "black", label=f"Boot {k} sole")
        t.region(f"toe_{k}", ellipse(x + 290, 690, 70, 60).intersection(boot), "skyblue", label=f"Boot {k} toe")
        t.region(f"flake_{k}", _flake(x + 110, 470, 60), "white", label=f"Boot {k} snowflake")
    return t


def bobble_hat():
    t = Template("bobble_hat", "Bobble Hat", CAT)
    hat = union(ellipse(500, 560, 300, 330).intersection(halfplane_above(640)))
    for i, part in enumerate(hbands(hat, [380, 480])):
        t.region(f"stripe_{i + 1}", part, ["red", "white", "red"][i], label=f"Hat stripe {i + 1}")
    t.region("bobble", wavy(500, 230, 100, 0.1, 12), "white")
    t.region("brim", rect(180, 600, 640, 150, 60), "white")
    clipped_lines(t, rect(180, 600, 640, 150), [((x, 590), (x, 760)) for x in range(230, 800, 50)], 8, 7)
    t.region("heart", union(circle(470, 430, 34), circle(530, 430, 34), poly([(440, 445), (560, 445), (500, 510)], 6)), "pink")
    return t


def ski_lift():
    t = Template("ski_lift", "Ski Lift", CAT)
    t.region("mountain", poly([(0, 1000), (0, 700), (300, 350), (520, 600), (720, 400), (1000, 760), (1000, 1000)], 30), "skyblue")
    t.region("snow_cap", poly([(300, 350), (230, 430), (300, 470), (370, 430)], 20).union(poly([(720, 400), (650, 480), (720, 510), (790, 480)], 20)), "white")
    t.line([(0, 140), (1000, 340)], 12, smooth=False)
    t.region("arm", rect(480, 230, 30, 180, 10), "grey")
    t.region("roof", rect(380, 380, 240, 50, 20), "red")
    t.region("chair", union(rect(380, 420, 240, 160, 30)), "red")
    t.region("window", rect(410, 450, 180, 90, 20), "skyblue")
    t.region("sun", circle(140, 360, 70), "yellow")
    return t


def snowplow():
    t = Template("snowplow", "Snow Plough", CAT)
    _snow(t, 820)
    t.region("snow_pile", union(circle(130, 780, 120), circle(240, 800, 90)), "white")
    t.region("plow", poly([(150, 500), (300, 520), (320, 800), (130, 780)], 30), "yellow")
    t.region("body", rect(300, 500, 560, 220, 30), "orange")
    t.region("cab", rect(560, 300, 260, 230, 30), "orange")
    t.region("window", rect(600, 340, 180, 130, 20), "skyblue")
    t.region("light", rect(660, 260, 60, 50, 14), "yellow")
    t.region("wheel_1", circle(420, 760, 90), "black", label="Wheel 1")
    t.region("wheel_2", circle(740, 760, 90), "black", label="Wheel 2")
    t.region("hub_1", circle(420, 760, 36), "grey", label="Wheel 1 middle")
    t.region("hub_2", circle(740, 760, 36), "grey", label="Wheel 2 middle")
    return t


def snowmobile():
    t = Template("snowmobile", "Snowmobile", CAT)
    _snow(t, 830)
    t.region("ski", band([(150, 780), (500, 780), (560, 740)], 36), "black")
    t.region("track", rect(450, 650, 400, 140, 70), "black")
    t.region("body", poly([(140, 640), (260, 520), (560, 500), (860, 560), (880, 680), (160, 700)], 40), "red")
    t.region("windscreen", poly([(300, 520), (380, 380), (460, 380), (430, 510)], 16), "skyblue")
    t.region("seat", rect(520, 450, 300, 80, 36), "black")
    t.region("stripe", band([(200, 640), (840, 620)], 40, smooth=False), "white")
    t.region("light", ellipse(190, 610, 40, 30), "yellow")
    return t


def frosty_window():
    t = Template("frosty_window", "Frosty Window", CAT)
    t.region("frame", rect(150, 120, 700, 760, 20), "brown")
    for i, (x, y) in enumerate([(200, 170), (510, 170), (200, 520), (510, 520)]):
        t.region(f"pane_{i + 1}", rect(x, y, 290, 310, 10), "skyblue", label=f"Glass {i + 1}")
    for i, (x, y, r) in enumerate([(345, 325, 90), (655, 325, 70), (345, 675, 70), (655, 675, 90)]):
        t.region(f"flake_{i + 1}", _flake(x, y, r), "white", label=f"Frost flake {i + 1}")
    t.region("sill", rect(110, 860, 780, 60, 24), "white")
    return t


def winter_cabin():
    t = Template("winter_cabin", "Snowy Cabin", CAT)
    _snow(t, 860)
    t.region("chimney", rect(640, 200, 80, 160, 10), "red")
    t.region("smoke", union(circle(690, 140, 40), circle(740, 90, 34)), "white")
    t.region("walls", rect(220, 470, 560, 410, 10), "brown")
    for y in range(530, 880, 70):
        t.line([(225, y), (775, y)], 8, smooth=False)
    t.region("roof", poly([(160, 490), (500, 230), (840, 490)], 20), "red")
    t.region("roof_snow", union(band([(180, 470), (500, 220), (820, 470)], 50)), "white", label="Snow on roof")
    t.region("door", rect(430, 650, 140, 230, 16), "orange")
    t.region("window", rect(280, 560, 110, 100, 14), "yellow")
    t.region("window_2", rect(610, 560, 110, 100, 14), "yellow", label="Window 2")
    return t


def arctic_hare():
    t = Template("arctic_hare", "Snow Bunny", CAT)
    _snow(t, 860)
    t.region("ear_left", ellipse(420, 230, 55, 150, -10), "white", label="Left ear")
    t.region("ear_right", ellipse(580, 230, 55, 150, 10), "white", label="Right ear")
    t.region("inner_left", ellipse(420, 240, 26, 100, -10), "pink", label="Left inner ear")
    t.region("inner_right", ellipse(580, 240, 26, 100, 10), "pink", label="Right inner ear")
    t.region("tail", circle(700, 760, 60), "white")
    t.region("body", ellipse(520, 700, 200, 190), "white")
    t.region("head", circle(500, 450, 140), "white")
    t.region("cheek_left", circle(420, 500, 30), "pink", label="Left cheek")
    t.region("cheek_right", circle(580, 500, 30), "pink", label="Right cheek")
    t.region("feet", union(ellipse(420, 870, 80, 34), ellipse(600, 870, 80, 34)), "white")
    face(t, 500, 440, 1.0)
    return t


def snow_leopard():
    t = Template("snow_leopard", "Snow Leopard", CAT)
    t.region("tail", band([(680, 800), (840, 760), (880, 560), (800, 480)], 80), "white")
    t.region("body", ellipse(500, 740, 210, 170), "white")
    t.region("ear_left", circle(360, 270, 60), "white", label="Left ear")
    t.region("ear_right", circle(640, 270, 60), "white", label="Right ear")
    t.region("head", ellipse(500, 420, 200, 170), "white")
    t.region("muzzle", ellipse(500, 490, 80, 55), "white")
    t.region("nose", poly([(455, 448), (545, 448), (500, 505)], 10), "pink")
    for i, (x, y, r) in enumerate([(380, 700, 40), (560, 650, 34), (620, 790, 40), (450, 820, 34), (360, 340, 30), (640, 340, 30)]):
        t.region(f"spot_{i + 1}", annulus(x, y, r, r * 0.45) if r > 35 else circle(x, y, r), "grey", label=f"Spot {i + 1}")
    t.region("paws", union(ellipse(420, 890, 70, 34), ellipse(580, 890, 70, 34)), "white")
    t.eyes(500, 400, 130, 18)
    t.smile(500, 520, 36, 12)
    return t


def ice_castle():
    t = Template("ice_castle", "Ice Castle", CAT)
    _snow(t, 880)
    for i, (x, w, top) in enumerate([(130, 150, 380), (720, 150, 380), (410, 180, 220)]):
        k = i + 1
        t.region(f"roof_{k}", poly([(x - 15, top), (x + w / 2, top - 200), (x + w + 15, top)], 16), "skyblue", label=f"Tower {k} roof")
        t.region(f"tower_{k}", rect(x, top - 5, w, 890 - top, 10), "white", label=f"Tower {k}")
        t.region(f"window_{k}", _flake(x + w / 2, top + 110, 50), "skyblue", label=f"Tower {k} window")
    t.region("wall", rect(270, 560, 460, 320), "white")
    t.region("door", union(rect(440, 720, 120, 160), circle(500, 720, 60)), "skyblue")
    for i, (x, y) in enumerate([(340, 640), (660, 640)]):
        t.region(f"icicle_{i + 1}", poly([(x - 40, 570), (x + 40, 570), (x, 680)], 12), "skyblue", label=f"Icicle {i + 1}")
    return t


def thermos():
    t = Template("thermos", "Flask", CAT)
    t.region("cup", poly([(330, 100), (670, 100), (640, 260), (360, 260)], 24), "red")
    t.region("neck", rect(370, 250, 260, 70, 16), "grey")
    t.region("flask", rect(310, 300, 380, 590, 70), "red")
    t.region("band", rect(310, 520, 380, 150), "white")
    t.region("flake", _flake(500, 595, 60), "skyblue")
    t.region("cup_2", poly([(720, 700), (900, 700), (880, 880), (740, 880)], 20), "red", label="Little cup")
    for x in (780, 840):
        t.line([(x, 660), (x - 20, 600), (x + 15, 540)], 9)
    return t


def wreath():
    t = Template("wreath", "Winter Wreath", CAT)
    ring = annulus(500, 520, 330, 180)
    for i, s in enumerate(sectors(500, 520, 400, 8)):
        t.region(f"leaves_{i + 1}", ring.intersection(s), "green" if i % 2 else "lightgreen", label=f"Leaves {i + 1}")
    for i, a in enumerate((200, 260, 320, 30, 90, 140)):
        r = math.radians(a)
        t.region(f"berry_{i + 1}", circle(500 + 255 * math.cos(r), 520 + 255 * math.sin(r), 34), "red", label=f"Berry {i + 1}")
    t.region("bow", union(lens((500, 200), 160, 170, 100), lens((500, 200), 20, 170, 100), circle(500, 200, 44)), "red")
    return t


TEMPLATES = [
    sled, ice_skates, skis, snowboard, hot_cocoa, snow_globe, snow_fort, snowballs, icicles, snowy_tree,
    snow_shovel, fireplace, arctic_fox, snowy_owl, reindeer, husky, sleigh, candy_cane, snow_boots, bobble_hat,
    ski_lift, snowplow, snowmobile, frosty_window, winter_cabin, arctic_hare, snow_leopard, ice_castle, thermos, wreath,
]
