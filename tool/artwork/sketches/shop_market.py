"""Shops & Market: shopping, market stalls and pretend-play shops."""

import math

from lib import (
    Template,
    annulus,
    band,
    blob,
    circle,
    ellipse,
    lens,
    petal,
    poly,
    rect,
    star,
    union,
)
from sketches.kit import face, hbands, rotated, sectors, vbands, wave_strip, wavy, wedge

CAT = "shop_market"


def _heart(cx, cy, s):
    return union(circle(cx - s * 0.5, cy, s * 0.55), circle(cx + s * 0.5, cy, s * 0.55),
                 poly([(cx - s * 1.02, cy + s * 0.2), (cx + s * 1.02, cy + s * 0.2), (cx, cy + s * 1.2)], s * 0.1))


def _flower(cx, cy, r, n=5):
    return union(*[petal((cx, cy), i * 360 / n - 90, r, r * 0.7) for i in range(n)])


def _awning(t, x0, x1, y, h, colours=("red", "white"), n=6):
    w = (x1 - x0) / n
    for i in range(n):
        x = x0 + i * w
        g = union(rect(x, y, w, h), circle(x + w / 2, y + h, w / 2).intersection(rect(x, y + h, w, w / 2)))
        t.region(f"awning_{i + 1}", g, colours[i % len(colours)], label=f"Awning stripe {i + 1}")


def _shop(t, wall, door, window_colour="skyblue"):
    t.region("wall", rect(140, 300, 720, 600, 10), wall)
    t.region("door", rect(560, 600, 180, 300, 20), door)
    t.region("window", rect(220, 560, 280, 220, 16), window_colour)
    t.region("sign", rect(260, 330, 480, 100, 20), "white")
    t.region("ground", rect(-20, 900, 1040, 120), "grey", label="Pavement")


def shopping_cart():
    t = Template("shopping_cart", "Shopping Trolley", CAT)
    t.region("handle", rect(120, 200, 140, 50, 20), "red")
    t.region("basket", poly([(220, 300), (880, 300), (800, 640), (300, 640)], 20), "grey")
    t.region("apple", circle(400, 280, 70), "red")
    t.region("bread", ellipse(560, 260, 110, 60, -15), "orange")
    t.region("milk", rect(680, 160, 100, 150, 16), "white")
    t.region("base", rect(300, 660, 480, 40, 14), "grey", label="Bottom rack")
    t.region("wheel_1", circle(340, 800, 60), "black", label="Wheel 1")
    t.region("wheel_2", circle(740, 800, 60), "black", label="Wheel 2")
    t.line([(300, 640), (340, 740)], 14, smooth=False)
    t.line([(780, 640), (740, 740)], 14, smooth=False)
    for x in range(330, 820, 90):
        t.line([(x, 320), (x - 10, 620)], 7, smooth=False)
    return t


def shopping_basket():
    t = Template("shopping_basket", "Shopping Basket", CAT)
    t.region("handle", annulus(500, 420, 260, 220).intersection(rect(200, 140, 600, 280)), "blue")
    t.region("banana", lens((360, 400), -30, 260, 80), "yellow")
    t.region("carrot", poly([(560, 260), (620, 260), (600, 460)], 10), "orange")
    t.region("grapes", union(*[circle(700 + dx, 380 + dy, 34) for dx, dy in [(0, 0), (-34, 30), (34, 30), (0, 60)]]), "purple")
    basket = poly([(160, 420), (840, 420), (760, 840), (240, 840)], 30)
    t.region("basket", basket, "blue")
    t.region("rim", rect(140, 400, 720, 60, 24), "skyblue")
    for x in range(260, 760, 80):
        t.line([(x, 480), (x + (500 - x) * 0.1, 800)], 8, smooth=False)
    return t


def cash_register():
    t = Template("cash_register", "Till", CAT)
    t.region("screen", poly([(560, 120), (820, 120), (800, 280), (580, 280)], 16), "black")
    t.region("screen_glow", rect(600, 150, 180, 90, 10), "green", label="Screen")
    t.region("body", poly([(180, 300), (820, 300), (880, 700), (120, 700)], 30), "pink")
    t.region("drawer", rect(140, 700, 720, 170, 20), "pink")
    t.region("handle", rect(420, 760, 160, 40, 16), "grey")
    for i in range(9):
        x = 260 + (i % 3) * 110
        y = 380 + (i // 3) * 90
        t.region(f"key_{i + 1}", rect(x - 40, y - 30, 80, 60, 14), "white", label=f"Button {i + 1}")
    t.region("coin", circle(720, 470, 60), "yellow")
    return t


def market_stall():
    t = Template("market_stall", "Market Stall", CAT)
    t.region("ground", rect(-20, 880, 1040, 140), "grey")
    _awning(t, 100, 900, 120, 120, ("green", "white"))
    t.region("post_left", rect(120, 240, 40, 640, 10), "brown", label="Left pole")
    t.region("post_right", rect(840, 240, 40, 640, 10), "brown", label="Right pole")
    t.region("table", rect(100, 600, 800, 280, 20), "brown")
    t.region("cloth", rect(100, 600, 800, 80), "red", label="Table cloth")
    for i, (x, c) in enumerate([(240, "red"), (500, "orange"), (760, "yellow")]):
        t.region(f"pile_{i + 1}", union(*[circle(x + dx, 550 + dy, 45) for dx, dy in [(-50, 0), (50, 0), (0, -60)]]), c, label=f"Fruit pile {i + 1}")
    return t


def fruit_crate():
    t = Template("fruit_crate", "Fruit Crate", CAT)
    for i, (x, y) in enumerate([(280, 360), (420, 330), (560, 350), (700, 370), (350, 250), (620, 250)]):
        t.region(f"orange_{i + 1}", circle(x, y, 75), "orange", label=f"Orange {i + 1}")
    crate = rect(140, 380, 720, 420, 20)
    for i, part in enumerate(hbands(crate, [520, 660])):
        t.region(f"slat_{i + 1}", part, "brown" if i % 2 == 0 else "orange", label=f"Crate slat {i + 1}")
    t.region("label", rect(400, 540, 200, 100, 16), "white")
    t.region("leaf", lens((420, 250), -40, 90, 40), "green")
    return t


def price_tag():
    t = Template("price_tag", "Price Tag", CAT)
    tag = rotated(poly([(250, 300), (700, 300), (850, 500), (700, 700), (250, 700)], 40), -20, (500, 500))
    t.region("tag", tag, "yellow")
    t.region("hole", circle(*rotated(circle(760, 500, 1), -20, (500, 500)).centroid.coords[0], 45), "white")
    t.region("star", rotated(star(440, 500, 120), -20, (500, 500)), "red")
    t.region("ribbon", band([(760, 450), (880, 300), (940, 180)], 30), "blue")
    t.region("coin_1", circle(200, 820, 80), "yellow", label="Coin 1")
    t.region("coin_2", circle(360, 870, 70), "yellow", label="Coin 2")
    return t


def shopping_bag():
    t = Template("shopping_bag", "Shopping Bag", CAT)
    t.region("handle", annulus(500, 300, 140, 100).intersection(rect(340, 140, 320, 170)), "brown")
    t.region("bag", poly([(220, 290), (780, 290), (820, 880), (180, 880)], 30), "orange")
    t.region("leek", band([(330, 300), (300, 100)], 60), "green")
    t.region("bread", ellipse(620, 240, 70, 150, 15), "yellow")
    t.region("heart", _heart(500, 560, 110), "red")
    return t


def piggy_bank():
    t = Template("piggy_bank", "Piggy Bank", CAT)
    t.region("coin", circle(500, 120, 70), "yellow")
    t.region("leg_1", rect(310, 700, 90, 160, 30), "pink", label="Leg 1")
    t.region("leg_2", rect(600, 700, 90, 160, 30), "pink", label="Leg 2")
    t.region("ear", poly([(320, 300), (330, 170), (420, 270)], 16), "pink")
    t.region("body", ellipse(500, 520, 330, 250), "pink")
    t.region("snout", ellipse(200, 540, 70, 90), "pink")
    t.region("slot", rect(440, 260, 120, 30, 14), "black")
    t.region("tail", band([(820, 480), (890, 430), (870, 380)], 26), "pink")
    t.eye(310, 460, 20)
    t.dot(185, 515, 13)
    t.dot(185, 570, 13)
    return t


def coin_purse():
    t = Template("coin_purse", "Coin Purse", CAT)
    t.region("clasp_left", circle(440, 250, 40), "yellow", label="Clasp 1")
    t.region("clasp_right", circle(560, 250, 40), "yellow", label="Clasp 2")
    t.region("frame", annulus(500, 420, 260, 220).intersection(rect(240, 150, 520, 270)), "yellow", label="Frame")
    t.region("purse", union(ellipse(500, 560, 300, 260).intersection(rect(200, 420, 600, 400))), "purple")
    t.region("flower", _flower(500, 600, 80), "pink")
    t.region("flower_middle", circle(500, 600, 34), "yellow", label="Flower middle")
    for i, (x, y) in enumerate([(160, 860), (300, 900), (760, 880)]):
        t.region(f"coin_{i + 1}", circle(x, y, 60), "yellow", label=f"Coin {i + 1}")
    return t


def toy_shop():
    t = Template("toy_shop", "Toy Shop", CAT)
    _awning(t, 120, 880, 200, 90, ("blue", "yellow"))
    _shop(t, "red", "yellow")
    t.region("teddy", union(circle(320, 700, 60), circle(280, 650, 24), circle(360, 650, 24)), "brown", label="Teddy in window")
    t.region("ball", circle(430, 720, 50), "pink", label="Ball in window")
    t.region("sign_star", star(500, 380, 40), "yellow", label="Sign star")
    return t


def flower_shop():
    t = Template("flower_shop", "Flower Shop", CAT)
    _awning(t, 120, 880, 200, 90, ("pink", "white"))
    _shop(t, "lightgreen", "pink")
    t.region("bucket", rect(780, 780, 100, 120, 20), "grey")
    for i, (x, c) in enumerate([(790, "red"), (870, "yellow")]):
        t.region(f"flower_{i + 1}", _flower(x, 740, 46), c, label=f"Flower {i + 1}")
    t.region("sign_flower", _flower(500, 380, 40), "red", label="Sign flower")
    t.region("window_pot", union(_flower(360, 660, 50), rect(330, 700, 60, 70, 10)), "purple", label="Window flower")
    return t


def vending_machine():
    t = Template("vending_machine", "Snack Machine", CAT)
    t.region("body", rect(220, 80, 560, 860, 40), "red")
    t.region("glass", rect(270, 140, 340, 600, 20), "skyblue")
    for row in range(3):
        y = 230 + row * 190
        t.line([(280, y + 40), (600, y + 40)], 10, smooth=False)
        for k in range(3):
            x = 330 + k * 105
            if row == 1 and k == 1:
                continue
            t.region(f"snack_{row * 3 + k + 1}", rect(x - 35, y - 50, 70, 90, 14), ["yellow", "green", "orange"][(row + k) % 3],
                     label=f"Snack {row * 3 + k + 1}")
    t.region("panel", rect(640, 140, 100, 300, 16), "grey")
    t.region("slot", rect(290, 790, 300, 100, 20), "black", label="Pick-up flap")
    return t


def gumball_machine():
    t = Template("gumball_machine", "Gumball Machine", CAT)
    t.region("base", poly([(330, 600), (670, 600), (720, 900), (280, 900)], 30), "red")
    t.region("globe", circle(500, 390, 260), "skyblue")
    t.region("lid", ellipse(500, 140, 90, 50), "red")
    gum = [(400, 330, "red"), (520, 300, "yellow"), (620, 380, "green"), (440, 450, "blue"), (560, 470, "pink"), (380, 560, "orange"),
           (500, 580, "purple"), (630, 540, "red")]
    for i, (x, y, c) in enumerate(gum):
        t.region(f"gumball_{i + 1}", circle(x, y, 48), c, label=f"Gumball {i + 1}")
    t.region("chute", rect(450, 700, 100, 70, 16), "grey")
    t.region("knob", circle(500, 820, 40), "grey")
    return t


def cereal_box():
    t = Template("cereal_box", "Cereal Box", CAT)
    t.region("box", rect(260, 100, 420, 760, 20), "yellow")
    t.region("side", poly([(680, 100), (780, 160), (780, 900), (680, 860)], 10), "orange")
    t.region("bowl", ellipse(470, 600, 160, 110).intersection(rect(300, 600, 340, 120)), "blue")
    t.region("cereal", wavy(470, 600, 150, 0.08, 10, ry=40).intersection(rect(310, 540, 320, 60)), "orange", label="Cereal")
    t.region("sun", circle(470, 300, 110), "orange", label="Happy sun")
    t.region("spoon", rotated(union(rect(800, 600, 40, 260, 14), ellipse(820, 600, 50, 70)), 15, (820, 720)), "grey")
    face(t, 470, 300, 1.0)
    return t


def juice_bottle():
    t = Template("juice_bottle", "Juice Bottle", CAT)
    t.region("cap", rect(410, 80, 180, 90, 20), "green")
    t.region("neck", poly([(420, 160), (580, 160), (660, 300), (340, 300)], 20), "orange")
    t.region("bottle", rect(320, 290, 360, 600, 60), "orange")
    t.region("label", rect(320, 460, 360, 240), "white")
    t.region("orange_slice", circle(500, 580, 90), "orange", label="Orange slice")
    t.region("straw_glass", rect(740, 620, 160, 260, 30), "skyblue", label="Glass")
    t.region("straw", band([(800, 650), (780, 520), (850, 480)], 26), "red")
    for a in range(0, 360, 60):
        r = math.radians(a)
        t.line([(500, 580), (500 + 75 * math.cos(r), 580 + 75 * math.sin(r))], 7, smooth=False)
    return t


def cheese_wheel():
    t = Template("cheese_wheel", "Cheese", CAT)
    t.region("board", ellipse(500, 760, 440, 130), "brown")
    t.region("wheel_side", rect(150, 470, 520, 220).union(ellipse(410, 690, 260, 70)), "yellow", label="Cheese side")
    t.region("wheel_top", ellipse(410, 470, 260, 80), "yellow", label="Cheese top")
    t.region("wedge", poly([(620, 560), (900, 640), (900, 760), (620, 700)], 16), "yellow", label="Cheese slice")
    t.region("wedge_top", poly([(620, 560), (900, 640), (840, 560)], 10), "orange", label="Slice top")
    t.region("mouse", union(ellipse(760, 380, 80, 50), circle(700, 330, 34)), "grey")
    for x, y, r in [(260, 580, 30), (420, 620, 26), (720, 660, 24), (820, 700, 20)]:
        t.dot(x, y, r, "#FFFFFF")
    t.eye(690, 330, 8)
    return t


def tin_cans():
    t = Template("tin_cans", "Tin Cans", CAT)
    cans = [(300, 620, "red"), (500, 620, "green"), (700, 620, "blue"), (400, 330, "yellow"), (600, 330, "orange")]
    for i, (x, y, c) in enumerate(cans):
        k = i + 1
        t.region(f"can_{k}", rect(x - 95, y - 130, 190, 260, 20), "grey", label=f"Can {k}")
        t.region(f"label_{k}", rect(x - 95, y - 70, 190, 140), c, label=f"Can {k} label")
    t.region("shelf", rect(80, 750, 840, 60, 16), "brown")
    return t


def freezer_chest():
    t = Template("freezer_chest", "Ice Lolly Freezer", CAT)
    t.region("body", rect(140, 440, 720, 420, 40), "white", label="Freezer")
    t.region("lid", rect(120, 380, 760, 90, 30), "skyblue")
    t.region("handle", rect(440, 470, 120, 40, 16), "grey")
    t.region("lolly_1", union(rect(250, 600, 110, 160, 40), rect(290, 760, 30, 60, 8)), "pink", label="Lolly picture 1")
    t.region("lolly_2", union(rect(640, 600, 110, 160, 40), rect(680, 760, 30, 60, 8)), "orange", label="Lolly picture 2")
    t.region("cone", union(poly([(440, 640), (560, 640), (500, 800)], 10), circle(500, 620, 60)), "yellow", label="Ice cream picture")
    t.region("wheel_1", circle(220, 880, 40), "black", label="Wheel 1")
    t.region("wheel_2", circle(780, 880, 40), "black", label="Wheel 2")
    t.region("sun", circle(820, 180, 90), "yellow")
    return t


def balloon_stall():
    t = Template("balloon_stall", "Balloon Seller", CAT)
    t.region("cart", rect(260, 640, 480, 200, 30), "blue")
    t.region("wheel_1", circle(340, 860, 60), "black", label="Wheel 1")
    t.region("wheel_2", circle(660, 860, 60), "black", label="Wheel 2")
    balloons = [(330, 260, "red"), (500, 200, "yellow"), (670, 260, "green"), (410, 400, "pink"), (590, 400, "purple")]
    for i, (x, y, c) in enumerate(balloons):
        t.line([(x, y + 95), (500, 640)], 6)
        t.region(f"balloon_{i + 1}", ellipse(x, y, 80, 100), c, label=f"Balloon {i + 1}")
    t.region("star", star(500, 740, 60), "yellow")
    return t


def sweet_shop():
    t = Template("sweet_shop", "Sweet Shop", CAT)
    _awning(t, 120, 880, 200, 90, ("pink", "white"))
    _shop(t, "purple", "pink")
    for i, (x, c) in enumerate([(290, "red"), (430, "yellow")]):
        t.region(f"jar_{i + 1}", rect(x - 50, 620, 100, 140, 24), c, label=f"Sweet jar {i + 1}")
    t.region("lollipop", union(circle(500, 380, 40), rect(490, 410, 20, 10)), "red", label="Sign lollipop")
    return t


def delivery_bike():
    t = Template("delivery_bike", "Delivery Bike", CAT)
    t.region("wheel_back", circle(230, 720, 140), "black", label="Back wheel")
    t.region("wheel_front", circle(760, 720, 140), "black", label="Front wheel")
    t.region("hub_back", circle(230, 720, 50), "grey", label="Back hub")
    t.region("hub_front", circle(760, 720, 50), "grey", label="Front hub")
    t.region("frame", band([(230, 720), (430, 520), (650, 520), (760, 720)], 34, smooth=False), "green")
    t.region("box", rect(110, 340, 260, 220, 20), "orange", label="Delivery box")
    t.region("box_star", star(240, 450, 60), "yellow", label="Box star")
    t.region("seat", ellipse(430, 470, 70, 28), "black")
    t.region("handlebar", band([(650, 520), (690, 380), (760, 360)], 30), "grey")
    t.region("basket", rect(760, 400, 160, 110, 20), "brown")
    return t


def parcel():
    t = Template("parcel", "Parcel", CAT)
    t.region("box_top", poly([(220, 330), (560, 230), (820, 330), (480, 430)], 10), "orange", label="Box top")
    t.region("box_left", poly([(220, 330), (480, 430), (480, 840), (220, 740)], 10), "brown", label="Box side")
    t.region("box_right", poly([(480, 430), (820, 330), (820, 740), (480, 840)], 10), "orange", label="Box front")
    t.region("tape", poly([(380, 280), (420, 270), (680, 370), (640, 385)]), "yellow")
    t.region("label", poly([(560, 540), (740, 480), (740, 600), (560, 660)], 10), "white")
    t.region("heart", _heart(650, 545, 30), "red")
    t.region("arrow", poly([(320, 520), (370, 600), (340, 600), (340, 700), (300, 690), (300, 590), (270, 590)], 6), "black",
             label="This way up")
    return t


def veg_box():
    t = Template("veg_box", "Vegetable Box", CAT)
    t.region("carrot_1", poly([(260, 200), (330, 200), (295, 500)], 16), "orange", label="Carrot 1")
    t.region("carrot_2", poly([(340, 230), (410, 230), (375, 520)], 16), "orange", label="Carrot 2")
    t.region("carrot_tops", union(lens((295, 200), -100, 120, 50), lens((375, 230), -80, 120, 50)), "green", label="Carrot leaves")
    t.region("broccoli", union(circle(560, 360, 70), circle(640, 330, 70), circle(720, 380, 60)), "green")
    t.region("tomato", circle(470, 450, 70), "red")
    t.region("eggplant", ellipse(740, 470, 110, 70, -20), "purple")
    t.region("box", poly([(140, 500), (860, 500), (820, 860), (180, 860)], 20), "brown")
    t.region("label", rect(380, 620, 240, 120, 20), "white")
    return t


def clothes_rail():
    t = Template("clothes_rail", "Clothes Rail", CAT)
    t.region("rail", rect(100, 160, 800, 40, 16), "grey")
    t.region("leg_left", rect(110, 180, 40, 700, 14), "grey", label="Left leg")
    t.region("leg_right", rect(850, 180, 40, 700, 14), "grey", label="Right leg")
    t.region("base", rect(60, 860, 880, 50, 20), "black")
    clothes = [(290, "red", "dress"), (500, "blue", "shirt"), (710, "yellow", "coat")]
    for i, (x, c, kind) in enumerate(clothes):
        k = i + 1
        t.line([(x, 190), (x, 250)], 8, smooth=False)
        t.line([(x - 100, 300), (x, 250), (x + 100, 300)], 8, smooth=False)
        if kind == "dress":
            g = poly([(x - 70, 290), (x + 70, 290), (x + 150, 700), (x - 150, 700)], 20)
        else:
            g = union(rect(x - 90, 290, 180, 380, 20), rect(x - 150, 290, 300, 110, 30))
        t.region(f"clothes_{k}", g, c, label=["Dress", "Shirt", "Coat"][i])
    return t


def hat_stand():
    t = Template("hat_stand", "Hat Stand", CAT)
    t.region("pole", rect(480, 220, 40, 640, 14), "brown")
    t.region("base", ellipse(500, 880, 220, 50), "brown")
    t.region("hat_1", union(ellipse(330, 330, 150, 40), ellipse(330, 290, 90, 70).intersection(rect(230, 200, 200, 100))), "red", label="Hat 1")
    t.region("hat_2", union(ellipse(680, 450, 150, 40), rect(610, 330, 140, 120, 20)), "black", label="Top hat")
    t.region("hat_3", union(ellipse(350, 600, 160, 50), ellipse(350, 560, 100, 80).intersection(rect(240, 470, 220, 100))), "yellow",
             label="Sun hat")
    t.region("band", rect(610, 400, 140, 40), "purple", label="Hat band")
    t.region("flower", _flower(420, 540, 34), "pink", label="Hat flower")
    t.region("knob", circle(500, 200, 40), "brown")
    return t


def shop_bell():
    t = Template("shop_bell", "Shop Bell", CAT)
    t.region("door", rect(200, 300, 600, 700, 20), "green", label="Shop door")
    t.region("glass", rect(280, 380, 440, 300, 16), "skyblue", label="Door window")
    t.region("bracket", band([(500, 60), (500, 140), (600, 140)], 26, smooth=False), "black")
    t.region("bell", union(ellipse(600, 220, 80, 80).intersection(rect(500, 140, 200, 90)), poly([(520, 220), (680, 220), (720, 320), (480, 320)], 20)),
             "yellow")
    t.region("clapper", circle(600, 340, 26).buffer(10), "orange")
    t.region("handle", rect(700, 700, 40, 120, 16), "yellow")
    t.region("sign", rect(330, 450, 340, 140, 20), "white", label="Door sign")
    t.region("sign_heart", _heart(500, 500, 40), "red", label="Sign heart")
    return t


def bread_basket():
    t = Template("bread_basket", "Bread Basket", CAT)
    t.region("loaf", ellipse(360, 420, 170, 110, -20), "orange")
    t.region("baguette", rotated(ellipse(620, 360, 70, 240), 30), "orange")
    t.region("roll", circle(520, 520, 90), "yellow")
    t.region("cloth", poly([(160, 500), (840, 500), (760, 600), (240, 600)], 10), "red")
    t.region("basket", poly([(160, 560), (840, 560), (760, 860), (240, 860)], 30), "brown")
    for x in range(260, 760, 80):
        t.line([(x, 600), (x + (500 - x) * 0.1, 840)], 8, smooth=False)
    for x, y in [(300, 400), (380, 380), (460, 360)]:
        t.line([(x - 20, y), (x + 20, y - 30)], 8)
    return t


def pizza_box():
    t = Template("pizza_box", "Pizza Box", CAT)
    t.region("lid", poly([(180, 120), (820, 120), (860, 360), (140, 360)], 16), "white", label="Box lid")
    t.region("lid_star", star(500, 240, 70), "red", label="Lid star")
    t.region("box", rect(100, 360, 800, 480, 20), "white", label="Box")
    t.region("crust", circle(500, 600, 220), "orange")
    t.region("cheese", circle(500, 600, 180), "yellow")
    for i, (x, y) in enumerate([(430, 520), (580, 540), (470, 680), (600, 680)]):
        t.region(f"topping_{i + 1}", circle(x, y, 40), "red", label=f"Tomato {i + 1}")
    return t


def popcorn_machine():
    t = Template("popcorn_machine", "Popcorn Machine", CAT)
    t.region("roof", poly([(220, 200), (500, 80), (780, 200)], 20), "red")
    t.region("case", rect(240, 200, 520, 420, 20), "skyblue", label="Glass case")
    t.region("popcorn", wavy(500, 560, 230, 0.07, 14, ry=90).intersection(rect(250, 440, 500, 170)), "yellow")
    t.region("kettle", ellipse(500, 300, 100, 70), "grey")
    t.region("cart", rect(220, 620, 560, 220, 20), "red")
    t.region("star", star(500, 730, 70), "yellow")
    t.region("wheel_1", circle(300, 860, 60), "black", label="Wheel 1")
    t.region("wheel_2", circle(700, 860, 60), "black", label="Wheel 2")
    return t


def shoe_box():
    t = Template("shoe_box", "Shoe Box", CAT)
    t.region("lid", rotated(rect(160, 120, 640, 120, 16), -10, (480, 180)), "blue")
    t.region("box", rect(120, 420, 760, 420, 20), "blue")
    t.region("paper", wavy(500, 440, 380, 0.05, 14, ry=110).intersection(rect(100, 300, 800, 140)), "white", label="Tissue paper")
    for i, (x, c) in enumerate([(320, "red"), (640, "red")]):
        k = i + 1
        shoe = union(ellipse(x + 40, 420, 170, 90).intersection(rect(x - 140, 330, 360, 90)), rect(x - 120, 300, 120, 120, 40))
        t.region(f"shoe_{k}", shoe, c, label=f"Shoe {k}")
        t.region(f"strap_{k}", rect(x - 70, 330, 140, 30, 10), "yellow", label=f"Shoe {k} strap")
    t.region("label", rect(380, 560, 240, 140, 20), "white")
    return t


TEMPLATES = [
    shopping_cart, shopping_basket, cash_register, market_stall, fruit_crate, price_tag, shopping_bag, piggy_bank, coin_purse,
    toy_shop, flower_shop, vending_machine, gumball_machine, cereal_box, juice_bottle, cheese_wheel, tin_cans, freezer_chest,
    balloon_stall, sweet_shop, delivery_bike, parcel, veg_box, clothes_rail, hat_stand, shop_bell, bread_basket, pizza_box,
    popcorn_machine, shoe_box,
]
