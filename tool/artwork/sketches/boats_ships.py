"""Boats & Ships: working boats, holiday boats and boats from around the world."""

from lib import Template, annulus, band, circle, ellipse, lens, poly, rect, union
from sketches.kit import rotated, wave_strip, wavy
from sketches.people import kid

CAT = "boats_ships"


def _sea(t, y=700, colour="blue"):
    t.region("sea", wave_strip(-10, 1010, y, 1010, 16, 5), colour)


def _hull(x0, x1, top, depth, slant=80, r=20):
    return poly([(x0, top), (x1, top), (x1 - slant, top + depth), (x0 + slant * 0.6, top + depth)], r)


def _sky(t):
    t.region("sun", circle(860, 130, 75), "yellow")
    t.region("cloud", wavy(170, 140, 110, 0.08, 9, ry=55), "white")


def tugboat():
    t = Template("tugboat", "Tugboat", CAT)
    _sky(t)
    _sea(t)
    t.region("hull", _hull(80, 920, 560, 200), "red")
    t.region("tyres", union(*[annulus(x, 660, 40, 18) for x in (200, 360, 520)]), "black", label="Bumper tyres")
    t.region("cabin", rect(480, 360, 300, 210, 20), "white")
    t.region("windows", union(rect(520, 400, 90, 70, 14), rect(650, 400, 90, 70, 14)), "skyblue")
    t.region("funnel", rect(560, 220, 110, 150, 16), "yellow")
    t.region("funnel_band", rect(560, 260, 110, 40), "black", label="Funnel stripe")
    return t


def fishing_boat():
    t = Template("fishing_boat", "Fishing Boat", CAT)
    _sky(t)
    _sea(t)
    t.region("hull", _hull(120, 880, 560, 180), "blue")
    t.region("cabin", rect(560, 380, 220, 190, 16), "white")
    t.region("window", rect(600, 420, 140, 70, 14), "skyblue")
    t.region("mast", rect(330, 160, 30, 410, 10), "brown")
    t.region("net", poly([(345, 200), (180, 560), (345, 560)], 10), "yellow", label="Fishing net")
    t.region("fish", union(ellipse(260, 800, 60, 30), poly([(310, 800), (350, 770), (350, 830)])), "orange", label="Fish")
    for x in range(200, 345, 40):
        t.line([(x, 520), (345, 300)], 6, smooth=False)
    return t


def houseboat():
    t = Template("houseboat", "Houseboat", CAT)
    _sea(t, 720, "skyblue")
    t.region("hull", rect(80, 600, 840, 160, 30), "green")
    t.region("house", rect(160, 360, 680, 250, 10), "yellow")
    t.region("roof", poly([(120, 380), (300, 220), (700, 220), (880, 380)], 20), "red")
    t.region("windows", union(rect(220, 420, 120, 100, 14), rect(660, 420, 120, 100, 14)), "skyblue")
    t.region("door", rect(440, 420, 120, 190, 14), "brown")
    t.region("plants", union(circle(250, 580, 40), circle(330, 580, 40), circle(680, 580, 40)), "pink", label="Flower pots")
    t.region("chimney", rect(620, 150, 60, 100, 10), "grey")
    return t


def paddle_steamer():
    t = Template("paddle_steamer", "Paddle Steamer", CAT)
    _sea(t, 720, "skyblue")
    t.region("hull", _hull(60, 940, 600, 140, 60), "white")
    t.region("wheel", annulus(500, 600, 160, 100).intersection(rect(320, 420, 360, 180)), "red", label="Paddle wheel")
    t.region("deck", rect(140, 430, 720, 130, 16), "white", label="Deck")
    t.region("windows", union(*[circle(x, 495, 30) for x in (220, 300, 700, 780)]), "skyblue")
    t.region("funnel_1", rect(330, 180, 80, 260, 14), "black", label="Funnel 1")
    t.region("funnel_2", rect(590, 180, 80, 260, 14), "black", label="Funnel 2")
    t.region("bands", union(rect(330, 220, 80, 40), rect(590, 220, 80, 40)), "red", label="Funnel bands")
    t.region("smoke", union(circle(370, 120, 50), circle(630, 110, 60), circle(500, 90, 40)), "grey")
    return t


def catamaran():
    t = Template("catamaran", "Catamaran", CAT)
    _sea(t, 720, "skyblue")
    t.region("hull_left", ellipse(300, 700, 250, 50), "white", label="Left hull")
    t.region("hull_right", ellipse(700, 720, 250, 50), "white", label="Right hull")
    t.region("deck", rect(220, 610, 560, 60, 16), "yellow")
    t.region("mast", rect(485, 120, 30, 500, 10), "grey")
    t.region("sail_main", poly([(470, 140), (470, 590), (200, 590)], 10), "red", label="Main sail")
    t.region("sail_front", poly([(530, 180), (530, 590), (780, 590)], 10), "orange", label="Front sail")
    t.region("sun", circle(860, 140, 70), "yellow")
    return t


def hovercraft():
    t = Template("hovercraft", "Hovercraft", CAT)
    _sea(t, 760, "skyblue")
    t.region("skirt", rect(80, 620, 840, 160, 70), "black", label="Air skirt")
    t.region("body", rect(140, 440, 720, 200, 40), "orange")
    t.region("windows", union(*[rect(200 + k * 140, 480, 100, 80, 16) for k in range(5)]), "skyblue")
    t.region("fans", union(annulus(330, 330, 110, 80), annulus(670, 330, 110, 80)), "grey", label="Fans")
    t.region("fan_blades", union(circle(330, 330, 80), circle(670, 330, 80)), "white", label="Fan middles")
    t.region("spray", union(circle(80, 780, 40), circle(920, 780, 40), circle(140, 820, 30)), "white")
    return t


def speedboat():
    t = Template("speedboat", "Speedboat", CAT)
    _sea(t, 680, "skyblue")
    t.region("wake", poly([(700, 700), (1020, 640), (1020, 760)], 10), "white", label="Splash")
    t.region("hull", poly([(60, 560), (760, 540), (720, 700), (220, 700)], 30), "red")
    t.region("stripe", band([(120, 620), (740, 600)], 30), "white")
    t.region("windscreen", poly([(320, 550), (380, 440), (480, 440), (480, 550)], 10), "skyblue")
    t.region("seat", rect(500, 470, 160, 80, 20), "yellow")
    t.region("engine", rect(740, 480, 80, 160, 20), "black")
    return t


def junk_boat():
    t = Template("junk_boat", "Junk Boat", CAT)
    _sea(t, 740, "skyblue")
    t.region("hull", poly([(80, 600), (920, 600), (820, 780), (180, 780)], 30), "brown")
    t.region("deck_house", rect(620, 500, 200, 110, 10), "red")
    for i, (x, h) in enumerate([(240, 420), (480, 480)]):
        sail = poly([(x - 140, 600 - h), (x + 140, 600 - h + 40), (x + 160, 570), (x - 130, 570)], 20)
        t.region(f"sail_{i + 1}", sail, "orange" if i == 0 else "red", label=f"Sail {i + 1}")
        for y in range(600 - h + 60, 570, 80):
            t.line([(x - 140, y), (x + 150, y + 10)], 7, smooth=False)
    t.region("sun", circle(860, 150, 80), "yellow")
    return t


def narrowboat():
    t = Template("narrowboat", "Canal Boat", CAT)
    t.region("bank", rect(-20, 520, 1040, 120), "green")
    t.region("canal", rect(-20, 640, 1040, 400), "skyblue")
    t.region("hull", rect(40, 600, 920, 120, 20), "black")
    t.region("cabin", rect(100, 450, 760, 160, 20), "green")
    t.region("roof", rect(80, 420, 800, 40, 16), "red")
    t.region("windows", union(*[circle(x, 520, 34) for x in (220, 340, 460, 580, 700)]), "skyblue")
    t.region("pots", union(circle(300, 400, 34), circle(380, 400, 34)), "pink", label="Flower pots")
    t.region("can", rect(600, 340, 70, 90, 14), "yellow", label="Water can")
    return t


def icebreaker():
    t = Template("icebreaker", "Icebreaker", CAT)
    t.region("sea", rect(-20, 700, 1040, 340), "darkblue")
    t.region("ice", union(poly([(-20, 680), (220, 690), (180, 820), (-20, 800)], 10), poly([(780, 700), (1020, 680), (1020, 820), (820, 800)], 10),
                          poly([(80, 880), (300, 860), (280, 960), (60, 960)], 10)), "white")
    t.region("hull", poly([(120, 520), (880, 520), (820, 760), (220, 760)], 30), "red")
    t.region("deck", rect(300, 360, 460, 170, 16), "white")
    t.region("bridge", rect(420, 240, 280, 130, 16), "white", label="Bridge")
    t.region("windows", union(*[rect(450 + k * 80, 280, 50, 50, 10) for k in range(3)]), "skyblue")
    t.region("funnel", rect(620, 140, 80, 110, 14), "yellow")
    t.region("penguin", union(ellipse(900, 640, 40, 60), circle(900, 570, 32)), "black", label="Penguin")
    return t


def container_ship():
    t = Template("container_ship", "Container Ship", CAT)
    _sea(t, 720)
    t.region("hull", _hull(40, 960, 580, 170, 60), "darkblue")
    t.region("containers_1", union(*[rect(100 + c * 130, 470, 120, 110, 6) for c in range(5)]), "red", label="Bottom boxes")
    t.region("containers_2", union(*[rect(160 + c * 130, 360, 120, 110, 6) for c in range(4)]), "yellow", label="Middle boxes")
    t.region("containers_3", union(*[rect(220 + c * 130, 250, 120, 110, 6) for c in range(2)]), "green", label="Top boxes")
    t.region("bridge", rect(780, 300, 140, 280, 14), "white")
    t.region("windows", rect(800, 330, 100, 60, 10), "skyblue")
    return t


def dinghy():
    t = Template("dinghy", "Little Dinghy", CAT)
    _sea(t, 680, "skyblue")
    t.region("tube", ellipse(500, 660, 320, 110), "orange", label="Air tube")
    t.region("inside", ellipse(500, 640, 240, 60), "grey", label="Floor")
    t.region("oar_left", rotated(union(rect(140, 420, 30, 300, 14), ellipse(155, 740, 40, 80)), 20, (155, 600)), "yellow", label="Left oar")
    t.region("oar_right", rotated(union(rect(830, 420, 30, 300, 14), ellipse(845, 740, 40, 80)), -20, (845, 600)), "yellow", label="Right oar")
    t.region("duck", union(ellipse(500, 590, 70, 44), circle(450, 540, 40)), "yellow", label="Duck passenger")
    t.region("beak", poly([(428, 518), (335, 552), (428, 586)], 8), "orange")
    t.eye(445, 530, 9)
    _sky(t)
    return t


def yacht():
    t = Template("yacht", "Yacht", CAT)
    _sea(t, 720)
    t.region("hull", _hull(100, 900, 600, 130, 120), "white")
    t.region("stripe", band([(140, 640), (860, 640)], 26), "blue")
    t.region("cabin", rect(400, 520, 260, 90, 30), "white")
    t.region("mast", rect(515, 100, 26, 500, 10), "grey")
    t.region("main_sail", poly([(500, 120), (500, 500), (220, 500)], 10), "white", label="Main sail")
    t.region("jib", poly([(560, 160), (560, 500), (800, 500)], 10), "skyblue", label="Front sail")
    t.region("flag", poly([(540, 60), (680, 95), (540, 130)], 6), "red")
    return t


def jet_ski():
    t = Template("jet_ski", "Jet Ski", CAT)
    _sea(t, 680, "skyblue")
    t.region("spray", union(circle(840, 640, 60), circle(920, 600, 50), circle(900, 690, 40)), "white")
    t.region("body", poly([(100, 640), (760, 600), (820, 700), (180, 720)], 40), "green")
    t.region("seat", rect(440, 540, 260, 70, 30), "black")
    t.region("handle", band([(300, 600), (330, 470), (400, 450)], 30), "grey")
    k = kid(t, 520, 640, 0.55, top="orange", bottom="blue", shoes="black", arms="forward", legs="knees", hair="black")
    t.region("vest", rect(k["neck"][0] - 40, k["neck"][1] + 10, 80, 70, 20), "yellow", label="Life jacket")
    return t


def fireboat():
    t = Template("fireboat", "Fireboat", CAT)
    _sea(t, 720)
    t.region("jet_left", band([(260, 420), (140, 200), (40, 260)], 40), "skyblue", label="Water jet")
    t.region("jet_right", band([(700, 400), (840, 160), (960, 220)], 40), "skyblue", label="Water jet 2")
    t.region("hull", _hull(80, 920, 580, 170), "red")
    t.region("cabin", rect(320, 380, 360, 210, 20), "white")
    t.region("windows", union(rect(360, 420, 120, 80, 14), rect(520, 420, 120, 80, 14)), "skyblue")
    t.region("cannons", union(rect(230, 410, 60, 180, 16), rect(680, 400, 60, 190, 16)), "yellow", label="Water cannons")
    t.region("light", circle(500, 350, 40), "blue")
    return t


def tall_ship():
    t = Template("tall_ship", "Tall Ship", CAT)
    _sea(t, 760)
    t.region("hull", _hull(100, 900, 620, 190, 100), "brown")
    t.region("stripe", band([(130, 670), (880, 670)], 30), "yellow")
    for i, x in enumerate((280, 500, 720)):
        t.region(f"mast_{i + 1}", rect(x - 12, 120, 24, 520, 8), "brown", label=f"Mast {i + 1}")
    for i, x in enumerate((280, 500, 720)):
        for j, (y, h) in enumerate([(170, 140), (340, 200)]):
            w = 150 + j * 40
            sail = poly([(x - w / 2 + 10, y), (x + w / 2 - 10, y), (x + w / 2, y + h), (x - w / 2, y + h)], 16)
            t.region(f"sail_{i + 1}_{j + 1}", sail, "white", label=f"Sail {i * 2 + j + 1}")
    t.region("flag", poly([(500, 80), (600, 105), (500, 130)]), "red")
    return t


def barge():
    t = Template("barge", "River Barge", CAT)
    t.region("river", rect(-20, 640, 1040, 400), "skyblue")
    t.region("bank", wave_strip(-10, 1010, 360, 660, 14, 3), "green")
    t.region("hull", rect(60, 580, 880, 140, 20), "black")
    t.region("cargo", union(ellipse(300, 580, 200, 80), ellipse(560, 580, 160, 70)), "yellow", label="Sand cargo")
    t.region("cabin", rect(760, 440, 150, 150, 14), "red")
    t.region("window", rect(790, 470, 90, 60, 10), "skyblue")
    t.region("tree", union(circle(160, 280, 100), rect(140, 340, 40, 120)), "lightgreen")
    return t


def coracle():
    t = Template("coracle", "Coracle", CAT)
    _sea(t, 700, "skyblue")
    t.region("bowl", ellipse(500, 680, 300, 130).intersection(rect(180, 640, 640, 200)), "brown", label="Round boat")
    t.region("rim", ellipse(500, 640, 310, 60), "orange")
    t.region("inside", ellipse(500, 640, 260, 40), "brown", label="Inside")
    t.region("paddle", rotated(union(rect(680, 300, 30, 380, 14), ellipse(695, 700, 46, 90)), 20, (695, 500)), "yellow")
    t.region("frog", union(ellipse(470, 600, 70, 50), circle(440, 550, 28), circle(500, 550, 28)), "green", label="Frog sailor")
    t.dot(440, 550, 10)
    t.dot(500, 550, 10)
    _sky(t)
    return t


def dragon_boat():
    t = Template("dragon_boat", "Dragon Boat", CAT)
    _sea(t, 680, "skyblue")
    t.region("hull", poly([(160, 600), (880, 600), (840, 700), (200, 700)], 30), "red")
    t.region("tail", poly([(860, 600), (960, 480), (930, 620)], 16), "green")
    t.region("neck", band([(190, 620), (130, 500), (160, 400)], 60), "green")
    t.region("head", ellipse(180, 380, 90, 60), "green")
    t.region("mane", lens((220, 340), -60, 120, 50), "yellow")
    t.region("scales", union(*[circle(260 + k * 80, 650, 26) for k in range(8)]), "yellow")
    t.region("drum", rect(460, 520, 100, 80, 16), "orange")
    t.region("paddles", union(*[rotated(rect(x, 560, 20, 160, 8), 20, (x, 600)) for x in (320, 420, 620, 720)]), "brown")
    t.eye(150, 370, 12)
    return t


def dhow():
    t = Template("dhow", "Dhow", CAT)
    _sea(t, 740, "skyblue")
    t.region("hull", poly([(60, 560), (940, 600), (820, 760), (200, 760)], 30), "brown")
    t.region("mast", rect(480, 200, 28, 400, 10), "brown", label="Mast")
    t.region("sail", poly([(200, 560), (760, 140), (720, 560)], 20), "white")
    t.region("flag", poly([(500, 120), (620, 160), (500, 200)], 6), "green")
    t.region("sun", circle(160, 180, 90), "orange")
    return t


def outrigger_canoe():
    t = Template("outrigger_canoe", "Outrigger Canoe", CAT)
    _sea(t, 640, "teal")
    t.region("float", ellipse(560, 560, 280, 30), "yellow", label="Float")
    t.region("arms", union(band([(360, 650), (420, 560)], 26, smooth=False), band([(660, 650), (720, 560)], 26, smooth=False)), "brown",
             label="Side arms")
    t.region("canoe", ellipse(480, 680, 400, 60).intersection(rect(60, 640, 840, 120)), "red")
    t.region("island", ellipse(820, 520, 160, 60), "yellow", label="Island")
    t.region("palm", union(lens((820, 360), -150, 160, 50), lens((820, 360), -30, 160, 50), lens((820, 360), -90, 140, 50)), "green")
    t.region("trunk", band([(820, 480), (830, 420), (820, 360)], 26), "brown")
    t.region("sun", circle(160, 160, 80), "yellow")
    return t


def glass_bottom_boat():
    t = Template("glass_bottom_boat", "Glass-bottom Boat", CAT)
    t.region("sea", rect(-20, 360, 1040, 660), "skyblue")
    t.region("hull", poly([(120, 300), (880, 300), (800, 460), (200, 460)], 20), "white")
    t.region("glass", poly([(260, 420), (740, 420), (720, 460), (280, 460)], 6).buffer(10), "skyblue", label="Glass floor")
    t.region("canopy", rect(200, 160, 600, 50, 20), "orange")
    t.line([(240, 210), (240, 300)], 9, smooth=False)
    t.line([(760, 210), (760, 300)], 9, smooth=False)
    t.region("fish", union(ellipse(400, 700, 90, 50), poly([(480, 700), (540, 660), (540, 740)])), "yellow")
    t.region("coral", union(circle(700, 900, 80), circle(780, 860, 60), circle(620, 880, 50)), "pink")
    t.region("turtle", union(ellipse(240, 860, 90, 60), circle(150, 850, 34)), "green")
    return t


def swan_pedalo():
    t = Template("swan_pedalo", "Swan Pedalo", CAT)
    t.region("lake", wave_strip(-10, 1010, 640, 1010, 12, 5), "skyblue")
    t.region("body", ellipse(500, 640, 340, 130), "white", label="Swan boat")
    t.region("wing", lens((480, 600), 10, 380, 120), "white")
    t.region("neck", band([(240, 600), (180, 420), (230, 260)], 70), "white")
    t.region("head", circle(250, 250, 60), "white")
    t.region("beak", poly([(205, 230), (115, 265), (205, 295)], 8), "orange")
    t.region("seat", rect(440, 480, 200, 70, 20), "pink")
    t.region("tree", union(circle(860, 260, 110), rect(840, 340, 40, 200)), "green")
    t.eye(250, 240, 11)
    return t


def bumper_boat():
    t = Template("bumper_boat", "Bumper Boat", CAT)
    t.region("pool", rect(-20, -20, 1040, 1040), "skyblue")
    for i, (x, y, c) in enumerate([(320, 400, "red"), (700, 640, "yellow")]):
        k = i + 1
        t.region(f"ring_{k}", annulus(x, y, 200, 120), c, label=f"Boat {k}")
        t.region(f"seat_{k}", circle(x, y, 120), "white", label=f"Boat {k} seat")
        t.region(f"wheel_{k}", annulus(x, y - 30, 50, 30), "black", label=f"Boat {k} wheel")
    t.region("ball", circle(820, 220, 60), "orange", label="Beach ball")
    return t


def lifeboat():
    t = Template("lifeboat", "Lifeboat", CAT)
    _sea(t, 700)
    t.region("hull", _hull(100, 900, 560, 180), "orange")
    t.region("cabin", rect(320, 340, 380, 230, 30), "white")
    t.region("windows", union(*[rect(360 + k * 110, 390, 80, 70, 14) for k in range(3)]), "skyblue")
    t.region("light", circle(510, 300, 40), "blue")
    t.region("ring", annulus(780, 470, 70, 40), "red", label="Life ring")
    t.region("stripe", band([(130, 620), (870, 620)], 30), "white")
    return t


def research_ship():
    t = Template("research_ship", "Science Ship", CAT)
    _sea(t, 700)
    t.region("hull", _hull(60, 940, 560, 170), "white")
    t.region("stripe", band([(100, 620), (900, 620)], 30), "teal")
    t.region("bridge", rect(560, 360, 280, 210, 16), "white")
    t.region("windows", rect(590, 400, 220, 60, 12), "skyblue")
    t.region("crane", band([(160, 560), (240, 300), (400, 260)], 30, smooth=False), "yellow")
    t.line([(400, 260), (400, 620)], 7, smooth=False)
    t.region("sub", union(ellipse(400, 860, 120, 60), rect(380, 780, 40, 50, 10)), "yellow", label="Mini submarine")
    t.region("dish", circle(700, 300, 60).intersection(rect(640, 240, 120, 60)), "grey", label="Dish")
    return t


def marina():
    t = Template("marina", "Marina", CAT)
    t.region("water", rect(-20, 400, 1040, 620), "skyblue")
    t.region("jetty", union(rect(-20, 560, 1040, 60), rect(460, 560, 80, 460)), "brown")
    for i, (x, y, c) in enumerate([(220, 460, "red"), (780, 460, "blue"), (220, 760, "yellow"), (780, 760, "green")]):
        t.region(f"boat_{i + 1}", ellipse(x, y, 160, 50), c, label=f"Boat {i + 1}")
        t.region(f"sail_{i + 1}", poly([(x, y - 200), (x, y - 50), (x + 120, y - 50)], 10), "white", label=f"Sail {i + 1}")
    t.region("sun", circle(500, 160, 90), "yellow")
    return t


def sailor_kid():
    t = Template("sailor_kid", "Little Sailor", CAT)
    _sea(t, 760)
    k = kid(t, 450, 960, 1.1, top="white", bottom="darkblue", shoes="black", arms="wave", hair_style="none")
    hx, hy = k["head"]
    t.region("hat", union(ellipse(hx, hy - 70, 140, 40), ellipse(hx, hy - 100, 100, 60).intersection(rect(hx - 110, hy - 170, 220, 80))), "white",
             label="Sailor hat")
    t.region("collar", poly([(hx - 110, hy + 120), (hx + 110, hy + 120), (hx, hy + 230)], 10), "blue", label="Sailor collar")
    t.region("anchor", union(rect(800, 300, 30, 220, 10), annulus(815, 280, 34, 16), annulus(815, 470, 90, 60).intersection(rect(700, 470, 230, 100))),
             "grey", label="Anchor flag")
    return t


def canal_lock():
    t = Template("canal_lock", "Canal Lock", CAT)
    t.region("walls", union(rect(-20, 380, 180, 640), rect(840, 380, 200, 640)), "grey", label="Stone walls")
    t.region("water", rect(160, 560, 680, 460), "skyblue")
    t.region("gate", rect(160, 380, 680, 140, 10), "brown", label="Lock gate")
    t.region("beams", union(band([(40, 360), (300, 400)], 34, smooth=False), band([(960, 360), (700, 400)], 34, smooth=False)), "black",
             label="Gate arms")
    t.region("boat", rect(280, 620, 440, 120, 20), "red", label="Canal boat")
    t.region("cabin", rect(360, 540, 280, 90, 14), "green")
    t.region("grass", rect(-20, -20, 1040, 400), "green")
    return t


def bath_toy_boat():
    t = Template("bath_toy_boat", "Bath Boat", CAT)
    t.region("bath", rect(60, 400, 880, 420, 80), "white", label="Bath")
    t.region("water", rect(100, 520, 800, 260, 60), "skyblue", label="Bath water")
    t.region("bubbles", union(*[circle(x, 520, r) for x, r in [(160, 50), (260, 40), (720, 50), (820, 40)]]), "white", label="Bubbles")
    t.region("hull", poly([(320, 520), (680, 520), (620, 620), (380, 620)], 20), "yellow", label="Toy boat")
    t.region("sail", poly([(500, 300), (500, 510), (640, 510)], 10), "red")
    t.region("duck", union(ellipse(260, 640, 70, 44), circle(220, 590, 40)), "yellow", label="Rubber duck")
    t.region("feet", union(rect(140, 820, 60, 100, 20), rect(800, 820, 60, 100, 20)), "grey", label="Bath feet")
    t.eye(210, 580, 9)
    return t


TEMPLATES = [
    tugboat, fishing_boat, houseboat, paddle_steamer, catamaran, hovercraft, speedboat, junk_boat, narrowboat, icebreaker, container_ship,
    dinghy, yacht, jet_ski, fireboat, tall_ship, barge, coracle, dragon_boat, dhow, outrigger_canoe, glass_bottom_boat, swan_pedalo,
    bumper_boat, lifeboat, research_ship, marina, sailor_kid, canal_lock, bath_toy_boat,
]
