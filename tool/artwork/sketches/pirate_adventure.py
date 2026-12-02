"""Pirate Adventure: friendly pirates, ships, islands and hidden treasure."""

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
from sketches.kit import face, hbands, rotated, sectors, vbands, wave_strip, wavy, wedge

CAT = "pirate_adventure"


def _sea(t, y=760, colour="blue"):
    t.region("sea", wave_strip(-10, 1010, y, 1010, 20, 5), colour)


def _coin(t, name, x, y, r=60, label=None):
    t.region(name, circle(x, y, r), "yellow", label=label)
    t.lines.append((list(circle(x, y, r * 0.65).exterior.coords), 6))


def _pirate_hat(cx, cy, s=1.0):
    return union(ellipse(cx, cy, 260 * s, 90 * s), ellipse(cx, cy - 60 * s, 160 * s, 120 * s).intersection(
        rect(cx - 170 * s, cy - 190 * s, 340 * s, 150 * s)))


def pirate_hat():
    t = Template("pirate_hat", "Pirate Hat", CAT)
    hat = union(poly([(120, 560), (500, 260), (880, 560), (500, 700)], 60), ellipse(500, 420, 260, 200).intersection(rect(240, 200, 520, 300)))
    t.region("hat", hat, "black")
    t.region("band", band([(170, 560), (500, 640), (830, 560)], 50).intersection(hat), "red")
    t.region("badge", circle(500, 430, 90), "white", label="Smiley badge")
    t.region("feather", lens((620, 300), -50, 300, 90), "red")
    t.eyes(500, 410, 50, 12)
    t.smile(500, 450, 50, 16)
    return t


def ship_wheel():
    t = Template("ship_wheel", "Ship's Wheel", CAT)
    for a in range(0, 360, 45):
        r = math.radians(a)
        t.region(f"handle_{a // 45 + 1}", circle(500 + 380 * math.cos(r), 500 + 380 * math.sin(r), 48), "brown",
                 label=f"Handle {a // 45 + 1}")
    spokes = union(*[rotated(rect(480, 140, 40, 720, 14), a, (500, 500)) for a in (0, 45, 90, 135)])
    t.region("rim", annulus(500, 500, 330, 260), "brown")
    t.region("spokes", spokes.intersection(circle(500, 500, 262)), "orange")
    t.region("hub", circle(500, 500, 90), "yellow")
    t.region("hub_middle", circle(500, 500, 40), "brown", label="Hub middle")
    return t


def spyglass():
    t = Template("spyglass", "Spyglass", CAT)
    a = -20
    for i, (x, w, h, c) in enumerate([(140, 240, 120, "brown"), (370, 200, 150, "yellow"), (560, 260, 190, "brown")]):
        t.region(f"tube_{i + 1}", rotated(rect(x, 500 - h / 2, w, h, 20), a, (500, 500)), c, label=f"Tube {i + 1}")
    t.region("lens", rotated(ellipse(820, 500, 40, 100), a, (500, 500)), "skyblue")
    t.region("ring", rotated(rect(540, 400, 40, 200, 10), a, (500, 500)), "yellow")
    t.region("ship", union(poly([(140, 780), (360, 780), (320, 840), (180, 840)], 10), poly([(250, 640), (250, 770), (340, 770)])),
             "white", label="Ship far away")
    t.region("sun", circle(860, 160, 80), "yellow")
    return t


def gold_coins():
    t = Template("gold_coins", "Gold Coins", CAT)
    t.region("pile", ellipse(500, 820, 380, 120), "orange", label="Coin pile")
    for i, (x, y, r) in enumerate([(300, 660, 100), (520, 620, 110), (720, 690, 95), (420, 450, 90), (640, 420, 85)]):
        _coin(t, f"coin_{i + 1}", x, y, r, f"Coin {i + 1}")
    t.region("gem", star(180, 300, 70, 50, n=6, r=8), "red", label="Jewel")
    t.region("sparkle", star(830, 220, 60, 18, n=4, r=4), "yellow")
    return t


def pirate_cannon():
    t = Template("pirate_cannon", "Pirate Cannon", CAT)
    t.region("deck", rect(-20, 840, 1040, 180), "brown")
    t.region("carriage", poly([(220, 620), (640, 620), (700, 820), (180, 820)], 20), "brown")
    t.region("wheel_left", circle(270, 820, 80), "black", label="Left wheel")
    t.region("wheel_right", circle(620, 820, 80), "black", label="Right wheel")
    barrel = rotated(union(rect(240, 470, 520, 170, 80), circle(260, 555, 70)), -10, (400, 555))
    t.region("barrel", barrel, "grey")
    t.region("band", rotated(rect(560, 470, 50, 170), -10, (400, 555)).intersection(barrel), "yellow")
    t.region("puff", union(circle(850, 420, 70), circle(920, 360, 50), circle(820, 330, 50)), "white", label="Smoke puff")
    return t


def pirate_flag():
    t = Template("pirate_flag", "Pirate Flag", CAT)
    t.region("pole", rect(140, 80, 40, 860, 14), "brown")
    t.region("knob", circle(160, 80, 40), "yellow")
    flag = poly([(180, 140), (860, 180), (820, 360), (880, 560), (180, 560)], 20)
    t.region("flag", flag, "black")
    t.region("face", circle(500, 330, 120), "white", label="Smiley face")
    t.region("bandana", circle(500, 330, 120).intersection(rect(370, 200, 260, 70)), "red")
    t.region("bones", union(rotated(rect(340, 470, 320, 40, 20), 15, (500, 490)), rotated(rect(340, 470, 320, 40, 20), -15, (500, 490))),
             "white", label="Crossed bones")
    t.eyes(500, 320, 70, 14)
    t.smile(500, 370, 50, 16)
    return t


def rowboat():
    t = Template("rowboat", "Rowing Boat", CAT)
    _sea(t, 680)
    t.region("oar_left", band([(150, 420), (300, 640)], 26, smooth=False), "brown", label="Left oar")
    t.region("oar_right", band([(850, 420), (700, 640)], 26, smooth=False), "brown", label="Right oar")
    t.region("blade_left", ellipse(130, 400, 40, 70, -35), "brown", label="Left oar blade")
    t.region("blade_right", ellipse(870, 400, 40, 70, 35), "brown", label="Right oar blade")
    t.region("hull", poly([(150, 560), (850, 560), (740, 760), (260, 760)], 40), "red")
    t.region("rim", rect(140, 540, 720, 50, 20), "brown")
    t.region("chest", rect(420, 450, 160, 110, 16), "yellow", label="Little chest")
    t.region("gull", union(lens((780, 180), -20, 100, 40), lens((780, 180), -160, 100, 40)), "white", label="Seagull")
    return t


def treasure_island():
    t = Template("treasure_island", "Treasure Island", CAT)
    _sea(t, 680)
    t.region("sand", ellipse(500, 720, 380, 150).intersection(rect(100, 560, 800, 200)), "yellow")
    t.region("trunk", band([(420, 640), (440, 450), (500, 300)], 40), "brown")
    for i, a in enumerate((-160, -110, -60, -10)):
        t.region(f"leaf_{i + 1}", lens((500, 300), a, 230, 80), "green", label=f"Palm leaf {i + 1}")
    t.region("chest", rect(580, 560, 160, 100, 16), "brown")
    t.region("cross", union(rotated(rect(220, 610, 100, 26, 10), 45, (270, 623)), rotated(rect(220, 610, 100, 26, 10), -45, (270, 623))),
             "red", label="X marks the spot")
    t.region("sun", circle(150, 150, 80), "yellow")
    return t


def pirate_captain():
    t = Template("pirate_captain", "Pirate Captain", CAT)
    t.region("coat", poly([(240, 650), (760, 650), (820, 980), (180, 980)], 40), "red")
    t.region("belt", rect(200, 820, 600, 60), "black")
    t.region("buckle", rect(450, 805, 100, 90, 14), "yellow")
    t.region("beard", wavy(500, 560, 200, 0.06, 12, ry=140).intersection(rect(280, 480, 440, 260)), "orange")
    t.region("face", circle(500, 430, 170), "peach")
    t.region("patch", circle(570, 420, 46), "black", label="Eye patch")
    t.region("hat", _pirate_hat(500, 280), "black")
    t.region("hat_badge", circle(500, 220, 46), "white", label="Hat badge")
    t.region("parrot", union(ellipse(800, 560, 60, 90), circle(800, 460, 50)), "green", label="Parrot friend")
    t.line([(570, 420), (690, 360)], 7)
    t.eye(430, 420, 18)
    t.smile(500, 500, 70, 22)
    t.eye(810, 450, 10)
    return t


def pirate_girl():
    t = Template("pirate_girl", "Pirate Girl", CAT)
    t.region("hair", union(circle(500, 470, 220), ellipse(300, 600, 80, 160), ellipse(700, 600, 80, 160)), "brown")
    t.region("shirt", poly([(280, 700), (720, 700), (780, 980), (220, 980)], 40), "white")
    for i, y in enumerate((760, 860)):
        t.region(f"stripe_{i + 1}", rect(200, y, 600, 50).intersection(poly([(280, 700), (720, 700), (780, 980), (220, 980)], 40)), "red",
                 label=f"Shirt stripe {i + 1}")
    t.region("face", circle(500, 480, 160), "peach")
    t.region("bandana", circle(500, 480, 160).intersection(rect(320, 300, 360, 100)).union(lens((650, 360), 30, 150, 60)), "red")
    t.region("earring", circle(335, 580, 36), "yellow")
    t.eyes(500, 480, 100, 17)
    t.smile(500, 540, 60, 20)
    return t


def pirate_boots():
    t = Template("pirate_boots", "Pirate Boots", CAT)
    for i, x in enumerate((90, 520)):
        k = i + 1
        boot = poly([(x + 40, 300), (x + 220, 300), (x + 230, 600), (x + 380, 640), (x + 390, 780), (x + 30, 780)], 40)
        t.region(f"boot_{k}", boot, "black", label=f"Boot {k}")
        t.region(f"cuff_{k}", poly([(x, 200), (x + 260, 200), (x + 240, 330), (x + 20, 330)], 20), "brown", label=f"Boot {k} cuff")
        t.region(f"buckle_{k}", rect(x + 80, 470, 100, 80, 14), "yellow", label=f"Boot {k} buckle")
    return t


def water_barrel():
    t = Template("water_barrel", "Barrel", CAT)
    barrel = union(ellipse(500, 520, 280, 380).intersection(rect(200, 200, 600, 640)))
    parts = hbands(barrel, [300, 360, 680, 740])
    for i, part in enumerate(parts):
        t.region(f"part_{i + 1}", part, "grey" if i in (1, 3) else "brown", label=["Top", "Top band", "Middle", "Bottom band", "Bottom"][i])
    t.region("lid", ellipse(500, 200, 210, 50), "orange")
    t.region("tap", rect(470, 500, 60, 90, 14), "yellow")
    t.region("drop", union(circle(500, 650, 20).buffer(14), poly([(476, 645), (500, 610), (524, 645)])), "skyblue", label="Water drop")
    for x in (330, 420, 580, 670):
        t.line([(x, 380), (x, 660)], 7)
    return t


def cannonballs():
    t = Template("cannonballs", "Cannonballs", CAT)
    t.region("deck", rect(-20, 820, 1040, 200), "brown")
    balls = [(320, 720), (500, 720), (680, 720), (410, 560), (590, 560), (500, 400)]
    for i, (x, y) in enumerate(balls):
        t.region(f"ball_{i + 1}", circle(x, y, 92), "black", label=f"Ball {i + 1}")
        t.arc(x - 25, y - 25, 40, 200, 260, width=9)
    t.region("rope", annulus(840, 760, 90, 40), "orange", label="Coiled rope")
    return t


def crows_nest():
    t = Template("crows_nest", "Lookout Post", CAT)
    t.region("mast", rect(470, 380, 60, 640), "brown")
    t.region("sail", poly([(530, 600), (880, 640), (880, 900), (530, 900)], 20), "white")
    t.region("flag", poly([(500, 60), (640, 90), (500, 120)]), "red")
    t.line([(500, 60), (500, 260)], 9, smooth=False)
    t.region("nest", poly([(320, 260), (680, 260), (640, 400), (360, 400)], 20), "brown", label="Lookout basket")
    t.region("pirate", circle(500, 230, 70), "peach", label="Pirate lookout")
    t.region("bandana", circle(500, 230, 70).intersection(rect(420, 150, 160, 50)), "red")
    t.region("spyglass", rect(570, 210, 160, 40, 14), "yellow")
    t.region("cloud", wavy(200, 140, 110, 0.08, 8, ry=60), "white")
    t.eye(470, 230, 11)
    return t


def pearl_necklace():
    t = Template("pearl_necklace", "Pearl Necklace", CAT)
    t.region("shell", union(*[lens((500, 860), a, 320, 120) for a in (-150, -125, -100, -80, -55, -30)]), "pink", label="Shell")
    for k in range(10):
        a = math.radians(5 + k * 18.9)
        x, y = 500 + 340 * math.cos(a), 200 + 300 * math.sin(a)
        if abs(x - 500) > 60:
            t.region(f"pearl_{k + 1}", circle(x, y, 42), "white", label=f"Pearl {k + 1}")
    t.region("jewel", union(circle(500, 520, 70), poly([(440, 540), (560, 540), (500, 640)], 10)), "purple", label="Jewel")
    return t


def jewels():
    t = Template("jewels", "Jewels", CAT)
    gems = [(250, 640, "red", 6), (500, 560, "blue", 8), (750, 660, "green", 6), (380, 330, "purple", 5), (640, 330, "yellow", 4)]
    for i, (x, y, c, n) in enumerate(gems):
        t.region(f"gem_{i + 1}", star(x, y, 120, 105, n=n, r=10) if n != 4 else poly([(x, y - 130), (x + 100, y), (x, y + 130), (x - 100, y)], 10),
                 c, label=f"Jewel {i + 1}")
        t.lines.append((list(circle(x, y, 50).exterior.coords), 6))
    t.region("cushion", ellipse(500, 880, 400, 70), "red")
    return t


def sea_serpent():
    t = Template("sea_serpent", "Friendly Sea Serpent", CAT)
    _sea(t, 700)
    for i, x in enumerate((300, 520)):
        t.region(f"hump_{i + 1}", ellipse(x, 720, 90, 140).intersection(rect(x - 100, 560, 200, 160)), "green", label=f"Hump {i + 1}")
    t.region("tail", lens((700, 720), -40, 180, 80), "green")
    t.region("neck", band([(140, 720), (150, 500), (230, 360)], 100), "green")
    t.region("head", ellipse(290, 330, 130, 90, -10), "green")
    t.region("fin", poly([(170, 420), (90, 360), (140, 480)], 14), "lightgreen")
    t.region("belly", band([(160, 720), (175, 520)], 40), "yellow")
    t.region("bubble", circle(560, 200, 60), "skyblue")
    t.eye(300, 300, 20)
    t.smile(370, 360, 50, 14)
    return t


def x_marks_spot():
    t = Template("x_marks_spot", "X Marks the Spot", CAT)
    t.region("sand", rect(-20, 400, 1040, 620), "yellow")
    t.region("hole", ellipse(450, 700, 220, 90), "brown")
    t.region("cross", union(rotated(rect(330, 680, 240, 40, 16), 30, (450, 700)), rotated(rect(330, 680, 240, 40, 16), -30, (450, 700))),
             "red", label="Big X")
    t.region("spade_handle", rect(760, 300, 40, 400, 14), "brown", label="Spade handle")
    t.region("spade", poly([(720, 690), (840, 690), (840, 820), (780, 880), (720, 820)], 16), "grey")
    t.region("sky", rect(-20, -20, 1040, 420), "skyblue")
    t.region("sun", circle(160, 170, 90), "yellow")
    return t


def pirate_cat():
    t = Template("pirate_cat", "Pirate Cat", CAT)
    t.region("tail", band([(680, 800), (820, 780), (860, 640)], 50), "orange")
    t.region("body", ellipse(500, 730, 200, 170), "orange")
    t.region("vest", ellipse(500, 730, 200, 170).intersection(rect(300, 560, 400, 120)), "red")
    t.region("head", circle(500, 430, 160), "orange")
    t.region("patch", circle(560, 410, 40), "black", label="Eye patch")
    t.region("hat", _pirate_hat(500, 270, 0.85), "black")
    t.region("hat_badge", circle(500, 200, 40), "white", label="Hat badge")
    t.region("muzzle", ellipse(500, 490, 70, 46), "white")
    t.line([(560, 410), (640, 330)], 7)
    t.eye(440, 410, 17)
    t.dot(500, 475, 13)
    t.smile(500, 505, 34, 10)
    return t


def ship_bell():
    t = Template("ship_bell", "Ship's Bell", CAT)
    t.region("bracket", rect(300, 120, 400, 60, 20), "brown")
    t.region("hanger", rect(470, 170, 60, 100, 14), "grey")
    bell = union(ellipse(500, 420, 180, 180).intersection(rect(300, 240, 400, 200)), poly([(320, 420), (680, 420), (760, 720), (240, 720)], 30))
    t.region("bell", bell, "yellow")
    t.region("band", rect(240, 560, 520, 50).intersection(bell), "orange")
    t.region("lip", rect(220, 700, 560, 60, 26), "orange")
    t.region("clapper", circle(500, 800, 50), "grey")
    t.region("rope", band([(500, 840), (520, 920), (480, 980)], 30), "brown")
    for a in (-20, 200):
        t.arc(500, 500, 330, a - 15, a + 15)
    return t


def ship_in_bottle():
    t = Template("ship_in_bottle", "Ship in a Bottle", CAT)
    bottle = union(ellipse(470, 520, 360, 200), rect(800, 470, 140, 100, 20))
    t.region("bottle", bottle, "skyblue")
    t.region("cork", rect(920, 480, 70, 80, 14), "brown")
    t.region("sea", ellipse(470, 520, 360, 200).intersection(wave_strip(100, 840, 590, 760, 12, 4)), "blue")
    t.region("hull", poly([(300, 560), (640, 560), (590, 620), (350, 620)], 10), "brown")
    t.region("sail", poly([(470, 380), (470, 550), (600, 550)], 10), "white")
    t.region("sail_2", poly([(450, 420), (450, 550), (340, 550)], 10), "white", label="Small sail")
    t.region("stand", rect(280, 720, 400, 60, 20), "brown")
    return t


def bandana():
    t = Template("bandana", "Bandana", CAT)
    cloth = poly([(140, 340), (860, 340), (500, 860)], 40)
    t.region("cloth", cloth, "red")
    t.region("knot", circle(500, 300, 70), "red")
    t.region("tail_left", lens((450, 300), 160, 220, 90), "red", label="Left tie")
    t.region("tail_right", lens((550, 300), 20, 220, 90), "red", label="Right tie")
    for i, (x, y) in enumerate([(320, 430), (500, 450), (680, 430), (410, 580), (590, 580), (500, 710)]):
        t.region(f"spot_{i + 1}", circle(x, y, 40), "white", label=f"Spot {i + 1}")
    return t


def treasure_bag():
    t = Template("treasure_bag", "Treasure Sack", CAT)
    sack = blob([(300, 380), (500, 340), (700, 380), (800, 650), (720, 900), (500, 920), (280, 900), (200, 650)])
    t.region("sack", sack, "brown")
    t.region("top", wavy(500, 300, 140, 0.12, 9, ry=70), "brown", label="Sack top")
    t.region("rope", rect(380, 350, 240, 46, 20), "yellow")
    _coin(t, "coin_1", 260, 900, 70, "Coin 1")
    _coin(t, "coin_2", 760, 900, 70, "Coin 2")
    t.region("patch", rect(410, 600, 180, 160, 20), "orange")
    t.region("dollar", star(500, 680, 60), "yellow", label="Star patch")
    return t


def shipwreck():
    t = Template("shipwreck", "Sunken Ship", CAT)
    t.region("water", rect(-20, -20, 1040, 1040), "blue")
    t.region("sand", wave_strip(-10, 1010, 800, 1010, 16, 4), "yellow")
    t.region("hull", rotated(poly([(150, 620), (820, 620), (720, 840), (250, 840)], 30), -10, (500, 730)), "brown")
    t.region("mast", rotated(rect(470, 300, 40, 360, 10), 15, (490, 650)), "brown")
    t.region("sail", rotated(poly([(510, 330), (720, 400), (510, 560)], 16), 15, (490, 650)), "white")
    t.region("window_1", circle(360, 720, 40), "black", label="Window 1")
    t.region("window_2", circle(560, 690, 40), "black", label="Window 2")
    t.region("fish", union(ellipse(760, 280, 80, 46), poly([(830, 280), (900, 230), (900, 330)])), "orange")
    t.region("bubble_1", circle(300, 200, 40), "skyblue", label="Bubble 1")
    t.region("seaweed", band([(880, 1000), (850, 860), (900, 720)], 40), "green")
    t.eye(730, 270, 10)
    return t


def pier():
    t = Template("pier", "Harbour", CAT)
    _sea(t, 620)
    t.region("deck", rect(-20, 520, 620, 70), "brown")
    for i, x in enumerate((60, 260, 460)):
        t.region(f"post_{i + 1}", rect(x, 520, 60, 420, 14), "brown", label=f"Post {i + 1}")
    t.region("boat", poly([(560, 640), (960, 640), (900, 760), (620, 760)], 26), "red")
    t.region("sail", poly([(760, 300), (760, 620), (930, 620)], 10), "white")
    t.line([(750, 290), (750, 640)], 9, smooth=False)
    t.region("barrel", rect(320, 400, 120, 130, 30), "orange")
    t.region("lamp", rect(120, 330, 60, 80, 14), "yellow")
    t.line([(150, 410), (150, 520)], 10, smooth=False)
    t.region("gull", union(lens((560, 180), -20, 100, 40), lens((560, 180), -160, 100, 40)), "white", label="Seagull")
    return t


def pirate_cove():
    t = Template("pirate_cove", "Pirate Cove", CAT)
    t.region("cliff_left", blob([(-20, 200), (200, 160), (320, 400), (260, 700), (-20, 760)]), "grey", label="Left cliff")
    t.region("cliff_right", blob([(1020, 260), (820, 220), (700, 480), (760, 720), (1020, 760)]), "grey", label="Right cliff")
    _sea(t, 640)
    t.region("cave", ellipse(160, 600, 100, 140).intersection(rect(40, 440, 240, 200)), "black")
    t.region("ship_hull", poly([(380, 560), (640, 560), (600, 640), (420, 640)], 20), "brown", label="Ship")
    t.region("ship_sail", poly([(500, 340), (500, 550), (620, 550)], 10), "white", label="Sail")
    t.region("flag", poly([(500, 270), (610, 305), (500, 340)]), "black")
    t.region("moon", circle(500, 140, 70), "yellow")
    t.region("chest", rect(800, 150, 130, 90, 14), "yellow", label="Treasure chest")
    t.line([(495, 300), (495, 560)], 9, smooth=False)
    return t


def gold_cup():
    t = Template("gold_cup", "Golden Cup", CAT)
    t.region("cup", ellipse(500, 280, 220, 260).intersection(rect(280, 280, 440, 260)), "yellow")
    t.region("rim", ellipse(500, 280, 220, 50), "orange")
    t.region("stem", poly([(460, 520), (540, 520), (560, 760), (440, 760)], 14), "yellow")
    t.region("knot", ellipse(500, 620, 70, 40), "orange")
    t.region("base", ellipse(500, 790, 200, 60), "yellow")
    for i, (x, c) in enumerate([(400, "red"), (500, "blue"), (600, "green")]):
        t.region(f"gem_{i + 1}", circle(x, 400, 36), c, label=f"Jewel {i + 1}")
    t.region("sparkle", star(800, 180, 60, 18, n=4, r=4), "yellow")
    return t


def mop_bucket():
    t = Template("mop_bucket", "Mop and Bucket", CAT)
    t.region("deck", rect(-20, 860, 1040, 160), "brown")
    t.region("handle", rotated(rect(560, 100, 40, 640, 14), 15, (580, 740)), "brown", label="Mop handle")
    t.region("mop", wavy(470, 780, 130, 0.12, 12, ry=80).intersection(rect(320, 720, 300, 150)), "white")
    t.region("bucket", poly([(140, 520), (440, 520), (410, 860), (170, 860)], 20), "grey")
    t.region("water", ellipse(290, 520, 150, 34), "skyblue")
    t.region("bubbles", union(circle(220, 470, 34), circle(300, 440, 40), circle(370, 480, 30)), "white")
    t.region("handle_bucket", annulus(290, 520, 170, 140).intersection(rect(110, 350, 360, 170)), "black", label="Bucket handle")
    return t


def treasure_key():
    t = Template("treasure_key", "Treasure Key", CAT)
    a = -30
    key = union(annulus(300, 400, 150, 70), rect(430, 370, 420, 60, 14), rect(700, 430, 50, 110, 10), rect(790, 430, 50, 80, 10))
    t.region("key", rotated(key, a, (500, 500)), "yellow")
    t.region("gem", rotated(circle(300, 400, 70), a, (500, 500)), "red", label="Key jewel")
    t.region("ribbon", rotated(union(lens((300, 250), 200, 120, 60), lens((300, 250), -20, 120, 60)), a, (500, 500)), "blue")
    t.region("sparkle_1", star(800, 200, 60, 18, n=4, r=4), "yellow", label="Sparkle 1")
    t.region("sparkle_2", star(200, 820, 60, 18, n=4, r=4), "yellow", label="Sparkle 2")
    return t


def ship_lantern():
    t = Template("ship_lantern", "Ship Lantern", CAT)
    t.region("ring", annulus(500, 140, 70, 40), "black")
    t.region("cap", poly([(340, 300), (500, 180), (660, 300)], 20), "black")
    t.region("frame", rect(330, 290, 340, 470, 30), "black")
    t.region("glass", rect(370, 330, 260, 390, 20), "yellow")
    t.region("flame", union(circle(500, 560, 50), poly([(455, 545), (500, 430), (545, 545)])), "orange")
    t.region("base", rect(300, 750, 400, 80, 26), "black")
    return t


TEMPLATES = [
    pirate_hat, ship_wheel, spyglass, gold_coins, pirate_cannon, pirate_flag, rowboat, treasure_island, pirate_captain,
    pirate_girl, pirate_boots, water_barrel, cannonballs, crows_nest, pearl_necklace, jewels, sea_serpent, x_marks_spot,
    pirate_cat, ship_bell, ship_in_bottle, bandana, treasure_bag, shipwreck, pier, pirate_cove, gold_cup, mop_bucket,
    treasure_key, ship_lantern,
]
