"""Trains & Railways: engines, carriages, stations and life on the line."""

import math

from lib import Template, annulus, band, circle, ellipse, poly, rect, star, union
from sketches.kit import face, rotated, wave_strip, wavy
from sketches.people import kid

CAT = "trains_railway"


def _track(t, y=860, colour="brown"):
    t.region("rails", rect(-20, y, 1040, 40), "grey", label="Rails")
    t.region("sleepers", union(*[rect(x, y + 40, 70, 40, 8) for x in range(10, 1000, 120)]), colour, label="Sleepers")


def _wheels(t, xs, y, r=60, colour="black", name="wheels"):
    t.region(name, union(*[circle(x, y, r) for x in xs]), colour, label="Wheels")


def steam_engine():
    t = Template("steam_engine", "Steam Engine", CAT)
    _track(t)
    t.region("smoke", union(circle(300, 140, 70), circle(390, 100, 80), circle(480, 140, 60)), "white")
    t.region("chimney", poly([(270, 200), (370, 200), (350, 380), (290, 380)], 10), "black")
    t.region("boiler", rect(160, 360, 480, 300, 140), "green")
    t.region("cab", rect(600, 260, 300, 400, 20), "red")
    t.region("roof", rect(570, 230, 360, 60, 20), "black")
    t.region("window", rect(660, 320, 180, 140, 20), "yellow")
    t.region("front", circle(160, 510, 110), "grey", label="Front")
    _wheels(t, (260, 440), 790, 90)
    t.region("big_wheel", circle(720, 760, 120), "red", label="Big wheel")
    t.region("hubs", union(circle(260, 790, 30), circle(440, 790, 30), circle(720, 760, 40)), "yellow", label="Hubs")
    face(t, 160, 510, 1.0)
    return t


def bullet_train():
    t = Template("bullet_train", "Bullet Train", CAT)
    _track(t, 820)
    t.region("mountain", poly([(500, 600), (760, 220), (1020, 600)], 20), "grey")
    t.region("snow", poly([(690, 320), (760, 220), (830, 320), (790, 300), (760, 330), (730, 300)], 10), "white")
    t.region("body", union(rect(300, 560, 760, 240, 40), poly([(40, 800), (300, 560), (300, 800)], 40)), "white")
    t.region("stripe", rect(30, 700, 1040, 40).intersection(union(rect(300, 560, 760, 240, 40), poly([(40, 800), (300, 560), (300, 800)], 40))),
             "blue")
    t.region("windscreen", poly([(160, 690), (300, 590), (330, 590), (330, 690)], 10), "skyblue")
    t.region("windows", union(*[rect(400 + k * 130, 600, 90, 70, 16) for k in range(5)]), "skyblue", label="Windows")
    t.region("sun", circle(160, 180, 80), "yellow")
    return t


def freight_train():
    t = Template("freight_train", "Goods Train", CAT)
    _track(t)
    t.region("engine", union(rect(660, 500, 300, 300, 20), rect(760, 400, 200, 120, 16)), "yellow")
    t.region("wagon_1", rect(360, 560, 270, 240, 16), "red", label="Box wagon")
    t.region("logs", union(*[circle(110 + k * 70, 620, 40) for k in range(4)], *[circle(145 + k * 70, 560, 40) for k in range(3)]), "brown")
    t.region("wagon_2", rect(40, 660, 300, 140, 16), "blue", label="Flat wagon")
    _wheels(t, (110, 270, 420, 570, 720, 900), 830, 46)
    return t


def train_carriage():
    t = Template("train_carriage", "Train Carriage", CAT)
    _track(t)
    t.region("roof", rect(60, 280, 880, 80, 40), "grey")
    t.region("body", rect(80, 340, 840, 460, 30), "red")
    t.region("windows", union(*[rect(140 + k * 200, 410, 140, 150, 20) for k in range(4)]), "skyblue", label="Windows")
    t.region("door", rect(440, 590, 120, 210, 10), "yellow")
    t.region("stripe", rect(80, 600, 840, 40), "white")
    _wheels(t, (200, 330, 670, 800), 830, 50)
    return t


def station_platform():
    t = Template("station_platform", "Station Platform", CAT)
    t.region("roof", poly([(-20, 260), (1020, 260), (1020, 180), (-20, 100)], 10), "red")
    t.region("posts", union(rect(120, 260, 40, 480), rect(840, 260, 40, 480)), "grey", label="Posts")
    t.region("clock", circle(500, 380, 90), "white")
    t.region("bench", union(rect(300, 640, 400, 50, 16), rect(330, 690, 30, 50), rect(640, 690, 30, 50)), "brown")
    t.region("platform", rect(-20, 740, 1040, 120), "grey")
    t.region("edge", rect(-20, 740, 1040, 30), "yellow", label="Safety line")
    _track(t, 880)
    t.line([(500, 380), (500, 320)], 10, smooth=False)
    t.line([(500, 380), (550, 400)], 10, smooth=False)
    return t


def railway_signal():
    t = Template("railway_signal", "Railway Signal", CAT)
    _track(t)
    t.region("post", rect(470, 380, 60, 500, 14), "grey")
    t.region("box", rect(380, 80, 240, 400, 40), "black", label="Signal box")
    for i, (y, c) in enumerate([(160, "red"), (280, "yellow"), (400, "green")]):
        t.region(f"light_{i + 1}", circle(500, y, 50), c, label=f"Light {i + 1}")
    return t


def level_crossing():
    t = Template("level_crossing", "Level Crossing", CAT)
    t.region("road", poly([(380, 1020), (620, 1020), (560, 500), (440, 500)]), "grey")
    _track(t, 640)
    t.region("barrier", union(*[rect(80 + k * 100, 500, 100, 40) for k in range(5)]), "red", label="Barrier")
    t.region("barrier_white", union(*[rect(130 + k * 100, 500, 50, 40) for k in range(4)]), "white", label="Barrier stripes")
    t.region("post", rect(50, 420, 50, 420, 14), "black")
    t.region("lights", union(circle(75, 360, 44), circle(75, 260, 44)), "red", label="Warning lights")
    t.region("sign", poly([(780, 200), (920, 340), (780, 480), (640, 340)], 10), "yellow", label="Train sign")
    return t


def station_clock():
    t = Template("station_clock", "Station Clock", CAT)
    t.region("bracket", rect(470, 40, 60, 150, 10), "black")
    t.region("rim", circle(500, 500, 330), "black", label="Clock rim")
    t.region("face", circle(500, 500, 280), "white", label="Clock face")
    t.region("hand_hour", band([(500, 500), (500, 330)], 34, smooth=False), "red", label="Hour hand")
    t.region("hand_min", band([(500, 500), (680, 560)], 26, smooth=False), "blue", label="Minute hand")
    t.region("middle", circle(500, 500, 30), "yellow")
    for k in range(12):
        a = math.radians(k * 30)
        t.line([(500 + 240 * math.cos(a), 500 + 240 * math.sin(a)), (500 + 265 * math.cos(a), 500 + 265 * math.sin(a))], 12, smooth=False)
    return t


def conductor_cap():
    t = Template("conductor_cap", "Train Driver's Cap", CAT)
    t.region("cap", union(ellipse(500, 420, 330, 180).intersection(rect(160, 240, 680, 230)), rect(170, 400, 660, 120, 30)), "darkblue",
             label="Cap")
    t.region("band", rect(170, 460, 660, 60, 20), "red")
    t.region("peak", ellipse(500, 540, 340, 70).intersection(rect(150, 520, 700, 120)), "black", label="Peak")
    t.region("badge", star(500, 350, 70), "yellow")
    t.region("whistle", union(rect(560, 760, 220, 90, 40), circle(800, 805, 40)), "grey", label="Whistle")
    t.line([(560, 780), (420, 700), (300, 760)], 8)
    return t


def railway_bridge():
    t = Template("railway_bridge", "Railway Bridge", CAT)
    t.region("river", wave_strip(-10, 1010, 760, 1010, 14, 5), "skyblue")
    t.region("bridge", rect(-20, 460, 1040, 70), "red")
    t.region("arches", union(*[annulus(x, 740, 210, 160).intersection(rect(x - 210, 520, 420, 500)) for x in (160, 500, 840)]), "red",
             label="Arches")
    t.region("train", union(rect(140, 340, 260, 120, 20), rect(420, 360, 220, 100, 20), rect(660, 360, 220, 100, 20)), "yellow", label="Train")
    t.region("train_windows", union(*[rect(x, 380, 50, 40, 10) for x in (180, 260, 460, 540, 700, 780)]), "skyblue", label="Windows")
    t.region("sun", circle(860, 140, 80), "yellow")
    return t


def train_tunnel():
    t = Template("train_tunnel", "Tunnel", CAT)
    t.region("hill", ellipse(500, 760, 560, 560), "green")
    t.region("tunnel", union(rect(300, 520, 400, 400), circle(500, 520, 200)), "black")
    t.region("bricks", annulus(500, 520, 250, 200).intersection(rect(0, 0, 1000, 520)).union(rect(250, 520, 50, 400)).union(rect(700, 520, 50, 400)),
             "orange", label="Tunnel bricks")
    t.region("train", union(rect(380, 600, 240, 240, 30), circle(500, 620, 60)), "red", label="Train front")
    t.region("light", circle(500, 650, 40), "yellow", label="Headlight")
    _track(t, 900)
    t.region("tree", union(circle(140, 320, 80), rect(125, 380, 30, 120)), "lightgreen")
    return t


def monorail():
    t = Template("monorail", "Monorail", CAT)
    t.region("city", union(rect(40, 200, 160, 800), rect(780, 150, 180, 850), rect(240, 340, 120, 660)), "grey", label="Buildings")
    t.region("beam", rect(-20, 640, 1040, 60), "white", label="Track beam")
    t.region("pillar", rect(460, 700, 80, 340, 10), "white")
    t.region("train", rect(200, 420, 600, 220, 100), "teal")
    t.region("windows", union(*[rect(260 + k * 130, 470, 90, 80, 20) for k in range(4)]), "skyblue", label="Windows")
    t.region("stripe", rect(200, 580, 600, 30).intersection(rect(200, 420, 600, 220, 100)), "yellow")
    return t


def funicular():
    t = Template("funicular", "Mountain Railway", CAT)
    t.region("mountain", poly([(-20, 1020), (-20, 600), (800, 100), (1020, 200), (1020, 1020)], 30), "green")
    t.region("track", rotated(rect(-100, 560, 1300, 40), -32, (500, 580)), "brown", label="Track")
    car = rotated(poly([(380, 400), (640, 400), (640, 560), (380, 560)], 20), -32, (510, 480))
    t.region("car", car, "red", label="Car")
    t.region("window", rotated(rect(420, 430, 180, 70, 14), -32, (510, 480)), "skyblue")
    t.region("sun", circle(160, 160, 80), "yellow")
    t.region("cloud", wavy(840, 380, 110, 0.08, 9, ry=55), "white")
    return t


def sleeper_train():
    t = Template("sleeper_train", "Sleeper Carriage", CAT)
    t.region("night", rect(-20, -20, 1040, 860), "darkblue")
    t.region("moon", circle(820, 140, 70).difference(circle(850, 120, 60)), "yellow")
    _track(t)
    t.region("carriage", rect(60, 360, 880, 450, 30), "purple")
    for i, x in enumerate((120, 520)):
        t.region(f"window_{i + 1}", rect(x, 420, 340, 260, 20), "yellow", label=f"Window {i + 1}")
        t.region(f"pillow_{i + 1}", ellipse(x + 90, 600, 70, 34), "white", label=f"Pillow {i + 1}")
        t.region(f"blanket_{i + 1}", rect(x + 140, 560, 180, 100, 20), "pink", label=f"Blanket {i + 1}")
        t.region(f"face_{i + 1}", circle(x + 110, 560, 40), "peach", label=f"Sleeper {i + 1}")
        t.sleepy_eye(x + 100, 560, 20)
    _wheels(t, (200, 360, 640, 800), 830, 46)
    return t


def dining_car():
    t = Template("dining_car", "Dining Carriage", CAT)
    t.region("window", rect(80, 100, 840, 420, 30), "skyblue")
    t.region("hills", wavy(500, 900, 600, 0.04, 4, ry=460).intersection(rect(80, 350, 840, 170)), "green")
    t.region("table", rect(160, 560, 680, 50, 16), "white", label="Table")
    t.region("table_leg", rect(470, 600, 60, 300), "brown")
    t.region("cup", union(rect(260, 460, 100, 100, 20), annulus(370, 500, 40, 22)), "red", label="Cup")
    t.region("plate", ellipse(600, 550, 140, 30), "white")
    t.region("cake", rect(540, 460, 120, 80, 14), "pink")
    t.region("seats", union(rect(40, 620, 140, 300, 30), rect(820, 620, 140, 300, 30)), "red")
    return t


def guards_van():
    t = Template("guards_van", "Caboose", CAT)
    _track(t)
    t.region("cupola", rect(380, 220, 240, 140, 16), "red", label="Lookout")
    t.region("roof", rect(140, 340, 720, 60, 20), "black")
    t.region("body", rect(160, 390, 680, 410, 20), "red")
    t.region("windows", union(rect(220, 460, 140, 130, 16), rect(640, 460, 140, 130, 16), rect(420, 250, 160, 80, 12)), "yellow", label="Windows")
    t.region("door", rect(430, 520, 140, 280, 10), "brown")
    t.region("lamp", circle(870, 470, 40), "orange")
    _wheels(t, (270, 730), 830, 60)
    return t


def water_tower():
    t = Template("water_tower", "Water Tower", CAT)
    _track(t)
    t.region("legs", union(band([(380, 520), (320, 860)], 30, smooth=False), band([(620, 520), (680, 860)], 30, smooth=False)), "brown")
    t.region("tank", rect(300, 260, 400, 280, 40), "brown")
    t.region("bands", union(rect(300, 320, 400, 30), rect(300, 450, 400, 30)), "black", label="Tank bands")
    t.region("roof", poly([(280, 270), (500, 120), (720, 270)], 20), "grey")
    t.region("spout", band([(700, 420), (820, 520)], 36, smooth=False), "grey")
    t.region("water", union(circle(820, 600, 30), circle(830, 680, 24)), "skyblue")
    return t


def ticket_office():
    t = Template("ticket_office", "Ticket Office", CAT)
    t.region("wall", rect(80, 180, 840, 740, 10), "orange")
    t.region("roof", poly([(40, 200), (500, 40), (960, 200)], 20), "red")
    t.region("window", rect(280, 320, 440, 300, 20), "skyblue", label="Ticket window")
    t.region("counter", rect(240, 600, 520, 60, 16), "brown")
    t.region("ticket", rotated(rect(440, 520, 160, 90, 10), -10, (520, 560)), "yellow")
    t.region("sign", rect(320, 220, 360, 80, 20), "white")
    t.region("door", rect(800, 660, 100, 260, 10), "brown")
    t.line([(360, 260), (640, 260)], 10, smooth=False)
    return t


def model_railway():
    t = Template("model_railway", "Toy Train Set", CAT)
    t.region("table", rect(40, 120, 920, 760, 40), "green")
    t.region("track", annulus(500, 500, 330, 280), "brown", label="Track loop")
    t.region("tunnel", rect(420, 760, 160, 120, 40), "grey")
    t.region("engine", union(rect(150, 380, 110, 150, 20), rect(150, 330, 50, 60)), "red", label="Toy engine")
    t.region("carriage", rect(150, 560, 110, 130, 20), "blue", label="Toy carriage")
    t.region("house", union(rect(420, 420, 160, 120), poly([(400, 430), (500, 340), (600, 430)])), "yellow", label="Little house")
    t.region("tree", circle(640, 600, 50), "lightgreen")
    return t


def diesel_train():
    t = Template("diesel_train", "Diesel Train", CAT)
    _track(t)
    t.region("body", rect(80, 380, 840, 400, 40), "orange")
    t.region("cab_window", rect(120, 430, 200, 140, 20), "skyblue", label="Cab window")
    t.region("grille", rect(400, 440, 420, 120, 16), "grey")
    t.region("stripe", rect(80, 620, 840, 50), "yellow")
    t.region("roof", rect(110, 340, 780, 60, 20), "black")
    t.region("light", circle(80, 700, 40), "yellow", label="Headlight")
    _wheels(t, (220, 360, 640, 780), 820, 50)
    for x in range(430, 800, 50):
        t.line([(x, 460), (x, 540)], 8, smooth=False)
    return t


def train_whistle():
    t = Template("train_whistle", "Train Whistle", CAT)
    t.region("pipe", rect(460, 600, 80, 340, 16), "grey")
    t.region("whistle", union(rect(380, 220, 240, 400, 40), ellipse(500, 220, 120, 40)), "yellow", label="Whistle")
    t.region("bands", union(rect(380, 320, 240, 40), rect(380, 480, 240, 40)), "orange", label="Bands")
    t.region("steam", union(circle(360, 120, 60), circle(470, 80, 70), circle(590, 110, 60), circle(690, 70, 50)), "white")
    t.region("lever", band([(620, 560), (760, 520)], 30, smooth=False), "red")
    return t


def luggage_cart():
    t = Template("luggage_cart", "Station Trolley", CAT)
    t.region("platform", rect(-20, 880, 1040, 140), "grey")
    t.region("cart", rect(120, 700, 760, 60, 20), "green")
    t.region("handle", band([(880, 720), (940, 520)], 30, smooth=False), "green")
    for i, (x, w, h, c) in enumerate([(160, 260, 220, "red"), (440, 200, 160, "blue"), (660, 200, 260, "yellow"), (240, 160, 140, "purple")]):
        y = 700 - h if i < 3 else 340
        t.region(f"case_{i + 1}", rect(x, y, w, h, 20), c, label=f"Suitcase {i + 1}")
    _wheels(t, (220, 780), 820, 50)
    return t


def snow_train():
    t = Template("snow_train", "Snow Plough Train", CAT)
    t.region("snow", wave_strip(-10, 1010, 760, 1010, 12, 4), "white")
    _track(t, 860)
    t.region("plough", poly([(60, 840), (60, 560), (260, 640), (260, 840)], 16), "red")
    t.region("engine", rect(240, 440, 560, 400, 30), "blue")
    t.region("window", rect(580, 500, 160, 130, 16), "skyblue")
    t.region("spray", union(circle(80, 500, 60), circle(150, 430, 50), circle(30, 420, 40)), "white", label="Snow spray")
    t.region("flakes", union(*[star(x, y, 46, 20, n=6) for x, y in [(400, 160), (600, 260), (820, 140)]]), "skyblue", label="Snowflakes")
    _wheels(t, (360, 680), 840, 60)
    return t


def handcar():
    t = Template("handcar", "Handcar", CAT)
    _track(t)
    t.region("cart", rect(200, 660, 600, 120, 20), "red")
    t.region("post", rect(470, 460, 60, 200, 14), "black")
    t.region("lever", rotated(rect(260, 430, 480, 40, 20), -10, (500, 450)), "yellow")
    _wheels(t, (300, 700), 820, 60)
    kid(t, 320, 660, 0.6, top="green", bottom="blue", shoes="black", arms="up", hair="black")
    return t


def departure_board():
    t = Template("departure_board", "Departure Board", CAT)
    t.region("board", rect(60, 160, 880, 600, 30), "black")
    t.region("header", rect(60, 160, 880, 110, 30), "yellow", label="Header")
    for i, (y, c) in enumerate([(310, "orange"), (450, "green"), (590, "skyblue")]):
        t.region(f"row_{i + 1}", rect(100, y, 800, 100, 16), c, label=f"Train {i + 1}")
    t.region("posts", union(rect(140, 760, 40, 240), rect(820, 760, 40, 240)), "grey", label="Posts")
    for y in (360, 500, 640):
        t.line([(140, y), (400, y)], 12, smooth=False)
        t.line([(700, y), (860, y)], 12, smooth=False)
    return t


def roundhouse():
    t = Template("roundhouse", "Engine Shed", CAT)
    t.region("ground", rect(-20, 780, 1040, 240), "grey")
    t.region("shed", rect(100, 300, 800, 500, 10), "red")
    t.region("roof", poly([(60, 320), (500, 120), (940, 320)], 20), "black")
    for i, x in enumerate((160, 400, 640)):
        t.region(f"door_{i + 1}", union(rect(x, 520, 200, 280), circle(x + 100, 520, 100)), "brown", label=f"Door {i + 1}")
    t.region("engine", union(rect(420, 600, 160, 200, 20), rect(450, 540, 40, 70)), "green", label="Engine peeking out")
    t.region("window", circle(500, 260, 50), "yellow")
    return t


def mail_train():
    t = Template("mail_train", "Mail Train", CAT)
    _track(t)
    t.region("van", rect(80, 400, 620, 400, 30), "red", label="Mail van")
    t.region("envelope", rect(220, 480, 340, 220, 10), "white")
    t.line([(220, 480), (390, 600), (560, 480)], 10, smooth=False)
    t.region("heart", union(circle(370, 640, 22), circle(410, 640, 22), poly([(350, 646), (430, 646), (390, 690)])), "pink", label="Heart stamp")
    t.region("engine", rect(720, 460, 240, 340, 20), "yellow")
    t.region("bags", union(ellipse(840, 380, 80, 70), ellipse(760, 380, 60, 60)), "brown", label="Mail bags")
    _wheels(t, (190, 590, 800, 920), 830, 50)
    return t


def train_ticket():
    t = Template("train_ticket", "Train Ticket", CAT)
    tk = rect(80, 260, 840, 480, 30)
    t.region("ticket", tk, "skyblue")
    t.region("stripe", rect(80, 260, 840, 110).intersection(tk), "blue")
    t.region("train", union(rect(160, 460, 280, 150, 30), rect(380, 410, 60, 60)), "red", label="Train picture")
    t.region("wheels", union(circle(220, 630, 30), circle(380, 630, 30)), "black")
    t.region("punch_hole", circle(820, 640, 40), "white", label="Punched hole")
    for y in (450, 520, 590):
        t.line([(520, y), (820, y)], 10, smooth=False)
    return t


def train_driver():
    t = Template("train_driver", "Train Driver", CAT)
    t.region("cab", rect(-20, -20, 1040, 1040), "red", label="Cab wall")
    t.region("window", rect(80, 80, 840, 380, 30), "skyblue")
    t.region("hills", wavy(500, 760, 700, 0.04, 4, ry=420).intersection(rect(80, 300, 840, 160)), "green")
    t.region("panel", rect(80, 760, 840, 280, 20), "grey", label="Controls")
    k = kid(t, 500, 1000, 0.9, top="darkblue", bottom="darkblue", shoes="black", arms="forward", hair_style="none")
    hx, hy = k["head"]
    t.region("cap", union(circle(hx, hy - 20, 100).intersection(rect(hx - 110, hy - 130, 220, 80)), rect(hx - 110, hy - 60, 220, 30, 10)), "darkblue")
    return t


def toy_train_engine():
    t = Template("toy_train_engine", "Happy Train", CAT)
    _track(t)
    t.region("chimney", rect(260, 220, 100, 180, 20), "red")
    t.region("boiler", rect(140, 380, 520, 360, 80), "blue")
    t.region("cab", rect(600, 260, 300, 480, 30), "yellow")
    t.region("roof", rect(570, 220, 360, 70, 30), "red")
    t.region("window", rect(660, 320, 180, 160, 30), "skyblue")
    t.region("cheeks", union(circle(230, 620, 40), circle(450, 620, 40)), "pink", label="Cheeks")
    _wheels(t, (260, 480, 760), 800, 80, "red")
    t.eyes(340, 540, 140, 24)
    t.smile(340, 610, 120, 40)
    return t


TEMPLATES = [
    steam_engine, bullet_train, freight_train, train_carriage, station_platform, railway_signal, level_crossing, station_clock, conductor_cap,
    railway_bridge, train_tunnel, monorail, funicular, sleeper_train, dining_car, guards_van, water_tower, ticket_office, model_railway,
    diesel_train, train_whistle, luggage_cart, snow_train, handcar, departure_board, roundhouse, mail_train, train_ticket, train_driver,
    toy_train_engine,
]
