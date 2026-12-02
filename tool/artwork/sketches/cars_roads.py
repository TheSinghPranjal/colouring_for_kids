"""Cars & Roads: all sorts of cars, the roads they drive on and the places they stop."""

import math

from lib import Template, annulus, band, circle, ellipse, lens, poly, rect, star, union
from sketches.glyphs import write_word
from sketches.kit import rotated, wavy
from sketches.people import kid

CAT = "cars_roads"


def _road(t, y=800, h=240, colour="grey", dashes=True):
    t.region("road", rect(-20, y, 1040, h), colour, label="Road")
    if dashes:
        t.region("road_lines", union(*[rect(x, y + h / 2 - 12, 110, 24, 6) for x in range(30, 1000, 200)]), "white", label="Road lines")


def _sun(t, x=860, y=140):
    t.region("sun", circle(x, y, 75), "yellow")


def _car(t, cx, base, w=520, h=200, colour="red", prefix="", label="Car", window="skyblue", wheel_r=None):
    """A side-view car: body, cabin windows and wheels. Returns wheel y."""
    wr = wheel_r or h * 0.38
    body = union(rect(cx - w / 2, base - h - wr * 0.4, w, h * 0.62, h * 0.2),
                 poly([(cx - w * 0.3, base - h * 0.62 - wr * 0.4), (cx - w * 0.18, base - h * 1.25 - wr * 0.4),
                       (cx + w * 0.2, base - h * 1.25 - wr * 0.4), (cx + w * 0.34, base - h * 0.62 - wr * 0.4)], h * 0.12))
    t.region(f"{prefix}body", body, colour, label=label)
    top = base - h * 1.25 - wr * 0.4
    mid = base - h * 0.62 - wr * 0.4
    t.region(f"{prefix}windows", union(poly([(cx - w * 0.24, mid - 10), (cx - w * 0.14, top + 24), (cx - w * 0.01, top + 24), (cx - w * 0.01, mid - 10)], 10),
                                       poly([(cx + w * 0.03, mid - 10), (cx + w * 0.03, top + 24), (cx + w * 0.17, top + 24), (cx + w * 0.27, mid - 10)], 10)),
             window, label="Windows")
    t.region(f"{prefix}wheels", union(circle(cx - w * 0.3, base - wr, wr), circle(cx + w * 0.3, base - wr, wr)), "black", label="Wheels")
    return base - wr


def electric_car():
    t = Template("electric_car", "Electric Car", CAT)
    _sun(t)
    _road(t)
    _car(t, 460, 860, 560, 220, "teal")
    t.region("bolt", poly([(470, 600), (420, 680), (460, 680), (440, 740), (510, 650), (470, 650), (500, 600)], 6).buffer(6), "yellow", label="Lightning bolt")
    t.region("leaf", lens((820, 400), -40, 160, 70), "green", label="Green leaf")
    return t


def charging_station():
    t = Template("charging_station", "Charging Station", CAT)
    _road(t, 860, 180, dashes=False)
    t.region("charger", rect(700, 360, 180, 500, 30), "green", label="Charger")
    t.region("screen", rect(730, 400, 120, 100, 14), "skyblue")
    t.region("bolt", poly([(800, 540), (760, 620), (790, 620), (770, 690), (830, 600), (800, 600), (820, 540)], 6).buffer(6), "yellow", label="Bolt sign")
    t.region("cable", band([(700, 600), (620, 700), (560, 640)], 26), "black")
    _car(t, 320, 900, 500, 200, "purple")
    return t


def car_wash():
    t = Template("car_wash", "Car Wash", CAT)
    t.region("ground", rect(-20, 860, 1040, 180), "grey")
    t.region("arch", union(rect(60, 140, 880, 100, 30), rect(60, 140, 90, 760, 30), rect(850, 140, 90, 760, 30)), "blue", label="Wash arch")
    t.region("brushes", union(rect(170, 300, 90, 520, 40), rect(740, 300, 90, 520, 40)), "pink", label="Brushes")
    _car(t, 500, 880, 400, 170, "yellow")
    t.region("bubbles", union(*[circle(x, y, r) for x, y, r in [(340, 340, 50), (440, 300, 40), (560, 320, 56), (660, 360, 40), (500, 400, 30)]]), "white",
             label="Bubbles")
    t.region("drops", union(*[ellipse(x, 260, 16, 26) for x in (260, 360, 640, 740)]).buffer(6), "skyblue", label="Water drops")
    return t


def garage_workshop():
    t = Template("garage_workshop", "Car Garage", CAT)
    t.region("wall", rect(-20, -20, 1040, 880), "orange", label="Wall")
    t.region("floor", rect(-20, 860, 1040, 180), "grey")
    t.region("board", rect(80, 100, 360, 260, 20), "brown", label="Tool board")
    t.region("tools", union(band([(140, 150), (140, 300)], 30), band([(240, 150), (240, 300)], 30), circle(350, 220, 50)), "grey", label="Tools")
    t.region("lift", union(rect(520, 760, 380, 40, 10), rect(690, 800, 40, 70)), "red", label="Car lift")
    _car(t, 710, 760, 360, 150, "skyblue", window="white")
    t.region("tyres", union(annulus(220, 760, 100, 50), annulus(220, 560, 100, 50)), "black", label="Tyres")
    return t


def parking_lot():
    t = Template("parking_lot", "Car Park", CAT)
    t.region("tarmac", rect(-20, 300, 1040, 740), "grey", label="Tarmac")
    t.region("bays", union(*[rect(x, 300, 24, 420) for x in (40, 360, 680, 976)]), "white", label="Bay lines")
    t.region("sign", union(rect(80, 60, 160, 160, 30), rect(145, 220, 30, 90)), "blue", label="P sign")
    t.line([(130, 180), (130, 100), (180, 100), (195, 120), (180, 140), (130, 140)], 12, smooth=False)
    for i, (x, c) in enumerate([(200, "red"), (520, "yellow"), (840, "green")]):
        t.region(f"car_{i + 1}", rect(x - 110, 360, 220, 320, 60), c, label=f"Car {i + 1}")
        t.region(f"glass_{i + 1}", union(rect(x - 80, 410, 160, 70, 20), rect(x - 80, 580, 160, 60, 20)), "skyblue", label=f"Car {i + 1} windows")
    return t


def roundabout():
    t = Template("roundabout", "Traffic Roundabout", CAT)
    t.region("grass", rect(-20, -20, 1040, 1040), "green")
    t.region("roads", union(annulus(500, 500, 360, 180), rect(420, -20, 160, 1040), rect(-20, 420, 1040, 160)), "grey", label="Roads")
    t.region("island", circle(500, 500, 180), "lightgreen", label="Middle island")
    t.region("flowers", union(*[circle(500 + dx, 500 + dy, 40) for dx, dy in [(-60, 0), (60, 0), (0, -60), (0, 60)]]), "pink")
    t.region("flower_mid", circle(500, 500, 40), "yellow")
    t.region("car_a", rect(640, 210, 90, 150, 30), "red", label="Red car")
    t.region("car_b", rect(270, 640, 90, 150, 30), "blue", label="Blue car")
    return t


def zebra_crossing():
    t = Template("zebra_crossing", "Zebra Crossing", CAT)
    t.region("pavement", union(rect(-20, 520, 1040, 80), rect(-20, 960, 1040, 80)), "grey", label="Pavement")
    t.region("road", rect(-20, 600, 1040, 360), "black")
    t.region("stripes", union(*[rect(x, 620, 80, 320, 10) for x in range(300, 720, 130)]), "white", label="Crossing stripes")
    t.region("beacon", union(rect(160, 220, 30, 320), circle(175, 200, 54)), "yellow", label="Beacon")
    t.region("beacon_post", union(*[rect(160, y, 30, 40) for y in (290, 370, 450)]), "black", label="Post stripes")
    kid(t, 600, 860, 0.7, top="orange", bottom="blue", shoes="red", arms="wave", legs="run", hair="black", hair_style="curly")
    return t


def stop_sign():
    t = Template("stop_sign", "Road Signs", CAT)
    t.region("post", rect(470, 480, 60, 520, 10), "grey")
    oct_pts = [(500 + 240 * math.cos(math.radians(22.5 + k * 45)), 330 + 240 * math.sin(math.radians(22.5 + k * 45))) for k in range(8)]
    t.region("octagon", poly(oct_pts, 10), "red", label="Stop sign")
    t.region("rim", poly(oct_pts, 10).difference(poly(oct_pts, 10).buffer(-26)), "white", label="Sign rim")
    t.region("triangle", poly([(150, 600), (300, 860), (0, 860)], 20), "yellow", label="Warning sign")
    t.region("circle_sign", circle(850, 720, 120), "blue", label="Round sign")
    t.region("arrow", poly([(800, 700), (870, 700), (870, 660), (930, 720), (870, 780), (870, 740), (800, 740)], 6), "white", label="Arrow")
    write_word(t, "STOP", 500, 330, max_w=320, max_h=110, width=14)
    return t


def toll_booth():
    t = Template("toll_booth", "Toll Booth", CAT)
    _road(t, 780, 260, dashes=False)
    t.region("booth", rect(560, 300, 260, 500, 20), "yellow")
    t.region("roof", rect(520, 240, 340, 80, 20), "red")
    t.region("window", rect(600, 380, 180, 160, 16), "skyblue")
    t.region("barrier", union(*[rect(160 + k * 80, 560, 80, 40) for k in range(5)]), "red", label="Barrier")
    t.region("barrier_white", union(*[rect(200 + k * 80, 560, 40, 40) for k in range(5)]), "white", label="Barrier stripes")
    t.region("light", circle(690, 190, 40), "green", label="Go light")
    _car(t, 260, 940, 380, 150, "blue", prefix="car_")
    return t


def highway():
    t = Template("highway", "Motorway", CAT)
    t.region("sky_hills", wavy(500, 900, 700, 0.03, 4, ry=520), "lightgreen", label="Hills")
    t.region("road", poly([(-20, 1020), (1020, 1020), (560, 380), (440, 380)], 4), "grey", label="Motorway")
    t.region("lines", union(*[poly([(500 - w, y), (500 + w, y), (500 + w * 0.8, y - h), (500 - w * 0.8, y - h)]) for y, w, h in [(980, 26, 120), (780, 18, 80), (640, 12, 50),
                                                                                                                       (540, 8, 30)]]), "white",
             label="Lane lines")
    t.region("sign", union(rect(600, 160, 340, 140, 16), rect(660, 300, 24, 260), rect(860, 300, 24, 260)), "green", label="Road sign")
    t.region("car", rect(190, 760, 200, 120, 30), "red", label="Car")
    t.region("truck", rect(620, 560, 140, 140, 16), "yellow", label="Lorry")
    _sun(t, 140, 140)
    return t


def mountain_road():
    t = Template("mountain_road", "Mountain Road", CAT)
    t.region("mountain", poly([(-20, 1020), (-20, 500), (300, 160), (600, 420), (800, 220), (1020, 460), (1020, 1020)], 30), "green")
    t.region("snow", union(poly([(220, 245), (300, 160), (380, 245), (330, 230), (300, 260), (270, 230)], 10), poly([(740, 285), (800, 220), (860, 285)], 10)),
             "white", label="Snowy tops")
    t.region("road", band([(-40, 920), (500, 860), (300, 700), (760, 640), (560, 500)], 70), "grey", label="Winding road")
    t.region("car", rotated(rect(420, 820, 140, 70, 24), -6, (490, 855)), "red", label="Little car")
    t.region("trees", union(*[poly([(x, y - 120), (x + 60, y), (x - 60, y)], 10) for x, y in [(860, 820), (920, 900), (120, 740)]]), "lightgreen", label="Trees")
    _sun(t, 520, 120)
    return t


def convertible():
    t = Template("convertible", "Convertible", CAT)
    _sun(t)
    _road(t)
    t.region("body", union(rect(160, 600, 680, 170, 50), poly([(260, 610), (360, 540), (460, 540), (460, 610)], 16)), "red", label="Car")
    t.region("windscreen", poly([(470, 610), (540, 470), (570, 470), (520, 610)], 8), "skyblue", label="Windscreen")
    t.region("seats", union(rect(580, 520, 70, 100, 20), rect(680, 520, 70, 100, 20)), "brown", label="Seats")
    t.region("wheels", union(circle(300, 790, 80), circle(700, 790, 80)), "black")
    t.region("driver", circle(630, 460, 60), "peach", label="Driver")
    t.region("scarf", band([(600, 520), (760, 470), (860, 500)], 34), "yellow", label="Flying scarf")
    t.eyes(630, 455, 44, 8)
    return t


def limousine():
    t = Template("limousine", "Long Limo", CAT)
    _road(t)
    t.region("body", union(rect(40, 600, 920, 180, 50), rect(220, 500, 600, 120, 40)), "black", label="Limo")
    t.region("windows", union(*[rect(260 + k * 140, 520, 110, 80, 14) for k in range(4)]), "skyblue")
    t.region("wheels", union(circle(200, 800, 70), circle(800, 800, 70)), "grey", label="Wheels")
    t.region("lights", union(rect(40, 640, 40, 50, 10), rect(920, 640, 40, 50, 10)), "yellow", label="Lights")
    t.region("stars", union(star(200, 200, 50), star(500, 140, 40), star(800, 220, 50)), "yellow", label="Stars")
    return t


def pickup_truck():
    t = Template("pickup_truck", "Pick-up Truck", CAT)
    _sun(t, 150, 140)
    _road(t)
    t.region("body", union(rect(100, 600, 800, 180, 30), rect(560, 440, 300, 180, 30)), "orange", label="Truck")
    t.region("window", rect(600, 480, 200, 110, 16), "skyblue")
    t.region("crates", union(rect(140, 500, 160, 110, 10), rect(320, 500, 160, 110, 10)), "brown", label="Crates")
    t.region("melons", union(circle(220, 470, 50), circle(400, 470, 50)), "green", label="Melons")
    t.region("wheels", union(circle(260, 790, 80), circle(740, 790, 80)), "black")
    return t


def car_transporter():
    t = Template("car_transporter", "Car Carrier", CAT)
    _road(t, 860, 180)
    t.region("cab", rect(780, 520, 200, 340, 30), "blue", label="Cab")
    t.region("cab_window", rect(820, 560, 120, 100, 14), "skyblue", label="Cab window")
    t.region("decks", union(rect(40, 760, 720, 40), rect(40, 520, 720, 40), rect(60, 520, 30, 280), rect(720, 520, 30, 280)), "grey", label="Decks")
    t.region("car_top_1", rect(80, 410, 300, 110, 40), "red", label="Top car 1")
    t.region("car_top_2", rect(420, 410, 300, 110, 40), "green", label="Top car 2")
    t.region("car_low_1", rect(100, 650, 280, 110, 40), "yellow", label="Lower car 1")
    t.region("car_low_2", rect(420, 650, 280, 110, 40), "pink", label="Lower car 2")
    t.region("wheels", union(*[circle(x, 860, 54) for x in (160, 300, 600, 860)]), "black")
    return t


def concrete_truck():
    t = Template("concrete_truck", "Concrete Mixer", CAT)
    _road(t)
    t.region("cab", rect(680, 460, 240, 320, 30), "yellow", label="Cab")
    t.region("window", rect(720, 500, 160, 110, 16), "skyblue")
    t.region("chassis", rect(80, 700, 620, 80, 16), "grey", label="Truck base")
    drum = rotated(ellipse(380, 520, 280, 170), -12, (380, 520))
    t.region("drum", drum, "orange", label="Mixing drum")
    t.region("stripes", drum.intersection(union(*[rotated(rect(x, 300, 50, 500), 20, (x, 520)) for x in (240, 400, 560)])), "white", label="Drum stripes")
    t.region("wheels", union(*[circle(x, 800, 70) for x in (200, 420, 800)]), "black")
    return t


def recycling_truck():
    t = Template("recycling_truck", "Recycling Truck", CAT)
    _road(t)
    t.region("body", rect(80, 400, 600, 380, 30), "green", label="Truck body")
    t.region("cab", rect(680, 500, 240, 280, 30), "white", label="Cab")
    t.region("window", rect(720, 540, 160, 100, 16), "skyblue")
    t.region("badge", circle(380, 590, 120), "white", label="Badge")
    t.region("leaf", lens((300, 660), -45, 220, 100), "lightgreen", label="Leaf")
    t.region("bin", rect(-10, 560, 100, 220, 16), "blue", label="Bin")
    t.region("wheels", union(*[circle(x, 800, 70) for x in (220, 520, 800)]), "black")
    return t


def go_kart():
    t = Template("go_kart", "Go-kart", CAT)
    t.region("track", rect(-20, 700, 1040, 340), "grey", label="Track")
    t.region("kerb", union(*[rect(x, 680, 100, 40) for x in range(-20, 1040, 200)]), "red", label="Kerb")
    t.region("kerb_white", union(*[rect(x, 680, 100, 40) for x in range(80, 1040, 200)]), "white", label="Kerb stripes")
    t.region("flag_pole", rect(140, 160, 24, 520, 10), "grey", label="Flag pole")
    t.region("flag", rect(164, 160, 240, 160), "white", label="Finish flag")
    t.region("flag_checks", union(*[rect(164 + c * 60, 160 + r * 53, 60, 53) for r in range(3) for c in range(4) if (r + c) % 2 == 0]), "black",
             label="Flag checks")
    t.region("driver", union(rect(470, 520, 150, 200, 40), band([(560, 600), (420, 650)], 40)), "blue", label="Driver")
    t.region("face", circle(545, 460, 70), "peach", label="Face")
    t.region("helmet", circle(545, 450, 84).intersection(rect(450, 340, 200, 100)), "red", label="Helmet")
    t.region("kart", union(rect(240, 680, 600, 100, 40), poly([(240, 700), (340, 620), (420, 620), (420, 700)], 16)), "orange", label="Kart")
    t.region("wheel_hub", circle(400, 660, 40), "black", label="Steering wheel")
    t.region("wheels", union(circle(320, 800, 80), circle(760, 800, 80)), "black")
    t.eyes(545, 470, 50, 9)
    t.smile(545, 500, 40, 14, 6)
    return t


def monster_truck():
    t = Template("monster_truck", "Monster Truck", CAT)
    _sun(t, 150, 140)
    t.region("dirt", wavy(500, 1100, 700, 0.04, 4, ry=280), "brown", label="Dirt hill")
    t.region("body", union(rect(200, 360, 600, 180, 40), rect(380, 240, 300, 140, 30)), "purple", label="Truck")
    t.region("window", rect(420, 270, 220, 90, 14), "skyblue")
    t.region("flames", union(*[lens((x, 470), 180, 140, 50) for x in (360, 480)]), "orange", label="Flame stripes")
    t.region("wheels", union(circle(310, 720, 160), circle(690, 720, 160)), "black", label="Giant wheels")
    t.region("hubs", union(circle(310, 720, 60), circle(690, 720, 60)), "yellow", label="Hubs")
    return t


def vintage_car():
    t = Template("vintage_car", "Old-time Car", CAT)
    _road(t)
    t.region("body", union(rect(140, 600, 720, 160, 30), rect(140, 520, 300, 100, 20)), "green", label="Car")
    t.region("cabin", rect(480, 380, 300, 240, 20), "green", label="Cabin")
    t.region("roof", rect(460, 360, 340, 40, 16), "black")
    t.region("window", rect(520, 420, 220, 140, 16), "skyblue")
    t.region("lamp", circle(130, 560, 44), "yellow", label="Lamp")
    t.region("horn", union(band([(240, 520), (240, 440)], 16), poly([(240, 440), (180, 400), (180, 480)], 6)), "orange", label="Horn")
    t.region("wheels", union(circle(260, 790, 90), circle(740, 790, 90)), "black")
    t.region("spokes", union(circle(260, 790, 40), circle(740, 790, 40)), "red", label="Wheel middles")
    return t


def sports_car():
    t = Template("sports_car", "Sports Car", CAT)
    _road(t)
    t.region("speed", union(*[rect(780, y, 200, 24, 12) for y in (560, 640, 720)]), "skyblue", label="Speed lines")
    t.region("body", poly([(60, 740), (120, 640), (360, 600), (480, 520), (660, 520), (760, 620), (780, 740)], 40), "red", label="Sports car")
    t.region("window", poly([(400, 610), (490, 545), (640, 545), (700, 610)], 10), "skyblue")
    t.region("stripe", band([(120, 680), (760, 680)], 30), "white")
    t.region("spoiler", union(rect(700, 560, 120, 26, 10), rect(740, 580, 20, 60)), "black")
    t.region("wheels", union(circle(220, 770, 70), circle(640, 770, 70)), "black")
    return t


def steering_wheel():
    t = Template("steering_wheel", "Steering Wheel", CAT)
    t.region("dash", rect(-20, 700, 1040, 340, 30), "grey", label="Dashboard")
    t.region("dials", union(circle(170, 820, 80), circle(830, 820, 80)), "white", label="Dials")
    t.region("wheel", annulus(500, 500, 330, 270), "black", label="Wheel rim")
    t.region("spokes", union(rect(230, 470, 540, 60, 20), rect(470, 500, 60, 300, 20)), "grey")
    t.region("middle", circle(500, 500, 110), "blue", label="Middle")
    t.region("horn", star(500, 500, 60), "yellow", label="Horn")
    t.line([(170, 820), (220, 770)], 10, smooth=False)
    t.line([(830, 820), (780, 780)], 10, smooth=False)
    return t


def toy_car_track():
    t = Template("toy_car_track", "Toy Car Track", CAT)
    t.region("rug", rect(40, 40, 920, 920, 60), "lightgreen", label="Play rug")
    t.region("track", union(annulus(500, 360, 240, 160), annulus(500, 700, 200, 130)), "grey", label="Track")
    t.region("ramp", poly([(760, 500), (940, 380), (940, 460), (820, 560)], 10), "orange")
    t.region("car_a", rect(260, 300, 70, 110, 24), "red", label="Toy car 1")
    t.region("car_b", rect(660, 660, 110, 70, 24), "blue", label="Toy car 2")
    t.region("cones", union(*[poly([(x - 30, 940), (x + 30, 940), (x, 860)], 6) for x in (140, 860)]), "orange", label="Cones")
    t.region("house", union(rect(440, 320, 120, 90), poly([(420, 330), (500, 260), (580, 330)])), "yellow", label="Little house")
    return t


def road_trip():
    t = Template("road_trip", "Road Trip", CAT)
    _sun(t)
    t.region("hills", wavy(500, 1000, 700, 0.03, 4, ry=420), "green")
    _road(t, 820, 220)
    _car(t, 480, 900, 520, 200, "yellow")
    t.region("luggage", union(rect(300, 470, 160, 90, 14), rect(480, 450, 140, 110, 14)), "red", label="Luggage")
    t.region("dog", union(circle(560, 640, 46), ellipse(530, 600, 18, 34), ellipse(590, 600, 18, 34)), "brown", label="Dog")
    t.eye(560, 635, 9)
    return t


def drive_in_movie():
    t = Template("drive_in_movie", "Drive-in Cinema", CAT)
    t.region("night", rect(-20, -20, 1040, 640), "darkblue", label="Night sky")
    t.region("stars", union(*[star(x, y, 40) for x, y in [(100, 100), (900, 100), (880, 400)]]), "yellow", label="Stars")
    t.region("screen", rect(180, 80, 640, 380, 20), "white", label="Big screen")
    t.region("movie", union(circle(500, 260, 90), ellipse(500, 420, 200, 40)), "skyblue", label="Movie picture")
    t.region("posts", union(rect(260, 460, 40, 200), rect(700, 460, 40, 200)), "grey", label="Screen legs")
    t.region("ground", rect(-20, 620, 1040, 420), "grey", label="Car park")
    t.region("car_1", union(rect(80, 760, 340, 160, 50), rect(140, 680, 220, 110, 40)), "red", label="Car 1")
    t.region("car_2", union(rect(580, 760, 340, 160, 50), rect(640, 680, 220, 110, 40)), "green", label="Car 2")
    t.region("popcorn", poly([(450, 820), (550, 820), (530, 960), (470, 960)], 10), "yellow", label="Popcorn")
    return t


def bike_lane():
    t = Template("bike_lane", "Bike Lane", CAT)
    t.region("grass", rect(-20, -20, 1040, 600), "lightgreen")
    t.region("lane", rect(-20, 580, 1040, 300), "red", label="Bike lane")
    t.region("kerb", rect(-20, 880, 1040, 160), "grey", label="Pavement")
    t.region("symbol", union(annulus(820, 800, 44, 24), annulus(950, 800, 44, 24), band([(820, 800), (880, 760), (950, 800)], 16)), "white",
             label="Bike sign")
    t.region("bike_wheels", union(annulus(330, 760, 90, 62), annulus(640, 760, 90, 62)), "black", label="Bike wheels")
    t.region("frame", union(band([(330, 760), (460, 650), (640, 760)], 26, smooth=False), band([(460, 650), (600, 630)], 26, smooth=False)), "blue",
             label="Bike frame")
    kid(t, 480, 760, 0.62, top="yellow", bottom="blue", shoes="black", arms="forward", legs="run", hair="brown")
    t.region("tree", union(circle(160, 240, 120), rect(140, 320, 40, 220)), "green")
    return t


def petrol_pump():
    t = Template("petrol_pump", "Fuel Pump", CAT)
    t.region("ground", rect(-20, 880, 1040, 160), "grey")
    t.region("pump", rect(300, 200, 360, 680, 40), "red", label="Pump")
    t.region("screen", rect(360, 260, 240, 160, 16), "white")
    t.region("digits", rect(390, 300, 180, 80, 10), "black", label="Numbers")
    t.region("buttons", union(*[circle(400 + k * 80, 500, 30) for k in range(3)]), "yellow", label="Buttons")
    t.region("hose", band([(660, 560), (780, 620), (760, 820), (700, 860)], 30), "black")
    t.region("nozzle", rect(640, 520, 80, 120, 20), "grey")
    t.region("light", circle(480, 140, 60), "yellow", label="Lamp")
    return t


def tyre_change():
    t = Template("tyre_change", "Changing a Tyre", CAT)
    t.region("ground", rect(-20, 860, 1040, 180), "grey")
    t.region("car", union(rect(80, 520, 560, 200, 40), rect(180, 400, 340, 140, 30)), "blue", label="Car")
    t.region("windows", union(rect(210, 430, 130, 90, 14), rect(360, 430, 130, 90, 14)), "skyblue")
    t.region("jack", rect(140, 720, 120, 140, 10), "yellow", label="Car jack")
    t.region("wheel", circle(500, 760, 90), "black", label="Wheel")
    t.region("new_tyre", annulus(820, 760, 110, 50), "black", label="New tyre")
    t.region("hub", circle(820, 760, 50), "grey", label="Hub")
    t.region("wrench", rotated(union(rect(700, 560, 200, 30, 14), annulus(690, 575, 34, 16)), -20, (800, 575)), "grey", label="Spanner")
    return t


def car_dashboard():
    t = Template("car_dashboard", "Car Dashboard", CAT)
    t.region("windscreen", rect(-20, -20, 1040, 440), "skyblue", label="Windscreen")
    t.region("road", poly([(380, 420), (620, 420), (540, 180), (460, 180)], 6), "grey", label="Road ahead")
    t.region("hills", union(wavy(200, 420, 280, 0.03, 3, ry=140), wavy(820, 420, 260, 0.03, 3, ry=160)).intersection(rect(-20, 200, 1040, 220)), "green",
             label="Hills")
    t.region("dash", rect(-20, 400, 1040, 640, 30), "black", label="Dashboard")
    t.region("map", rect(380, 500, 240, 180, 20), "lightgreen", label="Map screen")
    t.region("pin", union(circle(500, 570, 40), poly([(466, 590), (534, 590), (500, 650)], 6)), "red", label="Map pin")
    t.region("dials", union(circle(170, 620, 120), circle(830, 620, 120)), "white", label="Dials")
    t.region("vents", union(rect(260, 780, 180, 80, 20), rect(560, 780, 180, 80, 20)), "grey", label="Air vents")
    t.line([(170, 620), (230, 540)], 10, smooth=False)
    t.line([(830, 620), (760, 560)], 10, smooth=False)
    return t


def minibus():
    t = Template("minibus", "Minibus", CAT)
    _sun(t, 150, 140)
    _road(t)
    t.region("body", rect(100, 380, 800, 400, 80), "skyblue", label="Minibus")
    t.region("roof", rect(100, 380, 800, 160, 80).intersection(rect(100, 380, 800, 120)), "white", label="Roof")
    t.region("windows", union(*[rect(160 + k * 170, 520, 130, 110, 20) for k in range(4)]), "white", label="Windows")
    t.region("door", rect(800, 520, 80, 220, 16), "yellow")
    t.region("wheels", union(circle(260, 790, 80), circle(740, 790, 80)), "black")
    t.region("light", circle(880, 700, 30), "yellow", label="Headlight")
    return t


TEMPLATES = [
    electric_car, charging_station, car_wash, garage_workshop, parking_lot, roundabout, zebra_crossing, stop_sign, toll_booth, highway,
    mountain_road, convertible, limousine, pickup_truck, car_transporter, concrete_truck, recycling_truck, go_kart, monster_truck, vintage_car,
    sports_car, steering_wheel, toy_car_track, road_trip, drive_in_movie, bike_lane, petrol_pump, tyre_change, car_dashboard, minibus,
]
