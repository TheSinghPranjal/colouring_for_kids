"""Travel Time: suitcases, ways to travel and famous places around the world."""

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

CAT = "travel_time"


def _sky(t, sun=True, cloud=True):
    if sun:
        t.region("sun", circle(860, 140, 80), "yellow")
    if cloud:
        t.region("cloud", wavy(170, 150, 110, 0.08, 9, ry=55), "white")


def _ground(t, y=880, colour="green"):
    t.region("ground", wave_strip(-10, 1010, y, 1010, 10, 5), colour)


def _wheels(t, xs, y, r=60, hub=24):
    for i, x in enumerate(xs):
        t.region(f"wheel_{i + 1}", circle(x, y, r), "black", label=f"Wheel {i + 1}")
        if hub >= 30:
            t.region(f"hub_{i + 1}", circle(x, y, hub), "grey", label=f"Hub {i + 1}")


def suitcase():
    t = Template("suitcase", "Suitcase", CAT)
    t.region("handle", rect(410, 180, 180, 120, 40).difference(rect(450, 220, 100, 80, 20)), "black")
    case = rect(180, 280, 640, 560, 50)
    t.region("case", case, "red")
    t.region("strap", rect(180, 520, 640, 80), "brown")
    t.region("sticker_1", circle(320, 400, 60), "yellow", label="Sticker 1")
    t.region("sticker_2", star(680, 720, 70), "blue", label="Sticker 2")
    t.region("sticker_3", rect(300, 660, 140, 100, 16), "green", label="Sticker 3")
    t.region("buckle", rect(460, 530, 80, 60, 10), "yellow")
    _wheels(t, (260, 740), 870, 40, 16)
    return t


def passport():
    t = Template("passport", "Passport", CAT)
    t.region("book", rotated(rect(260, 160, 480, 660, 30), -8), "blue")
    t.region("globe", rotated(circle(500, 470, 150), -8), "white")
    t.region("land", rotated(union(ellipse(450, 430, 70, 50), ellipse(560, 520, 60, 40)), -8).intersection(rotated(circle(500, 470, 150), -8)), "green")
    t.region("band", rotated(rect(260, 700, 480, 50), -8), "yellow")
    t.region("stamp", rotated(circle(780, 780, 90), 10), "red", label="Stamp")
    t.region("stamp_star", star(780, 780, 55), "white", label="Stamp star")
    return t


def postcard():
    t = Template("postcard", "Postcard", CAT)
    t.region("card", rect(100, 200, 800, 560, 20), "white")
    t.region("picture", rect(140, 240, 380, 480, 10), "skyblue")
    t.region("sea", rect(140, 560, 380, 160), "blue")
    t.region("sun", circle(400, 360, 60), "yellow")
    t.region("island", ellipse(260, 570, 110, 40), "yellow")
    t.region("stamp", rect(720, 260, 140, 150, 10), "pink")
    t.region("stamp_heart", union(circle(775, 330, 28), circle(805, 330, 28), poly([(748, 340), (832, 340), (790, 385)])), "red",
             label="Stamp heart")
    for y in (480, 560, 640):
        t.line([(560, y), (860, y)], 8, smooth=False)
    t.line([(540, 260), (540, 720)], 8, smooth=False)
    return t


def world_map():
    t = Template("world_map", "World Map", CAT)
    t.region("sea", rect(60, 160, 880, 600, 30), "skyblue")
    lands = [blob([(150, 260), (320, 230), (380, 330), (300, 420), (200, 400)]),
             blob([(300, 460), (380, 450), (390, 600), (330, 700), (290, 560)]),
             blob([(460, 250), (560, 230), (580, 300), (500, 330)]),
             blob([(480, 360), (600, 360), (620, 520), (540, 620), (480, 480)]),
             blob([(600, 230), (820, 240), (860, 380), (720, 420), (620, 330)]),
             blob([(740, 540), (860, 540), (860, 640), (760, 640)])]
    for i, g in enumerate(lands):
        t.region(f"land_{i + 1}", g, ["green", "orange", "lightgreen", "yellow", "green", "orange"][i], label=f"Land {i + 1}")
    t.region("pin", union(circle(550, 420, 40), poly([(515, 435), (585, 435), (550, 500)])), "red", label="Map pin")
    return t


def travel_pillow():
    t = Template("travel_pillow", "Travel Pillow", CAT)
    pillow = annulus(500, 500, 330, 140).difference(poly([(500, 500), (380, 900), (620, 900)]))
    t.region("pillow", pillow, "purple")
    for i, (x, y) in enumerate([(300, 330), (500, 230), (700, 330), (760, 560), (240, 560)]):
        t.region(f"star_{i + 1}", star(x, y, 50), "yellow", label=f"Star {i + 1}")
    t.region("mask", union(ellipse(420, 830, 110, 60), ellipse(580, 830, 110, 60)), "pink", label="Sleep mask")
    t.sleepy_eye(420, 830, 60)
    t.sleepy_eye(580, 830, 60)
    return t


def luggage_tag():
    t = Template("luggage_tag", "Luggage Tag", CAT)
    tag = rotated(poly([(300, 280), (600, 220), (760, 400), (800, 760), (340, 820)], 30), -10, (550, 520))
    t.region("tag", tag, "orange")
    t.region("window", rotated(rect(400, 460, 300, 220, 16), -10, (550, 520)), "white", label="Name window")
    t.region("hole", circle(560, 320, 40), "white")
    t.region("strap", band([(560, 300), (470, 160), (300, 120), (200, 220)], 34), "black")
    t.region("tag_star", star(550, 570, 80), "blue", label="Tag star")
    return t


def control_tower():
    t = Template("control_tower", "Control Tower", CAT)
    _ground(t, 880, "grey")
    t.region("tower", poly([(440, 420), (560, 420), (600, 900), (400, 900)], 10), "white")
    t.region("cab", poly([(300, 280), (700, 280), (640, 440), (360, 440)], 20), "skyblue", label="Glass room")
    t.region("roof", rect(280, 220, 440, 70, 20), "red")
    t.region("mast", rect(485, 90, 30, 140), "grey")
    t.region("light", circle(500, 90, 40), "red")
    t.region("door", rect(460, 780, 80, 120, 20), "blue")
    t.region("plane", union(rect(620, 610, 300, 50, 24), poly([(740, 610), (800, 520), (840, 610)]), rect(870, 580, 30, 40)), "white",
             label="Plane")
    return t


def cruise_ship():
    t = Template("cruise_ship", "Cruise Ship", CAT)
    t.region("sea", wave_strip(-10, 1010, 720, 1010, 18, 5), "blue")
    t.region("hull", poly([(60, 560), (940, 560), (840, 760), (140, 760)], 30), "darkblue")
    t.region("deck_1", rect(150, 440, 680, 130, 16), "white", label="Lower deck")
    t.region("deck_2", rect(240, 330, 500, 120, 16), "white", label="Upper deck")
    t.region("funnel_1", poly([(400, 200), (480, 200), (470, 330), (410, 330)], 10), "red", label="Funnel 1")
    t.region("funnel_2", poly([(540, 200), (620, 200), (610, 330), (550, 330)], 10), "red", label="Funnel 2")
    t.region("stripe", rect(80, 600, 840, 40), "red")
    for x in range(200, 800, 80):
        t.dot(x, 500, 18)
    for x in range(290, 720, 80):
        t.dot(x, 390, 16)
    return t


def hotel():
    t = Template("hotel", "Hotel", CAT)
    _sky(t)
    t.region("building", rect(200, 240, 600, 660, 10), "pink")
    t.region("roof", rect(180, 220, 640, 50, 16), "purple")
    for i in range(9):
        x = 270 + (i % 3) * 170
        y = 300 + (i // 3) * 140
        t.region(f"window_{i + 1}", rect(x, y, 100, 90, 12), "skyblue", label=f"Window {i + 1}")
    t.region("door", rect(420, 740, 160, 160, 20), "yellow")
    t.region("awning", rect(390, 700, 220, 50, 20), "red")
    return t


def luggage_trolley():
    t = Template("luggage_trolley", "Luggage Trolley", CAT)
    t.region("handle", rect(140, 180, 50, 600, 20), "grey")
    t.region("grip", rect(120, 160, 160, 50, 20), "blue")
    t.region("base", rect(160, 760, 680, 50, 20), "grey")
    t.region("case_big", rect(250, 400, 360, 360, 30), "green", label="Big suitcase")
    t.region("case_small", rect(300, 220, 260, 190, 26), "yellow", label="Small suitcase")
    t.region("bag", ellipse(720, 680, 120, 90), "orange", label="Bag")
    t.region("bag_strap", annulus(720, 600, 90, 60).intersection(rect(620, 500, 200, 100)), "brown", label="Bag strap")
    _wheels(t, (250, 760), 840, 50, 20)
    return t


def jumbo_jet():
    t = Template("jumbo_jet", "Jumbo Jet", CAT)
    _sky(t, sun=False)
    t.region("wing_back", poly([(560, 460), (760, 260), (820, 270), (680, 480)], 16), "grey", label="Back wing")
    t.region("tail", poly([(800, 470), (900, 260), (960, 270), (930, 480)], 16), "red")
    t.region("body", union(rect(150, 420, 780, 150, 75)), "white")
    t.region("nose", ellipse(160, 495, 110, 75).intersection(rect(40, 400, 160, 200)), "white")
    t.region("cockpit", poly([(120, 450), (220, 450), (220, 490), (100, 490)], 10), "skyblue")
    t.region("wing_front", poly([(460, 540), (700, 760), (780, 760), (620, 540)], 16), "grey", label="Front wing")
    t.region("stripe", rect(150, 520, 780, 30), "blue")
    t.region("engine", rect(600, 640, 120, 60, 30), "red")
    for x in range(280, 860, 70):
        t.dot(x, 470, 15, "#1F1B2E")
    return t


def seaplane():
    t = Template("seaplane", "Seaplane", CAT)
    t.region("sea", wave_strip(-10, 1010, 760, 1010, 18, 5), "skyblue")
    t.region("float_left", ellipse(330, 720, 200, 40), "yellow", label="Float 1")
    t.region("float_right", ellipse(680, 730, 200, 40), "yellow", label="Float 2")
    t.line([(330, 680), (380, 560)], 12, smooth=False)
    t.line([(680, 690), (620, 560)], 12, smooth=False)
    t.region("body", union(ellipse(500, 500, 330, 90), poly([(760, 480), (900, 340), (920, 520)], 16)), "red")
    t.region("wing", rect(260, 380, 500, 50, 20), "white")
    t.region("window", ellipse(310, 480, 60, 40), "skyblue")
    t.region("propeller", ellipse(150, 500, 20, 120), "grey")
    _sky(t)
    return t


def map_pin():
    t = Template("map_pin", "Map Pin", CAT)
    t.region("paper", rotated(rect(100, 500, 800, 420, 10), 4), "white", label="Map")
    t.region("road", band([(120, 820), (400, 700), (600, 780), (880, 620)], 40), "grey")
    t.region("lake", ellipse(250, 600, 100, 60), "skyblue")
    t.region("park", ellipse(750, 800, 110, 70), "green")
    pin = union(circle(500, 330, 200), poly([(320, 400), (680, 400), (500, 760)], 30))
    t.region("pin", pin, "red")
    t.region("pin_middle", circle(500, 330, 90), "white", label="Pin middle")
    t.region("heart", union(circle(475, 320, 30), circle(525, 320, 30), poly([(447, 330), (553, 330), (500, 385)])), "pink")
    return t


def roof_box_car():
    t = Template("roof_box_car", "Holiday Car", CAT)
    _ground(t, 860, "grey")
    t.region("roof_box", rect(300, 200, 380, 100, 50), "yellow", label="Roof box")
    t.region("bars", rect(300, 290, 380, 30, 10), "black", label="Roof bars")
    t.region("body", union(rect(120, 480, 760, 220, 60), poly([(260, 320), (700, 320), (790, 500), (180, 500)], 40)), "blue")
    t.region("window_1", poly([(290, 350), (470, 350), (470, 480), (230, 480)], 16), "skyblue", label="Window 1")
    t.region("window_2", poly([(500, 350), (680, 350), (750, 480), (500, 480)], 16), "skyblue", label="Window 2")
    t.region("light", rect(820, 540, 60, 50, 14), "yellow", label="Headlight")
    _wheels(t, (280, 720), 720, 85, 34)
    return t


def caravan():
    t = Template("caravan", "Caravan", CAT)
    _ground(t, 880)
    _sky(t, cloud=False)
    t.region("body", rect(140, 340, 620, 420, 90), "white")
    t.region("stripe", rect(140, 560, 620, 60), "orange")
    t.region("window", rect(220, 410, 200, 120, 30), "skyblue")
    t.region("door", rect(520, 410, 140, 300, 30), "orange")
    t.region("hitch", rect(750, 690, 180, 30, 10), "grey")
    t.region("flower_box", rect(220, 530, 200, 30, 10), "brown", label="Flower box")
    _wheels(t, (420,), 780, 90, 36)
    return t


def double_decker_bus():
    t = Template("double_decker_bus", "Double-decker Bus", CAT)
    _ground(t, 880, "grey")
    t.region("body", rect(120, 200, 760, 600, 50), "red")
    t.region("windows_top", rect(170, 250, 660, 140, 20), "skyblue", label="Top windows")
    t.region("windows_bottom", rect(170, 480, 480, 130, 20), "skyblue", label="Bottom windows")
    t.region("door", rect(690, 480, 140, 280, 16), "yellow")
    t.region("stripe", rect(120, 410, 760, 40), "yellow")
    for x in (330, 500, 660):
        t.line([(x, 255), (x, 385)], 10, smooth=False)
    for x in (330, 490):
        t.line([(x, 485), (x, 605)], 10, smooth=False)
    _wheels(t, (280, 720), 810, 80, 32)
    return t


def tuk_tuk():
    t = Template("tuk_tuk", "Auto Rickshaw", CAT)
    _ground(t, 880, "grey")
    t.region("roof", union(rect(180, 220, 560, 80, 40), ellipse(460, 240, 280, 60).intersection(rect(180, 180, 560, 60))), "black")
    t.region("body", poly([(180, 300), (600, 300), (780, 520), (780, 760), (180, 760)], 40), "yellow")
    t.region("cab_back", rect(200, 300, 260, 300, 20), "green", label="Back seat")
    t.region("seat", rect(230, 460, 200, 80, 20), "red")
    t.region("window", poly([(560, 330), (620, 330), (740, 500), (600, 500)], 16), "skyblue")
    t.region("light", circle(790, 600, 40), "white", label="Headlight")
    _wheels(t, (300, 680), 780, 80, 32)
    return t


def gondola():
    t = Template("gondola", "Gondola", CAT)
    t.region("water", wave_strip(-10, 1010, 640, 1010, 16, 6), "skyblue")
    t.region("building_left", rect(-20, 100, 260, 560), "orange", label="Left building")
    t.region("building_right", rect(760, 160, 280, 500), "pink", label="Right building")
    t.region("window_left", union(rect(60, 220, 90, 140, 40)), "skyblue", label="Left window")
    t.region("window_right", union(rect(850, 280, 90, 140, 40)), "skyblue", label="Right window")
    boat = band([(120, 560), (300, 640), (700, 640), (900, 540)], 60)
    t.region("boat", boat, "black")
    t.region("seat", rect(420, 560, 160, 50, 16), "red")
    t.region("oar", band([(700, 300), (760, 700)], 24, smooth=False), "brown")
    t.region("flag", poly([(120, 400), (220, 430), (120, 460)]), "red")
    t.line([(120, 400), (120, 560)], 8, smooth=False)
    return t


def eiffel_tower():
    t = Template("eiffel_tower", "Eiffel Tower", CAT)
    _ground(t, 900)
    _sky(t)
    t.region("legs", poly([(200, 900), (420, 520), (580, 520), (800, 900), (640, 900), (500, 720), (360, 900)], 10), "brown",
             label="Tower legs")
    t.region("deck_1", rect(330, 500, 340, 50, 10), "brown", label="First deck")
    t.region("middle", poly([(420, 500), (460, 300), (540, 300), (580, 500)], 6), "brown", label="Middle part")
    t.region("deck_2", rect(420, 280, 160, 40, 10), "brown", label="Second deck")
    t.region("top", poly([(470, 290), (490, 90), (510, 90), (530, 290)], 6), "brown")
    t.region("arch", ellipse(500, 900, 140, 180).intersection(rect(360, 720, 280, 180)), "skyblue", label="Arch")
    t.region("flag", poly([(500, 20), (610, 55), (500, 90)]), "red")
    return t


def taj_mahal():
    t = Template("taj_mahal", "Taj Mahal", CAT)
    t.region("pool", rect(380, 860, 240, 140), "skyblue", label="Pool")
    t.region("base", rect(100, 760, 800, 100, 10), "white", label="Platform")
    t.region("minaret_left", union(rect(120, 360, 60, 400, 10), circle(150, 350, 40)), "white", label="Left tower")
    t.region("minaret_right", union(rect(820, 360, 60, 400, 10), circle(850, 350, 40)), "white", label="Right tower")
    t.region("building", rect(260, 480, 480, 280, 10), "white")
    t.region("dome", union(ellipse(500, 400, 170, 180).intersection(rect(320, 200, 360, 280)), poly([(480, 230), (500, 120), (520, 230)])),
             "white", label="Big dome")
    t.region("door", union(rect(440, 600, 120, 160), circle(500, 600, 60)), "skyblue")
    t.region("dome_left", ellipse(320, 470, 50, 50).intersection(rect(270, 410, 100, 70)), "white", label="Small dome 1")
    t.region("dome_right", ellipse(680, 470, 50, 50).intersection(rect(630, 410, 100, 70)), "white", label="Small dome 2")
    t.region("sun", circle(860, 140, 70), "orange")
    return t


def leaning_tower():
    t = Template("leaning_tower", "Leaning Tower", CAT)
    _ground(t, 880)
    _sky(t)
    tower = rotated(rect(380, 200, 240, 700, 30), 6, (500, 880))
    t.region("tower", tower, "white")
    for i, y in enumerate((320, 460, 600, 740)):
        t.region(f"ring_{i + 1}", rotated(rect(360, y, 280, 30, 10), 6, (500, 880)), "grey", label=f"Floor {i + 1}")
    t.region("top", rotated(rect(410, 150, 180, 70, 20), 6, (500, 880)), "grey")
    t.region("door", rotated(union(rect(460, 790, 80, 100), circle(500, 790, 40)), 6, (500, 880)), "brown")
    return t


def pagoda():
    t = Template("pagoda", "Pagoda", CAT)
    _ground(t, 900)
    for i, (y, w) in enumerate([(220, 200), (400, 280), (580, 360)]):
        k = i + 1
        t.region(f"wall_{k}", rect(500 - w * 0.6 / 1.2, y, w * 0.85, 140, 6).intersection(rect(500 - w / 2, y, w, 200)), "white",
                 label=f"Floor {k}")
    for i, (y, w) in enumerate([(220, 260), (400, 340), (580, 420)]):
        roof = poly([(500 - w / 2 - 40, y + 20), (500 - w / 2 + 40, y - 40), (500 + w / 2 - 40, y - 40), (500 + w / 2 + 40, y + 20)], 10)
        t.region(f"roof_{i + 1}", roof, "red", label=f"Roof {i + 1}")
    t.region("base", rect(260, 740, 480, 160, 10), "white")
    t.region("door", rect(440, 780, 120, 120, 20), "brown")
    t.region("spire", poly([(480, 180), (500, 60), (520, 180)], 6), "yellow")
    return t


def great_wall():
    t = Template("great_wall", "Great Wall", CAT)
    t.region("hills", blob([(-20, 520), (200, 380), (450, 460), (700, 340), (1020, 420), (1020, 1020), (-20, 1020)]), "green")
    wall = band([(-20, 900), (240, 700), (500, 640), (720, 520), (1020, 440)], 90)
    t.region("wall", wall, "brown")
    t.region("tower_1", rect(200, 560, 120, 170, 10), "orange", label="Watch tower 1")
    t.region("tower_2", rect(660, 400, 110, 150, 10), "orange", label="Watch tower 2")
    t.region("window_1", rect(240, 610, 40, 50, 10), "black", label="Tower window 1")
    t.region("window_2", rect(695, 440, 40, 50, 10), "black", label="Tower window 2")
    _sky(t)
    return t


def opera_house():
    t = Template("opera_house", "Opera House", CAT)
    t.region("sea", wave_strip(-10, 1010, 760, 1010, 14, 5), "blue")
    t.region("base", rect(120, 660, 760, 110, 10), "brown")
    sails = [((180, 670), (420, 330), (460, 670)), ((380, 670), (640, 260), (680, 670)), ((600, 670), (820, 380), (860, 670))]
    for i, (a, b, c) in enumerate(sails):
        g = poly([a, (b[0] - 40, b[1] + 60), b, (c[0] - 20, (b[1] + c[1]) / 2), c], 10)
        t.region(f"shell_{i + 1}", g, "white", label=f"Roof shell {i + 1}")
    t.region("boat", poly([(120, 820), (320, 820), (290, 870), (150, 870)], 10), "red")
    _sky(t)
    return t


def colosseum():
    t = Template("colosseum", "Colosseum", CAT)
    _ground(t, 880, "yellow")
    _sky(t, cloud=False)
    body = rect(100, 300, 800, 580, 20).difference(poly([(700, 280), (920, 280), (920, 520)]))
    t.region("wall", body, "orange")
    k = 0
    for row, y in enumerate((360, 520, 700)):
        for x in range(160, 860, 140):
            if (row == 0 and x > 620) or (row == 2 and x > 700):
                continue
            k += 1
            t.region(f"arch_{k}", union(rect(x, y + 30, 80, 100), circle(x + 40, y + 30, 40)), "brown", label=f"Arch {k}")
    return t


def night_train():
    t = Template("night_train", "Night Train", CAT)
    t.region("moon", circle(820, 160, 90).difference(circle(860, 130, 80)), "yellow")
    t.region("star_1", star(200, 150, 50), "yellow", label="Star 1")
    t.region("star_2", star(500, 120, 40), "yellow", label="Star 2")
    t.region("track", rect(-20, 800, 1040, 50), "brown")
    t.region("engine", union(rect(620, 440, 300, 330, 30), rect(560, 560, 80, 210)), "blue")
    t.region("chimney", rect(700, 330, 70, 120, 14), "black")
    t.region("carriage", rect(60, 470, 500, 300, 30), "darkblue")
    for i, x in enumerate((110, 240, 370)):
        t.region(f"window_{i + 1}", rect(x, 520, 100, 90, 16), "yellow", label=f"Window {i + 1}")
    for i, x in enumerate((160, 460, 700, 860)):
        t.region(f"wheel_{i + 1}", circle(x, 790, 50), "black", label=f"Wheel {i + 1}")
    return t


def travel_journal():
    t = Template("travel_journal", "Travel Diary", CAT)
    t.region("cover", rect(160, 140, 680, 740, 30), "brown")
    t.region("strap", rect(720, 140, 60, 740), "black")
    t.region("label", rect(260, 220, 380, 140, 20), "white")
    t.region("label_heart", union(circle(420, 280, 34), circle(470, 280, 34), poly([(388, 292), (502, 292), (445, 345)])), "red", label="Label heart")
    t.region("photo", rotated(rect(260, 440, 300, 240, 10), -8), "white", label="Photo")
    t.region("photo_hill", rotated(rect(280, 460, 260, 200), -8).intersection(rotated(circle(410, 700, 160), -8)), "green", label="Photo hill")
    t.region("ticket", rotated(rect(460, 680, 240, 100, 10), 10), "yellow")
    t.region("pen", rotated(rect(800, 300, 40, 400, 14), 15), "red")
    return t


def mountain_train():
    t = Template("mountain_train", "Mountain Train", CAT)
    t.region("mountain", poly([(-20, 900), (420, 150), (1020, 900)]), "grey")
    t.region("snow", poly([(330, 300), (420, 150), (510, 300), (460, 280), (420, 320), (380, 280)]), "white")
    t.region("track", rotated(rect(-100, 700, 1200, 40), -28, (500, 720)), "brown")
    car = rotated(rect(340, 540, 360, 200, 30), -28, (500, 640))
    t.region("carriage", car, "red")
    t.region("window", rotated(rect(380, 570, 280, 90, 16), -28, (500, 640)), "skyblue")
    t.region("grass", wave_strip(-10, 1010, 900, 1010, 10, 5), "green")
    t.region("sun", circle(860, 140, 80), "yellow")
    return t


def ferry():
    t = Template("ferry", "Ferry", CAT)
    t.region("sea", wave_strip(-10, 1010, 700, 1010, 18, 5), "blue")
    t.region("hull", poly([(80, 520), (920, 520), (840, 740), (160, 740)], 30), "white")
    t.region("stripe", rect(100, 600, 800, 50), "green")
    t.region("deck", rect(200, 380, 560, 150, 20), "white")
    t.region("cabin", rect(320, 270, 280, 120, 20), "yellow")
    t.region("funnel", rect(640, 250, 90, 140, 16), "green")
    t.region("car_1", rect(240, 450, 140, 70, 20), "red", label="Car 1")
    t.region("car_2", rect(420, 450, 140, 70, 20), "orange", label="Car 2")
    t.region("gull", union(lens((160, 200), -20, 100, 40), lens((160, 200), -160, 100, 40)), "white", label="Seagull")
    return t


def balloon_festival():
    t = Template("balloon_festival", "Balloon Festival", CAT)
    _ground(t, 880)
    balloons = [(250, 400, 150, "red"), (560, 280, 180, "yellow"), (820, 470, 120, "purple")]
    for i, (x, y, r, c) in enumerate(balloons):
        k = i + 1
        env = union(circle(x, y, r), poly([(x - r * 0.9, y + r * 0.4), (x + r * 0.9, y + r * 0.4), (x + r * 0.3, y + r * 1.25), (x - r * 0.3, y + r * 1.25)], 20))
        t.region(f"balloon_{k}", env, c, label=f"Balloon {k}")
        t.region(f"stripe_{k}", rect(x - r * 0.25, y - r - 10, r * 0.5, r * 2.4).intersection(env), "white", label=f"Balloon {k} stripe")
        t.region(f"basket_{k}", rect(x - r * 0.3, y + r * 1.45, r * 0.6, r * 0.4, 10), "brown", label=f"Basket {k}")
        t.line([(x - r * 0.28, y + r * 1.22), (x - r * 0.26, y + r * 1.46)], 6, smooth=False)
        t.line([(x + r * 0.28, y + r * 1.22), (x + r * 0.26, y + r * 1.46)], 6, smooth=False)
    return t


TEMPLATES = [
    suitcase, passport, postcard, world_map, travel_pillow, luggage_tag, control_tower, cruise_ship, hotel, luggage_trolley,
    jumbo_jet, seaplane, map_pin, roof_box_car, caravan, double_decker_bus, tuk_tuk, gondola, eiffel_tower, taj_mahal,
    leaning_tower, pagoda, great_wall, opera_house, colosseum, night_train, travel_journal, mountain_train, ferry,
    balloon_festival,
]
