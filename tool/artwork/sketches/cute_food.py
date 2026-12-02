"""Cute Food Friends: smiley snacks, fruits and treats with happy faces."""

import math

from shapely.geometry import LineString

from lib import Template, band, circle, ellipse, lens, poly, rect, star, union
from sketches.kit import face, rotated, wavy

CAT = "cute_food"


def _plate(t, y=860, colour="skyblue"):
    t.region("plate", ellipse(500, y, 420, 90), colour, label="Plate")


def _cheeks(t, cx, cy, gap, r=28, colour="pink", name="cheeks"):
    t.region(name, union(circle(cx - gap, cy, r), circle(cx + gap, cy, r)), colour, label="Cheeks")


def _sparkles(t, colour="yellow"):
    t.region("sparkles", union(star(140, 160, 50, 20, n=4), star(860, 180, 44, 18, n=4)), colour, label="Sparkles")


def happy_avocado():
    t = Template("happy_avocado", "Happy Avocado", CAT)
    _sparkles(t)
    body = union(circle(500, 620, 260), circle(500, 380, 180))
    t.region("skin", body, "green", label="Avocado skin")
    t.region("flesh", union(circle(500, 630, 210), circle(500, 400, 140)), "lightgreen", label="Avocado")
    t.region("stone", circle(500, 660, 110), "brown", label="Stone")
    _cheeks(t, 500, 440, 90, 26)
    face(t, 500, 400, 0.8)
    t.region("arms", union(band([(250, 600), (170, 520)], 40), band([(750, 600), (830, 520)], 40)), "green", label="Arms")
    return t


def sushi_roll():
    t = Template("sushi_roll", "Sushi Friends", CAT)
    _plate(t, 840, "white")
    for i, x in enumerate((300, 700)):
        t.region(f"nori_{i + 1}", rect(x - 160, 480, 320, 340, 60), "black", label=f"Seaweed {i + 1}")
        t.region(f"rice_{i + 1}", ellipse(x, 520, 150, 70), "white", label=f"Rice {i + 1}")
        t.region(f"filling_{i + 1}", circle(x, 520, 44), ["orange", "lightgreen"][i], label=f"Filling {i + 1}")
        t.region(f"cheek_{i + 1}", union(circle(x - 90, 700, 24), circle(x + 90, 700, 24)), "pink", label=f"Cheeks {i + 1}")
    t.region("chopsticks", union(rotated(rect(200, 140, 600, 30, 15), -12, (500, 160)), rotated(rect(220, 220, 600, 30, 15), -6, (520, 230))), "brown",
             label="Chopsticks")
    for x in (300, 700):
        t.eye(x - 50, 660, 13)
        t.eye(x + 50, 660, 13)
        t.smile(x, 700, 60, 20, 8)
    return t


def dumplings():
    t = Template("dumplings", "Dumpling Buddies", CAT)
    t.region("basket", rect(100, 560, 800, 320, 40), "brown", label="Steamer basket")
    t.region("rim", rect(80, 520, 840, 80, 30), "yellow", label="Basket rim")
    for i, x in enumerate((260, 500, 740)):
        d = union(ellipse(x, 470, 130, 100).intersection(rect(x - 140, 360, 280, 120)), rect(x - 130, 460, 260, 60, 30))
        t.region(f"dumpling_{i + 1}", d, "white", label=f"Dumpling {i + 1}")
        t.eye(x - 40, 450, 11)
        t.eye(x + 40, 450, 11)
        t.smile(x, 480, 40, 14, 7)
        for k in (-1, 0, 1):
            t.line([(x + k * 40, 380), (x + k * 30, 410)], 7)
    t.region("steam", union(band([(300, 300), (280, 220), (310, 150)], 30), band([(700, 300), (720, 220), (690, 150)], 30)), "skyblue", label="Steam")
    return t


def rice_ball():
    t = Template("rice_ball", "Rice Ball", CAT)
    _sparkles(t, "pink")
    t.region("rice", poly([(500, 160), (840, 760), (160, 760)], 120), "white", label="Rice")
    t.region("nori", rect(360, 580, 280, 200, 20), "black", label="Seaweed")
    _cheeks(t, 500, 500, 120, 30)
    t.region("bow", union(lens((500, 840), 160, 130, 70), lens((500, 840), 20, 130, 70)), "red", label="Bow")
    t.region("bow_knot", circle(500, 840, 30), "red")
    face(t, 500, 450, 0.9)
    return t


def pineapple_pal():
    t = Template("pineapple_pal", "Pineapple Pal", CAT)
    t.region("leaves", union(*[lens((500, 330), a, 250, 80) for a in (-130, -105, -90, -75, -50)]), "green", label="Leaves")
    body = ellipse(500, 600, 230, 290)
    t.region("body", body, "yellow", label="Pineapple")
    inner = body.buffer(-14)
    for k in range(-4, 5):
        for a, b in (((380 + k * 70, 330), (620 + k * 70, 880)), ((620 + k * 70, 330), (380 + k * 70, 880))):
            seg = inner.intersection(LineString([a, b]))
            if not seg.is_empty and seg.length > 40:
                t.line(list(seg.coords), 7, smooth=False)
    t.region("face_patch", ellipse(500, 600, 140, 110), "yellow", label="Face")
    _cheeks(t, 500, 630, 90, 24, "orange")
    t.region("sunglasses", union(ellipse(440, 580, 55, 38), ellipse(560, 580, 55, 38), rect(480, 570, 40, 14)), "black", label="Sunglasses")
    t.smile(500, 650, 60, 20, 8)
    return t


def kiwi_slice():
    t = Template("kiwi_slice", "Kiwi Slice", CAT)
    _sparkles(t)
    t.region("skin", circle(500, 520, 330), "brown", label="Kiwi skin")
    t.region("flesh", circle(500, 520, 300), "lightgreen", label="Kiwi")
    t.region("middle", ellipse(500, 520, 120, 100), "white", label="Middle")
    t.region("seeds", union(*[ellipse(500 + 175 * math.cos(math.radians(a)), 520 + 155 * math.sin(math.radians(a)), 14, 22) for a in range(0, 360, 30)]),
             "black", label="Seeds")
    _cheeks(t, 500, 560, 70, 22)
    t.eye(460, 500, 12)
    t.eye(540, 500, 12)
    t.smile(500, 540, 40, 16, 7)
    return t


def mango_smile():
    t = Template("mango_smile", "Smiley Mango", CAT)
    t.region("stalk", band([(560, 230), (590, 150)], 28), "brown")
    t.region("leaf", lens((590, 180), -20, 200, 80), "green")
    m = rotated(ellipse(500, 540, 260, 320), 25, (500, 540))
    t.region("mango", m, "orange")
    t.region("blush", m.intersection(rect(0, 640, 1000, 400)), "red", label="Rosy side")
    _cheeks(t, 480, 520, 90, 26, "pink")
    face(t, 480, 480, 0.9)
    t.region("table", rect(-20, 880, 1040, 160), "brown")
    return t


def coconut_friend():
    t = Template("coconut_friend", "Coconut Friend", CAT)
    t.region("sand", rect(-20, 820, 1040, 220), "yellow")
    t.region("shell", circle(500, 560, 300), "brown", label="Coconut")
    t.region("top", circle(500, 560, 300).intersection(rect(180, 240, 640, 180)), "white", label="Coconut inside")
    t.region("straw", band([(600, 300), (700, 120)], 30), "pink", label="Straw")
    t.region("umbrella", poly([(520, 260), (680, 140), (720, 300)], 16), "yellow", label="Little umbrella")
    _cheeks(t, 500, 640, 110, 30)
    face(t, 500, 580, 1.0)
    t.region("flower", union(*[circle(300 + dx, 440 + dy, 30) for dx, dy in [(-30, 0), (30, 0), (0, -30), (0, 30)]]), "red", label="Flower")
    return t


def pea_pod_family():
    t = Template("pea_pod_family", "Peas in a Pod", CAT)
    t.region("pod", lens((80, 560), -5, 840, 330), "green", label="Pea pod")
    t.region("inside", lens((150, 560), -5, 700, 200), "lightgreen", label="Pod inside")
    t.region("stalk", band([(860, 520), (940, 440)], 30), "green", label="Stalk")
    for i, x in enumerate((300, 500, 700)):
        t.region(f"pea_{i + 1}", circle(x, 550 - (x - 500) * 0.08, 90), "green", label=f"Pea {i + 1}")
        y = 550 - (x - 500) * 0.08
        t.eye(x - 30, y - 10, 10)
        t.eye(x + 30, y - 10, 10)
        t.smile(x, y + 25, 34, 12, 6)
    return t


def bento_box():
    t = Template("bento_box", "Bento Box", CAT)
    t.region("box", rect(100, 180, 800, 640, 40), "red", label="Box")
    t.region("rice_part", rect(140, 220, 360, 560, 20), "white", label="Rice")
    t.region("salad", rect(540, 220, 320, 260, 20), "lightgreen", label="Salad")
    t.region("fruit", rect(540, 520, 320, 260, 20), "yellow", label="Fruit corner")
    t.region("bear", union(circle(320, 500, 110), circle(240, 400, 44), circle(400, 400, 44)), "brown", label="Rice bear")
    t.region("strawberries", union(*[poly([(x - 40, 620), (x + 40, 620), (x, 720)], 20) for x in (620, 780)]), "red", label="Strawberries")
    t.region("tomatoes", union(circle(620, 340, 50), circle(780, 360, 50)), "red", label="Cherry tomatoes")
    t.eye(290, 490, 11)
    t.eye(350, 490, 11)
    t.smile(320, 530, 40, 14, 7)
    return t


def steamed_bun():
    t = Template("steamed_bun", "Steamed Bun", CAT)
    _plate(t, 860, "skyblue")
    t.region("bun", union(ellipse(500, 640, 300, 220).intersection(rect(180, 400, 640, 400)), rect(200, 640, 600, 160, 60)), "white", label="Bun")
    t.region("swirl", circle(500, 440, 50), "pink", label="Top swirl")
    _cheeks(t, 500, 700, 140, 34)
    face(t, 500, 650, 1.1)
    t.region("steam", union(band([(380, 340), (360, 250), (390, 170)], 30), band([(620, 340), (640, 250), (610, 170)], 30)), "skyblue", label="Steam")
    return t


def pudding_cup():
    t = Template("pudding_cup", "Wobbly Pudding", CAT)
    _plate(t, 860, "pink")
    t.region("pudding", poly([(260, 820), (740, 820), (660, 420), (340, 420)], 50), "yellow", label="Pudding")
    t.region("caramel", wavy(500, 420, 170, 0.06, 8, ry=60).union(rect(330, 400, 340, 70, 30)), "brown", label="Caramel")
    t.region("cream", union(circle(500, 330, 60), circle(450, 360, 50), circle(550, 360, 50)), "white", label="Cream")
    t.region("cherry", circle(500, 260, 40), "red")
    _cheeks(t, 500, 670, 100, 28)
    face(t, 500, 630, 0.9)
    return t


def macaron_stack():
    t = Template("macaron_stack", "Macaron Tower", CAT)
    for i, (y, c, f) in enumerate([(760, "pink", "white"), (520, "lightgreen", "white"), (290, "purple", "yellow")]):
        t.region(f"bottom_{i + 1}", ellipse(500, y + 50, 230, 60), c, label=f"Macaron {i + 1} bottom")
        t.region(f"filling_{i + 1}", rect(290, y - 10, 420, 50, 25), f, label=f"Filling {i + 1}")
        t.region(f"top_{i + 1}", ellipse(500, y - 50, 230, 80), c, label=f"Macaron {i + 1} top")
        t.eye(450, y - 50, 11)
        t.eye(550, y - 50, 11)
        t.smile(500, y - 20, 40, 14, 6)
    return t


def fruit_kebab():
    t = Template("fruit_kebab", "Fruit Stick", CAT)
    t.region("stick", rotated(rect(60, 485, 880, 30, 15), -20, (500, 500)), "brown", label="Stick")
    items = [(220, 600, "red", "strawberry"), (390, 540, "orange", "melon"), (560, 480, "lightgreen", "grape"), (740, 410, "yellow", "pineapple")]
    for i, (x, y, c, n) in enumerate(items):
        shape = circle(x, y, 90) if n in ("grape", "melon") else rect(x - 85, y - 85, 170, 170, 30)
        if n == "strawberry":
            shape = poly([(x - 90, y - 70), (x + 90, y - 70), (x, y + 110)], 50)
        t.region(f"fruit_{i + 1}", shape, c, label=n.title())
        t.eye(x - 28, y - 10, 10)
        t.eye(x + 28, y - 10, 10)
        t.smile(x, y + 22, 30, 10, 6)
    t.region("leaves", union(lens((220, 520), -120, 90, 40), lens((220, 520), -60, 90, 40)), "green", label="Strawberry leaves")
    return t


def berry_tart():
    t = Template("berry_tart", "Berry Tart", CAT)
    t.region("plate", ellipse(500, 760, 420, 110), "skyblue")
    t.region("crust", union(ellipse(500, 560, 340, 110), rect(160, 560, 680, 160, 20), ellipse(500, 720, 340, 70)), "orange", label="Crust")
    t.region("cream", ellipse(500, 560, 300, 90), "yellow", label="Custard")
    t.region("berries", union(*[circle(x, y, 40) for x, y in [(330, 540), (420, 500), (580, 500), (670, 540), (500, 600)]]), "purple", label="Berries")
    t.region("strawberry", poly([(440, 470), (560, 470), (500, 380)], 30).union(circle(500, 470, 60)), "red", label="Strawberry")
    _cheeks(t, 500, 670, 160, 26)
    t.eye(420, 640, 12)
    t.eye(580, 640, 12)
    t.smile(500, 670, 50, 16, 7)
    return t


def boba_tea():
    t = Template("boba_tea", "Bubble Tea", CAT)
    cup = poly([(280, 300), (720, 300), (660, 900), (340, 900)], 40)
    t.region("cup", cup, "white", label="Cup")
    t.region("tea", cup.intersection(rect(0, 420, 1000, 600)), "orange", label="Tea")
    t.region("pearls", union(*[circle(x, y, 30) for x, y in [(390, 840), (460, 820), (540, 840), (610, 820), (430, 770), (570, 770)]]), "black",
             label="Bubbles")
    t.region("lid", ellipse(500, 300, 240, 50), "pink", label="Lid")
    t.region("straw", rotated(rect(540, 80, 50, 280, 25), 15, (560, 300)), "purple", label="Straw")
    _cheeks(t, 500, 600, 110, 28)
    face(t, 500, 560, 0.9)
    return t


def cherry_twins():
    t = Template("cherry_twins", "Cherry Twins", CAT)
    t.region("stems", union(band([(330, 520), (440, 260), (520, 160)], 26), band([(670, 520), (580, 260), (520, 160)], 26)), "green", label="Stems")
    t.region("leaf", lens((520, 170), -20, 220, 90), "green", label="Leaf")
    for i, x in enumerate((320, 680)):
        t.region(f"cherry_{i + 1}", union(circle(x - 50, 640, 160), circle(x + 50, 640, 160)), "red", label=f"Cherry {i + 1}")
        t.region(f"shine_{i + 1}", ellipse(x - 90, 560, 30, 46), "white", label=f"Shine {i + 1}")
        t.eye(x - 40, 640, 13)
        t.eye(x + 40, 640, 13)
        t.smile(x, 680, 50, 16, 7)
    return t


def fries_box():
    t = Template("fries_box", "Happy Fries", CAT)
    t.region("fries", union(*[rotated(rect(x, 160, 60, 420, 20), a, (x + 30, 560)) for x, a in [(300, -12), (380, -5), (460, 0), (540, 4), (620, 10)]]),
             "yellow", label="Fries")
    t.region("box", poly([(240, 440), (760, 440), (700, 900), (300, 900)], 30), "red", label="Box")
    t.region("heart", union(circle(470, 740, 40), circle(530, 740, 40), poly([(432, 752), (568, 752), (500, 830)], 6)), "white", label="Heart")
    _cheeks(t, 500, 640, 140, 28, "pink")
    face(t, 500, 600, 0.9)
    t.region("ketchup", ellipse(840, 860, 100, 50), "red", label="Ketchup dip")
    return t


def mochi_trio():
    t = Template("mochi_trio", "Mochi Friends", CAT)
    _plate(t, 820, "lightgreen")
    for i, (x, c) in enumerate([(260, "pink"), (500, "white"), (740, "lightgreen")]):
        t.region(f"mochi_{i + 1}", ellipse(x, 680, 130, 110), c, label=f"Mochi {i + 1}")
        t.region(f"blush_{i + 1}", union(circle(x - 70, 700, 20), circle(x + 70, 700, 20)), "pink" if c != "pink" else "red", label=f"Cheeks {i + 1}")
        t.eye(x - 40, 670, 11)
        t.eye(x + 40, 670, 11)
        t.smile(x, 700, 36, 12, 6)
    t.region("hearts", union(*[union(circle(x - 18, 400, 22), circle(x + 18, 400, 22), poly([(x - 38, 408), (x + 38, 408), (x, 450)], 4)) for x in (380, 620)]),
             "red", label="Hearts")
    return t


def boiled_egg():
    t = Template("boiled_egg", "Egg Friend", CAT)
    t.region("cup", union(poly([(320, 620), (680, 620), (620, 820), (380, 820)], 30), rect(340, 820, 320, 60, 20)), "blue", label="Egg cup")
    t.region("egg", ellipse(500, 460, 210, 270), "white", label="Egg")
    t.region("yolk_hat", ellipse(500, 460, 210, 270).intersection(wavy(500, 160, 240, 0.08, 10, ry=170)), "yellow", label="Yolk top")
    _cheeks(t, 500, 520, 110, 26)
    face(t, 500, 480, 0.9)
    t.region("toast", union(rect(760, 560, 100, 280, 20), rect(120, 560, 100, 280, 20)), "orange", label="Toast soldiers")
    return t


def blueberry_bunch():
    t = Template("blueberry_bunch", "Blueberry Bunch", CAT)
    t.region("leaves", union(lens((500, 260), -150, 220, 90), lens((500, 260), -30, 220, 90)), "green", label="Leaves")
    for i, (x, y, r) in enumerate([(380, 420, 130), (620, 420, 130), (500, 640, 150), (290, 680, 110), (710, 680, 110)]):
        t.region(f"berry_{i + 1}", circle(x, y, r), "blue", label=f"Blueberry {i + 1}")
        t.eye(x - r * 0.3, y - r * 0.05, 10)
        t.eye(x + r * 0.3, y - r * 0.05, 10)
        t.smile(x, y + r * 0.25, r * 0.35, 12, 6)
    return t


def spring_roll():
    t = Template("spring_roll", "Spring Rolls", CAT)
    _plate(t, 800, "white")
    for i, y in enumerate((520, 680)):
        t.region(f"roll_{i + 1}", rotated(rect(220, y - 80, 560, 160, 80), -8 if i else 8, (500, y)), "orange", label=f"Spring roll {i + 1}")
        t.eye(440, y - 20, 11)
        t.eye(520, y - 20, 11)
        t.smile(480, y + 20, 40, 14, 6)
    t.region("dip", union(ellipse(820, 400, 110, 50), rect(710, 400, 220, 80, 30)), "red", label="Dipping sauce")
    t.region("leaf", lens((140, 420), -30, 200, 80), "green", label="Herb leaf")
    return t


def tofu_cube():
    t = Template("tofu_cube", "Tofu Cube", CAT)
    t.region("bowl", ellipse(500, 760, 380, 160).intersection(rect(100, 700, 800, 300)), "skyblue", label="Bowl")
    t.region("soup", ellipse(500, 700, 380, 70), "orange", label="Soup")
    t.region("tofu", rect(300, 300, 400, 380, 50), "white", label="Tofu")
    t.region("tofu_top", poly([(320, 300), (680, 300), (620, 220), (380, 220)], 20), "white", label="Tofu top")
    _cheeks(t, 500, 520, 120, 28)
    face(t, 500, 480, 1.0)
    return t


def happy_burrito():
    t = Template("happy_burrito", "Happy Burrito", CAT)
    t.region("filling", union(circle(380, 260, 60), circle(470, 230, 60), circle(560, 250, 60), circle(640, 280, 50)), "red", label="Filling")
    t.region("lettuce", wavy(500, 320, 200, 0.12, 10, ry=60), "lightgreen", label="Lettuce")
    t.region("wrap", rect(280, 300, 440, 600, 120), "yellow", label="Wrap")
    t.region("fold", poly([(280, 640), (720, 560), (720, 780), (280, 860)], 60).intersection(rect(280, 300, 440, 600, 120)), "orange", label="Wrap fold")
    _cheeks(t, 500, 500, 120, 30)
    face(t, 500, 460, 1.0)
    return t


def yogurt_pot():
    t = Template("yogurt_pot", "Yogurt Pot", CAT)
    t.region("pot", poly([(260, 340), (740, 340), (680, 880), (320, 880)], 40), "white", label="Pot")
    t.region("label", poly([(290, 600), (710, 600), (690, 780), (310, 780)], 10), "pink", label="Label")
    t.region("strawberry", union(poly([(440, 640), (560, 640), (500, 750)], 20), circle(500, 650, 50)), "red", label="Strawberry")
    t.region("lid", ellipse(500, 340, 260, 60), "skyblue", label="Lid")
    t.region("spoon", union(rotated(rect(720, 100, 40, 320, 20), 20, (740, 300)), ellipse(810, 110, 60, 80)), "grey", label="Spoon")
    face(t, 500, 470, 0.9)
    return t


def pepper_pals():
    t = Template("pepper_pals", "Pepper Pals", CAT)
    for i, (x, c) in enumerate([(280, "red"), (720, "yellow")]):
        t.region(f"stem_{i + 1}", union(rect(x - 20, 220, 40, 120, 16), ellipse(x, 340, 90, 30)), "green", label=f"Stem {i + 1}")
        t.region(f"pepper_{i + 1}", union(ellipse(x - 70, 560, 110, 230), ellipse(x + 70, 560, 110, 230), ellipse(x, 560, 110, 240)), c,
                 label=f"Pepper {i + 1}")
        t.eye(x - 40, 520, 12)
        t.eye(x + 40, 520, 12)
        t.smile(x, 570, 50, 16, 7)
    t.region("table", rect(-20, 840, 1040, 200), "brown")
    return t


def happy_radish():
    t = Template("happy_radish", "Happy Radish", CAT)
    t.region("leaves", union(lens((500, 340), -130, 280, 110), lens((500, 340), -90, 300, 110), lens((500, 340), -50, 280, 110)), "green", label="Leaves")
    t.region("radish", union(circle(500, 560, 230), poly([(420, 740), (580, 740), (500, 960)], 20)), "pink", label="Radish")
    t.region("tip", poly([(440, 780), (560, 780), (500, 960)], 20), "white", label="Root tip")
    _cheeks(t, 500, 590, 120, 30, "red")
    face(t, 500, 550, 1.0)
    return t


def fortune_cookie():
    t = Template("fortune_cookie", "Fortune Cookie", CAT)
    _plate(t, 640, "red")
    t.region("cookie", union(ellipse(500, 560, 330, 200).intersection(rect(160, 340, 680, 220)), lens((170, 560), 0, 660, 160)), "yellow",
             label="Cookie")
    t.region("paper", rotated(rect(620, 520, 300, 70, 10), -15, (700, 560)), "white", label="Fortune paper")
    t.region("heart", union(circle(800, 520, 18), circle(830, 520, 18), poly([(783, 525), (847, 525), (815, 560)], 4)).buffer(6), "red", label="Heart")
    _cheeks(t, 470, 500, 110, 28, "orange")
    face(t, 470, 460, 0.9)
    return t


def jelly_beans():
    t = Template("jelly_beans", "Jelly Bean Jar", CAT)
    jar = rect(240, 300, 520, 600, 80)
    t.region("jar", jar, "skyblue", label="Jar")
    t.region("lid", rect(280, 200, 440, 110, 30), "pink", label="Lid")
    colours = ["red", "yellow", "green", "orange", "purple", "pink"]
    for i, c in enumerate(colours):
        beans = [rotated(ellipse(300 + ((k * 97 + i * 61) % 380), 500 + ((k * 53 + i * 89) % 360), 40, 26), (k * 40 + i * 25) % 180,
                         (300 + ((k * 97 + i * 61) % 380), 500 + ((k * 53 + i * 89) % 360))) for k in range(2)]
        t.region(f"beans_{i + 1}", union(*beans), c, label=f"Jelly beans {i + 1}")
    t.region("label", rect(360, 340, 280, 120, 20), "white", label="Label")
    t.eye(460, 390, 11)
    t.eye(540, 390, 11)
    t.smile(500, 420, 40, 14, 6)
    return t


def dragon_fruit():
    t = Template("dragon_fruit", "Dragon Fruit", CAT)
    t.region("scales", union(*[lens((500 + 260 * math.cos(math.radians(a)), 560 + 300 * math.sin(math.radians(a))), a, 140, 70) for a in range(0, 360, 45)]),
             "green", label="Leafy tips")
    t.region("skin", ellipse(500, 560, 280, 320), "pink", label="Skin")
    t.region("flesh", ellipse(500, 560, 220, 260), "white", label="Fruit")
    t.region("seeds", union(*[ellipse(500 + dx, 560 + dy, 10, 14).buffer(4) for dx, dy in [(-120, -160), (120, -160), (-150, 60), (150, 60), (-80, 190),
                                                                                           (80, 190), (0, -200)]]), "black", label="Seeds")
    _cheeks(t, 500, 590, 110, 28)
    face(t, 500, 550, 1.0)
    return t


TEMPLATES = [
    happy_avocado, sushi_roll, dumplings, rice_ball, pineapple_pal, kiwi_slice, mango_smile, coconut_friend, pea_pod_family, bento_box,
    steamed_bun, pudding_cup, macaron_stack, fruit_kebab, berry_tart, boba_tea, cherry_twins, fries_box, mochi_trio, boiled_egg,
    blueberry_bunch, spring_roll, tofu_cube, happy_burrito, yogurt_pot, pepper_pals, happy_radish, fortune_cookie, jelly_beans, dragon_fruit,
]
