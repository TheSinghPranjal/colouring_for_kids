"""Helpers & Jobs: the gear and vehicles of people who help us every day."""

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
from sketches.kit import face, hbands, rotated, vbands, wave_strip, wavy, wedge

CAT = "helpers_jobs"


def _wheels(t, xs, y, r=75, hub=32, colour="black"):
    for i, x in enumerate(xs):
        t.region(f"wheel_{i + 1}", circle(x, y, r), colour, label=f"Wheel {i + 1}")
        t.region(f"hub_{i + 1}", circle(x, y, hub), "grey", label=f"Hub {i + 1}")


def _cross(cx, cy, s, w=None):
    w = w or s / 3
    return union(rect(cx - w / 2, cy - s / 2, w, s, 6), rect(cx - s / 2, cy - w / 2, s, w, 6))


def firefighter_helmet():
    t = Template("firefighter_helmet", "Firefighter Helmet", CAT)
    t.region("brim", ellipse(500, 680, 400, 130), "red")
    t.region("dome", ellipse(500, 560, 280, 290).intersection(rect(200, 260, 600, 400)), "red")
    t.region("ridge", ellipse(500, 470, 50, 220).intersection(rect(440, 240, 120, 420)), "yellow")
    t.region("shield", poly([(410, 380), (590, 380), (600, 520), (500, 600), (400, 520)], 30), "yellow", label="Front badge")
    t.region("badge_star", star(500, 480, 60), "red", label="Badge star")
    t.region("strap", band([(260, 720), (500, 820), (740, 720)], 30), "black")
    return t


def fire_hydrant():
    t = Template("fire_hydrant", "Fire Hydrant", CAT)
    t.region("ground", rect(100, 850, 800, 80, 30), "grey")
    t.region("base", rect(320, 780, 360, 80, 20), "red")
    t.region("body", rect(370, 360, 260, 440, 40), "red")
    t.region("cap", ellipse(500, 360, 150, 110).intersection(rect(340, 240, 320, 130)), "red", label="Top")
    t.region("top_knob", rect(470, 210, 60, 60, 16), "yellow", label="Top knob")
    t.region("collar", rect(340, 360, 320, 60, 20), "yellow")
    t.region("arm_left", rect(250, 480, 140, 110, 30), "red", label="Left outlet")
    t.region("arm_right", rect(610, 480, 140, 110, 30), "red", label="Right outlet")
    t.region("nut_left", circle(250, 535, 44), "yellow", label="Left cap")
    t.region("nut_right", circle(750, 535, 44), "yellow", label="Right cap")
    t.region("front", circle(500, 620, 70), "yellow", label="Front cap")
    return t


def fire_extinguisher():
    t = Template("fire_extinguisher", "Fire Extinguisher", CAT)
    t.region("hose", band([(560, 230), (720, 260), (760, 420), (720, 560)], 40), "black")
    t.region("nozzle", rect(690, 540, 70, 110, 20), "black")
    t.region("tank", rect(330, 300, 300, 600, 110), "red")
    t.region("label", rect(370, 480, 220, 220, 20), "white")
    t.region("label_flame", union(lens((480, 660), -90, 150, 90), circle(480, 640, 45)), "orange", label="Flame picture")
    t.region("neck", rect(430, 220, 100, 100, 20), "grey")
    t.region("handle", poly([(350, 180), (560, 160), (580, 210), (370, 240)], 16), "grey")
    t.region("gauge", circle(480, 360, 40), "white")
    t.dot(480, 360, 10)
    return t


def police_hat():
    t = Template("police_hat", "Police Hat", CAT)
    t.region("top", ellipse(500, 400, 360, 170), "darkblue")
    t.region("band", rect(210, 430, 580, 140, 20), "darkblue")
    t.region("checks", rect(210, 470, 580, 60), "white", label="Checked band")
    t.region("peak", ellipse(500, 600, 320, 90).intersection(rect(150, 570, 700, 140)), "black")
    t.region("badge", star(500, 380, 90, 50, n=8, r=10), "yellow")
    t.region("badge_middle", circle(500, 380, 36), "white", label="Badge middle")
    for x in range(250, 780, 80):
        t.line([(x, 475), (x, 525)], 8, smooth=False)
    return t


def police_badge():
    t = Template("police_badge", "Police Badge", CAT)
    t.region("badge", star(500, 520, 380, 280, n=7, r=40), "yellow")
    t.region("ring", circle(500, 520, 210), "orange")
    t.region("middle", circle(500, 520, 150), "white")
    t.region("star", star(500, 520, 110), "blue")
    t.region("ribbon_left", poly([(380, 80), (480, 80), (470, 210), (390, 210)], 10), "blue", label="Ribbon left")
    t.region("ribbon_right", poly([(520, 80), (620, 80), (610, 210), (530, 210)], 10), "red", label="Ribbon right")
    return t


def police_motorbike():
    t = Template("police_motorbike", "Police Motorbike", CAT)
    t.region("wheel_back", circle(250, 720, 140), "black", label="Back wheel")
    t.region("wheel_front", circle(760, 720, 140), "black", label="Front wheel")
    t.region("hub_back", circle(250, 720, 60), "grey", label="Back hub")
    t.region("hub_front", circle(760, 720, 60), "grey", label="Front hub")
    t.region("fork", band([(760, 720), (680, 420)], 40, smooth=False), "grey")
    t.region("body", poly([(220, 560), (380, 470), (650, 470), (700, 600), (300, 650)], 40), "white")
    t.region("stripe", poly([(260, 560), (650, 540), (670, 590), (290, 610)], 10), "blue")
    t.region("seat", rect(300, 420, 230, 60, 28), "black")
    t.region("screen", poly([(620, 300), (720, 300), (720, 440), (650, 440)], 16), "skyblue", label="Windscreen")
    t.region("light", rect(560, 330, 60, 60, 20), "blue", label="Flashing light")
    t.region("headlight", circle(750, 480, 40), "yellow")
    return t


def doctor_bag():
    t = Template("doctor_bag", "Doctor's Bag", CAT)
    t.region("handle", annulus(500, 300, 130, 85).intersection(rect(350, 160, 300, 150)), "brown")
    t.region("bag", rect(180, 290, 640, 520, 90), "black")
    t.region("flap", rect(180, 290, 640, 140, 60), "brown")
    t.region("clasp", rect(460, 400, 80, 60, 14), "yellow")
    t.region("cross_patch", circle(500, 620, 130), "white", label="Circle")
    t.region("cross", _cross(500, 620, 170), "green")
    return t


def stethoscope():
    t = Template("stethoscope", "Stethoscope", CAT)
    t.region("ear_tubes", band([(300, 120), (310, 330), (500, 470), (690, 330), (700, 120)], 40), "grey", label="Ear tubes")
    t.region("ear_left", circle(300, 110, 40), "black", label="Left ear tip")
    t.region("ear_right", circle(700, 110, 40), "black", label="Right ear tip")
    t.region("tube", band([(500, 460), (500, 620), (420, 760), (520, 860), (680, 780)], 40), "blue")
    t.region("chest_piece", circle(720, 760, 100), "grey", label="Listening part")
    t.region("chest_middle", circle(720, 760, 55), "white", label="Listening middle")
    t.region("heart", union(circle(200, 600, 60), circle(290, 600, 60), poly([(147, 625), (343, 625), (245, 740)], 10)), "red")
    return t


def first_aid_kit():
    t = Template("first_aid_kit", "First Aid Kit", CAT)
    t.region("handle", annulus(500, 270, 110, 70).intersection(rect(370, 150, 260, 120)), "grey")
    t.region("box", rect(160, 260, 680, 540, 60), "white")
    t.region("lid", rect(160, 260, 680, 120, 40), "red")
    t.region("cross", _cross(500, 590, 250), "green")
    t.region("latch_left", rect(250, 350, 60, 60, 12), "grey", label="Left latch")
    t.region("latch_right", rect(690, 350, 60, 60, 12), "grey", label="Right latch")
    t.region("plaster", rotated(rect(620, 790, 280, 90, 40), -20, (760, 835)), "peach", label="Plaster")
    t.region("pad", rotated(rect(720, 805, 80, 60, 10), -20, (760, 835)), "white", label="Plaster pad")
    return t


def bandage():
    t = Template("bandage", "Plaster", CAT)
    strip = rotated(rect(130, 400, 740, 220, 110), -30)
    t.region("strip", strip, "peach")
    t.region("pad", rotated(rect(390, 420, 220, 180, 20), -30), "white")
    t.region("heart", rotated(union(circle(475, 490, 40), circle(525, 490, 40), poly([(440, 505), (560, 505), (500, 570)], 8)), -30),
             "red")
    t.region("star_1", star(200, 200, 70), "yellow", label="Star 1")
    t.region("star_2", star(800, 810, 70), "yellow", label="Star 2")
    for x, y in [(230, 610), (300, 570), (700, 430), (770, 390)]:
        t.dot(x, y, 10)
    return t


def wheelchair():
    t = Template("wheelchair", "Wheelchair", CAT)
    t.region("big_wheel", circle(430, 650, 230), "black", label="Big wheel")
    t.region("rim", circle(430, 650, 170), "grey", label="Wheel rim")
    t.region("hub", circle(430, 650, 60), "blue")
    t.region("handle", band([(220, 180), (260, 160), (300, 200), (330, 470)], 34), "black")
    t.region("back", rect(290, 220, 90, 300, 30), "blue", label="Back rest")
    t.region("seat", rect(300, 470, 380, 70, 26), "blue")
    t.region("leg_rest", band([(650, 520), (720, 760)], 34, smooth=False), "grey", label="Leg rest")
    t.region("foot_plate", rect(690, 750, 140, 40, 14), "black", label="Foot plate")
    t.region("little_wheel", circle(760, 860, 60), "black", label="Little wheel")
    return t


def chef_hat():
    t = Template("chef_hat", "Chef's Hat", CAT)
    t.region("puff", union(circle(330, 350, 170), circle(500, 280, 190), circle(670, 350, 170)), "white", label="Puffy top")
    t.region("band", rect(290, 450, 420, 300, 30), "white")
    t.region("stripe", rect(290, 640, 420, 70), "red")
    t.region("spoon", union(ellipse(160, 760, 60, 80), rect(140, 820, 40, 150, 16)), "grey")
    t.region("whisk", ellipse(860, 750, 60, 110), "grey")
    t.region("whisk_handle", rect(840, 850, 40, 120, 16), "brown", label="Whisk handle")
    t.line([(330, 520), (330, 620)], 8, smooth=False)
    t.line([(500, 520), (500, 620)], 8, smooth=False)
    t.line([(670, 520), (670, 620)], 8, smooth=False)
    return t


def mail_bag():
    t = Template("mail_bag", "Mail Bag", CAT)
    t.region("strap", band([(200, 520), (300, 160), (700, 160), (800, 520)], 50), "brown")
    t.region("bag", rect(170, 420, 660, 460, 60), "blue")
    t.region("letter_1", rotated(rect(260, 330, 200, 140, 10), -10), "white", label="Letter 1")
    t.region("letter_2", rotated(rect(520, 330, 200, 140, 10), 12), "yellow", label="Letter 2")
    t.region("flap", poly([(170, 420), (830, 420), (830, 560), (500, 680), (170, 560)], 50), "blue")
    t.region("button", circle(500, 620, 40), "yellow")
    t.region("badge", poly([(560, 720), (760, 720), (760, 830), (560, 830)], 14), "red", label="Badge")
    t.line([(300, 345), (420, 440)], 7, smooth=False)
    return t


def envelope():
    t = Template("envelope", "Letter", CAT)
    env = rect(140, 280, 720, 480, 30)
    t.region("flap_left", poly([(140, 300), (500, 560), (140, 760)]).intersection(env), "white", label="Left side")
    t.region("flap_right", poly([(860, 300), (500, 560), (860, 760)]).intersection(env), "white", label="Right side")
    t.region("bottom", poly([(140, 760), (500, 500), (860, 760)]).intersection(env), "yellow", label="Bottom flap")
    t.region("top", poly([(140, 280), (860, 280), (500, 560)], 20), "yellow", label="Top flap")
    t.region("heart", union(circle(470, 520, 40), circle(530, 520, 40), poly([(436, 535), (564, 535), (500, 610)], 8)), "red", label="Heart seal")
    t.region("stamp", rect(690, 120, 160, 140, 10), "pink")
    t.region("stamp_sun", circle(770, 190, 40), "orange", label="Stamp sun")
    return t


def post_box():
    t = Template("post_box", "Post Box", CAT)
    t.region("ground", rect(150, 870, 700, 70, 30), "grey")
    t.region("base", rect(300, 800, 400, 80, 20), "black")
    t.region("body", rect(320, 300, 360, 520, 30), "red")
    t.region("cap", ellipse(500, 300, 200, 130).intersection(rect(290, 160, 420, 150)), "red", label="Top")
    t.region("rim", rect(300, 280, 400, 50, 20), "black")
    t.region("slot", rect(400, 400, 200, 50, 20), "black")
    t.region("door", rect(390, 520, 220, 200, 20), "red")
    t.region("plate", rect(430, 560, 140, 70, 14), "white", label="Little sign")
    t.region("letter", rotated(rect(600, 160, 200, 130, 10), 20), "white", label="Letter")
    return t


def mail_van():
    t = Template("mail_van", "Mail Van", CAT)
    t.region("body", rect(100, 360, 600, 360, 40), "red")
    t.region("cab", poly([(680, 420), (820, 420), (900, 560), (900, 720), (680, 720)], 30), "red")
    t.region("window", poly([(720, 450), (800, 450), (860, 560), (720, 560)], 16), "skyblue")
    t.region("stripe", rect(100, 560, 800, 60), "yellow")
    t.region("envelope", rect(220, 400, 260, 140, 10), "white")
    t.region("light", rect(860, 640, 50, 40, 10), "yellow", label="Headlight")
    t.line([(220, 400), (350, 480), (480, 400)], 8, smooth=False)
    _wheels(t, (260, 740), 730, 80, 34)
    return t


def pilot_cap():
    t = Template("pilot_cap", "Pilot's Cap", CAT)
    t.region("top", ellipse(500, 430, 360, 150), "darkblue")
    t.region("band", rect(220, 440, 560, 130, 20), "darkblue")
    t.region("cord", rect(220, 500, 560, 40, 10), "yellow", label="Gold cord")
    t.region("peak", ellipse(500, 600, 300, 80).intersection(rect(180, 570, 640, 120)), "black")
    t.region("wings", union(lens((500, 400), 180, 220, 70), lens((500, 400), 0, 220, 70)), "yellow")
    t.region("badge", circle(500, 400, 50), "white")
    t.region("plane", rotated(union(rect(620, 140, 250, 40, 20), rect(720, 80, 40, 160, 16)), -15), "white", label="Little plane")
    return t


def lifeguard_tower():
    t = Template("lifeguard_tower", "Lifeguard Tower", CAT)
    t.region("sand", wave_strip(-10, 1010, 850, 1010, 12, 4), "yellow")
    t.region("leg_left", band([(380, 550), (300, 870)], 34, smooth=False), "white", label="Left leg")
    t.region("leg_right", band([(620, 550), (700, 870)], 34, smooth=False), "white", label="Right leg")
    t.region("ladder", rect(440, 560, 120, 300), "brown")
    t.region("hut", rect(320, 340, 360, 230, 20), "red")
    t.region("window", rect(380, 380, 240, 110, 16), "skyblue")
    t.region("roof", poly([(280, 350), (500, 220), (720, 350)], 20), "white")
    t.region("flag", poly([(500, 100), (640, 140), (500, 180)]), "red")
    t.line([(500, 90), (500, 230)], 10, smooth=False)
    t.region("ring", annulus(830, 500, 90, 45), "orange", label="Life ring")
    for y in (620, 700, 780):
        t.line([(450, y), (550, y)], 9, smooth=False)
    return t


def rescue_boat():
    t = Template("rescue_boat", "Rescue Boat", CAT)
    t.region("sea", wave_strip(-10, 1010, 700, 1010, 20, 5), "blue")
    t.region("hull", poly([(100, 520), (900, 520), (780, 740), (200, 740)], 40), "orange")
    t.region("stripe", poly([(130, 580), (870, 580), (850, 620), (150, 620)]), "white")
    t.region("cabin", rect(300, 340, 340, 190, 30), "white")
    t.region("window_1", rect(340, 380, 110, 80, 16), "skyblue", label="Window 1")
    t.region("window_2", rect(490, 380, 110, 80, 16), "skyblue", label="Window 2")
    t.region("light", rect(440, 270, 60, 70, 16), "blue", label="Flashing light")
    t.region("ring", annulus(760, 440, 70, 36), "red", label="Life ring")
    return t


def rescue_helicopter():
    t = Template("rescue_helicopter", "Rescue Helicopter", CAT)
    t.region("rotor", rect(150, 170, 700, 40, 20), "grey")
    t.region("mast", rect(470, 200, 60, 90, 10), "grey")
    t.region("tail", poly([(600, 420), (900, 380), (900, 460), (600, 520)], 20), "red")
    t.region("tail_rotor", circle(880, 400, 60), "grey", label="Tail rotor")
    t.region("body", ellipse(440, 470, 270, 190), "red")
    t.region("window", ellipse(300, 430, 110, 90).intersection(ellipse(440, 470, 270, 190)), "skyblue")
    t.region("cross_patch", circle(520, 500, 80), "white", label="Circle")
    t.region("cross", _cross(520, 500, 110), "green")
    t.region("skid", band([(240, 760), (700, 760), (740, 720)], 34), "black")
    t.line([(330, 650), (330, 760)], 12, smooth=False)
    t.line([(560, 650), (560, 760)], 12, smooth=False)
    return t


def traffic_light():
    t = Template("traffic_light", "Traffic Light", CAT)
    t.region("pole", rect(470, 760, 60, 180, 10), "grey")
    t.region("base", rect(380, 900, 240, 60, 20), "grey")
    t.region("box", rect(330, 80, 340, 700, 70), "black")
    for i, (y, c) in enumerate([(220, "red"), (430, "yellow"), (640, "green")]):
        t.region(f"hood_{i + 1}", rect(360, y - 105, 280, 40, 14), "grey", label=f"Visor {i + 1}")
        t.region(f"light_{i + 1}", circle(500, y, 85), c, label=["Red light", "Amber light", "Green light"][i])
    return t


def lollipop_sign():
    t = Template("lollipop_sign", "Crossing Sign", CAT)
    t.region("pole", rect(470, 520, 60, 420, 20), "white")
    t.region("grip", rect(470, 760, 60, 120, 20), "black")
    t.region("sign", circle(500, 330, 260), "white")
    t.region("rim", annulus(500, 330, 260, 200), "red")
    t.region("child_1", union(circle(430, 250, 40), rect(395, 300, 70, 130, 30)), "black", label="Child 1")
    t.region("child_2", union(circle(570, 280, 34), rect(540, 320, 60, 110, 26)), "black", label="Child 2")
    t.region("stripe_1", rect(470, 600, 60, 60), "red", label="Pole stripe 1")
    t.region("stripe_2", rect(470, 900, 60, 40, 14), "red", label="Pole stripe 2")
    return t


def recycling_bin():
    t = Template("recycling_bin", "Recycling Bin", CAT)
    t.region("wheel_left", circle(330, 870, 60), "black", label="Left wheel")
    t.region("wheel_right", circle(670, 870, 60), "black", label="Right wheel")
    t.region("bin", poly([(240, 300), (760, 300), (720, 870), (280, 870)], 30), "green")
    t.region("lid", rect(200, 220, 600, 100, 30), "green")
    t.region("handle", rect(420, 170, 160, 60, 20), "black")
    t.region("arrow_1", rotated(lens((440, 560), -60, 150, 50), 0, (500, 580)), "white", label="Arrow 1")
    t.region("arrow_2", rotated(lens((440, 560), -60, 150, 50), 120, (500, 580)), "white", label="Arrow 2")
    t.region("arrow_3", rotated(lens((440, 560), -60, 150, 50), 240, (500, 580)), "white", label="Arrow 3")
    t.region("bottle", union(rect(820, 600, 90, 200, 30), rect(845, 540, 40, 80, 10)), "skyblue", label="Bottle")
    t.region("can", rect(80, 680, 110, 170, 20), "grey")
    return t


def street_sweeper():
    t = Template("street_sweeper", "Street Sweeper", CAT)
    t.region("ground", rect(-20, 880, 1040, 140), "grey", label="Road")
    t.region("tank", rect(120, 320, 450, 380, 40), "orange")
    t.region("cab", rect(560, 280, 300, 420, 40), "orange")
    t.region("window", rect(610, 320, 200, 150, 20), "skyblue")
    t.region("light", rect(640, 220, 80, 60, 16), "yellow", label="Flashing light")
    t.region("stripe", rect(120, 560, 740, 50), "white")
    t.region("brush_left", wavy(330, 850, 80, 0.12, 14), "yellow", label="Left brush")
    t.region("brush_right", wavy(700, 850, 80, 0.12, 14), "yellow", label="Right brush")
    _wheels(t, (230, 780), 740, 70, 30)
    return t


def barber_pole():
    t = Template("barber_pole", "Barber Pole", CAT)
    t.region("top", ellipse(500, 160, 140, 80).intersection(rect(340, 60, 320, 130)), "grey", label="Top cap")
    t.region("top_ring", rect(340, 170, 320, 60, 20), "grey", label="Top ring")
    glass = rect(370, 230, 260, 520)
    parts = []
    for k in range(4):
        y = 230 + k * 130
        stripe = poly([(370, y + 80), (630, y - 50), (630, y + 30), (370, y + 160)])
        parts.append(stripe.intersection(glass))
    t.region("glass", glass, "white")
    for i, p in enumerate(parts):
        t.region(f"stripe_{i + 1}", p, "red" if i % 2 == 0 else "blue", label=f"Stripe {i + 1}")
    t.region("bottom_ring", rect(340, 750, 320, 60, 20), "grey", label="Bottom ring")
    t.region("bottom", ellipse(500, 820, 140, 80).intersection(rect(340, 800, 320, 130)), "grey", label="Bottom cap")
    t.region("comb", rect(720, 480, 200, 60, 14), "black")
    for x in range(740, 910, 30):
        t.line([(x, 540), (x, 580)], 8, smooth=False)
    return t


def pet_carrier():
    t = Template("pet_carrier", "Pet Carrier", CAT)
    t.region("handle", annulus(500, 280, 110, 70).intersection(rect(370, 160, 260, 120)), "black")
    t.region("box", rect(150, 270, 700, 560, 80), "pink")
    t.region("door_frame", rect(260, 380, 480, 360, 40), "purple", label="Door frame")
    t.region("inside", rect(300, 420, 400, 280, 30), "white", label="Inside")
    t.region("kitty", union(circle(500, 590, 100), poly([(410, 540), (420, 450), (480, 510)], 10),
                            poly([(590, 540), (580, 450), (520, 510)], 10)), "orange", label="Kitty")
    t.region("blanket", rect(300, 640, 400, 60), "blue")
    for x in (370, 440, 560, 630):
        t.line([(x, 425), (x, 640)], 9, smooth=False)
    t.eyes(500, 580, 70, 12)
    return t


def dentist_chair():
    t = Template("dentist_chair", "Dentist Chair", CAT)
    t.region("base", rect(330, 840, 340, 70, 30), "grey")
    t.region("post", rect(470, 640, 60, 220, 14), "grey")
    t.region("seat", rect(260, 560, 420, 110, 50), "skyblue")
    t.region("back", rotated(rect(200, 250, 110, 380, 50), -20, (255, 600)), "skyblue", label="Back rest")
    t.region("leg_rest", rotated(rect(620, 580, 280, 100, 46), 20, (640, 620)), "skyblue", label="Leg rest")
    t.region("lamp_arm", band([(700, 140), (550, 120), (480, 200)], 26), "grey")
    t.region("lamp", ellipse(460, 250, 90, 50), "yellow")
    t.region("tooth", union(ellipse(820, 300, 90, 80), ellipse(780, 400, 30, 60), ellipse(860, 400, 30, 60)), "white", label="Happy tooth")
    t.eyes(820, 290, 50, 10)
    t.smile(820, 320, 26, 8)
    return t


def postal_stamp():
    t = Template("postal_stamp", "Stamp", CAT)
    pts = []
    for side in range(4):
        for k in range(9):
            f = k / 8
            if side == 0:
                x, y = 150 + 700 * f, 150
            elif side == 1:
                x, y = 850, 150 + 700 * f
            elif side == 2:
                x, y = 850 - 700 * f, 850
            else:
                x, y = 150, 850 - 700 * f
            pts.append((x, y))
    paper = rect(150, 150, 700, 700)
    for x, y in pts:
        paper = paper.difference(circle(x, y, 26))
    t.region("paper", paper, "white")
    t.region("picture", rect(240, 240, 520, 520, 10), "skyblue")
    t.region("hill", circle(500, 1000, 400).intersection(rect(240, 240, 520, 520)), "green")
    t.region("sun", circle(620, 380, 70), "yellow")
    t.region("bird", union(lens((380, 400), -20, 110, 45), lens((380, 400), -160, 110, 45)), "red")
    return t


def walkie_talkie():
    t = Template("walkie_talkie", "Walkie-talkie", CAT)
    t.region("antenna", rect(560, 70, 50, 220, 20), "black")
    t.region("body", rect(320, 250, 360, 640, 60), "yellow")
    t.region("speaker", rect(380, 320, 240, 200, 30), "black")
    t.region("screen", rect(380, 560, 240, 110, 16), "green")
    t.region("button_1", circle(420, 750, 42), "red", label="Button 1")
    t.region("button_2", circle(500, 750, 42), "blue", label="Button 2")
    t.region("button_3", circle(580, 750, 42), "green", label="Button 3")
    t.region("knob", rect(370, 200, 70, 70, 16), "black")
    for y in (360, 400, 440, 480):
        t.line([(410, y), (590, y)], 8, smooth=False)
    for k in range(3):
        t.arc(585, 80, 60 + 45 * k, -60, 0)
    return t


def book_cart():
    t = Template("book_cart", "Book Trolley", CAT)
    t.region("frame", rect(180, 260, 640, 520, 20), "brown")
    t.region("shelf_top", rect(220, 300, 560, 200), "white", label="Top shelf")
    t.region("shelf_bottom", rect(220, 540, 560, 200), "white", label="Bottom shelf")
    xs = [(240, 70, 180, "red"), (320, 60, 160, "blue"), (390, 80, 190, "green"), (480, 60, 150, "yellow"), (560, 90, 180, "purple")]
    for i, (x, w, h, c) in enumerate(xs):
        t.region(f"book_{i + 1}", rect(x, 500 - h, w, h - 10, 8), c, label=f"Book {i + 1}")
    t.region("book_stack", rect(300, 640, 380, 90, 10), "orange", label="Book pile")
    t.region("wheel_left", circle(260, 820, 50), "black", label="Left wheel")
    t.region("wheel_right", circle(740, 820, 50), "black", label="Right wheel")
    t.region("handle", band([(820, 280), (900, 200)], 30, smooth=False), "grey")
    return t


TEMPLATES = [
    firefighter_helmet, fire_hydrant, fire_extinguisher, police_hat, police_badge, police_motorbike, doctor_bag, stethoscope,
    first_aid_kit, bandage, wheelchair, chef_hat, mail_bag, envelope, post_box, mail_van, pilot_cap, lifeguard_tower,
    rescue_boat, rescue_helicopter, traffic_light, lollipop_sign, recycling_bin, street_sweeper, barber_pole, pet_carrier,
    dentist_chair, postal_stamp, walkie_talkie, book_cart,
]
