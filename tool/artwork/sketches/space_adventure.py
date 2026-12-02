"""Space Adventure: rockets, planets and friendly things up among the stars."""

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
from sketches.kit import face, hbands, rotated, wavy, wedge

CAT = "space_adventure"


def _stars(t, spots, r=55, prefix="star", label="Star", colour="yellow"):
    for i, (x, y) in enumerate(spots):
        t.region(f"{prefix}_{i + 1}", star(x, y, r), colour, label=f"{label} {i + 1}")


def _twinkles(t, spots, s=22):
    for x, y in spots:
        t.line([(x - s, y), (x + s, y)], 8, smooth=False)
        t.line([(x, y - s), (x, y + s)], 8, smooth=False)


def _rocket(t, cx, top, s=1.0, rot=0, origin=None, prefix=""):
    o = origin or (cx, top + 400 * s)
    p = prefix

    def r(g):
        return rotated(g, rot, o) if rot else g

    t.region(f"{p}fin_left", r(poly([(cx - 110 * s, top + 420 * s), (cx - 230 * s, top + 600 * s), (cx - 110 * s, top + 580 * s)], 16)),
             "red", label="Left fin")
    t.region(f"{p}fin_right", r(poly([(cx + 110 * s, top + 420 * s), (cx + 230 * s, top + 600 * s), (cx + 110 * s, top + 580 * s)], 16)),
             "red", label="Right fin")
    body = union(ellipse(cx, top + 330 * s, 130 * s, 300 * s)).intersection(rect(cx - 200 * s, top, 400 * s, 600 * s))
    t.region(f"{p}body", r(body), "white", label="Rocket body")
    t.region(f"{p}nose", r(ellipse(cx, top + 330 * s, 130 * s, 300 * s).intersection(rect(cx - 200 * s, top, 400 * s, 140 * s))),
             "red", label="Nose cone")
    t.region(f"{p}window", r(circle(cx, top + 280 * s, 62 * s)), "skyblue", label="Window")
    t.region(f"{p}fin_middle", r(rect(cx - 28 * s, top + 470 * s, 56 * s, 150 * s, 20 * s)), "red", label="Middle fin")
    return o


def rocket_ship():
    t = Template("rocket_ship", "Rocket Ship", CAT)
    t.region("flame_outer", union(lens((500, 720), 90, 260, 210), circle(500, 760, 100)), "orange", label="Flame")
    t.region("flame_inner", union(lens((500, 730), 90, 170, 110), circle(500, 760, 50)), "yellow", label="Inner flame")
    _rocket(t, 500, 110)
    _stars(t, [(170, 220), (830, 300), (200, 700), (820, 760)], 50)
    return t


def space_shuttle():
    t = Template("space_shuttle", "Space Shuttle", CAT)
    t.region("wing", poly([(500, 330), (820, 800), (180, 800)], 30), "grey")
    t.region("badge_left", star(300, 720, 55), "red", label="Left wing star")
    t.region("badge_right", star(700, 720, 55), "red", label="Right wing star")
    t.region("body", union(rect(400, 260, 200, 560, 40), ellipse(500, 280, 100, 170)), "white")
    t.region("nose", ellipse(500, 280, 100, 170).intersection(rect(380, 100, 240, 120)), "black")
    t.region("window", rect(440, 240, 120, 60, 24), "skyblue")
    t.region("bay_door", rect(440, 380, 120, 300, 20), "white", label="Cargo door")
    t.region("engine_left", rect(410, 820, 70, 60, 14), "grey", label="Left engine")
    t.region("engine_right", rect(520, 820, 70, 60, 14), "grey", label="Right engine")
    t.region("flame_left", lens((445, 875), 90, 110, 60), "orange", label="Left flame")
    t.region("flame_right", lens((555, 875), 90, 110, 60), "orange", label="Right flame")
    t.line([(500, 380), (500, 680)], 8, smooth=False)
    return t


def space_station():
    t = Template("space_station", "Space Station", CAT)
    for i, x in enumerate((60, 230)):
        t.region(f"panel_left_{i + 1}", rect(x, 330, 150, 340, 10), "blue", label=f"Left panel {i + 1}")
    for i, x in enumerate((620, 790)):
        t.region(f"panel_right_{i + 1}", rect(x, 330, 150, 340, 10), "blue", label=f"Right panel {i + 1}")
    t.region("truss", rect(200, 470, 600, 60, 10), "grey")
    t.region("module_top", rect(420, 140, 160, 260, 50), "white", label="Top module")
    t.region("module_bottom", rect(420, 600, 160, 260, 50), "white", label="Bottom module")
    t.region("hub", circle(500, 500, 120), "grey")
    t.region("window", circle(500, 500, 60), "skyblue")
    for x0 in (60, 230, 620, 790):
        for y in (415, 500, 585):
            t.line([(x0 + 15, y), (x0 + 135, y)], 6, smooth=False)
        t.line([(x0 + 75, 345), (x0 + 75, 655)], 6, smooth=False)
    return t


def moon_rover():
    t = Template("moon_rover", "Moon Rover", CAT)
    t.region("ground", blob([(-20, 800), (300, 760), (600, 790), (1020, 770), (1020, 1020), (-20, 1020)]), "grey", label="Moon ground")
    t.region("dish", lens((620, 210), 0, 190, 120), "white", label="Dish")
    t.region("mast", rect(690, 260, 30, 180, 10), "grey")
    t.region("body", rect(220, 430, 560, 200, 40), "yellow")
    t.region("panel", rect(250, 370, 330, 60, 14), "blue", label="Solar panel")
    t.region("camera", rect(720, 360, 100, 80, 20), "black")
    for i, x in enumerate((290, 500, 710)):
        t.region(f"wheel_{i + 1}", circle(x, 700, 95), "black", label=f"Wheel {i + 1}")
        t.region(f"hub_{i + 1}", circle(x, 700, 40), "grey", label=f"Hub {i + 1}")
    for c in [(140, 880), (870, 900)]:
        t.arc(c[0], c[1], 50, 180, 360, ry=20)
    return t


def lunar_lander():
    t = Template("lunar_lander", "Moon Lander", CAT)
    t.region("ground", blob([(-20, 860), (400, 830), (700, 860), (1020, 840), (1020, 1020), (-20, 1020)]), "grey", label="Moon ground")
    t.region("leg_left", band([(330, 560), (190, 840)], 34, smooth=False), "grey", label="Left leg")
    t.region("leg_right", band([(670, 560), (810, 840)], 34, smooth=False), "grey", label="Right leg")
    t.region("foot_left", ellipse(180, 850, 70, 26), "grey", label="Left foot")
    t.region("foot_right", ellipse(820, 850, 70, 26), "grey", label="Right foot")
    t.region("base", poly([(290, 500), (710, 500), (660, 680), (340, 680)], 24), "yellow")
    t.region("cabin", poly([(330, 230), (670, 230), (720, 500), (280, 500)], 40), "white")
    t.region("window", poly([(420, 290), (580, 290), (600, 400), (400, 400)], 20), "skyblue")
    t.region("antenna", circle(500, 150, 40), "red")
    t.line([(500, 190), (500, 232)], 9, smooth=False)
    t.region("door", rect(450, 430, 100, 70, 14), "grey")
    return t


def saturn():
    t = Template("saturn", "Saturn", CAT)
    back = ellipse(500, 500, 420, 120, -15).difference(ellipse(500, 500, 300, 70, -15))
    t.region("ring_back", back, "orange", label="Ring")
    t.region("planet", circle(500, 500, 230), "yellow")
    bands = hbands(circle(500, 500, 230), [410, 590])
    t.region("band_top", bands[0].intersection(circle(500, 500, 229)), "yellow", label="Top stripe")
    t.region("band_bottom", bands[2], "yellow", label="Bottom stripe")
    t.region("ring_front", back.difference(rotated(rect(-200, -400, 1400, 900), -15, (500, 500))), "orange", label="Front ring")
    _stars(t, [(150, 170), (850, 160), (160, 830), (840, 850)], 50)
    face(t, 500, 490, 1.2)
    return t


def jupiter():
    t = Template("jupiter", "Jupiter", CAT)
    p = circle(500, 500, 330)
    parts = hbands(p, [300, 400, 520, 620, 720])
    colours = ["peach", "orange", "white", "brown", "peach", "orange"]
    for i, part in enumerate(parts):
        t.region(f"stripe_{i + 1}", part, colours[i], label=f"Stripe {i + 1}")
    t.region("red_spot", ellipse(620, 570, 90, 50), "red", label="Red spot")
    _stars(t, [(120, 140), (880, 120), (110, 880), (890, 870)], 50)
    return t


def mars():
    t = Template("mars", "Mars", CAT)
    t.region("planet", circle(500, 500, 330), "red")
    t.region("ice_cap", circle(500, 500, 330).intersection(ellipse(500, 170, 190, 90)), "white", label="Ice cap")
    for i, (x, y, r) in enumerate([(400, 450, 70), (620, 560, 90), (430, 680, 55), (610, 360, 50)]):
        t.region(f"crater_{i + 1}", circle(x, y, r), "orange", label=f"Crater {i + 1}")
    t.region("moon_small", circle(860, 200, 60), "grey", label="Little moon")
    t.region("moon_tiny", ellipse(140, 820, 55, 42), "brown", label="Tiny moon")
    _twinkles(t, [(140, 160), (870, 830)])
    return t


def neptune():
    t = Template("neptune", "Neptune", CAT)
    t.region("ring", ellipse(500, 500, 440, 70, 10).difference(ellipse(500, 500, 400, 40, 10)), "skyblue", label="Thin ring")
    p = circle(500, 500, 300)
    swirl = band([(260, 420), (400, 380), (560, 430), (740, 390)], 70).intersection(p)
    t.region("planet", p, "blue")
    t.region("swirl", swirl, "skyblue")
    t.region("dark_spot", ellipse(420, 600, 80, 46), "darkblue", label="Dark spot")
    t.region("cloud", ellipse(620, 640, 70, 30), "white")
    _stars(t, [(150, 150), (860, 170), (850, 860)], 52)
    return t


def shooting_star():
    t = Template("shooting_star", "Shooting Star", CAT)
    for i, (y, c) in enumerate([(430, "pink"), (540, "purple"), (650, "blue")]):
        t.region(f"trail_{i + 1}", band([(90, y + 260), (330, y + 40), (520, y - 120)], 70), c, label=f"Trail {i + 1}")
    t.region("star", star(650, 330, 230, 110, r=30), "yellow")
    _stars(t, [(200, 180), (860, 720), (720, 880)], 50, prefix="little", label="Little star")
    face(t, 650, 330, 1.0)
    return t


def constellation():
    t = Template("constellation", "Star Pattern", CAT)
    pts = [(150, 300), (330, 200), (520, 330), (700, 240), (860, 400), (650, 600), (420, 720), (240, 560)]
    for a, b in zip(pts, pts[1:]):
        t.line([a, b], 8, smooth=False)
    t.line([pts[2], pts[5]], 8, smooth=False)
    for i, (x, y) in enumerate(pts):
        t.region(f"star_{i + 1}", star(x, y, 62 if i % 2 else 72), "yellow" if i % 2 else "white", label=f"Star {i + 1}")
    t.region("moon", circle(820, 830, 90).difference(circle(860, 800, 80)), "yellow")
    return t


def space_helmet():
    t = Template("space_helmet", "Space Helmet", CAT)
    t.region("collar", rect(220, 720, 560, 140, 50), "grey")
    t.region("helmet", circle(500, 460, 320), "white")
    t.region("visor", ellipse(500, 470, 230, 190), "skyblue")
    t.region("shine", lens((360, 380), -40, 160, 50), "white")
    t.region("light", circle(500, 160, 40), "yellow")
    t.region("ear_left", rect(150, 400, 60, 140, 26), "red", label="Left ear piece")
    t.region("ear_right", rect(790, 400, 60, 140, 26), "red", label="Right ear piece")
    t.region("antenna", circle(880, 180, 40), "red")
    t.line([(820, 300), (870, 215)], 10, smooth=False)
    for x in (320, 420, 580, 680):
        t.dot(x, 790, 18)
    return t


def rocket_launch():
    t = Template("rocket_launch", "Rocket Launch", CAT)
    t.region("tower", rect(720, 200, 90, 640, 10), "red", label="Launch tower")
    for y in (300, 450, 600):
        t.line([(735, y), (795, y + 110)], 8, smooth=False)
        t.line([(795, y), (735, y + 110)], 8, smooth=False)
    t.region("pad", rect(150, 840, 700, 90, 20), "grey", label="Launch pad")
    t.region("smoke_left", wavy(260, 800, 140, 0.08, 9, ry=90), "white", label="Left smoke")
    t.region("smoke_right", wavy(600, 810, 130, 0.08, 9, ry=80), "white", label="Right smoke")
    s = 0.85
    _rocket(t, 430, 120, s)
    t.region("flame", lens((430, 640), 90, 170, 120), "orange")
    return t


def space_dog():
    t = Template("space_dog", "Space Puppy", CAT)
    t.region("pack", rect(250, 520, 120, 240, 30), "grey", label="Air tank")
    t.region("suit", ellipse(500, 690, 220, 210), "white", label="Space suit")
    t.region("badge", star(560, 690, 60), "red")
    t.region("helmet", circle(500, 370, 260), "skyblue", label="Helmet glass")
    t.region("ear_left", ellipse(370, 330, 50, 110, 20), "brown", label="Left ear")
    t.region("ear_right", ellipse(630, 330, 50, 110, -20), "brown", label="Right ear")
    t.region("head", circle(500, 380, 140), "yellow", label="Puppy head")
    t.region("muzzle", ellipse(500, 440, 70, 50), "white")
    t.region("ring", annulus(500, 640, 160, 120).intersection(rect(300, 610, 400, 60)), "grey", label="Neck ring")
    t.eyes(500, 360, 110, 18)
    t.dot(500, 425, 18)
    t.smile(500, 455, 40, 14)
    return t


def asteroid():
    t = Template("asteroid", "Space Rock", CAT)
    rock = blob([(280, 300), (500, 220), (720, 300), (800, 520), (690, 750), (450, 790), (240, 650), (200, 450)])
    t.region("rock", rock, "brown")
    for i, (x, y, r) in enumerate([(380, 390, 70), (600, 380, 55), (560, 600, 85), (360, 610, 50)]):
        t.region(f"crater_{i + 1}", circle(x, y, r), "grey", label=f"Crater {i + 1}")
    _stars(t, [(130, 150), (870, 140), (880, 860), (140, 870)], 50)
    t.eyes(480, 500, 110, 18)
    t.smile(480, 540, 40, 14)
    return t


def galaxy():
    t = Template("galaxy", "Galaxy", CAT)
    arms = []
    for k in range(3):
        pts = []
        for i in range(12):
            a = math.radians(k * 120 + i * 24)
            rr = 70 + i * 28
            pts.append((500 + rr * math.cos(a), 500 + rr * math.sin(a)))
        arms.append(band(pts, 90))
    for i, arm in enumerate(arms):
        t.region(f"arm_{i + 1}", arm, ["purple", "pink", "blue"][i], label=f"Swirl {i + 1}")
    t.region("middle", circle(500, 500, 110), "yellow", label="Bright middle")
    _stars(t, [(120, 120), (880, 130), (120, 880), (880, 880)], 45)
    return t


def solar_system():
    t = Template("solar_system", "Solar System", CAT)
    for r in (300, 420):
        t.arc(130, 500, r, -60, 60)
    t.region("sun", circle(-20, 500, 250), "yellow")
    planets = [(330, 400, 40, "grey"), (390, 640, 52, "orange"), (500, 330, 58, "blue"), (560, 600, 50, "red"),
               (720, 420, 95, "peach"), (850, 700, 80, "yellow")]
    for i, (x, y, r, c) in enumerate(planets):
        t.region(f"planet_{i + 1}", circle(x, y, r), c, label=f"Planet {i + 1}")
    t.region("ring", ellipse(850, 700, 135, 32, -15).difference(circle(850, 700, 80)), "brown", label="Planet ring")
    face(t, 90, 500, 0.9)
    return t


def moon_base():
    t = Template("moon_base", "Moon Base", CAT)
    t.region("earth", circle(800, 180, 110), "blue")
    t.region("land", circle(800, 180, 110).intersection(union(ellipse(760, 150, 60, 40), ellipse(840, 220, 50, 40))), "green")
    t.region("ground", blob([(-20, 700), (300, 670), (700, 700), (1020, 680), (1020, 1020), (-20, 1020)]), "grey", label="Moon ground")
    t.region("dome_big", ellipse(380, 700, 230, 200).intersection(rect(100, 400, 600, 300)), "skyblue", label="Big dome")
    t.region("dome_small", ellipse(760, 700, 140, 130).intersection(rect(600, 500, 400, 200)), "skyblue", label="Little dome")
    t.region("tunnel", rect(600, 640, 40, 60), "white")
    t.region("door", rect(340, 600, 80, 100, 30), "red")
    t.region("flag", poly([(170, 400), (290, 430), (170, 470)]), "red")
    t.line([(170, 395), (170, 690)], 10, smooth=False)
    _stars(t, [(150, 150), (450, 220)], 45)
    return t


def space_probe():
    t = Template("space_probe", "Space Probe", CAT)
    t.region("dish", lens((300, 300), 45, 330, 160), "white", label="Dish")
    t.region("arm", band([(480, 470), (370, 370)], 30, smooth=False), "grey")
    t.region("body", poly([(420, 450), (620, 450), (680, 560), (620, 670), (420, 670), (360, 560)], 16), "yellow")
    t.region("panel_left", rect(110, 520, 220, 110, 10), "blue", label="Left panel")
    t.region("panel_right", rect(710, 520, 220, 110, 10), "blue", label="Right panel")
    t.region("boom", band([(560, 670), (700, 860)], 24, smooth=False), "grey")
    t.region("light", circle(710, 880, 40), "red")
    _stars(t, [(800, 200), (180, 840)], 55)
    for x in (165, 220, 275, 765, 820, 875):
        t.line([(x, 535), (x, 615)], 6, smooth=False)
    return t


def jetpack():
    t = Template("jetpack", "Jetpack", CAT)
    t.region("strap", band([(380, 180), (500, 120), (620, 180)], 34), "black")
    for i, x in enumerate((300, 560)):
        t.region(f"tank_{i + 1}", rect(x, 170, 140, 470, 70), "red", label=f"Tank {i + 1}")
        t.region(f"nozzle_{i + 1}", poly([(x + 30, 630), (x + 110, 630), (x + 130, 700), (x + 10, 700)], 10), "grey",
                 label=f"Nozzle {i + 1}")
        t.region(f"flame_{i + 1}", lens((x + 70, 690), 90, 220, 120), "orange", label=f"Flame {i + 1}")
    t.region("middle", rect(430, 260, 140, 300, 20), "grey", label="Middle")
    t.region("button", circle(500, 330, 40), "yellow")
    _stars(t, [(150, 150), (850, 160)], 55)
    return t


def space_capsule():
    t = Template("space_capsule", "Space Capsule", CAT)
    chute = [wedge(500, 300, 260, 180 + 60 * i, 240 + 60 * i) for i in range(3)]
    for i in range(3):
        t.region(f"chute_{i + 1}", chute[i], ["red", "white", "red"][i], label=f"Parachute {i + 1}")
    for x in (250, 370, 630, 750):
        t.line([(x, 310), (500, 560)], 7, smooth=False)
    t.region("capsule", poly([(420, 560), (580, 560), (680, 800), (320, 800)], 30), "white")
    t.region("heat_shield", rect(300, 790, 400, 60, 26), "brown", label="Heat shield")
    t.region("window", circle(500, 680, 52), "skyblue")
    t.region("waves", union(*[circle(x, 960, 80) for x in range(60, 1000, 150)]), "blue", label="Sea")
    return t


def meteor_shower():
    t = Template("meteor_shower", "Meteor Shower", CAT)
    for i, (x, y, c) in enumerate([(700, 220, "orange"), (420, 420, "red"), (780, 600, "yellow"), (300, 760, "orange")]):
        t.region(f"tail_{i + 1}", band([(x - 260, y - 180), (x - 30, y - 20)], 70), "white", label=f"Tail {i + 1}")
        t.region(f"rock_{i + 1}", circle(x, y, 70), c, label=f"Meteor {i + 1}")
    t.region("planet", circle(870, 900, 160), "purple")
    _twinkles(t, [(140, 140), (540, 140), (150, 560), (640, 880)])
    return t


def space_suit():
    t = Template("space_suit", "Space Suit", CAT)
    t.region("leg_left", rect(370, 650, 110, 230, 40), "white", label="Left leg")
    t.region("leg_right", rect(520, 650, 110, 230, 40), "white", label="Right leg")
    t.region("boot_left", ellipse(410, 890, 90, 45), "grey", label="Left boot")
    t.region("boot_right", ellipse(590, 890, 90, 45), "grey", label="Right boot")
    t.region("arm_left", band([(330, 430), (230, 600)], 90), "white", label="Left arm")
    t.region("arm_right", band([(670, 430), (770, 600)], 90), "white", label="Right arm")
    t.region("glove_left", circle(220, 640, 55), "grey", label="Left glove")
    t.region("glove_right", circle(780, 640, 55), "grey", label="Right glove")
    t.region("body", rect(320, 360, 360, 330, 70), "white")
    t.region("control", rect(420, 470, 160, 110, 20), "blue", label="Control box")
    t.region("helmet", circle(500, 230, 150), "white")
    t.region("visor", ellipse(500, 240, 100, 80), "orange")
    for x in (455, 500, 545):
        t.dot(x, 525, 15)
    return t


def radio_telescope():
    t = Template("radio_telescope", "Radio Dish", CAT)
    t.region("hill", blob([(-20, 800), (300, 740), (700, 760), (1020, 790), (1020, 1020), (-20, 1020)]), "green")
    t.region("leg_left", band([(500, 600), (360, 820)], 40, smooth=False), "grey", label="Left leg")
    t.region("leg_right", band([(500, 600), (640, 820)], 40, smooth=False), "grey", label="Right leg")
    t.region("dish", rotated(ellipse(500, 400, 300, 160).intersection(rect(150, 400, 700, 200)), -20), "white")
    t.region("dish_inside", rotated(ellipse(500, 400, 250, 110).intersection(rect(200, 400, 600, 150)), -20), "grey", label="Dish inside")
    t.region("tip", circle(430, 230, 40), "red")
    t.line([(470, 430), (440, 270)], 9, smooth=False)
    _stars(t, [(800, 160), (160, 200)], 55)
    t.region("moon", circle(840, 520, 70).difference(circle(870, 500, 60)), "yellow")
    return t


def crescent_moon():
    t = Template("crescent_moon", "Sleepy Moon", CAT)
    t.region("moon", circle(460, 500, 330).difference(circle(620, 420, 280)), "yellow")
    t.region("cloud", wavy(560, 820, 260, 0.06, 10, ry=100), "white")
    t.region("nightcap", poly([(210, 300), (330, 80), (420, 260)], 30), "blue", label="Night cap")
    t.region("pompom", circle(330, 90, 44), "white")
    _stars(t, [(760, 180), (870, 400), (640, 230)], 55)
    t.sleepy_eye(260, 470, 60)
    t.smile(250, 560, 50, 16)
    return t


def space_cat():
    t = Template("space_cat", "Space Kitty", CAT)
    t.region("tail", band([(680, 760), (820, 700), (850, 560)], 50), "orange")
    t.region("suit", ellipse(500, 720, 210, 200), "white", label="Space suit")
    t.region("belt", rect(300, 740, 400, 50, 20).intersection(ellipse(500, 720, 210, 200)), "red")
    t.region("helmet", circle(500, 380, 270), "skyblue", label="Helmet glass")
    t.region("ear_left", poly([(380, 260), (360, 140), (460, 220)], 16), "orange", label="Left ear")
    t.region("ear_right", poly([(620, 260), (640, 140), (540, 220)], 16), "orange", label="Right ear")
    t.region("head", circle(500, 360, 150), "orange", label="Kitty head")
    t.region("muzzle", ellipse(500, 420, 70, 45), "white")
    t.region("planet", circle(150, 180, 80), "purple")
    t.eyes(500, 340, 110, 18)
    t.dot(500, 405, 14)
    t.smile(500, 430, 36, 12)
    for side in (-1, 1):
        t.line([(500 + side * 75, 420), (500 + side * 140, 405)], 6, smooth=False)
    return t


def mission_patch():
    t = Template("mission_patch", "Space Badge", CAT)
    t.region("rim", circle(500, 500, 400), "darkblue", label="Badge rim")
    t.region("sky", circle(500, 500, 320), "blue")
    t.region("planet", circle(500, 820, 300).intersection(circle(500, 500, 320)), "green")
    t.region("moon", circle(700, 320, 70), "white")
    t.region("rocket", union(ellipse(430, 470, 60, 160), poly([(370, 560), (330, 640), (400, 620)]),
                             poly([(490, 560), (530, 640), (460, 620)])), "red")
    t.region("rocket_window", circle(430, 430, 30), "skyblue", label="Rocket window")
    _stars(t, [(300, 300), (620, 470)], 40, prefix="badge_star", label="Badge star")
    for a in range(0, 360, 30):
        r = math.radians(a)
        t.dot(500 + 360 * math.cos(r), 500 + 360 * math.sin(r), 12, "#FFFFFF")
    return t


def porthole():
    t = Template("porthole", "Space Window", CAT)
    t.region("wall", rect(40, 40, 920, 920, 40).difference(circle(500, 500, 360)), "grey", label="Wall")
    t.region("frame", annulus(500, 500, 360, 300), "white", label="Window frame")
    t.region("space", circle(500, 500, 300), "darkblue")
    t.region("earth", circle(560, 560, 170), "blue")
    t.region("land", circle(560, 560, 170).intersection(union(ellipse(500, 520, 80, 60), ellipse(620, 640, 70, 50))), "green")
    _stars(t, [(360, 340), (380, 660)], 40)
    for a in range(0, 360, 45):
        r = math.radians(a)
        t.dot(500 + 330 * math.cos(r), 500 + 330 * math.sin(r), 12)
    return t


def alien_planet():
    t = Template("alien_planet", "Alien Planet", CAT)
    t.region("big_planet", circle(760, 210, 150), "pink", label="Planet in the sky")
    t.region("ground", blob([(-20, 650), (300, 600), (650, 640), (1020, 610), (1020, 1020), (-20, 1020)]), "purple")
    for i, (x, h, c) in enumerate([(200, 300, "teal"), (480, 380, "green"), (780, 260, "teal")]):
        t.region(f"stalk_{i + 1}", rect(x - 20, 640 - h, 40, h, 18), "lightgreen", label=f"Plant stalk {i + 1}")
        t.region(f"bulb_{i + 1}", circle(x, 640 - h, 70), c, label=f"Plant top {i + 1}")
    t.region("pool", ellipse(500, 830, 200, 60), "skyblue", label="Pool")
    t.region("rock", ellipse(830, 760, 90, 60), "orange")
    _twinkles(t, [(120, 150), (400, 120)])
    return t


def moon_flag():
    t = Template("moon_flag", "Flag on the Moon", CAT)
    t.region("moon", circle(500, 1250, 650), "grey", label="Moon")
    for i, (x, y, r) in enumerate([(300, 760, 60), (680, 720, 50), (520, 880, 70)]):
        t.region(f"crater_{i + 1}", ellipse(x, y, r, r * 0.45), "white", label=f"Crater {i + 1}")
    t.region("pole", rect(480, 220, 26, 420, 10), "grey")
    t.region("flag", rect(506, 230, 300, 190, 12), "yellow")
    t.region("flag_star", star(656, 325, 70), "red", label="Flag star")
    t.region("earth", circle(180, 220, 100), "blue")
    _stars(t, [(850, 600), (180, 480)], 45)
    t.region("boot_print", union(ellipse(420, 650, 30, 50), ellipse(400, 720, 30, 26)), "brown", label="Footprint")
    return t


TEMPLATES = [
    rocket_ship, space_shuttle, space_station, moon_rover, lunar_lander, saturn, jupiter, mars, neptune, shooting_star,
    constellation, space_helmet, rocket_launch, space_dog, asteroid, galaxy, solar_system, moon_base, space_probe, jetpack,
    space_capsule, meteor_shower, space_suit, radio_telescope, crescent_moon, space_cat, mission_patch, porthole,
    alien_planet, moon_flag,
]
