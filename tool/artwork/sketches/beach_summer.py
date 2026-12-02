"""Beach & Summer: sunny days, sand and splashing."""

import math

from lib import (
    Template,
    annulus,
    band,
    blob,
    circle,
    ellipse,
    halfplane_above,
    halfplane_below,
    lens,
    mirror,
    poly,
    rect,
    star,
    teardrop,
    union,
)
from sketches.kit import clipped_lines, face, hbands, rot_pts, rotated, sectors, vbands, wave_strip, wavy, wedge

CAT = "beach_summer"


def _sun(cx, cy, r):
    return star(cx, cy, r * 1.35, r * 1.05, n=10, r=6).union(circle(cx, cy, r))


def _starfish(cx, cy, r, rot=-90):
    return star(cx, cy, r, r * 0.45, rot=rot, r=r * 0.18)


def beach_ball():
    t = Template("beach_ball", "Beach Ball", CAT)
    colours = ["red", "white", "blue", "white", "yellow", "white"]
    for i, s in enumerate(sectors(500, 500, 340, 6)):
        t.region(f"panel_{i + 1}", s, colours[i], label=f"Panel {i + 1}")
    t.region("top", circle(500, 500, 70), "white")
    t.region("shine", lens((300, 330), -45, 110, 40), "white")
    return t


def bucket_spade():
    t = Template("bucket_spade", "Bucket and Spade", CAT)
    t.region("sand", ellipse(500, 880, 460, 100), "yellow")
    t.region("handle", annulus(420, 420, 210, 180).intersection(halfplane_above(440)), "grey")
    t.region("bucket", poly([(220, 430), (620, 430), (570, 830), (270, 830)], 20), "red")
    t.region("rim", rect(200, 400, 440, 70, 26), "red")
    t.region("star", star(420, 640, 90), "yellow")
    t.region("spade_handle", band([(720, 820), (760, 280)], 40, smooth=False), "blue", label="Spade handle")
    t.region("grip", rect(700, 220, 120, 60, 26), "blue")
    t.region("spade", union(rect(660, 640, 140, 140, 20), poly([(660, 770), (800, 770), (730, 880)], 20)), "blue")
    return t


def beach_umbrella():
    t = Template("beach_umbrella", "Beach Umbrella", CAT)
    t.region("sand", wave_strip(-10, 1010, 820, 1010, 10, 6), "yellow")
    t.region("pole", rect(480, 200, 40, 660, 16), "white")
    canopy = union(ellipse(500, 400, 420, 260).intersection(halfplane_above(400)), *[circle(140 + 180 * k, 400, 90).intersection(halfplane_above(400)) for k in range(5)])
    canopy = ellipse(500, 400, 420, 260).intersection(halfplane_above(400)).union(
        union(*[ellipse(164 + 168 * k, 400, 84, 40) for k in range(5)]))
    for i, part in enumerate(vbands(canopy, [248, 416, 584, 752])):
        t.region(f"panel_{i + 1}", part, "red" if i % 2 == 0 else "white", label=f"Umbrella {i + 1}")
    t.region("top", circle(500, 135, 30), "red")
    t.region("ball", circle(780, 790, 70), "blue")
    t.region("towel", poly([(120, 820), (400, 820), (360, 900), (80, 900)], 10), "green")
    return t


def sunscreen():
    t = Template("sunscreen", "Sun Cream", CAT)
    t.region("cap", rect(400, 120, 200, 140, 30), "blue")
    t.region("bottle", union(rect(310, 240, 380, 620, 120)), "yellow")
    t.region("label", ellipse(500, 560, 150, 180), "white")
    t.region("sun", _sun(500, 520, 70), "orange")
    t.region("drop", teardrop(760, 340, 45), "white")
    face(t, 500, 510, 0.6)
    return t


def seashell():
    t = Template("seashell", "Seashell", CAT)
    for i in range(7):
        a0 = 200 + i * 20
        rib = wedge(500, 700, 440, a0, a0 + 20).union(circle(500 + 430 * math.cos(math.radians(a0 + 10)),
                                                              700 + 430 * math.sin(math.radians(a0 + 10)), 75))
        t.region(f"rib_{i + 1}", rib.difference(circle(500, 700, 120)), "pink" if i % 2 else "peach", label=f"Shell rib {i + 1}")
    t.region("base", union(rect(400, 640, 200, 120, 30), ellipse(500, 700, 140, 80)), "pink")
    t.region("ear_left", poly([(380, 700), (300, 770), (420, 780)], 14), "peach", label="Left corner")
    t.region("ear_right", poly([(620, 700), (700, 770), (580, 780)], 14), "peach", label="Right corner")
    return t


def surfboard():
    t = Template("surfboard", "Surfboard", CAT)
    a = 25
    t.region("fin", rotated(poly([(455, 820), (545, 820), (530, 975), (475, 955)], 14), a), "black")
    t.region("board", rotated(ellipse(500, 480, 170, 420), a), "skyblue")
    t.region("stripe", rotated(rect(330, 380, 340, 70), a).intersection(rotated(ellipse(500, 480, 170, 420), a)), "red")
    t.region("stripe_2", rotated(rect(330, 470, 340, 40), a).intersection(rotated(ellipse(500, 480, 170, 420), a)), "yellow")
    cx, cy = rot_pts([(500, 650)], a)[0]
    for i in range(5):
        ang = math.radians(i * 72 - 90)
        t.region(f"petal_{i + 1}", circle(cx + 40 * math.cos(ang), cy + 40 * math.sin(ang), 32), "pink", label=f"Petal {i + 1}")
    t.region("flower_middle", circle(cx, cy, 26), "yellow", label="Flower middle")
    return t


def lifebuoy():
    t = Template("lifebuoy", "Lifebuoy", CAT)
    ring = annulus(500, 500, 330, 180)
    for i, s in enumerate(sectors(500, 500, 400, 8, rot=-112.5)):
        t.region(f"part_{i + 1}", ring.intersection(s), "red" if i % 2 == 0 else "white", label=f"Ring part {i + 1}")
    t.region("rope", band([(500, 170), (500, 60), (300, 40)], 30), "brown")
    return t


def beach_chair():
    t = Template("beach_chair", "Deck Chair", CAT)
    t.region("back_leg", band([(320, 180), (640, 880)], 46, smooth=False), "brown", label="Back frame")
    t.region("front_leg", band([(250, 880), (520, 470)], 46, smooth=False), "brown", label="Front leg")
    canvas = poly([(320, 200), (420, 200), (720, 760), (600, 800)], 10)
    for i, part in enumerate(hbands(canvas, [340, 480, 620])):
        t.region(f"stripe_{i + 1}", part, "blue" if i % 2 == 0 else "white", label=f"Chair stripe {i + 1}")
    t.region("arm", band([(420, 560), (700, 560)], 40, smooth=False), "brown")
    t.region("arm_leg", band([(700, 560), (760, 880)], 46, smooth=False), "brown", label="Arm leg")
    t.region("sand", ellipse(500, 900, 450, 70), "yellow")
    return t


def snorkel_mask():
    t = Template("snorkel_mask", "Snorkel Mask", CAT)
    t.region("tube", band([(820, 640), (840, 300), (800, 120)], 60), "yellow")
    t.region("tip", rect(760, 70, 100, 70, 24), "orange")
    t.region("mouthpiece", rect(700, 620, 150, 90, 30), "black")
    t.region("strap", band([(150, 480), (180, 320), (500, 250), (790, 320), (820, 480)], 50), "blue")
    mask = union(ellipse(340, 500, 190, 160), ellipse(620, 500, 190, 160))
    t.region("frame", mask, "blue")
    t.region("lens_left", ellipse(340, 500, 140, 115), "skyblue", label="Left lens")
    t.region("lens_right", ellipse(620, 500, 140, 115), "skyblue", label="Right lens")
    t.region("nose", ellipse(480, 640, 70, 50), "blue")
    for x in (300, 580):
        t.line([(x - 40, 440), (x, 400)], 12, smooth=False)
    return t


def swim_ring():
    t = Template("swim_ring", "Duck Swim Ring", CAT)
    t.region("water", wave_strip(-10, 1010, 760, 1010, 18, 5), "skyblue")
    t.region("tail", poly([(170, 560), (90, 420), (230, 500)], 20), "yellow")
    t.region("ring", ellipse(480, 640, 330, 170).difference(ellipse(480, 630, 160, 70)), "yellow")
    t.region("neck", band([(700, 560), (760, 360)], 110), "yellow")
    t.region("head", circle(760, 300, 110), "yellow")
    t.region("beak", ellipse(880, 330, 70, 36), "orange")
    t.region("stripe", band([(170, 690), (480, 810), (790, 690)], 50).intersection(ellipse(480, 640, 330, 170)), "white")
    t.eye(780, 280, 18)
    return t


def flippers():
    t = Template("flippers", "Flippers", CAT)
    for i, (x, c) in enumerate([(320, "green"), (680, "blue")]):
        k = i + 1
        fin = poly([(x - 110, 420), (x + 110, 420), (x + 170, 860), (x + 60, 820), (x, 880), (x - 60, 820), (x - 170, 860)], 30)
        t.region(f"fin_{k}", fin, c, label=f"Flipper {k}")
        t.region(f"foot_{k}", rect(x - 120, 180, 240, 300, 100), c, label=f"Flipper {k} foot")
        t.region(f"opening_{k}", ellipse(x, 250, 80, 50), "black", label=f"Flipper {k} opening")
        t.region(f"stripe_{k}", band([(x - 100, 560), (x + 100, 560)], 50, smooth=False).intersection(fin), "white", label=f"Flipper {k} stripe")
    return t


def beach_hut():
    t = Template("beach_hut", "Beach Hut", CAT)
    t.region("sand", wave_strip(-10, 1010, 840, 1010, 10, 6), "yellow")
    hut = rect(260, 380, 480, 480)
    for i, part in enumerate(vbands(hut, [340, 420, 580, 660])):
        t.region(f"stripe_{i + 1}", part, "blue" if i % 2 == 0 else "white", label=f"Wall stripe {i + 1}")
    t.region("roof", poly([(200, 400), (500, 160), (800, 400)], 20), "red")
    t.region("door", rect(420, 560, 160, 300, 16), "yellow")
    t.region("window", circle(500, 310, 50), "skyblue")
    t.region("flag_pole", rect(482, 40, 36, 150, 12), "brown", label="Flag pole")
    t.region("flag", poly([(518, 40), (650, 80), (518, 125)], 8), "pink")
    t.dot(550, 710, 14)
    return t


def beach_towel():
    t = Template("beach_towel", "Beach Towel", CAT)
    towel = rotated(rect(170, 150, 660, 700, 20), -8)
    for i, part in enumerate(vbands(towel, [300, 420, 540, 660])):
        t.region(f"stripe_{i + 1}", part, ["pink", "white", "orange", "white", "pink"][i], label=f"Towel stripe {i + 1}")
    t.region("starfish", _starfish(330, 380, 110), "orange")
    t.region("shell", union(wedge(650, 700, 120, 200, 340), ellipse(650, 700, 60, 30)), "pink")
    t.region("glasses_left", circle(560, 330, 60), "black", label="Left sunglass")
    t.region("glasses_right", circle(700, 330, 60), "black", label="Right sunglass")
    t.line([(610, 320), (650, 320)], 12, smooth=False)
    return t


def cool_box():
    t = Template("cool_box", "Cool Box", CAT)
    t.region("can", rect(560, 180, 120, 200, 20), "red")
    t.region("bottle", union(rect(380, 190, 110, 200, 30), rect(410, 120, 50, 90, 10)), "green")
    t.region("handle", band([(250, 380), (250, 300), (750, 300), (750, 380)], 40, smooth=False), "grey")
    t.region("lid", rect(180, 340, 640, 120, 40), "white")
    t.region("box", rect(200, 440, 600, 400, 40), "blue")
    t.region("stripe", rect(200, 620, 600, 70), "white")
    t.region("snowflake", star(500, 760, 50, n=6, r_in=28), "white")
    return t


def message_bottle():
    t = Template("message_bottle", "Message in a Bottle", CAT)
    t.region("water", wave_strip(-10, 1010, 700, 1010, 22, 4), "skyblue")
    a = -20
    t.region("bottle", rotated(union(ellipse(470, 540, 280, 140), rect(690, 495, 140, 90, 20)), a), "green")
    t.region("cork", rotated(rect(810, 500, 80, 80, 16), a), "brown")
    t.region("note", rotated(rect(340, 470, 240, 120, 30), a), "white")
    t.region("ribbon", rotated(rect(440, 465, 40, 130, 8), a), "red")
    t.region("shine", rotated(lens((300, 480), 0, 160, 40), a), "white")
    t.region("sun", _sun(170, 170, 70), "yellow")
    return t


def lemonade():
    t = Template("lemonade", "Lemonade", CAT)
    t.region("straw", band([(470, 300), (560, 90), (640, 60)], 34), "pink")
    glass = poly([(280, 260), (620, 260), (580, 860), (320, 860)], 20)
    t.region("glass", glass.intersection(halfplane_above(330)), "skyblue")
    t.region("lemonade", glass.intersection(halfplane_below(330)), "yellow")
    t.region("ice_1", rotated(rect(340, 380, 100, 100, 20), 10, (390, 430)), "white", label="Ice cube 1")
    t.region("ice_2", rotated(rect(460, 500, 100, 100, 20), -15, (510, 550)), "white", label="Ice cube 2")
    t.region("slice", circle(640, 280, 110), "yellow")
    t.region("slice_inside", circle(640, 280, 80), "white", label="Lemon inside")
    for a in range(0, 360, 60):
        r = math.radians(a)
        t.line([(640, 280), (640 + 70 * math.cos(r), 280 + 70 * math.sin(r))], 8, smooth=False)
    face(t, 450, 700, 0.9)
    return t


def ice_cream_cart():
    t = Template("ice_cream_cart", "Ice Cream Cart", CAT)
    t.region("pole", rect(480, 160, 40, 280, 14), "grey")
    canopy = ellipse(500, 220, 330, 150).intersection(halfplane_above(240))
    for i, part in enumerate(vbands(canopy, [300, 430, 570, 700])):
        t.region(f"canopy_{i + 1}", part, "pink" if i % 2 == 0 else "white", label=f"Canopy {i + 1}")
    t.region("cart", rect(170, 420, 660, 340, 30), "skyblue")
    t.region("sign", circle(500, 590, 120), "white")
    t.region("cone", poly([(450, 600), (550, 600), (500, 700)], 10), "orange")
    t.region("scoop", circle(500, 570, 50), "pink")
    t.region("handle", band([(830, 470), (930, 400)], 30, smooth=False), "grey")
    t.region("wheel_1", circle(290, 800, 80), "black", label="Wheel 1")
    t.region("wheel_2", circle(710, 800, 80), "black", label="Wheel 2")
    return t


def beach_bag():
    t = Template("beach_bag", "Beach Bag", CAT)
    t.region("handle_left", annulus(380, 360, 110, 75).intersection(halfplane_above(380)), "brown", label="Left handle")
    t.region("handle_right", annulus(620, 360, 110, 75).intersection(halfplane_above(380)), "brown", label="Right handle")
    t.region("towel", rect(560, 250, 140, 160, 30), "pink")
    bag = poly([(200, 380), (800, 380), (740, 860), (260, 860)], 30)
    for i, part in enumerate(hbands(bag, [500, 620, 740])):
        t.region(f"stripe_{i + 1}", part, "blue" if i % 2 == 0 else "white", label=f"Bag stripe {i + 1}")
    t.region("starfish", _starfish(500, 620, 110), "orange")
    return t


def picnic_basket():
    t = Template("picnic_basket", "Picnic Basket", CAT)
    t.region("handle", annulus(500, 420, 260, 220).intersection(halfplane_above(420)), "brown")
    t.region("bread", rotated(ellipse(380, 360, 150, 50), -30, (380, 360)), "orange")
    t.region("cloth", union(poly([(250, 400), (760, 400), (700, 520), (300, 520)], 20)), "red")
    basket = poly([(200, 460), (800, 460), (730, 860), (270, 860)], 30)
    t.region("basket", basket, "brown")
    t.region("band", rect(190, 600, 620, 70).intersection(basket.buffer(5)), "orange")
    t.region("apple", union(circle(680, 410, 55), circle(720, 410, 55)), "green")
    clipped_lines(t, basket.difference(rect(190, 600, 620, 70)), [((x, 440), (x + (500 - x) * 0.15, 880)) for x in range(280, 760, 70)], 10, 8)
    clipped_lines(t, poly([(250, 400), (760, 400), (700, 520), (300, 520)]), [((x, 390), (x, 530)) for x in range(320, 720, 70)], 8, 7)
    return t


def camera():
    t = Template("camera", "Camera", CAT)
    t.region("strap", band([(160, 380), (120, 200), (500, 120), (880, 200), (840, 380)], 34), "black")
    t.region("flash", rect(250, 240, 160, 90, 20), "white")
    t.region("button", rect(660, 250, 110, 60, 20), "red")
    t.region("body", rect(120, 300, 760, 480, 70), "blue")
    t.region("band", rect(120, 420, 760, 240), "skyblue")
    t.region("lens", circle(500, 540, 190), "black")
    t.region("glass", circle(500, 540, 120), "skyblue")
    t.region("shine", lens((440, 480), -45, 80, 34), "white")
    t.region("window", rect(700, 340, 120, 60, 14), "white")
    return t


def seagull():
    t = Template("seagull", "Seagull", CAT)
    t.region("post", rect(400, 740, 200, 200, 20), "brown")
    t.region("leg_1", band([(470, 640), (460, 750)], 30, smooth=False), "orange", label="Leg 1")
    t.region("leg_2", band([(540, 640), (550, 750)], 30, smooth=False), "orange", label="Leg 2")
    t.region("tail", poly([(300, 520), (130, 560), (190, 630), (320, 600)], 20), "grey")
    t.region("body", ellipse(480, 540, 200, 130), "white")
    t.region("wing", lens((330, 500), 10, 300, 120), "grey")
    t.region("head", circle(650, 380, 100), "white")
    t.region("beak", poly([(730, 380), (870, 410), (730, 430)], 14), "yellow")
    t.region("sun", _sun(170, 170, 70), "yellow")
    t.eye(670, 360, 16)
    return t


def island():
    t = Template("island", "Island", CAT)
    t.region("sun", _sun(820, 180, 80), "yellow")
    t.region("sea", wave_strip(-10, 1010, 720, 1010, 16, 5), "blue")
    t.region("sand", ellipse(500, 750, 360, 100).intersection(halfplane_above(770)), "yellow")
    t.region("trunk", band([(470, 740), (440, 520), (480, 320)], 60), "brown")
    for i, a in enumerate((-170, -130, -50, -10)):
        t.region(f"leaf_{i + 1}", lens((480, 320), a, 280, 100), "green", label=f"Palm leaf {i + 1}")
    t.region("coconut_1", circle(450, 360, 40), "brown", label="Coconut 1")
    t.region("coconut_2", circle(520, 365, 40), "brown", label="Coconut 2")
    t.region("crab", ellipse(680, 700, 60, 40), "red")
    return t


def wave():
    t = Template("wave", "Big Wave", CAT)
    t.region("sun", _sun(800, 180, 80), "yellow")
    wave_shape = blob([(60, 900), (100, 600), (260, 340), (480, 240), (660, 290), (720, 420), (620, 480), (520, 420), (460, 500),
                       (520, 650), (720, 760), (940, 800), (960, 900)])
    t.region("wave", wave_shape, "blue")
    t.region("inside", blob([(480, 330), (590, 330), (640, 400), (590, 440), (520, 390), (450, 460), (400, 380)]), "skyblue")
    t.region("foam", union(circle(590, 310, 50), circle(660, 330, 46), circle(700, 390, 40)), "white")
    t.region("fish", union(ellipse(320, 700, 80, 50), poly([(240, 700), (180, 650), (180, 750)], 10)), "orange")
    t.region("foam_bottom", wave_strip(-10, 1010, 880, 1010, 10, 9), "white")
    t.eye(360, 690, 12)
    return t


def swimming_pool():
    t = Template("swimming_pool", "Paddling Pool", CAT)
    t.region("grass", rect(0, 640, 1000, 360), "green")
    t.region("pool", ellipse(500, 640, 420, 230), "blue")
    t.region("water", ellipse(500, 610, 360, 170), "skyblue")
    t.region("ring", ellipse(380, 600, 120, 60).difference(ellipse(380, 595, 55, 24)), "red")
    t.region("ball", circle(620, 560, 70), "yellow")
    t.region("ball_stripe", band([(550, 560), (690, 560)], 40, smooth=False).intersection(circle(620, 560, 70)), "red")
    t.region("duck", union(ellipse(560, 700, 60, 36), circle(590, 660, 30)), "yellow")
    t.region("sun", _sun(170, 170, 70), "yellow")
    return t


def flamingo_float():
    t = Template("flamingo_float", "Flamingo Float", CAT)
    t.region("water", wave_strip(-10, 1010, 760, 1010, 16, 5), "skyblue")
    t.region("ring", ellipse(450, 650, 340, 160).difference(ellipse(450, 640, 160, 60)), "pink")
    t.region("neck", band([(720, 600), (780, 400), (700, 260), (640, 200)], 80), "pink")
    t.region("head", circle(640, 200, 80), "pink")
    t.region("beak", poly([(590, 190), (450, 250), (580, 280)], 14), "white")
    t.region("beak_tip", poly([(510, 233), (470, 255), (520, 258)], 6).buffer(10), "black", label="Beak tip")
    t.region("wing", lens((300, 620), 0, 220, 100), "pink")
    t.eye(660, 180, 14)
    return t


def sprinkler():
    t = Template("sprinkler", "Sprinkler", CAT)
    t.region("grass", wave_strip(-10, 1010, 760, 1010, 12, 10), "green")
    t.region("hose", band([(560, 800), (760, 830), (900, 760)], 40), "green")
    t.region("base", ellipse(500, 790, 120, 40), "yellow")
    t.region("stem", rect(470, 620, 60, 180, 20), "yellow")
    t.region("head", ellipse(500, 610, 90, 40), "red")
    for i, (x, y) in enumerate([(300, 470), (390, 380), (500, 340), (610, 380), (700, 470), (220, 580), (780, 580)]):
        t.region(f"drop_{i + 1}", teardrop(x, y, 32), "skyblue", label=f"Water drop {i + 1}")
    return t


def electric_fan():
    t = Template("electric_fan", "Fan", CAT)
    t.region("base", ellipse(500, 870, 220, 60), "blue")
    t.region("stand", rect(470, 620, 60, 260, 20), "blue")
    t.region("cage", circle(500, 400, 300), "white")
    for i, a in enumerate((-90, 30, 150)):
        t.region(f"blade_{i + 1}", petal((500, 400), a, 260, 150), "skyblue", label=f"Blade {i + 1}")
    t.region("middle", circle(500, 400, 60), "blue")
    for i, x in enumerate((420, 500, 580)):
        t.region(f"button_{i + 1}", rect(x - 30, 820, 60, 40, 14), ["green", "yellow", "red"][i], label=f"Button {i + 1}")
    t.arc(500, 400, 300, 0, 360, 10)
    return t


def pinwheel():
    t = Template("pinwheel", "Pinwheel", CAT)
    t.region("stick", rect(480, 470, 40, 460, 16), "brown")
    cx, cy = 500, 420
    colours = ["red", "yellow", "blue", "green"]
    for i in range(4):
        a = math.radians(i * 90)
        p1 = (cx + 260 * math.cos(a), cy + 260 * math.sin(a))
        p2 = (cx + 260 * math.cos(a + math.pi / 2) * 0.05 + 220 * math.cos(a + math.radians(40)),
              cy + 220 * math.sin(a + math.radians(40)))
        t.region(f"blade_{i + 1}", poly([(cx, cy), p1, (cx + 240 * math.cos(a + math.radians(60)), cy + 240 * math.sin(a + math.radians(60)))], 16),
                 colours[i], label=f"Blade {i + 1}")
    t.region("pin", circle(cx, cy, 36), "white")
    return t


def hermit_crab():
    t = Template("hermit_crab", "Hermit Crab", CAT)
    t.region("sand", ellipse(500, 880, 460, 90), "yellow")
    for i, x in enumerate((420, 500, 580)):
        t.region(f"leg_{i + 1}", band([(x, 700), (x - 60 + 30 * i, 840)], 34), "red", label=f"Leg {i + 1}")
    shell = circle(600, 480, 250)
    for k in range(5):
        r = 250 * 0.82 ** k
        t.region(f"shell_{k + 1}", circle(600 + (250 - r) * 0.5, 480 - (250 - r) * 0.3, r), "pink" if k % 2 == 0 else "peach",
                 label=f"Shell ring {k + 1}")
    t.region("body", ellipse(380, 650, 150, 100), "red")
    t.region("claw_big", union(circle(220, 620, 80), poly([(160, 560), (140, 500), (230, 550)], 10)), "red", label="Big claw")
    t.region("claw_small", circle(300, 740, 55), "red", label="Small claw")
    t.region("eye_stalk_1", band([(360, 560), (330, 440)], 26), "red", label="Eye stalk 1")
    t.region("eye_stalk_2", band([(420, 560), (430, 440)], 26), "red", label="Eye stalk 2")
    t.region("eye_1", circle(330, 430, 36), "white", label="Eye 1")
    t.region("eye_2", circle(430, 430, 36), "white", label="Eye 2")
    t.dot(335, 435, 15)
    t.dot(435, 435, 15)
    t.smile(380, 660, 60, 18)
    return t


def paddle_boat():
    t = Template("paddle_boat", "Swan Boat", CAT)
    t.region("water", wave_strip(-10, 1010, 760, 1010, 18, 5), "skyblue")
    t.region("tail", poly([(160, 560), (90, 420), (260, 520)], 20), "white")
    t.region("boat", union(ellipse(480, 640, 330, 140).intersection(halfplane_below(560)), rect(150, 560, 660, 80, 30)), "white")
    t.region("seat", rect(300, 470, 240, 120, 30), "blue")
    t.region("wing", lens((240, 620), -5, 330, 120), "white")
    t.region("neck", band([(720, 620), (760, 380), (700, 220)], 80), "white")
    t.region("head", circle(690, 220, 75), "white")
    t.region("beak", poly([(740, 210), (850, 250), (740, 270)], 14), "orange")
    t.region("stripe", band([(160, 720), (800, 720)], 40, smooth=False).intersection(ellipse(480, 640, 330, 140)), "pink")
    t.eye(700, 200, 14)
    return t


from lib import petal  # noqa: E402  (used by electric_fan)

TEMPLATES = [
    beach_ball, bucket_spade, beach_umbrella, sunscreen, seashell, surfboard, lifebuoy, beach_chair, snorkel_mask, swim_ring,
    flippers, beach_hut, beach_towel, cool_box, message_bottle, lemonade, ice_cream_cart, beach_bag, picnic_basket, camera,
    seagull, island, wave, swimming_pool, flamingo_float, sprinkler, electric_fan, pinwheel, hermit_crab, paddle_boat,
]
