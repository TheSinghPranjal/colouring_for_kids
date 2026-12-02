"""Farm & Harvest: growing, picking and life around the farmyard."""

import math

from lib import Template, annulus, band, circle, ellipse, lens, poly, rect, star, union
from sketches.kit import rotated, wave_strip, wavy
from sketches.people import kid

CAT = "farm_harvest"


def _field(t, y=720, colour="green"):
    t.region("field", wave_strip(-10, 1010, y, 1010, 14, 3), colour)


def _sun(t, x=860, y=140):
    t.region("sun", circle(x, y, 75), "yellow")


def _pumpkin(cx, cy, r):
    return union(ellipse(cx - r * 0.45, cy, r * 0.65, r * 0.85), ellipse(cx + r * 0.45, cy, r * 0.65, r * 0.85), ellipse(cx, cy, r * 0.7, r * 0.9))


def _apple(cx, cy, r):
    return union(circle(cx - r * 0.3, cy, r * 0.8), circle(cx + r * 0.3, cy, r * 0.8))


def _tree(t, cx, base, r, name="tree", crown="green"):
    t.region(f"{name}_trunk", rect(cx - r * 0.18, base - r * 1.3, r * 0.36, r * 1.3, 10), "brown", label="Trunk")
    t.region(f"{name}_crown", union(circle(cx, base - r * 1.6, r), circle(cx - r * 0.7, base - r * 1.3, r * 0.7),
                                    circle(cx + r * 0.7, base - r * 1.3, r * 0.7)), crown, label="Leaves")


def farmer():
    t = Template("farmer", "Farmer", CAT)
    _sun(t)
    _field(t, 760)
    k = kid(t, 450, 960, 1.15, top="red", bottom="blue", shoes="brown", arms="wave", hair_style="none")
    hx, hy = k["head"]
    hr = k["head_r"]
    t.region("hat", union(ellipse(hx, hy - hr * 0.55, hr * 1.7, hr * 0.32), rect(hx - hr * 0.85, hy - hr * 1.35, hr * 1.7, hr * 0.85, 30)), "yellow",
             label="Straw hat")
    t.region("basket", union(rect(720, 760, 200, 140, 30), annulus(820, 760, 90, 64).intersection(rect(720, 640, 200, 120))), "brown")
    t.region("veg", union(circle(770, 740, 40), circle(860, 740, 40)), "red", label="Tomatoes")
    return t


def farmhouse():
    t = Template("farmhouse", "Farmhouse", CAT)
    _sun(t, 150, 140)
    _field(t, 800)
    t.region("house", rect(240, 420, 520, 400, 10), "white")
    t.region("roof", poly([(200, 440), (500, 200), (800, 440)], 20), "red")
    t.region("chimney", rect(620, 220, 70, 140, 10), "brown")
    t.region("door", union(rect(450, 640, 100, 180), circle(500, 640, 50)), "green")
    t.region("windows", union(rect(300, 500, 120, 110, 10), rect(580, 500, 120, 110, 10)), "skyblue")
    t.region("fence", union(*[rect(x, 760, 30, 120, 8) for x in range(20, 240, 60)], *[rect(x, 760, 30, 120, 8) for x in range(780, 1000, 60)],
                            rect(-20, 790, 260, 26), rect(760, 790, 260, 26)), "brown", label="Fence")
    return t


def milk_churn():
    t = Template("milk_churn", "Milk Churn", CAT)
    t.region("ground", rect(-20, 860, 1040, 180), "green")
    t.region("body", union(rect(300, 400, 400, 480, 60), poly([(340, 410), (660, 410), (600, 260), (400, 260)], 20)), "grey", label="Churn")
    t.region("lid", union(rect(370, 190, 260, 90, 30), rect(460, 140, 80, 60, 20)), "grey", label="Lid")
    t.region("bands", union(rect(300, 520, 400, 40), rect(300, 760, 400, 40)), "blue", label="Bands")
    t.region("handles", union(annulus(290, 400, 60, 36).intersection(rect(200, 300, 90, 200)), annulus(710, 400, 60, 36).intersection(rect(710, 300, 90, 200))),
             "black", label="Handles")
    t.region("label", ellipse(500, 660, 120, 60), "white")
    t.region("flower", union(*[circle(500 + dx, 660 + dy, 22) for dx, dy in [(-30, 0), (30, 0), (0, -26), (0, 26)]]), "pink")
    return t


def apple_orchard():
    t = Template("apple_orchard", "Apple Orchard", CAT)
    _sun(t)
    _field(t, 800)
    _tree(t, 260, 820, 150, "tree_1")
    _tree(t, 720, 820, 150, "tree_2", "lightgreen")
    t.region("apples", union(*[_apple(x, y, 30) for x, y in [(200, 520), (300, 580), (250, 440), (660, 520), (780, 560), (720, 440)]]), "red", label="Apples")
    t.region("ladder", union(rect(450, 560, 24, 320), rect(540, 560, 24, 320), *[rect(450, y, 114, 20) for y in range(600, 880, 70)]), "brown")
    t.region("basket", rect(400, 860, 220, 120, 30), "yellow")
    return t


def pumpkin_patch():
    t = Template("pumpkin_patch", "Pumpkin Patch", CAT)
    _sun(t)
    _field(t, 560, "brown")
    t.region("vines", union(band([(40, 700), (300, 640), (520, 760), (760, 660), (980, 720)], 24), lens((300, 640), -120, 120, 60),
                            lens((760, 660), -60, 120, 60)), "green", label="Vines")
    for i, (x, y, r) in enumerate([(220, 820, 140), (520, 870, 110), (820, 820, 130)]):
        t.region(f"pumpkin_{i + 1}", _pumpkin(x, y, r), "orange", label=f"Pumpkin {i + 1}")
    t.region("stalks", union(*[rect(x - 14, y - r * 0.95 - 40, 28, 60, 8) for x, y, r in [(220, 820, 140), (520, 870, 110), (820, 820, 130)]]), "brown",
             label="Stalks")
    t.region("cloud", wavy(260, 200, 120, 0.08, 9, ry=60), "white")
    return t


def corn_field():
    t = Template("corn_field", "Corn Field", CAT)
    _sun(t, 150, 140)
    t.region("ground", rect(-20, 860, 1040, 180), "brown")
    for i, x in enumerate((200, 500, 800)):
        t.region(f"stalk_{i + 1}", union(rect(x - 14, 300, 28, 580, 10), lens((x, 560), -150, 220, 50), lens((x, 680), -30, 220, 50)), "green",
                 label=f"Corn plant {i + 1}")
        t.region(f"cob_{i + 1}", ellipse(x + 50, 440, 44, 110), "yellow", label=f"Corn cob {i + 1}")
        t.region(f"husk_{i + 1}", lens((x + 30, 520), -100, 170, 50), "lightgreen", label=f"Husk {i + 1}")
    return t


def vegetable_patch():
    t = Template("vegetable_patch", "Vegetable Patch", CAT)
    t.region("soil", rect(-20, 520, 1040, 520), "brown")
    t.region("leaves_carrot", union(*[lens((x, 560), -90 + d, 160, 40) for x in (180, 320) for d in (-25, 0, 25)]), "green", label="Carrot tops")
    t.region("carrots", union(*[poly([(x - 40, 560), (x + 40, 560), (x, 760)], 16) for x in (180, 320)]), "orange", label="Carrots")
    t.region("lettuce", union(circle(560, 600, 90), circle(500, 640, 70), circle(620, 640, 70)), "lightgreen", label="Lettuce")
    t.region("beet_leaves", union(lens((820, 560), -110, 160, 50), lens((820, 560), -70, 160, 50)), "green", label="Beet leaves")
    t.region("beet", circle(820, 640, 80), "purple", label="Beetroot")
    t.region("worm", band([(320, 900), (400, 860), (480, 900), (560, 860)], 34), "pink", label="Worm")
    _sun(t)
    return t


def green_watering_can():
    t = Template("green_watering_can", "Green Watering Can", CAT)
    t.region("ground", rect(-20, 860, 1040, 180), "brown")
    t.region("spout", band([(640, 640), (860, 400)], 50, smooth=False), "green")
    t.region("rose", rotated(ellipse(880, 380, 40, 70), 40, (880, 380)), "green", label="Spray head")
    t.region("can", rect(240, 480, 420, 400, 60), "green", label="Can")
    t.region("handle", annulus(450, 480, 170, 130).intersection(rect(260, 300, 380, 180)), "green")
    t.region("drops", union(*[ellipse(x, y, 18, 28) for x, y in [(920, 480), (960, 560), (900, 600), (940, 660)]]), "skyblue", label="Water drops")
    t.region("label", circle(450, 680, 90), "yellow")
    t.region("flower", union(*[circle(840 + dx, 800 + dy, 32) for dx, dy in [(-34, 0), (34, 0), (0, -34), (0, 34)]]), "pink")
    return t


def egg_basket():
    t = Template("egg_basket", "Basket of Eggs", CAT)
    t.region("handle", annulus(500, 520, 300, 260).intersection(rect(180, 180, 640, 340)), "brown")
    t.region("straw", ellipse(500, 520, 320, 70), "yellow", label="Straw")
    for i, (x, y) in enumerate([(340, 470), (460, 440), (580, 450), (680, 480)]):
        t.region(f"egg_{i + 1}", ellipse(x, y, 60, 80), ["white", "orange", "white", "orange"][i], label=f"Egg {i + 1}")
    t.region("basket", poly([(160, 520), (840, 520), (760, 860), (240, 860)], 30), "brown")
    t.region("ribbon", poly([(200, 620), (800, 620), (788, 680), (212, 680)], 6), "red", label="Ribbon")
    return t


def beehive_box():
    t = Template("beehive_box", "Bee Hives", CAT)
    _field(t, 800)
    _sun(t, 150, 140)
    for i, x in enumerate((260, 700)):
        t.region(f"hive_{i + 1}", union(rect(x - 140, 440, 280, 380, 10), poly([(x - 170, 450), (x, 330), (x + 170, 450)], 10)), ["yellow", "skyblue"][i],
                 label=f"Hive {i + 1}")
        t.region(f"door_{i + 1}", rect(x - 50, 760, 100, 40, 10), "black", label=f"Hive door {i + 1}")
        t.line([(x - 140, 560), (x + 140, 560)], 9, smooth=False)
        t.line([(x - 140, 660), (x + 140, 660)], 9, smooth=False)
    t.region("bees", union(*[ellipse(x, y, 44, 30) for x, y in [(480, 300), (540, 420), (880, 300)]]), "yellow", label="Bees")
    t.region("wings", union(*[circle(x - 10, y - 36, 22) for x, y in [(480, 300), (540, 420), (880, 300)]]), "white", label="Bee wings")
    return t


def farm_gate():
    t = Template("farm_gate", "Farm Gate", CAT)
    _sun(t)
    t.region("hills", wavy(500, 1200, 900, 0.03, 4, ry=700), "lightgreen")
    t.region("path", poly([(420, 1020), (580, 1020), (530, 520), (470, 520)], 10), "yellow", label="Path")
    t.region("posts", union(rect(80, 440, 70, 500, 10), rect(850, 440, 70, 500, 10)), "brown", label="Gate posts")
    t.region("gate", union(*[rect(150, y, 700, 40, 10) for y in (500, 600, 700, 800)], rect(150, 500, 40, 340), rect(810, 500, 40, 340),
                           band([(170, 820), (830, 520)], 40, smooth=False)), "white", label="Gate")
    t.region("flowers", union(*[circle(x, 960, 34) for x in (120, 260, 740, 880)]), "pink")
    return t


def sheepdog():
    t = Template("sheepdog", "Sheepdog", CAT)
    _field(t, 700)
    t.region("body", ellipse(480, 680, 240, 130), "black", label="Dog body")
    t.region("chest", ellipse(300, 720, 90, 110), "white", label="White chest")
    t.region("legs", union(*[rect(x, 740, 50, 180, 20) for x in (300, 380, 560, 640)]), "white", label="Legs")
    t.region("tail", band([(700, 640), (800, 560), (860, 600)], 50), "black")
    t.region("head", circle(300, 520, 110), "black", label="Head")
    t.region("face_stripe", union(ellipse(300, 560, 60, 80), rect(280, 420, 40, 140, 20)), "white", label="Face stripe")
    t.region("ears", union(lens((220, 440), -130, 110, 60), lens((380, 440), -50, 110, 60)), "black")
    t.region("sheep", union(*[circle(820 + dx, 300 + dy, 50) for dx, dy in [(-50, 0), (50, 0), (0, -40), (0, 40)]]), "white", label="Little sheep")
    t.dot(260, 510, 12)
    t.dot(340, 510, 12)
    t.region("nose", ellipse(300, 600, 40, 28), "grey")
    return t


def combine_harvester():
    t = Template("combine_harvester", "Combine Harvester", CAT)
    _sun(t, 150, 140)
    t.region("wheat", rect(-20, 700, 1040, 340), "yellow", label="Wheat field")
    t.region("body", rect(320, 380, 480, 360, 30), "green")
    t.region("cab", rect(560, 220, 220, 180, 20), "skyblue", label="Cab window")
    t.region("roof", rect(540, 200, 260, 40, 16), "green")
    t.region("header", rect(60, 620, 320, 120, 20), "red", label="Cutter")
    t.region("reel", circle(220, 580, 100), "orange", label="Reel")
    t.region("chute", band([(400, 400), (300, 260), (220, 260)], 50, smooth=False), "green")
    t.region("wheels", union(circle(450, 760, 100), circle(720, 790, 70)), "black")
    return t


def grain_silo():
    t = Template("grain_silo", "Grain Silo", CAT)
    _sun(t, 150, 140)
    _field(t, 820)
    for i, (x, w, h) in enumerate([(340, 220, 600), (620, 260, 520)]):
        top = 860 - h
        t.region(f"silo_{i + 1}", rect(x - w / 2, top, w, h, 10), ["grey", "white"][i], label=f"Silo {i + 1}")
        t.region(f"dome_{i + 1}", ellipse(x, top, w / 2, w * 0.35).intersection(rect(x - w / 2, top - w, w, w)), "red", label=f"Silo top {i + 1}")
        for y in range(int(top) + 100, 860, 120):
            t.line([(x - w / 2, y), (x + w / 2, y)], 8, smooth=False)
    for x in (455, 505):
        t.line([(x, 330), (x, 860)], 9, smooth=False)
    for y in range(360, 860, 60):
        t.line([(455, y), (505, y)], 8, smooth=False)
    t.region("bird", union(ellipse(800, 300, 50, 30), circle(840, 280, 22)), "blue", label="Bird")
    return t


def baby_calf():
    t = Template("baby_calf", "Little Calf", CAT)
    _field(t, 700)
    _sun(t)
    t.region("body", ellipse(540, 640, 240, 140), "white", label="Body")
    t.region("spots", union(circle(500, 600, 60), circle(660, 680, 50)), "brown", label="Spots")
    t.region("legs", union(*[rect(x, 700, 50, 200, 20) for x in (380, 460, 600, 680)]), "white", label="Legs")
    t.region("hooves", union(*[rect(x, 880, 50, 40, 10) for x in (380, 460, 600, 680)]), "black", label="Hooves")
    t.region("ears", union(ellipse(200, 410, 70, 34), ellipse(400, 410, 70, 34)), "brown")
    t.region("head", ellipse(300, 480, 110, 120), "white", label="Head")
    t.region("snout", ellipse(300, 560, 80, 50), "pink", label="Nose")
    t.region("bell", circle(380, 610, 34), "yellow", label="Bell")
    t.eyes(300, 460, 80, 13)
    return t


def horse_stable():
    t = Template("horse_stable", "Stable", CAT)
    t.region("wall", rect(80, 260, 840, 700, 10), "red")
    t.region("roof", poly([(40, 280), (500, 80), (960, 280)], 20), "brown")
    t.region("door_bottom", rect(320, 620, 360, 340, 10), "white", label="Lower door")
    t.region("inside", rect(320, 340, 360, 280, 10), "black", label="Inside")
    t.region("horse", union(ellipse(500, 470, 90, 150), lens((440, 340), -100, 80, 40), lens((560, 340), -80, 80, 40)), "brown", label="Pony")
    t.region("mane", lens((500, 360), -90, 120, 40), "black")
    t.region("blaze", ellipse(500, 470, 26, 90), "white", label="White blaze")
    t.region("hay", union(ellipse(160, 920, 110, 60), ellipse(840, 920, 110, 60)), "yellow", label="Hay")
    t.eyes(500, 430, 120, 12)
    return t


def farm_stall():
    t = Template("farm_stall", "Farm Stall", CAT)
    t.region("awning", union(*[rect(100 + k * 160, 140, 160, 140, 10) for k in range(5)]), "red", label="Awning")
    t.region("awning_white", union(*[rect(260 + k * 320, 140, 160, 140, 10) for k in range(2)]), "white", label="Awning stripes")
    t.region("posts", union(rect(120, 280, 40, 440), rect(840, 280, 40, 440)), "brown")
    t.region("counter", rect(80, 640, 840, 300, 20), "brown")
    t.region("apples", union(*[_apple(x, 580, 46) for x in (220, 330)]), "red", label="Apples")
    t.region("pears", union(ellipse(470, 590, 50, 60), ellipse(560, 590, 50, 60)), "lightgreen", label="Pears")
    t.region("jam", union(rect(660, 500, 90, 130, 20), rect(780, 500, 90, 130, 20)), "purple", label="Jam jars")
    t.region("sign", rect(320, 740, 360, 120, 20), "white")
    return t


def berry_picking():
    t = Template("berry_picking", "Berry Picking", CAT)
    _sun(t)
    t.region("bush", union(*[circle(x, y, 140) for x, y in [(250, 660), (400, 560), (560, 640)]]), "green", label="Berry bush")
    t.region("berries", union(*[circle(x, y, 30) for x, y in [(220, 600), (330, 520), (400, 640), (500, 560), (600, 700), (280, 720)]]), "purple",
             label="Berries")
    k = kid(t, 800, 980, 0.8, top="yellow", bottom="green", shoes="red", arms="hold", hair="brown", hair_style="pigtails")
    hx, hy = k["right_hand"]
    t.region("bucket", rect(hx - 70, hy - 30, 140, 120, 20), "skyblue", label="Bucket")
    return t


def wheat_sheaf():
    t = Template("wheat_sheaf", "Wheat Sheaf", CAT)
    t.region("stalks", union(*[rotated(rect(490, 380, 20, 520, 8), a, (500, 640)) for a in (-20, -10, 0, 10, 20)]), "yellow", label="Stalks")
    for i, a in enumerate((-20, 0, 20)):
        t.region(f"ear_{i + 1}", rotated(ellipse(500, 260, 50, 150), a, (500, 640)), "orange", label=f"Wheat ear {i + 1}")
    t.region("ties", rect(420, 610, 160, 60, 20), "red", label="Ribbon")
    t.region("mouse", union(ellipse(780, 860, 90, 60), circle(720, 820, 40), circle(700, 780, 26)), "grey", label="Field mouse")
    t.line([(860, 870), (940, 830), (960, 880)], 8)
    t.eye(712, 815, 9)
    return t


def seed_packets():
    t = Template("seed_packets", "Seed Packets", CAT)
    for i, (x, c, kind) in enumerate([(200, "yellow", "sun"), (500, "pink", "tulip"), (800, "lightgreen", "pea")]):
        t.region(f"packet_{i + 1}", rect(x - 130, 220, 260, 420, 16), c, label=f"Packet {i + 1}")
        if kind == "sun":
            t.region("sunflower", union(*[circle(x + 60 * math.cos(a / 8 * 6.283), 380 + 60 * math.sin(a / 8 * 6.283), 40)
                                          for a in range(8)]), "orange", label="Sunflower petals")
        elif kind == "tulip":
            t.region("tulip", union(ellipse(x, 380, 70, 80), poly([(x - 70, 360), (x - 40, 290), (x, 340), (x + 40, 290), (x + 70, 360)])), "red",
                     label="Tulip")
        else:
            t.region("pod", lens((x, 380), -30, 200, 80), "green", label="Pea pod")
    t.region("seeds", union(*[ellipse(x, y, 22, 14) for x, y in [(200, 800), (300, 840), (420, 790), (580, 830), (700, 800), (820, 840)]]), "brown",
             label="Seeds")
    t.region("soil", rect(-20, 880, 1040, 160), "brown")
    return t


def cabbage():
    t = Template("cabbage", "Cabbage", CAT)
    t.region("soil", rect(-20, 800, 1040, 240), "brown")
    t.region("outer", union(lens((500, 620), 180, 420, 200), lens((500, 620), 0, 420, 200), lens((500, 620), -90, 360, 220)), "green",
             label="Outer leaves")
    t.region("head", circle(500, 560, 200), "lightgreen", label="Cabbage")
    t.line([(500, 760), (500, 380)], 8)
    t.line([(500, 640), (380, 470)], 8)
    t.line([(500, 640), (620, 470)], 8)
    t.region("snail", union(annulus(820, 760, 60, 0), ellipse(820, 820, 110, 26)), "yellow", label="Snail")
    t.region("ladybird", circle(640, 400, 40), "red", label="Ladybird")
    _sun(t, 150, 140)
    return t


def enormous_turnip():
    t = Template("enormous_turnip", "The Giant Turnip", CAT)
    _sun(t)
    t.region("soil", rect(-20, 820, 1040, 220), "brown")
    t.region("leaves", union(lens((300, 400), -120, 300, 110), lens((300, 400), -60, 300, 110), lens((300, 400), -90, 260, 100)), "green")
    t.region("turnip", union(circle(300, 620, 220), poly([(240, 820), (360, 820), (300, 960)])), "white", label="Turnip")
    t.region("turnip_top", circle(300, 620, 220).intersection(rect(60, 380, 480, 180)), "purple", label="Turnip top")
    k = kid(t, 700, 960, 0.85, top="blue", bottom="brown", shoes="black", arms="forward", hair="orange", legs="apart")
    t.region("grandpa_hat", ellipse(k["head"][0], k["head"][1] - k["head_r"] * 0.8, k["head_r"] * 1.2, k["head_r"] * 0.5), "red", label="Hat")
    return t


def sheep_shearing():
    t = Template("sheep_shearing", "Woolly Jumper", CAT)
    _field(t, 720)
    t.region("wool", union(*[circle(300 + dx, 600 + dy, 80) for dx, dy in [(-80, 0), (80, 0), (0, -60), (0, 60), (-60, 50), (60, 50)]]), "white",
             label="Woolly sheep")
    t.region("legs", union(*[rect(x, 680, 40, 180, 16) for x in (220, 340)]), "black")
    t.region("face", ellipse(160, 520, 70, 90), "black", label="Face")
    t.region("yarn", circle(740, 520, 150), "pink", label="Yarn ball")
    t.region("needles", union(band([(640, 360), (900, 700)], 22, smooth=False), band([(860, 360), (600, 700)], 22, smooth=False)), "brown",
             label="Knitting needles")
    t.region("jumper", union(rect(640, 800, 200, 160, 30), rect(580, 800, 320, 70, 30)), "purple", label="Jumper")
    t.eyes(160, 510, 50, 10)
    return t


def muddy_piglets():
    t = Template("muddy_piglets", "Muddy Piglets", CAT)
    _sun(t)
    _field(t, 600)
    t.region("mud", ellipse(500, 820, 440, 150), "brown", label="Mud puddle")
    for i, (x, y) in enumerate([(320, 760), (680, 780)]):
        t.region(f"piglet_{i + 1}", union(ellipse(x, y, 130, 90), circle(x - 110, y - 60, 70)), "pink", label=f"Piglet {i + 1}")
        t.region(f"snout_{i + 1}", ellipse(x - 160, y - 50, 34, 26), "pink", label=f"Snout {i + 1}")
        t.region(f"splat_{i + 1}", circle(x + 40, y - 20, 40), "brown", label=f"Mud splat {i + 1}")
        t.eye(x - 110, y - 80, 10)
    t.region("bubbles", union(circle(500, 680, 30), circle(560, 640, 22).buffer(8)), "white", label="Mud bubbles")
    return t


def hay_ride():
    t = Template("hay_ride", "Hay Ride", CAT)
    _sun(t, 150, 140)
    _field(t, 760)
    t.region("trailer", rect(80, 560, 600, 160, 20), "red")
    t.region("hay", union(*[rect(100 + k * 190, 420, 180, 140, 30) for k in range(3)]), "yellow", label="Hay bales")
    t.region("wheels", union(circle(200, 760, 70), circle(560, 760, 70)), "black")
    t.region("pumpkins", union(_pumpkin(200, 380, 50), _pumpkin(480, 380, 50)), "orange", label="Pumpkins")
    t.region("tractor", union(rect(700, 500, 220, 220, 20), rect(760, 380, 140, 140, 16)), "green", label="Tractor")
    t.region("tractor_wheel", circle(840, 760, 100), "black", label="Big wheel")
    t.region("hitch", rect(660, 620, 70, 50, 10), "grey")
    return t


def weather_vane():
    t = Template("rooster_vane", "Rooster Weather Vane", CAT)
    t.region("sky_clouds", union(wavy(200, 200, 110, 0.08, 9, ry=55), wavy(820, 300, 100, 0.08, 9, ry=50)), "white", label="Clouds")
    t.region("roof", poly([(100, 1020), (500, 700), (900, 1020)], 10), "red")
    t.region("pole", rect(480, 280, 40, 440, 10), "black")
    t.region("arrows", union(rect(300, 540, 180, 30, 10), rect(520, 540, 180, 30, 10), poly([(700, 515), (760, 555), (700, 595)], 6)), "black", label="Direction arms")
    t.region("rooster", union(ellipse(500, 250, 130, 70), circle(400, 190, 50), lens((620, 200), -60, 160, 70)), "yellow", label="Rooster")
    t.region("comb", union(circle(390, 135, 22), circle(420, 130, 22)), "red")
    t.region("ball", circle(500, 680, 30), "yellow")
    return t


def cornucopia():
    t = Template("cornucopia", "Harvest Basket", CAT)
    t.region("table", rect(-20, 820, 1040, 220), "brown")
    t.region("basket", union(ellipse(640, 640, 280, 200).intersection(rect(340, 640, 600, 200)), rect(340, 600, 600, 60, 30)), "orange", label="Basket")
    t.region("pumpkin", _pumpkin(240, 720, 110), "orange", label="Pumpkin")
    t.region("grapes", union(*[circle(470 + dx, 500 + dy, 34) for dx, dy in [(0, 0), (60, 0), (30, 50), (-30, 50), (90, 50), (30, 100)]]), "purple",
             label="Grapes")
    t.region("apple", _apple(700, 540, 60), "red")
    t.region("corn", rotated(ellipse(840, 520, 46, 120), 30, (840, 520)), "yellow")
    t.region("leaves", union(lens((700, 470), -60, 160, 60), lens((720, 470), -120, 140, 50)), "green")
    return t


def corn_maze():
    t = Template("corn_maze", "Corn Maze", CAT)
    t.region("corn", rect(60, 160, 880, 760, 20), "yellow", label="Corn walls")
    t.region("path", union(rect(120, 220, 760, 80), rect(800, 220, 80, 320), rect(240, 460, 640, 80), rect(240, 460, 80, 340),
                           rect(240, 720, 640, 80), rect(800, 720, 80, 200)), "brown", label="Maze path")
    t.region("start", circle(160, 260, 40), "green", label="Start")
    t.region("finish", star(840, 860, 46), "red", label="Finish")
    t.region("scare_hat", poly([(480, 360), (600, 360), (540, 260)], 10), "purple", label="Hidden hat")
    return t


def rooster_crow():
    t = Template("rooster_crow", "Rooster Waking Up", CAT)
    t.region("sun", circle(800, 300, 130), "orange", label="Rising sun")
    t.region("rays", union(*[rotated(rect(790, 80, 20, 70, 10), a, (800, 300)) for a in range(-90, 100, 30)]), "yellow")
    t.region("fence", union(rect(-20, 680, 1040, 40), rect(-20, 800, 1040, 40), *[rect(x, 620, 40, 400, 10) for x in (80, 400, 720)]), "brown")
    t.region("tail", union(lens((480, 460), -40, 260, 80), lens((480, 480), -10, 240, 70), lens((480, 500), 20, 200, 60)), "green", label="Tail feathers")
    t.region("body", ellipse(340, 530, 160, 120), "orange", label="Rooster")
    t.region("wing", lens((360, 530), 10, 200, 90), "red")
    t.region("comb", union(circle(220, 310, 30), circle(260, 300, 30), circle(240, 290, 26)), "red")
    t.region("head", circle(240, 380, 70), "orange", label="Head")
    t.region("beak", poly([(188, 352), (92, 382), (188, 422)], 8), "yellow")
    t.region("legs", union(rect(300, 640, 24, 80), rect(380, 640, 24, 80)), "yellow")
    t.eye(240, 360, 11)
    return t


def barn_owl():
    t = Template("barn_owl", "Barn Owl", CAT)
    t.region("night", rect(-20, -20, 1040, 1040), "darkblue", label="Night sky")
    t.region("moon", circle(820, 180, 90), "yellow")
    t.region("loft", poly([(80, 1020), (80, 420), (500, 140), (920, 420), (920, 1020)], 20), "red", label="Hay loft")
    t.region("window", union(rect(330, 460, 340, 420), circle(500, 460, 170)), "black", label="Loft window")
    t.region("hay", ellipse(500, 880, 170, 70), "yellow", label="Hay")
    t.region("owl", ellipse(500, 640, 140, 200), "orange", label="Owl")
    t.region("face", union(circle(450, 560, 70), circle(550, 560, 70)), "white", label="Owl face")
    t.region("belly", ellipse(500, 720, 80, 100), "white", label="Owl tummy")
    t.region("beak", poly([(480, 590), (520, 590), (500, 640)], 6).buffer(8), "yellow")
    t.eye(450, 555, 18)
    t.eye(550, 555, 18)
    return t


TEMPLATES = [
    farmer, farmhouse, milk_churn, apple_orchard, pumpkin_patch, corn_field, vegetable_patch, green_watering_can, egg_basket, beehive_box, farm_gate,
    sheepdog, combine_harvester, grain_silo, baby_calf, horse_stable, farm_stall, berry_picking, wheat_sheaf, seed_packets, cabbage, enormous_turnip,
    sheep_shearing, muddy_piglets, hay_ride, weather_vane, cornucopia, corn_maze, rooster_crow, barn_owl,
]
