"""Kitchen & Baking: cooking tools, breads and yummy things from the oven."""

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
    union,
)
from sketches.kit import face, hbands, rotated, seed, vbands, wave_strip, wavy

CAT = "kitchen_baking"


def _heart(cx, cy, s):
    return union(circle(cx - s * 0.5, cy, s * 0.55), circle(cx + s * 0.5, cy, s * 0.55),
                 poly([(cx - s * 1.02, cy + s * 0.2), (cx + s * 1.02, cy + s * 0.2), (cx, cy + s * 1.2)], s * 0.1))


def rolling_pin():
    t = Template("rolling_pin", "Rolling Pin", CAT)
    t.region("dough", ellipse(500, 760, 420, 130), "peach", label="Dough")
    a = -10
    t.region("handle_left", rotated(rect(60, 400, 180, 70, 34), a), "red", label="Left handle")
    t.region("handle_right", rotated(rect(760, 400, 180, 70, 34), a), "red", label="Right handle")
    t.region("roller", rotated(rect(200, 340, 600, 190, 60), a), "brown")
    t.region("heart_1", _heart(330, 760, 50), "pink", label="Heart cookie 1")
    t.region("star_2", star(660, 760, 70), "yellow", label="Star cookie")
    return t


def whisk():
    t = Template("whisk", "Whisk", CAT)
    t.region("bowl", ellipse(500, 760, 380, 200).intersection(rect(100, 700, 800, 300)), "skyblue", label="Bowl")
    t.region("batter", ellipse(500, 710, 340, 50), "yellow", label="Batter")
    t.region("handle", rotated(rect(470, 60, 60, 280, 30), 20, (500, 400)), "red")
    loops = union(*[ellipse(500 + dx, 520, w, 200).difference(ellipse(500 + dx, 520, w - 22, 178)) for dx, w in ((0, 120), (0, 70))])
    t.region("wires", rotated(loops.union(ellipse(500, 520, 26, 200).difference(ellipse(500, 520, 4, 178))), 20, (500, 400)), "grey")
    t.region("splash_1", circle(240, 600, 40), "yellow", label="Splash 1")
    t.region("splash_2", circle(780, 580, 34), "yellow", label="Splash 2")
    return t


def mixing_bowl():
    t = Template("mixing_bowl", "Mixing Bowl", CAT)
    t.region("spoon", rotated(union(rect(620, 140, 50, 400, 20), ellipse(645, 520, 60, 90)), 20, (645, 400)), "brown", label="Wooden spoon")
    t.region("batter", ellipse(500, 470, 330, 80), "yellow", label="Batter")
    t.region("bowl", ellipse(500, 470, 360, 400).intersection(rect(140, 470, 720, 400)), "blue")
    t.region("stripe", rect(140, 560, 720, 70).intersection(ellipse(500, 470, 360, 400)), "white")
    t.region("base", rect(380, 840, 240, 60, 20), "blue")
    t.region("egg", ellipse(160, 300, 70, 90), "white")
    t.region("chocolate_chip", circle(840, 300, 50), "brown", label="Choc chip")
    return t


def frying_pan():
    t = Template("frying_pan", "Frying Pan", CAT)
    t.region("handle", rect(620, 470, 340, 70, 34), "black")
    t.region("pan", circle(420, 500, 300), "grey")
    t.region("inside", circle(420, 500, 250), "black")
    t.region("egg_white", blob([(300, 400), (420, 330), (560, 400), (580, 540), (450, 640), (300, 600), (250, 500)]), "white",
             label="Egg white")
    t.region("yolk", circle(420, 480, 70), "yellow")
    t.region("sausage", ellipse(560, 640, 90, 36, -20), "brown")
    face(t, 420, 470, 0.6)
    return t


def spatula():
    t = Template("spatula", "Spatula", CAT)
    a = 25
    t.region("handle", rotated(rect(460, 480, 80, 440, 40), a), "orange")
    t.region("neck", rotated(rect(480, 380, 40, 120, 10), a), "grey")
    t.region("blade", rotated(rect(370, 100, 260, 300, 40), a), "grey")
    t.region("pancake", ellipse(220, 760, 170, 70), "yellow")
    t.region("butter", rect(190, 690, 70, 40, 8), "white")
    for x in (440, 500, 560):
        p1 = rotated(circle(x, 160, 1), a).centroid
        p2 = rotated(circle(x, 340, 1), a).centroid
        t.line([(p1.x, p1.y), (p2.x, p2.y)], 9, smooth=False)
    return t


def oven_mitt():
    t = Template("oven_mitt", "Oven Glove", CAT)
    mitt = union(rect(300, 300, 330, 470, 150), ellipse(270, 440, 90, 130, -30))
    t.region("mitt", mitt, "red")
    t.region("cuff", rect(290, 700, 350, 140, 30), "white")
    t.region("heart", _heart(470, 470, 70), "pink")
    t.region("loop", annulus(470, 880, 50, 26).intersection(rect(400, 840, 140, 100)), "white")
    for i, (x, y) in enumerate([(400, 600), (540, 610)]):
        t.region(f"dot_{i + 1}", circle(x, y, 34), "yellow", label=f"Spot {i + 1}")
    return t


def cutting_board():
    t = Template("cutting_board", "Chopping Board", CAT)
    t.region("board", union(rect(120, 300, 700, 480, 60), circle(880, 540, 80)), "brown")
    t.region("hole", circle(880, 540, 36), "white")
    t.region("carrot", poly([(200, 520), (480, 460), (480, 560)], 20), "orange")
    t.region("carrot_top", lens((480, 510), 0, 120, 70), "green", label="Carrot leaves")
    for i, x in enumerate((560, 620, 680)):
        t.region(f"slice_{i + 1}", circle(x, 430, 44), "orange", label=f"Carrot slice {i + 1}")
    t.region("tomato", circle(640, 640, 80), "red")
    t.region("tomato_top", star(640, 565, 60, 28, n=5, r=6), "green", label="Tomato top")
    return t


def measuring_cup():
    t = Template("measuring_cup", "Measuring Jug", CAT)
    jug = poly([(280, 250), (680, 250), (650, 860), (310, 860)], 30)
    t.region("handle", annulus(700, 520, 150, 90).intersection(rect(660, 330, 220, 380)), "red")
    t.region("jug", jug, "white", label="Jug")
    t.region("milk", jug.intersection(rect(200, 560, 600, 400)), "skyblue", label="Milk")
    t.region("spout", poly([(250, 230), (330, 250), (310, 320)], 10), "white")
    for y in (360, 460, 560, 660, 760):
        t.line([(330, y), (420, y)], 8, smooth=False)
    t.region("cookie", circle(150, 760, 80), "orange")
    for x, y in [(130, 740), (170, 780)]:
        t.dot(x, y, 12)
    return t


def egg_timer():
    t = Template("egg_timer", "Sand Timer", CAT)
    t.region("top", rect(240, 140, 520, 70, 26), "brown")
    t.region("bottom", rect(240, 790, 520, 70, 26), "brown")
    t.region("post_left", rect(260, 200, 40, 600), "brown", label="Left post")
    t.region("post_right", rect(700, 200, 40, 600), "brown", label="Right post")
    glass = union(poly([(330, 210), (670, 210), (520, 500), (480, 500)], 30), poly([(480, 500), (520, 500), (670, 790), (330, 790)], 30))
    t.region("glass", glass, "skyblue")
    t.region("sand_top", poly([(400, 330), (600, 330), (515, 480), (485, 480)], 10), "yellow", label="Top sand")
    t.region("sand_bottom", poly([(380, 790), (620, 790), (500, 650)], 10), "yellow", label="Bottom sand")
    t.line([(500, 490), (500, 650)], 6, smooth=False)
    return t


def salt_pepper():
    t = Template("salt_pepper", "Salt and Pepper", CAT)
    for i, (x, c, cap) in enumerate([(310, "white", "grey"), (690, "black", "grey")]):
        k = i + 1
        t.region(f"cap_{k}", ellipse(x, 300, 120, 110).intersection(rect(x - 130, 180, 260, 140)), cap, label=f"Shaker {k} top")
        t.region(f"body_{k}", poly([(x - 130, 310), (x + 130, 310), (x + 150, 820), (x - 150, 820)], 40), c, label=f"Shaker {k}")
        t.region(f"label_{k}", ellipse(x, 560, 80, 80), "yellow" if k == 1 else "red", label=f"Shaker {k} label")
        for dx in (-40, 0, 40):
            t.dot(x + dx, 240, 10)
    t.eyes(310, 550, 50, 10)
    t.smile(310, 585, 26, 8)
    t.eyes(690, 550, 50, 10)
    t.smile(690, 585, 26, 8)
    return t


def cheese_grater():
    t = Template("cheese_grater", "Cheese Grater", CAT)
    t.region("handle", annulus(420, 180, 90, 50).intersection(rect(320, 80, 200, 110)), "black")
    t.region("grater", poly([(320, 180), (520, 180), (600, 840), (240, 840)], 20), "grey")
    t.region("side", poly([(520, 180), (640, 230), (720, 800), (600, 840)], 20), "grey", label="Side")
    t.region("cheese", poly([(700, 660), (920, 600), (940, 800), (720, 860)], 16), "yellow")
    t.region("crumbs", union(circle(150, 880, 40), circle(230, 900, 34), circle(310, 890, 30)), "yellow", label="Grated cheese")
    for y in range(280, 800, 90):
        for x in (350, 420, 490):
            dx = (y - 180) * 0.12
            t.line([(x - dx * 0.5, y), (x - dx * 0.5 + 40, y)], 9, smooth=False)
    t.dot(800, 700, 20, "#FFFFFF")
    t.dot(860, 760, 16, "#FFFFFF")
    return t


def ladle():
    t = Template("ladle", "Ladle", CAT)
    t.region("handle", band([(620, 90), (560, 300), (520, 520)], 50), "grey")
    t.region("hook", circle(620, 90, 40), "grey")
    t.region("bowl_back", ellipse(500, 600, 170, 110), "grey", label="Ladle cup")
    t.region("soup", ellipse(500, 600, 140, 70), "orange")
    t.region("pot", rect(140, 700, 720, 240, 40), "red", label="Soup pot")
    t.region("pot_rim", rect(110, 680, 780, 60, 26), "red", label="Pot rim")
    t.region("steam_1", band([(250, 640), (220, 560), (260, 480)], 30), "white", label="Steam 1")
    t.region("steam_2", band([(780, 640), (750, 560), (790, 480)], 30), "white", label="Steam 2")
    return t


def colander():
    t = Template("colander", "Colander", CAT)
    t.region("handle_left", ellipse(170, 440, 90, 40), "red", label="Left handle")
    t.region("handle_right", ellipse(830, 440, 90, 40), "red", label="Right handle")
    t.region("pasta", wavy(500, 420, 300, 0.08, 12, ry=80).intersection(rect(150, 320, 700, 120)), "yellow", label="Noodles")
    t.region("bowl", ellipse(500, 440, 330, 360).intersection(rect(170, 440, 660, 360)), "red")
    t.region("base", rect(380, 780, 240, 60, 20), "red")
    for row, y in enumerate((540, 630, 710)):
        for k in range(5 - row):
            t.dot(500 + (k - (4 - row) / 2) * 90, y, 16, "#FFFFFF")
    for x in range(200, 820, 60):
        t.line([(x, 340), (x + 30, 400)], 8)
    return t


def bread_loaf():
    t = Template("bread_loaf", "Bread Loaf", CAT)
    t.region("loaf", union(rect(150, 420, 700, 360, 40), ellipse(500, 420, 350, 180)), "orange", label="Bread")
    t.region("slice", union(rect(560, 480, 300, 330, 30), ellipse(710, 480, 150, 90)), "peach", label="Bread slice")
    t.region("crust", union(rect(560, 480, 300, 330, 30), ellipse(710, 480, 150, 90)).difference(
        union(rect(590, 500, 240, 280, 20), ellipse(710, 500, 120, 70))), "brown", label="Crust")
    t.region("butter", rect(650, 600, 120, 80, 10), "yellow")
    for x in (260, 380, 500):
        t.line([(x - 40, 340), (x + 40, 300)], 9)
    face(t, 710, 560, 0.7, smile=False)
    return t


def baguette():
    t = Template("baguette", "French Stick", CAT)
    t.region("bag", poly([(230, 340), (520, 340), (560, 900), (190, 900)], 30), "white", label="Paper bag")
    t.region("bread_1", rotated(ellipse(380, 360, 90, 330), -12, (380, 600)), "orange", label="Bread 1")
    t.region("bread_2", rotated(ellipse(620, 420, 90, 330), 15, (620, 650)), "orange", label="Bread 2")
    t.region("band", poly([(210, 600), (540, 600), (545, 680), (205, 680)]), "red", label="Bag stripe")
    t.region("wheat", union(*[lens((800, 820 - 60 * k), -60 - 60 * (k % 2), 90, 40) for k in range(4)]), "yellow", label="Wheat")
    for y in (180, 270):
        t.line([(340, y), (420, y - 40)], 8)
    t.line([(820, 900), (800, 620)], 8)
    return t


def bagel():
    t = Template("bagel", "Bagel", CAT)
    t.region("plate", ellipse(500, 640, 420, 170), "white")
    t.region("bagel", annulus(500, 520, 290, 90), "orange")
    t.region("cream", wavy(500, 520, 235, 0.05, 12).difference(circle(500, 520, 130)).intersection(rect(200, 200, 600, 300)), "white", label="Cream cheese")
    for x, y, r in [(330, 450, 0), (420, 360, 30), (580, 360, -30), (670, 460, 10), (360, 640, 40), (640, 650, -40), (500, 720, 0)]:
        seed(t, x, y, 16, 9, r)
    t.region("cup", rect(780, 160, 160, 200, 30), "red", label="Cup")
    return t


def cinnamon_roll():
    t = Template("cinnamon_roll", "Cinnamon Roll", CAT)
    t.region("plate", ellipse(500, 720, 420, 160), "skyblue")
    t.region("roll", circle(500, 520, 300), "orange")
    pts = []
    for i in range(160):
        a = i * 0.12
        r = 20 + i * 1.65
        pts.append((500 + r * math.cos(a), 520 + r * math.sin(a)))
    t.line(pts, 14)
    t.region("icing", wavy(500, 380, 200, 0.12, 8, ry=80), "white")
    t.region("cherry", circle(500, 330, 50), "red")
    return t


def cake_stand():
    t = Template("cake_stand", "Cake Stand", CAT)
    t.region("foot", ellipse(500, 880, 160, 40), "grey")
    t.region("stem", rect(470, 640, 60, 240, 20), "grey")
    t.region("plate", ellipse(500, 640, 380, 70), "grey", label="Stand plate")
    t.region("cake", rect(220, 360, 560, 260, 30), "pink")
    t.region("icing", wave_strip(220, 780, 350, 430, 18, 7), "white")
    t.region("strawberry_1", union(circle(360, 320, 50), poly([(310, 330), (410, 330), (360, 400)])), "red", label="Strawberry 1")
    t.region("strawberry_2", union(circle(640, 320, 50), poly([(590, 330), (690, 330), (640, 400)])), "red", label="Strawberry 2")
    t.region("dome", annulus(500, 640, 470, 440).intersection(rect(0, 100, 1000, 530)), "skyblue", label="Glass lid edge")
    return t


def layer_cake():
    t = Template("layer_cake", "Layer Cake", CAT)
    t.region("plate", ellipse(500, 860, 400, 70), "white")
    cake = rect(180, 380, 640, 460, 30)
    for i, part in enumerate(hbands(cake, [530, 690])):
        t.region(f"layer_{i + 1}", part, ["brown", "pink", "brown"][i], label=f"Layer {i + 1}")
    t.region("jam_1", rect(180, 520, 640, 30), "red", label="Jam 1")
    t.region("jam_2", rect(180, 680, 640, 30), "red", label="Jam 2")
    t.region("icing", wave_strip(170, 830, 340, 420, 18, 8), "white")
    t.region("candle", rect(470, 160, 60, 200, 14), "blue")
    t.region("flame", union(circle(500, 130, 34), poly([(470, 125), (500, 50), (530, 125)])), "orange")
    return t


def cookie_cutters():
    t = Template("cookie_cutters", "Cookie Cutters", CAT)
    t.region("tray", rect(80, 560, 840, 380, 30), "grey", label="Baking tray")
    t.region("heart", _heart(280, 220, 140).difference(_heart(280, 230, 95)), "red", label="Heart cutter")
    t.region("star", star(720, 260, 200, 90, r=20).difference(star(720, 260, 140, 60, r=14)), "blue", label="Star cutter")
    t.region("cookie_1", circle(250, 740, 110), "orange", label="Round cookie")
    t.region("cookie_2", star(520, 740, 130, 60, r=16), "yellow", label="Star cookie")
    t.region("cookie_3", _heart(770, 700, 100), "pink", label="Heart cookie")
    return t


def piping_bag():
    t = Template("piping_bag", "Icing Bag", CAT)
    a = 35
    t.region("bag", rotated(poly([(330, 160), (670, 160), (540, 640), (460, 640)], 40), a), "purple")
    t.region("twist", rotated(rect(400, 100, 200, 80, 30), a), "pink", label="Twist")
    t.region("nozzle", rotated(poly([(460, 620), (540, 620), (500, 720)], 6), a), "grey")
    t.region("cupcake_case", poly([(560, 720), (860, 720), (820, 920), (600, 920)], 16), "yellow", label="Cupcake case")
    t.region("icing", union(ellipse(710, 700, 150, 60), ellipse(710, 640, 110, 50), ellipse(710, 585, 70, 40)), "pink")
    t.region("sprinkle", circle(710, 540, 30), "red", label="Cherry")
    for x in (610, 680, 750, 810):
        t.line([(x, 730), (x - 5, 900)], 7, smooth=False)
    return t


def egg_carton():
    t = Template("egg_carton", "Egg Box", CAT)
    t.region("lid", poly([(150, 260), (850, 260), (900, 420), (100, 420)], 20), "grey")
    t.region("box", rect(100, 560, 800, 230, 30), "grey")
    for i, x in enumerate((220, 400, 580, 760)):
        t.region(f"egg_{i + 1}", ellipse(x, 520, 80, 105), "white" if i % 2 == 0 else "peach", label=f"Egg {i + 1}")
    t.region("chick", union(circle(800, 160, 70), ellipse(800, 200, 90, 50)), "yellow", label="Chick")
    t.region("beak", poly([(860, 160), (910, 175), (860, 190)], 4).buffer(10), "orange")
    t.eye(820, 145, 10)
    return t


def milk_carton():
    t = Template("milk_carton", "Milk Carton", CAT)
    t.region("top", poly([(330, 280), (500, 120), (670, 280)], 16), "white")
    t.region("ridge", rect(440, 80, 120, 60, 10), "white")
    t.region("body", rect(310, 270, 380, 620, 20), "skyblue")
    t.region("label", rect(350, 400, 300, 330, 30), "white")
    t.region("cow", union(ellipse(500, 590, 110, 80), circle(500, 500, 60)), "white", label="Cow")
    t.region("spot", circle(450, 600, 34), "black", label="Cow spot")
    t.region("cap", rect(560, 160, 80, 60, 14), "blue")
    t.region("glass", rect(740, 560, 180, 300, 30), "white", label="Glass of milk")
    t.eyes(500, 495, 46, 9)
    return t


def flour_sack():
    t = Template("flour_sack", "Flour Bag", CAT)
    sack = blob([(260, 260), (500, 220), (740, 260), (780, 600), (740, 880), (500, 900), (260, 880), (220, 600)])
    t.region("sack", sack, "white", label="Flour sack")
    t.region("tie", rect(380, 230, 240, 60, 26), "red")
    t.region("top", wavy(500, 190, 130, 0.1, 9, ry=60), "white", label="Sack top")
    t.region("label", ellipse(500, 590, 180, 140), "yellow")
    t.region("wheat", union(*[lens((500, 660 - 50 * k), -60 - 60 * (k % 2), 100, 40) for k in range(4)]), "orange", label="Wheat")
    t.region("flour_puff", union(circle(160, 830, 70), circle(240, 870, 50)), "white", label="Flour puff")
    t.line([(500, 690), (500, 500)], 8)
    return t


def butter_dish():
    t = Template("butter_dish", "Butter Dish", CAT)
    t.region("dish", ellipse(500, 720, 400, 120), "skyblue")
    t.region("butter", poly([(260, 520), (740, 520), (720, 700), (280, 700)], 16), "yellow")
    t.region("butter_top", poly([(260, 520), (740, 520), (690, 440), (310, 440)], 16), "yellow", label="Butter top")
    t.region("knife", rotated(union(rect(560, 220, 60, 200, 20), rect(570, 400, 40, 160, 14)), 30, (590, 400)), "grey")
    t.region("knife_handle", rotated(rect(560, 220, 60, 200, 20), 30, (590, 400)), "brown", label="Knife handle")
    face(t, 500, 590, 1.0)
    return t


def jam_jar():
    t = Template("jam_jar", "Jam Jar", CAT)
    t.region("cloth", wavy(500, 260, 250, 0.08, 10, ry=80).intersection(rect(200, 180, 600, 120)), "red", label="Lid cloth")
    t.region("ribbon", rect(290, 290, 420, 40, 10), "pink")
    t.region("jar", rect(270, 320, 460, 560, 80), "purple")
    t.region("label", rect(330, 480, 340, 230, 30), "white")
    t.region("strawberry", union(circle(500, 590, 60), poly([(445, 600), (555, 600), (500, 680)])), "red")
    t.region("leaf", star(500, 530, 55, 26, n=5, r=6), "green")
    t.region("spoon", rotated(union(rect(780, 300, 40, 380, 16), ellipse(800, 700, 60, 90)), -15, (800, 500)), "grey")
    return t


def sugar_bowl():
    t = Template("sugar_bowl", "Sugar Bowl", CAT)
    t.region("handle_left", annulus(220, 560, 90, 50).intersection(rect(120, 460, 110, 200)), "pink", label="Left handle")
    t.region("handle_right", annulus(780, 560, 90, 50).intersection(rect(770, 460, 110, 200)), "pink", label="Right handle")
    t.region("bowl", ellipse(500, 520, 300, 300).intersection(rect(200, 440, 600, 400)), "white")
    t.region("band", rect(200, 560, 600, 60).intersection(ellipse(500, 520, 300, 300)), "pink")
    t.region("lid", ellipse(500, 440, 300, 80), "white")
    t.region("knob", circle(500, 350, 50), "pink")
    t.region("cubes", union(rect(130, 820, 90, 90, 10), rect(240, 840, 80, 80, 10)), "white", label="Sugar cubes")
    t.region("spoon", rotated(union(rect(780, 770, 160, 30, 12), ellipse(760, 785, 60, 40)), -10), "grey")
    return t


def stand_mixer():
    t = Template("stand_mixer", "Food Mixer", CAT)
    t.region("base", rect(160, 820, 560, 80, 30), "red")
    t.region("column", rect(560, 360, 140, 480, 40), "red")
    t.region("head", rect(220, 220, 520, 180, 90), "red")
    t.region("bowl", ellipse(400, 640, 220, 200).intersection(rect(180, 560, 440, 280)), "grey")
    t.region("bowl_rim", ellipse(400, 570, 230, 40), "grey", label="Bowl rim")
    t.region("beater", poly([(370, 400), (430, 400), (460, 560), (340, 560)], 20), "white")
    t.region("knob", circle(640, 300, 40), "white")
    t.region("logo", star(380, 300, 50), "yellow", label="Star sticker")
    return t


def kitchen_scale():
    t = Template("kitchen_scale", "Kitchen Scales", CAT)
    t.region("bowl", ellipse(500, 300, 320, 120).intersection(rect(180, 300, 640, 140)), "skyblue")
    t.region("apples", union(circle(400, 250, 70), circle(560, 240, 70)), "red")
    t.region("stem", rect(480, 400, 40, 80), "grey")
    t.region("body", rect(220, 460, 560, 420, 60), "yellow")
    t.region("dial", circle(500, 660, 150), "white")
    t.region("feet", union(rect(260, 860, 100, 50, 16), rect(640, 860, 100, 50, 16)), "black")
    for a in range(-150, -20, 26):
        r = math.radians(a)
        t.line([(500 + 110 * math.cos(r), 660 + 110 * math.sin(r)), (500 + 135 * math.cos(r), 660 + 135 * math.sin(r))], 8, smooth=False)
    t.line([(500, 660), (580, 560)], 10, smooth=False)
    t.dot(500, 660, 16)
    return t


def baking_tray():
    t = Template("baking_tray", "Baking Tray", CAT)
    t.region("tray", rect(80, 300, 840, 520, 30), "grey")
    t.region("paper", rect(130, 350, 740, 420, 20), "white", label="Baking paper")
    for i, (x, y) in enumerate([(260, 460), (500, 460), (740, 460), (380, 660), (620, 660)]):
        t.region(f"cookie_{i + 1}", circle(x, y, 85), "orange", label=f"Cookie {i + 1}")
        for dx, dy in [(-25, -20), (25, 10), (-10, 35)]:
            t.dot(x + dx, y + dy, 11)
    t.region("mitt", union(rect(780, 760, 160, 200, 60), ellipse(770, 820, 40, 60, -30)), "red", label="Oven glove")
    return t


TEMPLATES = [
    rolling_pin, whisk, mixing_bowl, frying_pan, spatula, oven_mitt, cutting_board, measuring_cup, egg_timer, salt_pepper,
    cheese_grater, ladle, colander, bread_loaf, baguette, bagel, cinnamon_roll, cake_stand, layer_cake, cookie_cutters,
    piping_bag, egg_carton, milk_carton, flour_sack, butter_dish, jam_jar, sugar_bowl, stand_mixer, kitchen_scale, baking_tray,
]
