"""Little Scientists: simple, safe science and things to discover."""

import math

from shapely import affinity

from lib import Template, annulus, band, circle, ellipse, lens, poly, rect, star, union
from sketches.kit import face, rotated, wave_strip, wavy
from sketches.people import kid

CAT = "science_lab"


def _flask(cx, top, w, h):
    neck = rect(cx - w * 0.16, top, w * 0.32, h * 0.35, 10)
    body = poly([(cx - w * 0.16, top + h * 0.3), (cx + w * 0.16, top + h * 0.3), (cx + w / 2, top + h), (cx - w / 2, top + h)], 40)
    return union(neck, body)


def test_tubes():
    t = Template("test_tubes", "Test Tubes", CAT)
    t.region("rack", union(rect(120, 520, 760, 60, 16), rect(140, 820, 720, 60, 16), rect(140, 520, 40, 360), rect(820, 520, 40, 360)), "brown")
    for i, (x, c) in enumerate([(260, "red"), (420, "green"), (580, "blue"), (740, "purple")]):
        k = i + 1
        t.region(f"tube_{k}", union(rect(x - 50, 220, 100, 540, 50)), "white", label=f"Tube {k}")
        t.region(f"liquid_{k}", rect(x - 50, 480 - i * 60, 100, 280 + i * 60, 50).intersection(rect(x - 50, 220, 100, 540, 50)), c, label=f"Liquid {k}")
    return t


def horseshoe_magnet():
    t = Template("horseshoe_magnet", "Magnet", CAT)
    arc = annulus(500, 420, 280, 140).intersection(rect(200, 100, 600, 320))
    t.region("arc", union(arc, rect(220, 420, 140, 220), rect(640, 420, 140, 220)), "red", label="Magnet")
    t.region("tip_left", rect(220, 640, 140, 120, 10), "grey", label="Left tip")
    t.region("tip_right", rect(640, 640, 140, 120, 10), "grey", label="Right tip")
    for i, (x, y, a) in enumerate([(300, 880, 20), (520, 900, -10), (720, 870, 30)]):
        clip = rotated(annulus(x, y, 50, 30).union(rect(x - 50, y - 10, 100, 20)), a, (x, y))
        t.region(f"clip_{i + 1}", clip, "skyblue", label=f"Paper clip {i + 1}")
    for x in (250, 750):
        t.line([(x, 790), (x, 820)], 8, smooth=False)
    return t


def lab_coat():
    t = Template("lab_coat", "Lab Coat", CAT)
    t.region("hanger", band([(380, 140), (500, 90), (620, 140)], 20), "grey")
    t.region("coat", poly([(320, 150), (680, 150), (820, 300), (800, 900), (200, 900), (180, 300)], 30), "white")
    t.region("sleeve_left", poly([(180, 300), (320, 260), (300, 700), (180, 700)], 30), "white", label="Left sleeve")
    t.region("sleeve_right", poly([(820, 300), (680, 260), (700, 700), (820, 700)], 30), "white", label="Right sleeve")
    t.region("collar", union(poly([(400, 150), (500, 300), (440, 330)], 10), poly([(600, 150), (500, 300), (560, 330)], 10)), "skyblue")
    t.region("pocket", rect(560, 420, 140, 140, 16), "skyblue")
    t.region("pens", union(rect(580, 360, 26, 90, 10), rect(630, 370, 26, 80, 10)), "red")
    t.region("badge", circle(360, 480, 50), "yellow")
    for y in (400, 560, 720):
        t.dot(500, y, 16)
    return t


def safety_goggles():
    t = Template("safety_goggles", "Safety Goggles", CAT)
    t.region("strap", band([(40, 520), (500, 440), (960, 520)], 60), "blue")
    t.region("frame", union(rect(160, 340, 680, 300, 140)), "green")
    t.region("lens_left", ellipse(340, 490, 150, 110), "skyblue", label="Left lens")
    t.region("lens_right", ellipse(660, 490, 150, 110), "skyblue", label="Right lens")
    t.region("shine", union(lens((290, 440), -40, 70, 20).buffer(10), lens((610, 440), -40, 70, 20).buffer(10)), "white")
    return t


def baking_soda_volcano():
    t = Template("baking_soda_volcano", "Fizzy Volcano", CAT)
    t.region("tray", rect(60, 840, 880, 80, 30), "grey")
    t.region("volcano", poly([(140, 860), (400, 360), (600, 360), (860, 860)], 30), "brown")
    t.region("lava", union(wavy(500, 300, 150, 0.1, 10, ry=110), band([(430, 380), (380, 560), (400, 700)], 60), band([(580, 380), (640, 520), (620, 640)], 60)),
             "red", label="Fizzy lava")
    t.region("bubbles", union(circle(380, 140, 40), circle(500, 100, 46), circle(620, 150, 36)), "orange")
    t.region("bottle", rect(60, 560, 120, 280, 30), "white", label="Vinegar bottle")
    t.region("label", rect(60, 660, 120, 90), "yellow")
    return t


def prism_rainbow():
    t = Template("prism_rainbow", "Rainbow Prism", CAT)
    t.region("beam", poly([(-20, 470), (330, 500), (330, 540), (-20, 510)]), "white", label="Light beam")
    colours = ["red", "orange", "yellow", "green", "blue", "purple"]
    for i, c in enumerate(colours):
        y0 = 360 + i * 70
        t.region(f"band_{i + 1}", poly([(520, 500 + i * 8 - 20), (1020, y0), (1020, y0 + 70), (520, 500 + i * 8)]), c, label=f"Rainbow {c}")
    t.region("prism", poly([(500, 220), (720, 720), (280, 720)], 20), "skyblue", label="Glass prism")
    return t


def atom_model():
    t = Template("atom_model", "Atom Model", CAT)
    for i, a in enumerate((0, 60, 120)):
        orbit = ellipse(500, 500, 420, 150).difference(ellipse(500, 500, 395, 125))
        t.region(f"orbit_{i + 1}", rotated(orbit, a), ["blue", "green", "purple"][i], label=f"Orbit {i + 1}")
    t.region("nucleus", union(circle(470, 480, 60), circle(540, 490, 60), circle(500, 540, 60)), "red")
    for i, a in enumerate((0, 60, 120)):
        x = 500 + 408 * math.cos(math.radians(a))
        y = 500 + 408 * math.sin(math.radians(a))
        t.region(f"electron_{i + 1}", circle(x, y, 40), "yellow", label=f"Electron {i + 1}")
    return t


def bean_jar():
    t = Template("bean_jar", "Growing Bean", CAT)
    t.region("jar", rect(300, 340, 400, 560, 60), "skyblue", label="Jar")
    t.region("paper", rect(330, 520, 340, 360, 40), "white", label="Wet paper")
    t.region("lid", rect(280, 300, 440, 70, 20), "red")
    t.region("bean", ellipse(500, 760, 80, 56), "brown")
    t.region("root", band([(480, 800), (460, 860), (480, 880)], 22).union(band([(520, 800), (540, 860)], 22)), "white", label="Roots")
    t.region("shoot", band([(500, 710), (480, 500), (520, 260), (500, 160)], 30), "green", label="Stem")
    t.region("leaves", union(lens((500, 170), -150, 160, 70), lens((500, 170), -30, 160, 70)), "lightgreen")
    return t


def light_bulb():
    t = Template("light_bulb", "Light Bulb", CAT)
    for a in range(-160, -10, 30):
        r = math.radians(a)
        t.line([(500 + 300 * math.cos(r), 400 + 300 * math.sin(r)), (500 + 380 * math.cos(r), 400 + 380 * math.sin(r))], 14, smooth=False)
    t.region("glass", union(circle(500, 400, 230), poly([(360, 560), (640, 560), (590, 700), (410, 700)], 20)), "yellow", label="Glass")
    t.region("screw", union(*[rect(400, 690 + k * 50, 200, 46, 16) for k in range(3)]), "grey", label="Screw base")
    t.region("tip", ellipse(500, 860, 50, 30), "black")
    t.region("shine", lens((390, 330), -60, 130, 50), "white")
    t.line([(440, 560), (470, 400), (500, 450), (530, 400), (560, 560)], 10)
    return t


def battery():
    t = Template("battery", "Battery", CAT)
    t.region("body", rect(320, 200, 360, 680, 50), "green")
    t.region("top", rect(320, 200, 360, 200, 50).intersection(rect(320, 200, 360, 200)), "black", label="Battery top")
    t.region("nub", rect(440, 140, 120, 70, 16), "grey")
    t.region("plus", union(rect(470, 520, 60, 200, 10), rect(400, 590, 200, 60, 10)), "white", label="Plus sign")
    t.region("bolt", poly([(200, 300), (120, 500), (190, 500), (150, 700), (270, 460), (200, 460), (250, 300)], 10), "yellow", label="Spark")
    return t


def crystal_geode():
    t = Template("crystal_geode", "Crystal Rock", CAT)
    rock = poly([(120, 520), (220, 260), (500, 160), (780, 240), (900, 520), (780, 820), (480, 880), (200, 780)], 60)
    t.region("rock", rock, "grey")
    t.region("inside", ellipse(500, 520, 300, 250), "purple")
    crystals = [(400, 450, -20), (520, 420, 10), (620, 520, 30), (450, 600, -40), (560, 640, 20)]
    for i, (x, y, a) in enumerate(crystals):
        t.region(f"crystal_{i + 1}", rotated(poly([(x - 45, y + 60), (x - 45, y - 40), (x, y - 110), (x + 45, y - 40), (x + 45, y + 60)], 8), a, (x, y)),
                 ["pink", "white", "skyblue", "pink", "white"][i], label=f"Crystal {i + 1}")
    return t


def rock_collection():
    t = Template("rock_collection", "Rock Collection", CAT)
    t.region("tray", rect(80, 160, 840, 680, 30), "brown")
    cells = [(140, 220), (420, 220), (700, 220), (140, 520), (420, 520), (700, 520)]
    rocks = [ellipse(0, 0, 90, 60), poly([(-80, 50), (-40, -60), (60, -70), (90, 40)], 20), circle(0, 0, 80), star(0, 0, 90, 50, n=6, r=10),
             ellipse(0, 0, 100, 50, 20), poly([(-90, 0), (0, -80), (90, 0), (0, 80)], 20)]
    for i, ((x, y), g) in enumerate(zip(cells, rocks)):
        t.region(f"box_{i + 1}", rect(x, y, 240, 260, 16), "white", label=f"Box {i + 1}")
        t.region(f"rock_{i + 1}", affinity.translate(g, x + 120, y + 130), ["grey", "orange", "pink", "purple", "yellow", "skyblue"][i],
                 label=f"Rock {i + 1}")
    return t


def bug_hotel():
    t = Template("bug_hotel", "Bug Hotel", CAT)
    t.region("roof", poly([(160, 280), (500, 80), (840, 280)], 20), "red")
    t.region("frame", rect(200, 260, 600, 640, 10), "brown")
    t.region("logs", union(*[circle(290 + k * 90, 360, 40) for k in range(5)]), "orange", label="Logs")
    t.region("pinecones", union(*[ellipse(300 + k * 130, 520, 50, 70) for k in range(4)]), "brown", label="Pine cones")
    t.region("straw", rect(220, 620, 560, 120, 10), "yellow")
    t.region("bricks", union(*[rect(230 + k * 140, 760, 120, 120, 10) for k in range(4)]), "pink", label="Bricks")
    t.region("ladybird", circle(860, 700, 60), "red")
    t.region("bee", union(ellipse(120, 420, 60, 40), lens((120, 390), -60, 70, 30), lens((120, 390), -120, 70, 30)), "yellow")
    t.dot(860, 680, 12)
    t.dot(840, 720, 10)
    return t


def funnel():
    t = Template("funnel", "Funnel", CAT)
    t.region("jug", union(rect(100, 120, 240, 300, 40), poly([(100, 160), (40, 130), (100, 200)], 10)), "skyblue", label="Jug")
    t.region("water", band([(60, 160), (260, 300), (480, 380)], 34), "blue", label="Pouring water")
    t.region("funnel", union(poly([(280, 360), (720, 360), (540, 600), (460, 600)], 20), rect(460, 580, 80, 160, 10)), "orange")
    t.region("bottle", union(rect(380, 720, 240, 260, 40), rect(450, 690, 100, 60, 10)), "white", label="Bottle")
    t.region("bottle_water", rect(380, 860, 240, 120, 40).intersection(rect(380, 720, 240, 260, 40)), "skyblue", label="Water in bottle")
    return t


def petri_dish():
    t = Template("petri_dish", "Petri Dish", CAT)
    t.region("dish", circle(500, 500, 380), "white")
    t.region("jelly", circle(500, 500, 330), "yellow", label="Jelly")
    for i, (x, y, r, c) in enumerate([(380, 380, 70, "green"), (600, 360, 50, "pink"), (620, 600, 80, "purple"), (400, 620, 56, "orange")]):
        t.region(f"spot_{i + 1}", wavy(x, y, r, 0.12, 8), c, label=f"Spot {i + 1}")
    t.region("lid", annulus(500, 500, 420, 385), "skyblue")
    return t


def weather_station():
    t = Template("weather_station", "Weather Station", CAT)
    t.region("grass", rect(-20, 880, 1040, 140), "green")
    t.region("pole", rect(480, 300, 40, 600, 14), "grey")
    t.region("cups", union(*[circle(500 + 160 * math.cos(math.radians(a)), 220 + 50 * math.sin(math.radians(a)), 44) for a in (0, 120, 240)]),
             "red", label="Wind cups")
    t.line([(340, 220), (660, 220)], 10, smooth=False)
    t.region("box", rect(380, 480, 240, 220, 20), "white", label="Box")
    t.region("rain_gauge", rect(140, 640, 120, 240, 20), "skyblue", label="Rain gauge")
    t.region("sock", poly([(520, 340), (780, 360), (780, 420), (520, 400)], 10), "orange", label="Wind sock")
    t.region("sun", circle(860, 140, 70), "yellow")
    return t


def solar_panel():
    t = Template("solar_panel", "Solar Panel", CAT)
    t.region("sun", circle(160, 160, 100), "yellow")
    t.region("panel", poly([(260, 420), (900, 360), (960, 700), (200, 760)], 10), "darkblue", label="Solar panel")
    t.region("frame", poly([(260, 420), (900, 360), (960, 700), (200, 760)], 10).difference(poly([(290, 445), (875, 390), (925, 680), (235, 735)])), "grey")
    t.region("stand", rect(560, 720, 60, 220, 14), "grey")
    t.region("ground", rect(-20, 920, 1040, 100), "green")
    for k in range(1, 4):
        t.line([(260 + k * 160, 420 - k * 15), (200 + k * 190, 760 - k * 15)], 7, smooth=False)
    t.line([(230, 590), (930, 530)], 7, smooth=False)
    return t


def wind_turbine():
    t = Template("wind_turbine", "Wind Turbine", CAT)
    t.region("hill", wave_strip(-10, 1010, 820, 1010, 30, 2), "green")
    t.region("tower", poly([(470, 320), (530, 320), (560, 900), (440, 900)], 10), "white")
    for i, a in enumerate((-90, 30, 150)):
        t.region(f"blade_{i + 1}", lens((500, 300), a, 330, 70), "white", label=f"Blade {i + 1}")
    t.region("hub", circle(500, 300, 50), "grey")
    t.region("cloud", wavy(180, 180, 110, 0.08, 9, ry=55), "white")
    return t


def balance_scales():
    t = Template("balance_scales", "Balance Scales", CAT)
    t.region("base", rect(380, 840, 240, 60, 20), "brown")
    t.region("post", rect(480, 220, 40, 640, 14), "brown")
    t.region("beam", rotated(rect(160, 220, 680, 30, 14), -8, (500, 235)), "brown")
    t.line([(180, 270), (130, 520)], 7, smooth=False)
    t.line([(180, 270), (290, 520)], 7, smooth=False)
    t.line([(820, 170), (760, 420)], 7, smooth=False)
    t.line([(820, 170), (900, 420)], 7, smooth=False)
    t.region("pan_left", ellipse(210, 540, 150, 40), "yellow", label="Left pan")
    t.region("pan_right", ellipse(830, 440, 150, 40), "yellow", label="Right pan")
    t.region("apple", union(circle(190, 450, 70), circle(240, 450, 70)), "red")
    t.region("feather", lens((760, 410), -20, 160, 50), "skyblue")
    return t


def bubbling_flask():
    t = Template("bubbling_flask", "Bubbling Flask", CAT)
    f = _flask(500, 200, 560, 640)
    t.region("flask", f, "white", label="Flask")
    t.region("liquid", f.intersection(rect(0, 560, 1000, 400)), "green", label="Potion")
    t.region("cork", rect(440, 140, 120, 80, 16), "brown")
    t.region("bubbles", union(circle(420, 700, 34), circle(560, 640, 26), circle(500, 760, 22)), "white")
    t.region("float_bubbles", union(circle(640, 120, 40), circle(720, 60, 26), circle(380, 90, 30)), "lightgreen", label="Floating bubbles")
    t.region("stand", rect(180, 840, 640, 60, 20), "grey")
    return t


def gears():
    t = Template("gears", "Gears", CAT)

    def gear(cx, cy, r, n):
        return union(circle(cx, cy, r), *[rotated(rect(cx - r * 0.14, cy - r - r * 0.25, r * 0.28, r * 0.5, 6), i * 360 / n, (cx, cy)) for i in range(n)])

    for i, (x, y, r, n, c) in enumerate([(340, 380, 220, 10, "orange"), (700, 640, 160, 8, "blue"), (750, 250, 110, 7, "green")]):
        g = gear(x, y, r, n)
        t.region(f"gear_{i + 1}", g, c, label=f"Gear {i + 1}")
        t.region(f"hub_{i + 1}", circle(x, y, r * 0.3), "grey", label=f"Gear {i + 1} middle")
    return t


def pulley():
    t = Template("pulley", "Pulley", CAT)
    t.region("beam", rect(100, 80, 800, 60, 20), "brown")
    t.region("wheel", circle(500, 240, 110), "grey")
    t.region("hub", circle(500, 240, 36), "black")
    t.line([(500, 140), (500, 200)], 10, smooth=False)
    t.line([(390, 240), (390, 620)], 9, smooth=False)
    t.line([(610, 240), (610, 760)], 9, smooth=False)
    t.region("bucket", poly([(300, 620), (480, 620), (460, 820), (320, 820)], 16), "blue")
    t.region("handle", annulus(390, 620, 90, 66).intersection(rect(290, 520, 200, 100)), "grey")
    t.region("ring", annulus(610, 790, 50, 30), "red", label="Pull ring")
    t.region("ground", rect(-20, 900, 1040, 120), "green")
    return t


def bottle_rocket():
    t = Template("bottle_rocket", "Bottle Rocket", CAT)
    t.region("grass", rect(-20, 880, 1040, 140), "green")
    t.region("fins", union(poly([(380, 640), (260, 820), (390, 800)], 16), poly([(620, 640), (740, 820), (610, 800)], 16)), "red")
    t.region("bottle", union(rect(380, 300, 240, 520, 80), poly([(380, 360), (500, 140), (620, 360)], 40)), "skyblue", label="Bottle")
    t.region("cone", poly([(420, 260), (500, 120), (580, 260)], 20), "red", label="Nose cone")
    t.region("water", rect(380, 640, 240, 180, 80).intersection(rect(380, 300, 240, 520, 80)), "blue")
    t.region("label", rect(380, 440, 240, 100), "yellow")
    t.region("splash", union(circle(420, 880, 40), circle(500, 900, 50), circle(580, 880, 40)), "white")
    return t


def water_cycle():
    t = Template("water_cycle", "Water Cycle", CAT)
    t.region("sun", circle(160, 160, 100), "yellow")
    t.region("cloud", wavy(650, 200, 200, 0.07, 10, ry=90), "white")
    t.region("rain", union(*[union(circle(x, 420, 22), poly([(x - 20, 412), (x + 20, 412), (x, 360)], 4)) for x in (560, 640, 720)]), "blue",
             label="Rain")
    t.region("mountain", poly([(500, 900), (760, 480), (1020, 900)], 20), "grey")
    t.region("sea", wave_strip(-10, 1010, 780, 1010, 14, 5), "skyblue")
    t.region("arrow", union(band([(240, 700), (260, 500), (420, 300)], 30), poly([(390, 260), (470, 270), (430, 340)], 10)), "red", label="Rising arrow")
    return t


def sundial():
    t = Template("sundial", "Sundial", CAT)
    t.region("grass", rect(-20, 800, 1040, 220), "green")
    t.region("pillar", rect(400, 560, 200, 280, 10), "grey")
    t.region("dial", ellipse(500, 540, 320, 110), "white")
    t.region("pointer", poly([(500, 540), (500, 360), (650, 540)], 10), "black")
    t.region("shadow", poly([(500, 540), (300, 500), (310, 540)], 6).buffer(10), "grey")
    t.region("sun", circle(860, 160, 90), "yellow")
    for a in range(200, 341, 28):
        r = math.radians(a)
        t.line([(500 + 270 * math.cos(r), 540 + 90 * math.sin(r)), (500 + 300 * math.cos(r), 540 + 100 * math.sin(r))], 7, smooth=False)
    return t


def young_scientist():
    t = Template("young_scientist", "Young Scientist", CAT)
    t.region("table", rect(-20, 780, 1040, 240), "brown")
    k = kid(t, 380, 980, 1.05, top="white", bottom="blue", shoes="black", arms="hold", hair="black", hair_style="bun")
    t.region("goggles", union(circle(k["head"][0] - 40, k["head"][1] + 10, 38), circle(k["head"][0] + 40, k["head"][1] + 10, 38)), "skyblue")
    f = _flask(740, 520, 220, 260)
    t.region("flask", f, "white", label="Flask")
    t.region("liquid", f.intersection(rect(0, 660, 1000, 200)), "pink", label="Potion")
    t.region("bubbles", union(circle(700, 470, 26), circle(760, 420, 20), circle(790, 470, 18)), "pink", label="Bubbles")
    return t


def circuit():
    t = Template("circuit", "Simple Circuit", CAT)
    t.region("board", rect(60, 120, 880, 760, 40), "brown", label="Board")
    t.region("wire", union(band([(260, 700), (260, 300), (480, 300)], 22, smooth=False), band([(520, 300), (740, 300), (740, 700), (560, 700)], 22, smooth=False),
                           band([(440, 700), (260, 700)], 22, smooth=False)), "red", label="Wire")
    t.region("battery", rect(440, 640, 120, 120, 16), "green")
    t.region("bulb", circle(500, 240, 90), "yellow", label="Bulb")
    t.region("bulb_base", rect(460, 300, 80, 60, 10), "grey")
    t.region("switch", rect(680, 460, 120, 70, 20), "black")
    for a in range(-160, -10, 30):
        r = math.radians(a)
        t.line([(500 + 110 * math.cos(r), 240 + 110 * math.sin(r)), (500 + 150 * math.cos(r), 240 + 150 * math.sin(r))], 9, smooth=False)
    return t


def slime_jar():
    t = Template("slime_jar", "Slime Jar", CAT)
    t.region("jar", rect(280, 280, 440, 560, 60), "white", label="Jar")
    t.region("slime", wavy(500, 640, 210, 0.08, 6, ry=190).intersection(rect(280, 440, 440, 400, 60)), "lightgreen", label="Slime")
    t.region("lid", rect(260, 220, 480, 90, 26), "purple")
    t.region("drip", union(circle(700, 260, 40), band([(700, 260), (720, 360)], 40)), "lightgreen", label="Slime drip")
    t.region("sparkle", star(160, 300, 60, 24, n=4), "yellow")
    face(t, 500, 640, 1.2)
    return t


def pipette():
    t = Template("pipette", "Dropper", CAT)
    t.region("bulb", ellipse(500, 200, 110, 130), "red")
    t.region("tube", poly([(450, 300), (550, 300), (520, 760), (480, 760)], 16), "white")
    t.region("liquid", poly([(462, 520), (538, 520), (520, 760), (480, 760)], 10), "blue")
    t.region("drop", union(circle(500, 860, 40), poly([(464, 846), (536, 846), (500, 780)], 6)), "blue", label="Drop")
    t.region("dish", ellipse(500, 930, 300, 50), "skyblue", label="Dish")
    return t


def chemistry_set():
    t = Template("chemistry_set", "Science Kit", CAT)
    t.region("box", rect(80, 380, 840, 480, 30), "blue", label="Kit box")
    t.region("lid", poly([(80, 380), (920, 380), (860, 140), (140, 140)], 20), "skyblue")
    t.region("star", star(500, 260, 80), "yellow")
    for i, (x, c) in enumerate([(220, "red"), (380, "yellow"), (540, "green"), (700, "purple")]):
        t.region(f"bottle_{i + 1}", union(rect(x - 50, 520, 100, 260, 30), rect(x - 26, 460, 52, 70, 10)), c, label=f"Bottle {i + 1}")
    t.region("tray", rect(120, 760, 760, 80, 16), "white")
    return t


TEMPLATES = [
    test_tubes, horseshoe_magnet, lab_coat, safety_goggles, baking_soda_volcano, prism_rainbow, atom_model, bean_jar, light_bulb, battery,
    crystal_geode, rock_collection, bug_hotel, funnel, petri_dish, weather_station, solar_panel, wind_turbine, balance_scales, bubbling_flask,
    gears, pulley, bottle_rocket, water_cycle, sundial, young_scientist, circuit, slime_jar, pipette, chemistry_set,
]
