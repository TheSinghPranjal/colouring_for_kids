"""Circus & Fair: clowns, acrobats, funfair rides and fairground games."""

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

CAT = "circus_fair"


def _person(t, cx, top, s=1.0, shirt="red", trousers="blue", skin="peach", prefix="", arms_up=False, legs=True):
    """A friendly simple person. Returns the head centre."""
    p = prefix
    hx, hy = cx, top + 90 * s
    if legs:
        t.region(f"{p}leg_left", rect(cx - 60 * s, top + 330 * s, 50 * s, 200 * s, 22 * s), trousers, label="Left leg")
        t.region(f"{p}leg_right", rect(cx + 10 * s, top + 330 * s, 50 * s, 200 * s, 22 * s), trousers, label="Right leg")
    if arms_up:
        t.region(f"{p}arm_left", band([(cx - 70 * s, top + 220 * s), (cx - 170 * s, top + 90 * s)], 46 * s), shirt, label="Left arm")
        t.region(f"{p}arm_right", band([(cx + 70 * s, top + 220 * s), (cx + 170 * s, top + 90 * s)], 46 * s), shirt, label="Right arm")
    else:
        t.region(f"{p}arm_left", band([(cx - 70 * s, top + 210 * s), (cx - 160 * s, top + 330 * s)], 46 * s), shirt, label="Left arm")
        t.region(f"{p}arm_right", band([(cx + 70 * s, top + 210 * s), (cx + 160 * s, top + 330 * s)], 46 * s), shirt, label="Right arm")
    t.region(f"{p}body", rect(cx - 85 * s, top + 170 * s, 170 * s, 200 * s, 50 * s), shirt, label="Body")
    t.region(f"{p}head", circle(hx, hy, 85 * s), skin, label="Head")
    t.eyes(hx, hy - 5 * s, 60 * s, 11 * s)
    t.smile(hx, hy + 30 * s, 40 * s, 14 * s)
    return hx, hy


def clown():
    t = Template("clown", "Happy Clown", CAT)
    t.region("collar", wavy(500, 830, 260, 0.08, 12, ry=110), "yellow", label="Frilly collar")
    t.region("hair_left", wavy(250, 470, 120, 0.12, 9), "orange", label="Left hair")
    t.region("hair_right", wavy(750, 470, 120, 0.12, 9), "orange", label="Right hair")
    t.region("face", circle(500, 500, 250), "white")
    t.region("hat", poly([(380, 290), (500, 40), (620, 290)], 20), "blue")
    t.region("pompom", circle(500, 50, 45), "red")
    t.region("cheek_left", circle(360, 560, 50), "pink", label="Left cheek")
    t.region("cheek_right", circle(640, 560, 50), "pink", label="Right cheek")
    t.region("nose", circle(500, 520, 60), "red")
    t.region("mouth", ellipse(500, 640, 110, 50).intersection(rect(380, 640, 240, 60)), "red")
    t.eyes(500, 430, 150, 22)
    return t


def juggler():
    t = Template("juggler", "Juggler", CAT)
    _person(t, 500, 340, 1.0, "purple", "black", arms_up=True)
    for i, (x, y, c) in enumerate([(300, 220, "red"), (500, 130, "yellow"), (700, 220, "blue")]):
        t.region(f"ball_{i + 1}", circle(x, y, 60), c, label=f"Ball {i + 1}")
    t.region("hat", rect(430, 270, 140, 90, 20), "black")
    t.region("hat_band", rect(430, 330, 140, 30), "red", label="Hat band")
    t.arc(500, 300, 230, 200, 340)
    return t


def acrobat():
    t = Template("acrobat", "Acrobat", CAT)
    t.region("mat", rect(100, 860, 800, 80, 30), "blue")
    t.region("leg_left", band([(470, 420), (360, 250), (300, 120)], 56), "pink", label="Left leg")
    t.region("leg_right", band([(530, 420), (640, 250), (700, 120)], 56), "pink", label="Right leg")
    t.region("body", rect(420, 400, 160, 230, 60), "pink")
    t.region("belt", rect(420, 400, 160, 50, 10), "yellow")
    t.region("arm_left", band([(440, 600), (380, 820)], 46), "peach", label="Left arm")
    t.region("arm_right", band([(560, 600), (620, 820)], 46), "peach", label="Right arm")
    t.region("head", circle(500, 720, 80), "peach")
    t.region("star_1", star(200, 500, 60), "yellow", label="Star 1")
    t.region("star_2", star(800, 500, 60), "yellow", label="Star 2")
    t.eyes(500, 730, 56, 10)
    t.smile(500, 690, 36, -12)
    return t


def unicycle():
    t = Template("unicycle", "Unicycle", CAT)
    t.region("wheel", circle(500, 720, 190), "black")
    t.region("rim", circle(500, 720, 140), "grey")
    t.region("hub", circle(500, 720, 50), "red")
    t.region("post", rect(480, 300, 40, 420, 10), "grey")
    t.region("seat", ellipse(500, 290, 120, 46), "red")
    t.region("pedal_left", rect(360, 760, 100, 40, 14), "yellow", label="Left pedal")
    t.region("pedal_right", rect(540, 640, 100, 40, 14), "yellow", label="Right pedal")
    t.region("star_1", star(200, 220, 70), "yellow", label="Star 1")
    t.region("star_2", star(800, 220, 70), "yellow", label="Star 2")
    for a in range(0, 360, 45):
        r = math.radians(a)
        t.line([(500 + 55 * math.cos(r), 720 + 55 * math.sin(r)), (500 + 135 * math.cos(r), 720 + 135 * math.sin(r))], 7, smooth=False)
    return t


def trapeze():
    t = Template("trapeze", "Trapeze", CAT)
    t.region("tent", poly([(-20, 300), (500, -20), (1020, 300)]), "red", label="Tent roof")
    t.region("stripe", poly([(380, 70), (500, -20), (620, 70), (560, 300), (440, 300)]).intersection(poly([(-20, 300), (500, -20), (1020, 300)])),
             "white", label="Roof stripe")
    t.line([(360, 160), (360, 560)], 8, smooth=False)
    t.line([(640, 160), (640, 560)], 8, smooth=False)
    t.region("bar", rect(330, 540, 340, 40, 16), "yellow")
    _person(t, 500, 430, 0.75, "blue", "blue", arms_up=True, prefix="flyer_")
    t.region("net", rect(60, 880, 880, 80, 20), "grey", label="Safety net")
    return t


def tightrope():
    t = Template("tightrope", "Tightrope", CAT)
    t.region("post_left", rect(60, 380, 50, 600, 10), "red", label="Left post")
    t.region("post_right", rect(890, 380, 50, 600, 10), "red", label="Right post")
    t.line([(85, 500), (915, 500)], 10, smooth=False)
    t.region("pole", rect(220, 330, 560, 26, 12), "brown", label="Balance pole")
    t.region("leg_left", band([(480, 400), (450, 495)], 40), "black", label="Left leg")
    t.region("leg_right", band([(520, 400), (550, 495)], 40), "black", label="Right leg")
    t.region("body", rect(440, 250, 120, 170, 40), "green")
    t.region("head", circle(500, 190, 65), "peach")
    t.region("umbrella", wedge(500, 120, 110, 180, 360), "pink", label="Little umbrella")
    t.eyes(500, 190, 46, 9)
    t.smile(500, 215, 30, 10)
    t.region("star", star(800, 160, 70), "yellow")
    return t


def stilts():
    t = Template("stilts", "Stilt Walker", CAT)
    t.region("stilt_left", rect(400, 560, 40, 380, 14), "brown", label="Left stilt")
    t.region("stilt_right", rect(560, 560, 40, 380, 14), "brown", label="Right stilt")
    t.region("trousers_left", rect(390, 420, 60, 240, 20), "red", label="Left trouser leg")
    t.region("trousers_right", rect(550, 420, 60, 240, 20), "red", label="Right trouser leg")
    stripes = union(rect(390, 470, 60, 30), rect(390, 560, 60, 30), rect(550, 470, 60, 30), rect(550, 560, 60, 30))
    t.region("trouser_stripes", stripes, "white", label="Trouser stripes")
    t.region("body", rect(400, 240, 200, 220, 50), "yellow")
    t.region("arm_left", band([(420, 270), (300, 180)], 44), "yellow", label="Left arm")
    t.region("arm_right", band([(580, 270), (700, 180)], 44), "yellow", label="Right arm")
    t.region("head", circle(500, 170, 75), "peach")
    t.region("hat", rect(440, 50, 120, 70, 16), "blue")
    t.eyes(500, 170, 50, 10)
    t.smile(500, 195, 30, 10)
    return t


def clown_car():
    t = Template("clown_car", "Clown Car", CAT)
    t.region("body", union(rect(160, 460, 680, 220, 80), ellipse(500, 460, 260, 160)), "yellow")
    t.region("window", ellipse(500, 440, 190, 110).intersection(rect(300, 300, 400, 140)), "skyblue")
    t.region("clown_hat", poly([(420, 330), (480, 150), (540, 330)], 14), "red", label="Clown hat")
    t.region("clown", circle(480, 360, 60).intersection(rect(400, 290, 160, 150)), "white", label="Clown face")
    t.region("nose", circle(480, 385, 30), "red")
    t.region("flower", star(700, 420, 70, 40, n=6, r=20), "pink")
    t.region("flower_middle", circle(700, 420, 26), "yellow", label="Flower middle")
    for i, x in enumerate((300, 700)):
        t.region(f"wheel_{i + 1}", circle(x, 700, 100), "black", label=f"Wheel {i + 1}")
        t.region(f"hub_{i + 1}", circle(x, 700, 42), "red", label=f"Hub {i + 1}")
    t.eyes(480, 345, 40, 8)
    return t


def clown_shoes():
    t = Template("clown_shoes", "Clown Shoes", CAT)
    for i, (x, c) in enumerate([(80, "red"), (520, "blue")]):
        k = i + 1
        t.region(f"shoe_{k}", union(ellipse(x + 220, 700, 220, 130), rect(x + 30, 520, 180, 200, 60)), c, label=f"Shoe {k}")
        t.region(f"toe_{k}", ellipse(x + 300, 700, 110, 90), "yellow", label=f"Shoe {k} toe")
        t.region(f"sole_{k}", rect(x, 790, 440, 60, 26), "black", label=f"Shoe {k} sole")
        t.region(f"bow_{k}", union(lens((x + 120, 560), 200, 80, 50), lens((x + 120, 560), -20, 80, 50), circle(x + 120, 560, 18)),
                 "green", label=f"Shoe {k} bow")
    return t


def ringmaster_hat():
    t = Template("ringmaster_hat", "Top Hat", CAT)
    t.region("brim", ellipse(500, 740, 400, 90), "black")
    t.region("crown", poly([(280, 240), (720, 240), (700, 740), (300, 740)], 30), "red")
    t.region("band", rect(290, 600, 420, 90), "yellow")
    t.region("top", ellipse(500, 240, 220, 60), "red", label="Hat top")
    t.region("star", star(500, 420, 100), "yellow")
    t.region("cane", band([(820, 940), (880, 420), (940, 360)], 30), "white", label="Cane")
    return t


def circus_cannon():
    t = Template("circus_cannon", "Circus Cannon", CAT)
    t.region("wheel", circle(380, 760, 150), "brown")
    t.region("hub", circle(380, 760, 50), "yellow")
    barrel = rotated(rect(200, 470, 560, 200, 80), -30, (380, 600))
    t.region("barrel", barrel, "red")
    t.region("stripe_1", rotated(rect(380, 470, 60, 200), -30, (380, 600)).intersection(barrel), "yellow", label="Stripe 1")
    t.region("stripe_2", rotated(rect(540, 470, 60, 200), -30, (380, 600)).intersection(barrel), "yellow", label="Stripe 2")
    t.region("rim", rotated(ellipse(760, 570, 50, 110), -30, (380, 600)), "grey")
    for i, (x, y, r) in enumerate([(760, 280, 70), (860, 170, 50), (680, 160, 40)]):
        t.region(f"confetti_{i + 1}", star(x, y, r), ["pink", "yellow", "blue"][i], label=f"Star burst {i + 1}")
    return t


def strongman_weights():
    t = Template("strongman_weights", "Big Weights", CAT)
    t.region("bar", rect(100, 470, 800, 50, 20), "grey")
    for i, x in enumerate((140, 760)):
        t.region(f"weight_{i + 1}", circle(x + 50, 495, 160), "black", label=f"Weight {i + 1}")
        t.region(f"middle_{i + 1}", circle(x + 50, 495, 60), "grey", label=f"Weight {i + 1} middle")
    t.region("feather", lens((380, 760), -20, 300, 90), "pink", label="Feather")
    t.region("mat", rect(200, 860, 600, 60, 20), "red")
    return t


def juggling_balls():
    t = Template("juggling_balls", "Juggling Balls", CAT)
    for i, (x, y, c) in enumerate([(300, 640, "red"), (700, 640, "blue"), (500, 330, "yellow")]):
        ball = circle(x, y, 170)
        t.region(f"ball_{i + 1}", ball, c, label=f"Ball {i + 1}")
        t.region(f"patch_{i + 1}", wedge(x, y, 170, -60, 30), "white", label=f"Ball {i + 1} patch")
    return t


def juggling_pins():
    t = Template("juggling_pins", "Juggling Clubs", CAT)
    for i, (x, rot, c) in enumerate([(280, -20, "red"), (500, 0, "yellow"), (720, 20, "blue")]):
        k = i + 1
        pin = union(ellipse(x, 470, 100, 230), rect(x - 34, 600, 68, 260, 30), circle(x, 870, 46))
        t.region(f"club_{k}", rotated(pin, rot, (x, 600)), c, label=f"Club {k}")
        t.region(f"band_{k}", rotated(rect(x - 100, 520, 200, 50), rot, (x, 600)).intersection(rotated(pin, rot, (x, 600))), "white",
                 label=f"Club {k} stripe")
    return t


def spinning_plates():
    t = Template("spinning_plates", "Spinning Plates", CAT)
    for i, (x, h, c) in enumerate([(250, 520, "red"), (500, 360, "blue"), (750, 520, "green")]):
        k = i + 1
        t.region(f"stick_{k}", rect(x - 12, h, 24, 900 - h, 10), "brown", label=f"Stick {k}")
        t.region(f"plate_{k}", ellipse(x, h, 160, 50), c, label=f"Plate {k}")
        t.region(f"middle_{k}", ellipse(x, h, 80, 24), "white", label=f"Plate {k} middle")
        t.arc(x, h, 190, 200, 340, ry=80)
    t.region("table", rect(100, 860, 800, 80, 20), "yellow")
    return t


def balance_ball():
    t = Template("balance_ball", "Star Ball", CAT)
    t.region("ball", circle(500, 650, 270), "blue")
    t.region("stripe", band([(230, 650), (500, 600), (770, 650)], 90).intersection(circle(500, 650, 270)), "yellow")
    t.region("star_1", star(400, 760, 70), "white", label="Star 1")
    t.region("star_2", star(620, 780, 60), "white", label="Star 2")
    _person(t, 500, 30, 0.65, "red", "red", arms_up=True, prefix="acrobat_", legs=True)
    return t


def ring_toss():
    t = Template("ring_toss", "Ring Toss", CAT)
    t.region("table", rect(80, 680, 840, 80, 20), "brown")
    for i, x in enumerate((220, 500, 780)):
        k = i + 1
        t.region(f"bottle_{k}", union(rect(x - 50, 480, 100, 200, 30), rect(x - 20, 380, 40, 120, 10)), "green", label=f"Bottle {k}")
    t.region("ring_on", ellipse(500, 470, 90, 30).difference(ellipse(500, 470, 55, 14)), "red", label="Ring on bottle")
    t.region("ring_flying", rotated(ellipse(760, 220, 90, 40).difference(ellipse(760, 220, 55, 20)), -20, (760, 220)), "yellow", label="Flying ring")
    t.region("ring_3", annulus(200, 860, 80, 45), "blue", label="Spare ring")
    t.region("ring_4", annulus(380, 880, 70, 40), "pink", label="Spare ring 2")
    return t


def hook_a_duck():
    t = Template("hook_a_duck", "Hook a Duck", CAT)
    t.region("pool", rect(60, 520, 880, 380, 60), "red", label="Pool edge")
    t.region("water", rect(110, 570, 780, 280, 40), "skyblue")
    for i, x in enumerate((260, 500, 740)):
        k = i + 1
        t.region(f"duck_{k}", union(ellipse(x, 700, 90, 55), circle(x - 50, 620, 46)), "yellow", label=f"Duck {k}")
        t.region(f"beak_{k}", ellipse(x - 110, 630, 40, 22), "orange", label=f"Duck {k} beak")
        t.eye(x - 55, 610, 9)
    t.region("rod", band([(760, 100), (330, 260)], 30, smooth=False), "brown", label="Fishing rod")
    t.line([(330, 260), (300, 470)], 7, smooth=False)
    t.region("hook", circle(300, 490, 36), "grey", label="Magnet")
    return t


def high_striker():
    t = Template("high_striker", "Strength Tester", CAT)
    t.region("tower", rect(420, 160, 160, 680, 20), "white")
    for i, y in enumerate((260, 420, 580)):
        t.region(f"stripe_{i + 1}", rect(420, y, 160, 80), ["red", "yellow", "green"][i], label=f"Stripe {i + 1}")
    t.region("bell", union(ellipse(500, 140, 90, 70).intersection(rect(400, 60, 200, 90)), rect(410, 130, 180, 30, 10)), "yellow")
    t.region("puck", rect(460, 680, 80, 50, 14), "blue")
    t.region("base", rect(330, 840, 340, 80, 20), "red")
    t.region("mallet_head", rect(700, 680, 200, 110, 30), "brown", label="Mallet head")
    t.region("mallet_handle", rect(780, 780, 40, 180, 14), "brown", label="Mallet handle")
    for a in (-150, -120, -60, -30):
        r = math.radians(a)
        t.line([(500 + 120 * math.cos(r), 120 + 120 * math.sin(r)), (500 + 170 * math.cos(r), 120 + 170 * math.sin(r))], 9,
               smooth=False)
    return t


def helter_skelter():
    t = Template("helter_skelter", "Helter Skelter", CAT)
    t.region("grass", wave_strip(-10, 1010, 880, 1010, 12, 6), "green")
    t.region("tower", poly([(400, 220), (600, 220), (640, 890), (360, 890)], 10), "red")
    t.region("roof", poly([(370, 230), (500, 60), (630, 230)], 16), "yellow")
    t.region("flag", poly([(500, 20), (600, 45), (500, 70)]), "blue")
    for i, (y, left) in enumerate([(320, True), (500, False), (680, True)]):
        if left:
            pts = [(620, y - 40), (420, y), (260, y + 80)]
        else:
            pts = [(380, y - 40), (580, y), (740, y + 80)]
        t.region(f"slide_{i + 1}", band(pts, 60), "yellow" if i % 2 == 0 else "white", label=f"Slide part {i + 1}")
    t.region("door", rect(460, 780, 80, 110, 30), "blue")
    t.region("mat", ellipse(230, 880, 110, 34), "brown")
    return t


def bumper_car():
    t = Template("bumper_car", "Bumper Car", CAT)
    t.region("pole", rect(480, 60, 40, 350, 14), "grey")
    t.region("spark", star(500, 60, 60), "yellow")
    t.region("bumper", rect(120, 620, 760, 140, 70), "black")
    t.region("car", union(rect(170, 460, 660, 220, 60), ellipse(400, 460, 220, 90)), "blue")
    t.region("seat", rect(260, 360, 200, 140, 40), "red")
    t.region("wheel", circle(620, 420, 70), "black", label="Steering wheel")
    t.region("number", circle(680, 570, 80), "white", label="Number circle")
    t.region("star", star(680, 570, 60, 28), "yellow")
    t.region("driver", circle(370, 320, 70), "peach")
    t.eyes(370, 315, 46, 9)
    t.smile(370, 340, 28, 9)
    return t


def teacup_ride():
    t = Template("teacup_ride", "Teacup Ride", CAT)
    t.region("floor", ellipse(500, 820, 460, 130), "purple", label="Ride floor")
    for i, (x, y, c) in enumerate([(280, 620, "pink"), (720, 620, "yellow"), (500, 420, "skyblue")]):
        k = i + 1
        t.region(f"handle_{k}", annulus(x + 150, y, 60, 30).intersection(rect(x + 130, y - 70, 100, 140)), c, label=f"Cup {k} handle")
        t.region(f"cup_{k}", ellipse(x, y, 160, 150).intersection(rect(x - 170, y - 40, 340, 200)), c, label=f"Teacup {k}")
        t.region(f"rim_{k}", ellipse(x, y - 40, 160, 40), "white", label=f"Cup {k} rim")
        t.region(f"spot_{k}", circle(x, y + 50, 40), "white", label=f"Cup {k} spot")
    return t


def candy_apple():
    t = Template("candy_apple", "Toffee Apple", CAT)
    t.region("stick", rect(480, 70, 40, 340, 14), "brown")
    t.region("apple", union(circle(420, 560, 220), circle(580, 560, 220)).intersection(circle(500, 560, 290)), "red")
    t.region("drip", wave_strip(200, 800, 700, 880, 30, 4).intersection(union(circle(420, 560, 220), circle(580, 560, 220))), "brown",
             label="Toffee")
    t.region("shine", lens((370, 440), -60, 120, 50), "white")
    t.region("leaf", lens((520, 330), -30, 160, 70), "green")
    t.region("paper", poly([(150, 840), (850, 840), (800, 940), (200, 940)], 16), "yellow", label="Paper tray")
    return t


def ticket_booth():
    t = Template("ticket_booth", "Ticket Booth", CAT)
    t.region("roof", union(*sectors(500, 260, 330, 8, 180)[:4]), "red")
    t.region("roof_stripe", sectors(500, 260, 330, 8, 180)[1].union(sectors(500, 260, 330, 8, 180)[3]), "white", label="Roof stripes")
    t.region("booth", rect(220, 260, 560, 620, 20), "yellow")
    t.region("window", union(rect(320, 340, 360, 220, 10), circle(500, 340, 180).intersection(rect(320, 160, 360, 180))), "skyblue")
    t.region("counter", rect(270, 560, 460, 60, 16), "brown")
    t.region("sign", rect(330, 680, 340, 120, 20), "white")
    t.region("ticket", rotated(rect(400, 710, 200, 60, 10), -6, (500, 740)), "pink", label="Ticket")
    t.region("person", circle(500, 460, 70), "peach", label="Ticket seller")
    t.eyes(500, 455, 46, 9)
    t.smile(500, 480, 28, 9)
    return t


def circus_train():
    t = Template("circus_train", "Circus Train", CAT)
    t.region("track", rect(-20, 800, 1040, 50), "brown")
    t.region("engine", rect(620, 420, 300, 330, 30), "red")
    t.region("chimney", rect(700, 300, 70, 140, 14), "black")
    t.region("cab_window", rect(760, 470, 110, 110, 16), "skyblue")
    t.region("wagon", rect(80, 480, 500, 270, 30), "yellow")
    for i, x in enumerate((140, 260, 380, 500)):
        t.line([(x, 490), (x, 740)], 10, smooth=False)
    t.region("balloons", union(circle(300, 360, 60), circle(390, 340, 60)), "pink", label="Balloons")
    t.line([(300, 420), (330, 490)], 6)
    t.line([(390, 400), (360, 490)], 6)
    for i, x in enumerate((180, 460, 700, 860)):
        t.region(f"wheel_{i + 1}", circle(x, 780, 60), "black", label=f"Wheel {i + 1}")
    t.region("smoke", union(circle(740, 230, 50), circle(800, 170, 40)), "white")
    return t


def spotlight():
    t = Template("spotlight", "Spotlight", CAT)
    t.region("beam", poly([(330, 300), (450, 250), (900, 940), (420, 940)]), "yellow", label="Light beam")
    t.region("stand", band([(250, 900), (320, 520), (390, 900)], 30, smooth=False), "black")
    t.region("lamp", rotated(rect(180, 230, 280, 180, 40), 25, (320, 320)), "grey")
    t.region("lens", rotated(ellipse(460, 320, 40, 90), 25, (320, 320)), "white")
    t.region("star_1", star(780, 220, 70), "yellow", label="Star 1")
    t.region("star_2", star(620, 120, 50), "yellow", label="Star 2")
    t.region("floor", ellipse(660, 940, 260, 60), "orange", label="Light spot")
    return t


def bass_drum():
    t = Template("bass_drum", "Big Drum", CAT)
    t.region("rim", annulus(500, 520, 330, 270), "yellow")
    t.region("skin", circle(500, 520, 270), "white")
    t.region("star", star(500, 520, 160), "blue")
    t.region("stick_left", rotated(union(rect(120, 40, 34, 240, 14), circle(137, 50, 40)), -30, (137, 160)), "brown", label="Drumstick 1")
    t.region("stick_right", rotated(union(rect(846, 40, 34, 240, 14), circle(863, 50, 40)), 30, (863, 160)), "brown", label="Drumstick 2")
    for a in range(0, 360, 30):
        r = math.radians(a)
        t.dot(500 + 300 * math.cos(r), 520 + 300 * math.sin(r), 12)
    return t


def prize_teddy():
    t = Template("prize_teddy", "Prize Teddy", CAT)
    t.region("body", ellipse(500, 690, 200, 180), "pink")
    t.region("belly", ellipse(500, 720, 110, 110), "white")
    t.region("ear_left", circle(360, 250, 60), "pink", label="Left ear")
    t.region("ear_right", circle(640, 250, 60), "pink", label="Right ear")
    t.region("head", circle(500, 400, 160), "pink")
    t.region("muzzle", ellipse(500, 460, 75, 55), "white")
    t.region("rosette", union(*[circle(720 + 50 * math.cos(math.radians(a)), 620 + 50 * math.sin(math.radians(a)), 34)
                                for a in range(0, 360, 45)]), "blue")
    t.region("rosette_middle", circle(720, 620, 40), "yellow", label="Rosette middle")
    t.region("ribbon", poly([(690, 680), (740, 680), (760, 820), (720, 790), (680, 820)], 6), "blue")
    t.eyes(500, 385, 110, 18)
    t.dot(500, 445, 15)
    t.smile(500, 475, 36, 12)
    return t


def fun_house():
    t = Template("fun_house", "Fun House", CAT)
    t.region("grass", wave_strip(-10, 1010, 880, 1010, 12, 6), "green")
    t.region("roof", poly([(140, 380), (380, 120), (520, 220), (700, 90), (870, 380)], 30), "purple")
    t.region("wall", poly([(180, 360), (840, 360), (800, 880), (200, 880)], 20), "yellow")
    t.region("door", union(rect(430, 660, 160, 220), circle(510, 660, 80)), "red")
    t.region("window_left", rotated(rect(250, 450, 140, 120, 16), -10), "skyblue", label="Wonky window 1")
    t.region("window_right", rotated(circle(680, 520, 70), 0), "skyblue", label="Round window")
    t.region("star", star(380, 240, 50), "yellow")
    face(t, 510, 640, 0.9)
    return t


def swing_boat():
    t = Template("swing_boat", "Swing Boat", CAT)
    t.region("grass", wave_strip(-10, 1010, 880, 1010, 12, 6), "green")
    t.region("frame", band([(160, 880), (500, 140), (840, 880)], 50, smooth=False), "red")
    t.line([(500, 160), (380, 560)], 9, smooth=False)
    t.line([(500, 160), (620, 560)], 9, smooth=False)
    boat = rotated(poly([(220, 540), (780, 540), (700, 720), (300, 720)], 30), 10, (500, 620))
    t.region("boat", boat, "blue")
    t.region("stripe", rotated(rect(200, 600, 600, 40), 10, (500, 620)).intersection(boat), "white")
    t.region("flag", poly([(500, 60), (600, 85), (500, 110)]), "yellow")
    t.line([(500, 60), (500, 150)], 8, smooth=False)
    return t


TEMPLATES = [
    clown, juggler, acrobat, unicycle, trapeze, tightrope, stilts, clown_car, clown_shoes, ringmaster_hat,
    circus_cannon, strongman_weights, juggling_balls, juggling_pins, spinning_plates, balance_ball, ring_toss, hook_a_duck,
    high_striker, helter_skelter, bumper_car, teacup_ride, candy_apple, ticket_booth, circus_train, spotlight, bass_drum,
    prize_teddy, fun_house, swing_boat,
]
