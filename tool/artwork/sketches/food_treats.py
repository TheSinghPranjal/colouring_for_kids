"""Yummy Treats: thirty foods and sweets."""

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
from sketches.kit import clipped_lines, face, hbands, seed, sectors, vbands, wave_strip, wavy

CAT = "food_treats"


def cupcake():
    t = Template("cupcake", "Cupcake", CAT)
    wrapper = poly([(290, 600), (710, 600), (650, 890), (350, 890)], 16)
    left = poly([(200, 560), (430, 560), (450, 920), (200, 920)])
    right = poly([(570, 560), (800, 560), (800, 920), (550, 920)])
    t.region("wrapper_left", wrapper.intersection(left), "pink", label="Wrapper left")
    t.region("wrapper_middle", wrapper.difference(left).difference(right), "white", label="Wrapper middle")
    t.region("wrapper_right", wrapper.intersection(right), "pink", label="Wrapper right")
    t.region("frosting_bottom", ellipse(500, 580, 250, 85), "skyblue", label="Bottom frosting")
    t.region("frosting_middle", ellipse(500, 480, 195, 80), "skyblue", label="Middle frosting")
    t.region("frosting_top", ellipse(500, 395, 130, 70), "skyblue", label="Top frosting")
    t.region("cherry", circle(510, 290, 58), "red")
    for i, (x, y, a) in enumerate([(380, 470, 30), (610, 460, -30), (470, 395, 70)]):
        t.region(f"sprinkle_{i + 1}", band([(x - 34 * math.cos(math.radians(a)), y - 34 * math.sin(math.radians(a))),
                                           (x + 34 * math.cos(math.radians(a)), y + 34 * math.sin(math.radians(a)))], 30),
                 ["yellow", "pink", "green"][i], label=f"Sprinkle {i + 1}")
    t.line([(520, 235), (540, 190), (580, 165)], 10)
    face(t, 500, 720, 1.1)
    return t


def ice_cream_cone():
    t = Template("ice_cream_cone", "Ice Cream Cone", CAT)
    cone = poly([(330, 500), (670, 500), (500, 930)], 22)
    t.region("cone", cone, "orange")
    clipped_lines(t, cone, [((300 + 90 * k, 480), (300 + 90 * k + 300, 960)) for k in range(-3, 4)]
                  + [((700 - 90 * k, 480), (700 - 90 * k - 300, 960)) for k in range(-3, 4)], width=8)
    drip = union(circle(500, 420, 175), *[circle(350 + 60 * k, 505, 36) for k in range(6)])
    t.region("scoop_bottom", drip, "pink", label="Bottom scoop")
    t.region("scoop_top", circle(500, 255, 140), "yellow", label="Top scoop")
    t.region("cherry", circle(500, 105, 50), "red")
    for i, (x, y, a) in enumerate([(430, 230, 20), (560, 210, -40), (520, 300, 60)]):
        t.region(f"sprinkle_{i + 1}", band([(x - 30 * math.cos(math.radians(a)), y - 30 * math.sin(math.radians(a))),
                                           (x + 30 * math.cos(math.radians(a)), y + 30 * math.sin(math.radians(a)))], 28),
                 ["blue", "green", "red"][i], label=f"Sprinkle {i + 1}")
    face(t, 500, 410, 1.1)
    return t


def pizza():
    t = Template("pizza", "Pizza", CAT)
    t.region("cheese", poly([(215, 250), (785, 250), (500, 910)], 24), "yellow")
    t.region("crust", rect(180, 160, 640, 130, 65), "orange")
    for i, (x, y, r) in enumerate([(400, 390, 58), (600, 400, 55), (500, 560, 52), (500, 730, 38)]):
        t.region(f"pepperoni_{i + 1}", circle(x, y, r), "red", label=f"Pepperoni {i + 1}")
    t.region("pepper_1", lens((330, 300), 30, 110, 50).intersection(poly([(215, 250), (785, 250), (500, 910)]).buffer(-20)),
             "green", label="Pepper 1")
    t.region("pepper_2", lens((590, 520), 60, 110, 50), "green", label="Pepper 2")
    t.region("pepper_3", lens((420, 640), -40, 100, 46), "green", label="Pepper 3")
    return t


def donut():
    t = Template("donut", "Donut", CAT)
    t.region("dough", annulus(500, 500, 340, 115), "orange")
    t.region("icing", wavy(500, 500, 285, 0.07, 9).difference(circle(500, 500, 140)), "pink")
    for i in range(7):
        a = math.radians(i * 360 / 7 + 10)
        x, y = 500 + 215 * math.cos(a), 500 + 215 * math.sin(a)
        d = a + math.radians(50 + 40 * (i % 2))
        t.region(f"sprinkle_{i + 1}", band([(x - 34 * math.cos(d), y - 34 * math.sin(d)), (x + 34 * math.cos(d), y + 34 * math.sin(d))], 30),
                 ["yellow", "blue", "green", "white", "purple", "yellow", "skyblue"][i], label=f"Sprinkle {i + 1}")
    return t


def cookie():
    t = Template("cookie", "Cookie", CAT)
    t.region("cookie", circle(500, 510, 340).difference(circle(830, 250, 140)), "orange")
    for i, (x, y) in enumerate([(330, 340), (520, 260), (300, 560), (690, 480), (420, 760), (640, 700)]):
        t.region(f"chip_{i + 1}", blob([(x - 40, y), (x - 10, y - 38), (x + 38, y - 18), (x + 34, y + 30), (x - 16, y + 36)]),
                 "brown", label=f"Chocolate chip {i + 1}")
    face(t, 500, 470, 1.2)
    return t


def lollipop():
    t = Template("lollipop", "Lollipop", CAT)
    t.region("stick", rect(470, 560, 60, 380, 24), "white")
    for i, s in enumerate(sectors(500, 360, 270, 6)):
        t.region(f"stripe_{i + 1}", s, ["red", "white", "yellow", "white", "skyblue", "white"][i], label=f"Stripe {i + 1}")
    t.region("middle", circle(500, 360, 75), "pink")
    t.region("bow_left", lens((500, 690), 160, 150, 90), "purple", label="Bow left")
    t.region("bow_right", lens((500, 690), 20, 150, 90), "purple", label="Bow right")
    t.region("knot", circle(500, 690, 38), "purple")
    return t


def sandwich():
    t = Template("sandwich", "Sandwich", CAT)
    t.region("bread_bottom", rect(200, 660, 600, 130, 45), "peach", label="Bottom bread")
    t.region("ham", wave_strip(190, 810, 610, 680, 10, 6), "pink")
    cheese = union(rect(215, 555, 570, 70, 12), *[poly([(x - 45, 610), (x + 45, 610), (x, 690)], 10) for x in (300, 500, 700)])
    t.region("cheese", cheese, "yellow")
    t.region("lettuce", wave_strip(180, 820, 505, 565, 14, 9), "green")
    t.region("tomato_left", rect(240, 455, 240, 70, 30), "red", label="Left tomato")
    t.region("tomato_right", rect(520, 455, 240, 70, 30), "red", label="Right tomato")
    t.region("bread_top", rect(200, 240, 600, 230, 90), "peach", label="Top bread")
    face(t, 500, 330, 1.2)
    return t


def burger():
    t = Template("burger", "Burger", CAT)
    t.region("bun_bottom", rect(220, 710, 560, 120, 55), "orange", label="Bottom bun")
    t.region("patty", rect(195, 615, 610, 115, 55), "brown")
    cheese = union(rect(210, 585, 580, 55, 10), poly([(270, 620), (360, 620), (315, 700)], 10), poly([(560, 620), (650, 620), (605, 705)], 10))
    t.region("cheese", cheese, "yellow")
    t.region("lettuce", wave_strip(185, 815, 540, 600, 14, 10), "green")
    t.region("tomato", rect(240, 495, 520, 65, 30), "red")
    bun = union(ellipse(500, 480, 310, 250).intersection(halfplane_above(480)), rect(190, 440, 620, 75, 35))
    t.region("bun_top", bun, "orange", label="Top bun")
    for x, y, a in [(360, 330, 20), (470, 280, -10), (600, 310, 30), (660, 400, -20), (330, 420, 10)]:
        seed(t, x, y, 16, 9, a)
    face(t, 500, 390, 1.1)
    return t


def hot_dog():
    t = Template("hot_dog", "Hot Dog", CAT)
    t.region("bun_back", rect(150, 400, 700, 220, 110), "orange", label="Back of bun")
    t.region("sausage", rect(100, 450, 800, 120, 60), "red")
    pts = [(170 + 55 * k, 495 + (25 if k % 2 else -10)) for k in range(13)]
    t.region("mustard", band(pts, 26), "yellow")
    t.region("bun_front", rect(150, 520, 700, 200, 100), "orange", label="Front of bun")
    t.region("napkin", poly([(260, 700), (740, 700), (680, 850), (320, 850)], 20), "white")
    face(t, 500, 590, 1.0)
    return t


def taco():
    t = Template("taco", "Taco", CAT)
    t.region("lettuce", wave_strip(180, 820, 330, 420, 22, 9).union(circle(250, 400, 50)).union(circle(750, 400, 50)), "green")
    for i, x in enumerate((340, 500, 660)):
        t.region(f"tomato_{i + 1}", circle(x, 330, 58), "red", label=f"Tomato {i + 1}")
    t.region("cheese_1", lens((400, 300), -60, 120, 46), "yellow", label="Cheese 1")
    t.region("cheese_2", lens((585, 290), -120, 120, 46), "yellow", label="Cheese 2")
    t.region("shell", circle(500, 420, 360).intersection(halfplane_below(420)), "orange")
    face(t, 500, 560, 1.2)
    return t


def pancakes():
    t = Template("pancakes", "Pancakes", CAT)
    t.region("plate", ellipse(500, 810, 390, 95), "white")
    t.region("pancake_bottom", rect(210, 650, 580, 115, 57), "peach", label="Bottom pancake")
    t.region("pancake_middle", rect(230, 545, 540, 115, 57), "peach", label="Middle pancake")
    t.region("pancake_top", rect(220, 440, 560, 115, 57), "peach", label="Top pancake")
    syrup = union(ellipse(500, 455, 230, 45), band([(330, 460), (330, 600)], 46), band([(640, 460), (640, 650)], 46),
                  band([(500, 470), (500, 540)], 40))
    t.region("syrup", syrup, "brown")
    t.region("butter", rect(445, 370, 110, 70, 14), "yellow")
    face(t, 500, 590, 0.9)
    return t


def waffle():
    t = Template("waffle", "Waffle", CAT)
    t.region("waffle", rect(190, 190, 620, 620, 90), "orange")
    for r in range(3):
        for c in range(3):
            t.region(f"square_{r * 3 + c + 1}", rect(250 + c * 175, 250 + r * 175, 150, 150, 18), "yellow",
                     label=f"Square {r * 3 + c + 1}")
    t.region("strawberry", union(circle(760, 760, 90), poly([(670, 790), (850, 790), (760, 930)], 30)), "red")
    t.region("leaf", union(lens((760, 690), -40, 90, 40), lens((760, 690), -140, 90, 40)), "green")
    return t


def popcorn():
    t = Template("popcorn", "Popcorn", CAT)
    for i, (x, y) in enumerate([(330, 400), (450, 360), (580, 370), (680, 410), (390, 270), (530, 240), (630, 290)]):
        t.region(f"kernel_{i + 1}", circle(x, y, 82), "white", label=f"Popcorn {i + 1}")
    box_ = poly([(290, 420), (710, 420), (650, 910), (350, 910)], 14)
    for i, part in enumerate(vbands(box_, [395, 465, 535, 605])):
        t.region(f"stripe_{i + 1}", part, "red" if i % 2 == 0 else "white", label=f"Box stripe {i + 1}")
    face(t, 500, 620, 1.0)
    return t


def candy():
    t = Template("candy", "Candy", CAT)
    t.region("wrapper_left", poly([(330, 500), (120, 340), (160, 500), (120, 660)], 30), "purple", label="Left wrapper")
    t.region("wrapper_right", poly([(670, 500), (880, 340), (840, 500), (880, 660)], 30), "purple", label="Right wrapper")
    sweet = ellipse(500, 500, 220, 165)
    t.region("candy", sweet, "pink")
    t.region("stripe_1", band([(330, 640), (470, 340)], 70, smooth=False).intersection(sweet), "white", label="Stripe 1")
    t.region("stripe_2", band([(530, 660), (670, 360)], 70, smooth=False).intersection(sweet), "white", label="Stripe 2")
    face(t, 500, 470, 0.9)
    return t


def muffin():
    t = Template("muffin", "Muffin", CAT)
    liner = poly([(280, 560), (720, 560), (660, 880), (340, 880)], 16)
    t.region("liner", liner, "skyblue")
    clipped_lines(t, liner, [((x, 540), (500 + (x - 500) * 0.8, 900)) for x in (370, 430, 570, 630)], width=8)
    t.region("top", union(ellipse(500, 500, 270, 140), circle(500, 410, 160)), "orange", label="Muffin top")
    for i, (x, y) in enumerate([(380, 480), (500, 330), (620, 470), (440, 580), (600, 590)]):
        t.region(f"berry_{i + 1}", circle(x, y, 40), "purple", label=f"Blueberry {i + 1}")
    face(t, 500, 700, 1.0)
    return t


def pretzel():
    t = Template("pretzel", "Pretzel", CAT)
    first = [(360, 820), (440, 660), (560, 520), (700, 400), (730, 270), (620, 190), (500, 270)]
    second = [(500, 270), (380, 190), (270, 270), (300, 400), (440, 520), (560, 660), (640, 820)]
    t.region("right_side", band(second, 90), "brown", label="Right side")
    t.region("left_side", band(first, 90), "brown", label="Left side")
    for i, (x, y) in enumerate([(300, 300), (700, 300), (450, 615), (370, 770)]):
        t.region(f"salt_{i + 1}", rect(x - 28, y - 28, 56, 56, 6), "white", label=f"Salt {i + 1}")
    return t


def croissant():
    t = Template("croissant", "Croissant", CAT)
    # Five puffy segments along an arch: the ends first, the middle on top.
    parts = [(200, 75, 95, "left_tip"), (340, 75, 95, "right_tip"), (232, 105, 120, "left_middle"),
             (308, 105, 120, "right_middle"), (270, 150, 135, "middle")]
    for a, radial, along, rid in parts:
        x = 500 + 300 * math.cos(math.radians(a))
        y = 820 + 300 * math.sin(math.radians(a))
        t.region(rid, ellipse(x, y, radial, along, a), "orange")
    face(t, 500, 510, 1.1)
    return t


def cheese():
    t = Template("cheese", "Cheese", CAT)
    t.region("top", poly([(170, 470), (830, 470), (830, 260)], 16), "yellow", label="Top")
    front = rect(170, 470, 660, 330, 18)
    t.region("front", front, "yellow")
    for i, (x, y, r) in enumerate([(290, 560, 55), (720, 720, 60), (680, 540, 42), (300, 730, 40)]):
        t.region(f"hole_{i + 1}", circle(x, y, r), "orange", label=f"Hole {i + 1}")
    t.region("top_hole", ellipse(720, 410, 55, 30), "orange", label="Top hole")
    face(t, 490, 610, 1.2)
    return t


def fried_egg():
    t = Template("fried_egg", "Fried Egg", CAT)
    t.region("handle", rect(700, 450, 290, 90, 40), "black")
    t.region("pan", circle(450, 500, 380), "grey")
    t.region("pan_inside", circle(450, 500, 330), "grey", label="Inside of pan")
    t.region("egg_white", blob([(250, 420), (380, 260), (560, 280), (660, 420), (640, 620), (470, 720), (280, 650)]), "white",
             label="Egg white")
    t.region("yolk", circle(460, 480, 120), "yellow")
    face(t, 460, 465, 1.0)
    return t


def juice_box():
    t = Template("juice_box", "Juice Box", CAT)
    t.region("straw", band([(560, 260), (620, 90), (700, 60)], 34), "pink")
    t.region("side", poly([(640, 300), (740, 240), (740, 800), (640, 860)]), "orange", label="Side")
    t.region("top", poly([(320, 300), (420, 240), (740, 240), (640, 300)]), "orange", label="Top")
    t.region("front", rect(320, 300, 320, 560), "orange")
    t.region("label", circle(480, 520, 125), "white")
    t.region("fruit", circle(480, 540, 75), "orange")
    t.region("leaf", lens((485, 465), -60, 80, 40), "green")
    face(t, 480, 730, 0.9)
    return t


def milkshake():
    t = Template("milkshake", "Milkshake", CAT)
    t.region("straw", band([(560, 400), (650, 160), (760, 110)], 44), "red")
    glass = poly([(320, 400), (680, 400), (610, 900), (390, 900)], 20)
    t.region("glass", glass.intersection(halfplane_above(470)), "skyblue", label="Glass top")
    t.region("shake", glass.intersection(halfplane_below(470)), "pink")
    t.region("stripe", band([(330, 760), (670, 760)], 50, smooth=False).intersection(glass), "white")
    t.region("cream", union(*[circle(x, y, r) for x, y, r in [(360, 400, 70), (450, 370, 85), (560, 375, 80), (640, 405, 65)]]),
             "white")
    t.region("cherry", circle(500, 260, 55), "red")
    t.line([(510, 205), (530, 160), (570, 140)], 10)
    face(t, 500, 590, 1.0)
    return t


def cereal_bowl():
    t = Template("cereal_bowl", "Cereal Bowl", CAT)
    t.region("spoon_handle", band([(600, 520), (800, 230)], 50), "grey", label="Spoon handle")
    t.region("milk", ellipse(500, 520, 320, 70), "white")
    for i, x in enumerate((290, 400, 510, 620, 720)):
        t.region(f"cereal_{i + 1}", circle(x, 505 - (i % 2) * 25, 52), ["orange", "yellow", "red", "green", "purple"][i],
                 label=f"Cereal {i + 1}")
        t.dot(x, 505 - (i % 2) * 25, 16, "#FFFFFF")
    t.region("bowl", circle(500, 520, 340).intersection(halfplane_below(540)), "skyblue")
    t.region("base", rect(380, 840, 240, 60, 25), "skyblue")
    face(t, 500, 660, 1.1)
    return t


def soup_bowl():
    t = Template("soup_bowl", "Soup", CAT)
    t.region("base", rect(370, 820, 260, 70, 25), "red")
    t.region("soup", ellipse(500, 470, 340, 80), "orange")
    for i, (x, y) in enumerate([(330, 460), (520, 440), (650, 480)]):
        t.region(f"carrot_{i + 1}", ellipse(x, y, 52, 32), "orange", label=f"Carrot {i + 1}")
    for i, (x, y) in enumerate([(420, 485), (750, 460)]):
        t.region(f"pea_{i + 1}", circle(x, y, 30), "green", label=f"Pea {i + 1}")
    t.region("bowl", circle(500, 470, 360).intersection(halfplane_below(500)), "red")
    t.region("stripe", band([(150, 620), (850, 620)], 50, smooth=False).intersection(circle(500, 470, 360)), "white")
    for x in (380, 500, 620):
        t.line([(x, 360), (x - 25, 300), (x + 20, 240), (x - 10, 180)], 10)
    face(t, 500, 710, 0.9)
    return t


def noodles():
    t = Template("noodles", "Noodles", CAT)
    t.region("chopstick_1", band([(560, 430), (700, 90)], 34, smooth=False), "brown", label="Chopstick 1")
    t.region("chopstick_2", band([(610, 440), (800, 140)], 34, smooth=False), "brown", label="Chopstick 2")
    t.region("noodles", union(ellipse(500, 420, 210, 90), circle(420, 380, 80), circle(560, 370, 80)), "yellow")
    for k in range(5):
        x = 360 + 65 * k
        t.line([(x, 470), (x - 20, 420), (x + 15, 370), (x - 5, 330)], 9)
    t.region("flap_left", poly([(250, 420), (330, 300), (420, 460)], 14), "white", label="Left flap")
    t.region("flap_right", poly([(750, 420), (670, 300), (580, 460)], 14), "white", label="Right flap")
    t.region("box", poly([(240, 440), (760, 440), (680, 900), (320, 900)], 18), "white")
    t.region("sticker", circle(500, 650, 100), "red")
    face(t, 500, 630, 0.9)
    return t


def honey_pot():
    t = Template("honey_pot", "Honey Pot", CAT)
    t.region("dipper_stick", band([(560, 330), (760, 90)], 34, smooth=False), "brown", label="Dipper stick")
    t.region("pot", union(ellipse(500, 620, 290, 260), rect(300, 300, 400, 120, 40)), "orange")
    t.region("rim", rect(270, 270, 460, 90, 45), "brown")
    t.region("honey", union(ellipse(500, 300, 200, 50), band([(380, 300), (380, 440)], 50), band([(600, 300), (600, 470)], 54),
                            circle(380, 445, 34), circle(600, 480, 36)), "yellow")
    t.region("dipper", union(ellipse(560, 300, 60, 75, 40), ellipse(560, 300, 70, 30, 40)), "yellow", label="Dipper")
    t.region("label", rect(340, 560, 320, 200, 50), "white")
    face(t, 500, 640, 1.0)
    return t


def toast():
    t = Template("toast", "Toast", CAT)
    t.region("plate", ellipse(500, 860, 370, 80), "white")
    shape = union(rect(230, 330, 540, 500, 60), circle(330, 330, 120), circle(670, 330, 120), rect(330, 230, 340, 160))
    t.region("crust", shape, "brown")
    t.region("bread", shape.buffer(-45), "peach")
    t.region("jam", blob([(300, 600), (360, 540), (460, 570), (520, 620), (460, 720), (360, 700)]), "red")
    t.region("butter", rect(560, 520, 140, 110, 20), "yellow")
    face(t, 500, 420, 1.1)
    return t


def gingerbread_man():
    t = Template("gingerbread_man", "Gingerbread Friend", CAT)
    body = union(circle(500, 240, 140), band([(500, 300), (500, 650)], 260), band([(280, 450), (720, 450)], 110),
                 band([(420, 600), (330, 880)], 120), band([(580, 600), (670, 880)], 120))
    t.region("body", body, "brown")
    for i, y in enumerate((470, 560, 650)):
        t.region(f"button_{i + 1}", circle(500, y, 36), ["red", "green", "yellow"][i], label=f"Button {i + 1}")
    t.region("bow_left", poly([(500, 385), (410, 340), (410, 430)], 10), "red", label="Bow left")
    t.region("bow_right", poly([(500, 385), (590, 340), (590, 430)], 10), "red", label="Bow right")
    t.region("cheek_left", circle(415, 265, 30), "pink", label="Left cheek")
    t.region("cheek_right", circle(585, 265, 30), "pink", label="Right cheek")
    for x in (260, 740):
        t.line([(x - 20, 420), (x + 10, 450), (x - 20, 480)], 9)
    face(t, 500, 220, 1.0)
    return t


def jelly():
    t = Template("jelly", "Jelly", CAT)
    t.region("plate", ellipse(500, 820, 380, 85), "white")
    t.region("jelly_bottom", poly([(230, 800), (770, 800), (710, 560), (290, 560)], 50), "red", label="Bottom of jelly")
    t.region("jelly_top", poly([(290, 580), (710, 580), (650, 360), (350, 360)], 50), "red", label="Top of jelly")
    t.region("shine", lens((330, 760), -75, 130, 44), "white")
    t.region("cream", union(ellipse(500, 360, 170, 60), circle(500, 300, 70)), "white")
    t.region("cherry", circle(500, 210, 55), "red")
    t.line([(510, 155), (530, 110), (570, 95)], 10)
    face(t, 500, 660, 1.1)
    return t


def popsicle():
    t = Template("popsicle", "Ice Pop", CAT)
    t.region("stick", rect(455, 700, 90, 230, 40), "peach")
    body = rect(310, 120, 380, 640, 150)
    for i, part in enumerate(hbands(body, [340, 550])):
        t.region(["top", "middle", "bottom"][i], part, ["red", "white", "blue"][i])
    t.region("drip", union(circle(360, 790, 30), band([(360, 740), (360, 790)], 60)), "blue")
    face(t, 500, 430, 1.1)
    return t


def pie():
    t = Template("pie", "Pie", CAT)
    t.region("dish", poly([(160, 560), (840, 560), (760, 820), (240, 820)], 30), "skyblue")
    t.region("crust", ellipse(500, 540, 360, 150), "orange")
    filling = ellipse(500, 540, 300, 110)
    t.region("filling", filling, "red")
    for i, x in enumerate((340, 500, 660)):
        t.region(f"strip_{i + 1}", band([(x - 60, 680), (x + 60, 400)], 46, smooth=False).intersection(filling),
                 "orange", label=f"Pastry strip {i + 1}")
    for x in (400, 520, 640):
        t.line([(x, 360), (x - 20, 300), (x + 15, 250), (x - 5, 200)], 10)
    face(t, 500, 690, 0.9)
    return t


TEMPLATES = [
    cupcake, ice_cream_cone, pizza, donut, cookie, lollipop, sandwich, burger, hot_dog, taco,
    pancakes, waffle, popcorn, candy, muffin, pretzel, croissant, cheese, fried_egg, juice_box,
    milkshake, cereal_bowl, soup_bowl, noodles, honey_pot, toast, gingerbread_man, jelly, popsicle, pie,
]
