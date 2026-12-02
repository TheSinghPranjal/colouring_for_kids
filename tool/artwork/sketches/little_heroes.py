"""Little Heroes: kind, brave pretend superheroes (all original, no famous characters)."""

from lib import Template, annulus, band, circle, ellipse, lens, poly, rect, star, union
from sketches.kit import rotated, wavy
from sketches.people import cape_shape, kid, mask_shape

CAT = "little_heroes"


def _bolt(cx, cy, s):
    return poly([(cx + 22 * s, cy - 75 * s), (cx - 52 * s, cy + 12 * s), (cx - 6 * s, cy + 12 * s), (cx - 22 * s, cy + 75 * s),
                 (cx + 52 * s, cy - 12 * s), (cx + 6 * s, cy - 12 * s)], 6 * s)


def _heart(cx, cy, s):
    return union(circle(cx - s * 0.5, cy, s * 0.55), circle(cx + s * 0.5, cy, s * 0.55),
                 poly([(cx - s * 1.02, cy + s * 0.2), (cx + s * 1.02, cy + s * 0.2), (cx, cy + s * 1.2)], s * 0.1))


def _hero(t, cx, base, s, cape, suit, mask, emblem, emblem_colour, prefix="", arms="hips", legs="stand", hair="brown",
          hair_style="short", sway=0, skirt=False, simple=False):
    neck = (cx, base - 370 * s)
    t.region(f"{prefix}cape", cape_shape(neck, s, sway), cape, label="Cape")
    k = kid(t, cx, base, s, top=suit, bottom=suit, shoes=cape, arms=arms, legs=legs, hair=hair, hair_style=hair_style, prefix=prefix,
            skirt=skirt)
    ex, ey = cx, base - 270 * s
    shape = {"star": lambda: star(ex, ey, 60 * s), "bolt": lambda: _bolt(ex, ey, s * 0.9), "heart": lambda: _heart(ex, ey - 20 * s, 42 * s)}[emblem]()
    if simple:
        # Fewer parts when two heroes share a page: badge and mask become line art.
        for g in (shape, mask_shape(k["head"], k["head_r"])):
            t.lines.append((list(g.exterior.coords), 8))
    else:
        t.region(f"{prefix}emblem", shape, emblem_colour, label="Badge")
        t.region(f"{prefix}mask", mask_shape(k["head"], k["head_r"]), mask, label="Mask")
    t.eye(k["head"][0] - k["head_r"] * 0.36, k["head"][1] + k["head_r"] * 0.2, 15 * s)
    t.eye(k["head"][0] + k["head_r"] * 0.36, k["head"][1] + k["head_r"] * 0.2, 15 * s)
    return k


def hero_girl():
    t = Template("hero_girl", "Super Girl Hero", CAT)
    t.region("sky", rect(-20, -20, 1040, 1040), "skyblue")
    t.region("cloud", wavy(850, 140, 110, 0.08, 9, ry=55), "white")
    _hero(t, 500, 965, 1.3, "red", "purple", "red", "star", "yellow", hair_style="pigtails", hair="orange", skirt=True)
    return t


def hero_boy():
    t = Template("hero_boy", "Super Boy Hero", CAT)
    t.region("sky", rect(-20, -20, 1040, 1040), "skyblue")
    t.region("sun", circle(860, 130, 80), "yellow")
    _hero(t, 500, 965, 1.3, "blue", "green", "black", "bolt", "yellow", hair="black", sway=-60)
    return t


def flying_hero():
    t = Template("flying_hero", "Flying Hero", CAT)
    t.region("cloud_1", wavy(200, 820, 140, 0.08, 9, ry=60), "white", label="Cloud 1")
    t.region("cloud_2", wavy(820, 200, 120, 0.08, 9, ry=55), "white", label="Cloud 2")
    t.region("cape", poly([(470, 380), (560, 380), (900, 560), (880, 700)], 30), "red")
    k = kid(t, 500, 700, 0.85, top="blue", bottom="blue", shoes="red", arms="up", legs="stand", hair="black", angle=70)
    t.region("emblem", star(*k["hips"], 48), "yellow", label="Badge")
    for y in (560, 620, 680):
        t.line([(60, y), (220, y)], 9, smooth=False)
    return t


def hero_dog():
    t = Template("hero_dog", "Super Puppy", CAT)
    t.region("cape", poly([(460, 420), (600, 420), (800, 760), (520, 780)], 30), "red")
    t.region("body", ellipse(500, 640, 210, 150), "brown")
    t.region("legs", union(*[rect(x, 700, 60, 170, 28) for x in (350, 440, 540, 620)]), "brown")
    t.region("tail", band([(700, 600), (790, 520), (830, 430)], 40), "brown")
    t.region("ear_left", ellipse(300, 330, 50, 100, 20), "black", label="Left ear")
    t.region("ear_right", ellipse(540, 330, 50, 100, -20), "black", label="Right ear")
    t.region("head", circle(420, 380, 130), "brown")
    t.region("mask", union(ellipse(375, 360, 55, 40), ellipse(465, 360, 55, 40), rect(390, 345, 60, 25)), "blue")
    t.region("snout", ellipse(420, 450, 70, 50), "peach")
    t.region("collar", band([(320, 500), (420, 530), (520, 500)], 40), "yellow")
    t.region("badge", star(420, 560, 50), "yellow", label="Badge")
    t.eyes(420, 360, 90, 15)
    t.dot(420, 430, 16)
    t.smile(420, 465, 40, 12)
    return t


def hero_cat():
    t = Template("hero_cat", "Super Kitty", CAT)
    t.region("building", rect(620, 300, 300, 700, 10), "grey")
    t.region("windows", union(*[rect(660 + (k % 2) * 130, 360 + (k // 2) * 150, 90, 100, 12) for k in range(8)]), "yellow")
    t.region("cape", poly([(330, 430), (470, 430), (580, 820), (220, 820)], 30), "purple")
    t.region("body", ellipse(400, 680, 140, 190), "orange")
    t.region("tail", band([(520, 820), (600, 760), (580, 660)], 40), "orange")
    t.region("ears", union(poly([(300, 310), (310, 190), (380, 280)], 14), poly([(500, 310), (490, 190), (420, 280)], 14)), "orange")
    t.region("head", circle(400, 380, 120), "orange")
    t.region("mask", mask_shape((400, 360), 120), "purple")
    t.region("belly", ellipse(400, 720, 80, 110), "white")
    t.region("badge", _heart(400, 610, 40), "pink")
    t.eyes(400, 382, 86, 14)
    t.smile(400, 440, 40, 12)
    return t


def hero_mask():
    t = Template("hero_mask", "Hero Mask", CAT)
    m = union(ellipse(330, 480, 230, 170), ellipse(670, 480, 230, 170), rect(400, 400, 200, 120, 40))
    t.region("strap_left", band([(110, 470), (20, 430)], 50), "black", label="Left strap")
    t.region("strap_right", band([(890, 470), (980, 430)], 50), "black", label="Right strap")
    t.region("mask", m, "red")
    t.region("eye_left", ellipse(320, 480, 110, 70), "white", label="Left eye hole")
    t.region("eye_right", ellipse(680, 480, 110, 70), "white", label="Right eye hole")
    t.region("star", star(500, 240, 90), "yellow")
    t.region("sparkle_1", star(200, 760, 60, 24, n=4), "yellow", label="Sparkle 1")
    t.region("sparkle_2", star(800, 760, 60, 24, n=4), "yellow", label="Sparkle 2")
    return t


def hero_boots():
    t = Template("hero_boots", "Hero Boots", CAT)
    for i, x in enumerate((260, 620)):
        k = i + 1
        t.region(f"boot_{k}", union(rect(x, 240, 200, 480, 40), ellipse(x + 160, 720, 200, 110).intersection(rect(x - 60, 640, 420, 190))), "red",
                 label=f"Boot {k}")
        t.region(f"top_{k}", rect(x - 20, 220, 240, 90, 30), "yellow", label=f"Boot {k} top")
        t.region(f"wing_{k}", union(lens((x - 10, 420), 200, 120, 50), lens((x - 10, 460), 170, 110, 46)), "white", label=f"Boot {k} wing")
        t.region(f"sole_{k}", rect(x - 40, 800, 420, 50, 20), "black", label=f"Boot {k} sole")
    return t


def hero_belt():
    t = Template("hero_belt", "Hero Belt", CAT)
    t.region("belt", rect(40, 420, 920, 160, 50), "yellow")
    for i, x in enumerate((110, 250, 680, 820)):
        t.region(f"pouch_{i + 1}", rect(x, 560, 110, 140, 26), "brown", label=f"Pouch {i + 1}")
    t.region("buckle", circle(500, 500, 150), "grey")
    t.region("buckle_star", star(500, 500, 100), "red", label="Buckle star")
    t.region("sparkle", star(500, 200, 70, 28, n=4), "yellow")
    return t


def hero_badge():
    t = Template("hero_badge", "Hero Badge", CAT)
    t.region("ribbon_left", poly([(380, 620), (470, 640), (400, 940), (330, 880)], 10), "blue", label="Left ribbon")
    t.region("ribbon_right", poly([(620, 620), (530, 640), (600, 940), (670, 880)], 10), "blue", label="Right ribbon")
    t.region("rim", circle(500, 430, 300), "yellow", label="Badge rim")
    t.region("middle", circle(500, 430, 230), "red", label="Badge middle")
    t.region("star", star(500, 430, 170), "yellow")
    t.region("heart", _heart(500, 410, 46), "pink")
    return t


def hero_shield():
    t = Template("hero_shield", "Hero Crest", CAT)
    crest = poly([(180, 120), (820, 120), (820, 480), (500, 900), (180, 480)], 60)
    t.region("crest", crest, "teal", label="Crest")
    t.region("border", crest.difference(crest.buffer(-60)), "yellow", label="Border")
    t.region("left_half", crest.buffer(-60).intersection(rect(0, 0, 500, 1000)), "green", label="Left side")
    t.region("heart", _heart(500, 400, 150), "pink")
    t.region("sparkle_1", star(110, 760, 60, 24, n=4), "yellow", label="Sparkle 1")
    t.region("sparkle_2", star(890, 760, 60, 24, n=4), "yellow", label="Sparkle 2")
    return t


def hero_car():
    t = Template("hero_car", "Hero Car", CAT)
    t.region("road", rect(-20, 820, 1040, 200), "grey")
    t.region("fin", poly([(130, 560), (180, 380), (280, 560)], 16), "purple")
    t.region("body", union(rect(80, 540, 840, 200, 70), poly([(300, 560), (420, 400), (700, 400), (780, 560)], 30)), "purple")
    t.region("window", poly([(400, 540), (460, 440), (680, 440), (730, 540)], 16), "skyblue")
    t.region("stripe", rect(80, 620, 840, 40), "yellow")
    t.region("light", ellipse(890, 600, 40, 30), "yellow", label="Headlight")
    t.region("emblem", _bolt(560, 690, 1.0), "yellow", label="Bolt")
    for i, x in enumerate((240, 760)):
        t.region(f"wheel_{i + 1}", circle(x, 760, 90), "black", label=f"Wheel {i + 1}")
        t.region(f"hub_{i + 1}", circle(x, 760, 38), "grey", label=f"Hub {i + 1}")
    return t


def hero_jet():
    t = Template("hero_jet", "Hero Jet", CAT)
    t.region("cloud", wavy(200, 800, 150, 0.08, 9, ry=70), "white")
    t.region("wing_back", poly([(520, 460), (700, 260), (760, 270), (640, 470)], 16), "grey", label="Back wing")
    t.region("body", union(ellipse(520, 500, 380, 100), poly([(820, 480), (930, 320), (960, 330), (900, 520)], 16)), "blue")
    t.region("cockpit", ellipse(330, 460, 110, 60).intersection(rect(200, 380, 260, 90)), "skyblue")
    t.region("wing_front", poly([(460, 540), (640, 760), (720, 760), (620, 540)], 16), "grey", label="Front wing")
    t.region("flame", union(lens((900, 500), 0, 120, 60), circle(920, 500, 30)), "orange")
    t.region("star", star(560, 500, 50), "yellow")
    return t


def hero_hq():
    t = Template("hero_hq", "Hero Headquarters", CAT)
    t.region("ground", rect(-20, 900, 1040, 120), "green")
    t.region("tower", rect(380, 120, 240, 800, 20), "grey")
    t.region("dome", circle(500, 140, 130).intersection(rect(370, 0, 260, 140)), "skyblue")
    t.region("wing_left", rect(120, 500, 280, 420, 20), "grey", label="Left building")
    t.region("wing_right", rect(600, 500, 280, 420, 20), "grey", label="Right building")
    t.region("door", union(rect(440, 760, 120, 160), circle(500, 760, 60)), "red")
    t.region("emblem", star(500, 400, 90), "yellow", label="Big star")
    t.region("windows", union(*[rect(x, y, 70, 70, 12) for x in (170, 290, 650, 770) for y in (560, 680)]), "yellow")
    return t


def kitten_rescue():
    t = Template("kitten_rescue", "Kitten Rescue", CAT)
    t.region("trunk", rect(680, 380, 100, 620, 20), "brown")
    t.region("leaves", union(circle(730, 260, 220), circle(600, 330, 150), circle(860, 340, 140)), "green")
    t.region("kitten", union(circle(760, 330, 50), ellipse(760, 400, 50, 46)), "orange", label="Kitten")
    t.eyes(760, 325, 40, 8)
    t.region("cape", cape_shape((330, 520), 0.8, 40), "red")
    k = kid(t, 330, 950, 0.8, top="teal", bottom="teal", shoes="red", arms="up", hair="black", hair_style="curly")
    t.region("mask", mask_shape(k["head"], k["head_r"]), "red")
    t.eye(k["head"][0] - k["head_r"] * 0.36, k["head"][1] + k["head_r"] * 0.2, 12)
    t.eye(k["head"][0] + k["head_r"] * 0.36, k["head"][1] + k["head_r"] * 0.2, 12)
    return t


def hero_team():
    t = Template("hero_team", "Hero Team", CAT)
    _hero(t, 290, 940, 0.8, "red", "blue", "red", "star", "yellow", prefix="a_", arms="up", hair="black", simple=True)
    _hero(t, 710, 940, 0.8, "green", "orange", "green", "heart", "pink", prefix="b_", arms="hips", hair="orange", hair_style="bun", skirt=True, simple=True)
    return t


def hero_signal():
    t = Template("hero_signal", "Hero Signal", CAT)
    t.region("sky", rect(-20, -20, 1040, 1040), "darkblue")
    t.region("beam", poly([(420, 880), (500, 880), (720, 360), (420, 300)], 10), "yellow", label="Light beam")
    t.region("circle", ellipse(560, 270, 220, 150), "yellow", label="Sky circle")
    t.region("star", star(560, 270, 110), "black", label="Star shape")
    t.region("moon", circle(150, 150, 80).difference(circle(185, 125, 70)), "white")
    t.region("city", union(rect(-20, 760, 200, 300), rect(170, 700, 160, 400), rect(600, 720, 180, 300), rect(780, 800, 240, 300)), "grey")
    t.region("lamp", union(rect(390, 840, 140, 80, 20), rect(430, 900, 60, 120)), "black")
    return t


def hero_bike():
    t = Template("hero_bike", "Hero Bike", CAT)
    t.region("road", rect(-20, 880, 1040, 140), "grey")
    t.region("wheel_back", circle(240, 760, 130), "black", label="Back wheel")
    t.region("wheel_front", circle(760, 760, 130), "black", label="Front wheel")
    t.region("hub_back", circle(240, 760, 50), "yellow", label="Back hub")
    t.region("hub_front", circle(760, 760, 50), "yellow", label="Front hub")
    t.region("frame", band([(240, 760), (420, 560), (640, 560), (760, 760)], 36, smooth=False), "red")
    t.region("bars", band([(640, 560), (680, 420), (760, 400)], 30), "grey")
    t.region("seat", ellipse(420, 520, 80, 30), "black")
    t.region("flag", poly([(240, 300), (380, 340), (240, 380)]), "yellow")
    t.region("pole", rect(225, 300, 30, 340, 10), "grey")
    t.region("star", star(530, 640, 50), "yellow")
    return t


def hero_hamster():
    t = Template("hero_hamster", "Super Hamster", CAT)
    t.region("cape", poly([(420, 470), (580, 470), (720, 820), (280, 820)], 30), "red")
    t.region("body", ellipse(500, 640, 220, 200), "orange")
    t.region("belly", ellipse(500, 690, 130, 130), "white")
    t.region("ears", union(circle(380, 330, 50), circle(620, 330, 50)), "pink")
    t.region("head", circle(500, 430, 150), "orange")
    t.region("cheeks", union(circle(410, 480, 50), circle(590, 480, 50)), "white")
    t.region("mask", mask_shape((500, 410), 150), "blue")
    t.region("badge", star(500, 690, 60), "yellow")
    t.region("feet", union(ellipse(410, 840, 60, 30), ellipse(590, 840, 60, 30)), "pink")
    t.eyes(500, 437, 108, 16)
    t.dot(500, 480, 12)
    return t


def robot_sidekick():
    t = Template("robot_sidekick", "Robot Sidekick", CAT)
    t.region("antenna", rect(485, 80, 30, 120), "grey")
    t.region("bulb", circle(500, 80, 40), "red")
    t.region("head", rect(330, 190, 340, 240, 50), "grey")
    t.region("visor", rect(370, 240, 260, 110, 40), "skyblue")
    t.region("cape", poly([(380, 440), (620, 440), (760, 850), (240, 850)], 30), "yellow")
    t.region("body", rect(340, 440, 320, 330, 40), "grey")
    t.region("arms", union(band([(340, 500), (230, 640)], 50), band([(660, 500), (770, 380)], 50)), "grey")
    t.region("chest", star(500, 600, 90), "red", label="Chest star")
    t.region("wheels", union(circle(410, 820, 60), circle(590, 820, 60)), "black")
    t.eyes(500, 295, 110, 18)
    return t


def power_gloves():
    t = Template("power_gloves", "Hero Gloves", CAT)
    for i, (x, a) in enumerate([(320, -10), (680, 10)]):
        k = i + 1
        hand = union(rect(x - 120, 300, 240, 300, 80), *[rect(x - 115 + j * 60, 180 + abs(j - 1.5) * 20, 52, 200, 26) for j in range(4)],
                     ellipse(x + (-150 if k == 2 else 150), 430, 50, 100, (-30 if k == 2 else 30)))
        t.region(f"glove_{k}", rotated(hand, a, (x, 500)), "green", label=f"Glove {k}")
        t.region(f"cuff_{k}", rotated(rect(x - 140, 580, 280, 140, 30), a, (x, 500)), "yellow", label=f"Glove {k} cuff")
        t.region(f"bolt_{k}", rotated(_bolt(x, 650, 0.9), a, (x, 500)), "red", label=f"Glove {k} bolt")
    return t


def hero_watch():
    t = Template("hero_watch", "Hero Watch", CAT)
    t.region("strap_top", rect(400, 40, 200, 300, 30), "blue", label="Top strap")
    t.region("strap_bottom", rect(400, 660, 200, 300, 30), "blue", label="Bottom strap")
    t.region("case", circle(500, 500, 220), "grey")
    t.region("screen", circle(500, 500, 170), "black")
    t.region("star", star(500, 500, 120), "yellow")
    t.region("button_1", rect(700, 440, 60, 50, 14), "red", label="Button 1")
    t.region("button_2", rect(700, 520, 60, 50, 14), "green", label="Button 2")
    return t


def hero_glider():
    t = Template("hero_glider", "Hero Glider", CAT)
    t.region("sky", rect(-20, -20, 1040, 700), "skyblue")
    t.region("hills", wavy(500, 1100, 700, 0.03, 4, ry=420).intersection(rect(-20, 650, 1040, 400)), "green")
    t.region("wing", poly([(40, 340), (500, 110), (960, 340), (500, 270)], 30), "orange")
    t.region("stripe", poly([(330, 200), (500, 120), (670, 200), (500, 230)], 10), "yellow")
    t.line([(250, 270), (500, 520)], 9)
    t.line([(750, 270), (500, 520)], 9)
    kid(t, 500, 900, 0.7, top="red", bottom="red", shoes="yellow", arms="up", hair="brown")
    return t


def speedy_hero():
    t = Template("speedy_hero", "Speedy Hero", CAT)
    for y in (360, 480, 600):
        t.line([(40, y), (200, y)], 10, smooth=False)
    t.region("cape", poly([(450, 400), (560, 400), (330, 760), (180, 700)], 30), "yellow")
    k = kid(t, 560, 930, 0.95, top="red", bottom="red", shoes="yellow", arms="run", legs="run", hair="black")
    t.region("emblem", _bolt(560, 670, 0.8), "yellow", label="Bolt")
    t.region("mask", mask_shape(k["head"], k["head_r"]), "yellow")
    t.eye(k["head"][0] - k["head_r"] * 0.36, k["head"][1] + k["head_r"] * 0.2, 14)
    t.eye(k["head"][0] + k["head_r"] * 0.36, k["head"][1] + k["head_r"] * 0.2, 14)
    return t


def strong_hero():
    t = Template("strong_hero", "Strong Hero", CAT)
    t.region("rock", union(ellipse(500, 330, 250, 110), ellipse(430, 290, 140, 90)), "grey", label="Big rock")
    _hero(t, 500, 940, 0.9, "orange", "teal", "orange", "star", "yellow", arms="up", legs="apart", hair="brown", hair_style="curly")
    return t


def hero_training():
    t = Template("hero_training", "Hero Training", CAT)
    t.region("grass", rect(-20, 860, 1040, 160), "green")
    for i, x in enumerate((180, 420, 660)):
        t.region(f"hoop_{i + 1}", annulus(x, 760, 90, 60), ["red", "yellow", "blue"][i], label=f"Hoop {i + 1}")
    t.region("cone_1", poly([(820, 860), (900, 860), (860, 720)], 10), "orange", label="Cone")
    t.region("flag", poly([(120, 160), (260, 200), (120, 240)]), "red")
    t.region("pole", rect(105, 160, 30, 700, 10), "grey")
    kid(t, 560, 600, 0.6, top="purple", bottom="purple", shoes="yellow", arms="up", legs="kick", hair="black")
    t.region("cape", poly([(520, 400), (600, 400), (450, 560), (380, 520)], 20), "yellow")
    return t


def hero_trophy():
    t = Template("hero_trophy", "Hero Trophy", CAT)
    t.region("base", rect(330, 800, 340, 120, 20), "brown")
    t.region("stem", rect(450, 620, 100, 190, 20), "yellow")
    t.region("handles", union(annulus(260, 380, 120, 70), annulus(740, 380, 120, 70)), "yellow")
    t.region("cup", ellipse(500, 380, 240, 300).intersection(rect(260, 160, 480, 470)), "yellow")
    t.region("rim", rect(250, 150, 500, 50, 20), "orange")
    t.region("star", star(500, 380, 110), "red")
    t.region("label", rect(380, 830, 240, 60, 14), "white")
    return t


def hero_grandma():
    t = Template("hero_grandma", "Super Grandma", CAT)
    t.region("cape", cape_shape((500, 470), 1.2, 20), "pink")
    k = kid(t, 500, 960, 1.2, top="purple", bottom="purple", shoes="pink", arms="hips", hair="white", hair_style="bun", skirt=True)
    for dx in (-46, 46):
        t.lines.append((list(circle(k["head"][0] + dx, k["head"][1] + 25, 36).exterior.coords), 8))
    t.region("emblem", _heart(500, 610, 54), "red", label="Badge")
    lx, ly = k["left_hand"]
    t.region("bag", rect(lx - 120, ly + 20, 150, 140, 30), "yellow", label="Handbag")
    return t


def hero_baby():
    t = Template("hero_baby", "Super Baby", CAT)
    t.region("cape", poly([(420, 380), (580, 380), (700, 760), (300, 760)], 30), "blue")
    t.region("body", ellipse(500, 600, 170, 190), "yellow")
    t.region("legs", union(ellipse(400, 790, 70, 60), ellipse(600, 790, 70, 60)), "yellow")
    t.region("arms", union(band([(360, 520), (240, 400)], 60), band([(640, 520), (760, 400)], 60)), "yellow")
    t.region("hands", union(circle(240, 390, 40), circle(760, 390, 40)), "peach")
    t.region("head", circle(500, 300, 150), "peach")
    t.region("curl", band([(500, 160), (530, 130), (510, 110)], 26), "brown")
    t.region("mask", mask_shape((500, 280), 150), "red")
    t.region("emblem", star(500, 600, 70), "red", label="Badge")
    t.region("dummy", circle(500, 390, 34), "pink", label="Dummy")
    t.eyes(500, 307, 108, 16)
    return t


def hero_teddy():
    t = Template("hero_teddy", "Super Teddy", CAT)
    t.region("cape", poly([(400, 430), (600, 430), (760, 860), (240, 860)], 30), "green")
    t.region("ears", union(circle(370, 220, 60), circle(630, 220, 60)), "brown")
    t.region("body", ellipse(500, 640, 200, 220), "brown")
    t.region("arms", union(ellipse(290, 600, 60, 120, 30), ellipse(710, 600, 60, 120, -30)), "brown")
    t.region("feet", union(ellipse(390, 850, 80, 60), ellipse(610, 850, 80, 60)), "brown")
    t.region("head", circle(500, 330, 150), "brown")
    t.region("muzzle", ellipse(500, 390, 70, 50), "peach")
    t.region("mask", mask_shape((500, 310), 150), "green")
    t.region("belly", circle(500, 660, 100), "peach")
    t.region("emblem", _heart(500, 640, 44), "red", label="Badge")
    t.eyes(500, 337, 108, 16)
    t.dot(500, 380, 14)
    return t


def hero_comic():
    t = Template("hero_comic", "Hero Comic", CAT)
    t.region("page", rect(80, 40, 840, 920, 20), "white")
    t.region("panel_1", rect(120, 80, 360, 400, 10), "skyblue", label="Picture 1")
    t.region("panel_2", rect(520, 80, 360, 400, 10), "yellow", label="Picture 2")
    t.region("panel_3", rect(120, 520, 760, 400, 10), "pink", label="Picture 3")
    t.region("star_1", star(300, 280, 110), "yellow", label="Star")
    t.region("bubble", union(ellipse(700, 230, 130, 90), poly([(640, 300), (700, 300), (620, 380)])), "white", label="Speech bubble")
    t.region("burst", star(500, 720, 200, 120, n=12, r=10), "orange", label="Pow burst")
    t.region("heart", _heart(500, 690, 60), "red")
    t.line([(620, 220), (780, 220)], 9, smooth=False)
    t.line([(620, 260), (740, 260)], 9, smooth=False)
    return t


TEMPLATES = [
    hero_girl, hero_boy, flying_hero, hero_dog, hero_cat, hero_mask, hero_boots, hero_belt, hero_badge, hero_shield,
    hero_car, hero_jet, hero_hq, kitten_rescue, hero_team, hero_signal, hero_bike, hero_hamster, robot_sidekick, power_gloves,
    hero_watch, hero_glider, speedy_hero, strong_hero, hero_training, hero_trophy, hero_grandma, hero_baby, hero_teddy,
    hero_comic,
]
