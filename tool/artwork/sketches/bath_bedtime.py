"""Bath & Bedtime: splashing, brushing and sleepy things."""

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
from sketches.kit import clipped_lines, face, hbands, rot_pts, rotated, sectors, vbands, wave_strip, wavy

CAT = "bath_bedtime"


def _heart(cx, cy, s):
    return union(circle(cx - 0.5 * s, cy, 0.55 * s), circle(cx + 0.5 * s, cy, 0.55 * s),
                 poly([(cx - 1.0 * s, cy + 0.2 * s), (cx + 1.0 * s, cy + 0.2 * s), (cx, cy + 1.25 * s)], 6))


def _cloud(cx, cy, s):
    return union(circle(cx - 0.9 * s, cy + 0.2 * s, 0.6 * s), circle(cx, cy - 0.2 * s, 0.85 * s), circle(cx + 0.9 * s, cy + 0.2 * s, 0.6 * s),
                 rect(cx - 0.9 * s, cy + 0.1 * s, 1.8 * s, 0.7 * s, 0.3 * s))


def _sleepy_face(t, cx, cy, s=1.0):
    t.sleepy_eye(cx - 45 * s, cy, 40 * s)
    t.sleepy_eye(cx + 45 * s, cy, 40 * s)
    t.smile(cx, cy + 45 * s, 36 * s, 12 * s)


def bathtub():
    t = Template("bathtub", "Bath Tub", CAT)
    t.region("tap", union(rect(110, 300, 60, 260, 20), band([(140, 310), (200, 260), (260, 300)], 44)), "grey")
    for i, x in enumerate((230, 720)):
        t.region(f"foot_{i + 1}", ellipse(x + 30, 820, 60, 50), "yellow", label=f"Foot {i + 1}")
    t.region("foam", union(*[circle(240 + 75 * k, 500 - (k % 3) * 25, 70) for k in range(8)]), "white")
    t.region("duck_body", ellipse(620, 440, 90, 60), "yellow", label="Duck")
    t.region("duck_head", circle(670, 370, 52), "yellow", label="Duck head")
    t.region("duck_beak", ellipse(725, 385, 40, 20), "orange", label="Duck beak")
    t.region("tub", union(rect(150, 500, 700, 300, 130), rect(130, 490, 740, 60, 30)), "skyblue")
    t.region("stripe", rect(150, 620, 700, 60).intersection(rect(150, 500, 700, 300, 130)), "white")
    t.eye(680, 360, 11)
    return t


def shower():
    t = Template("shower", "Shower", CAT)
    t.region("pipe", band([(150, 900), (150, 150), (300, 100), (420, 160)], 50), "grey")
    t.region("head", poly([(380, 160), (520, 160), (600, 290), (300, 290)], 24), "grey")
    t.region("face_plate", rect(300, 270, 300, 50, 20), "skyblue", label="Shower rose")
    for i, (x, y) in enumerate([(340, 430), (450, 400), (560, 440), (390, 590), (510, 560), (620, 610), (450, 740), (580, 780)]):
        t.region(f"drop_{i + 1}", teardrop(x, y, 32), "skyblue", label=f"Drop {i + 1}")
    t.region("tray", rect(240, 860, 520, 70, 30), "white")
    return t


def toothbrush():
    t = Template("toothbrush", "Toothbrush", CAT)
    a = -30
    t.region("handle", rotated(rect(130, 470, 560, 80, 40), a), "blue")
    t.region("grip", rotated(rect(220, 470, 160, 80, 30), a), "skyblue")
    t.region("head", rotated(rect(640, 470, 200, 70, 30), a), "blue")
    bristles = rotated(rect(660, 380, 170, 100, 10), a)
    t.region("bristles", bristles, "white")
    clipped_lines(t, bristles, [(rot_pts([(x, 370)], a)[0], rot_pts([(x, 490)], a)[0]) for x in range(690, 820, 30)], 6, 6)
    paste = rotated(union(ellipse(745, 360, 100, 40), ellipse(730, 310, 70, 35), ellipse(745, 270, 40, 28)), a)
    t.region("paste", paste, "pink", label="Toothpaste")
    t.region("bubble_1", circle(250, 250, 50), "white", label="Bubble 1")
    t.region("bubble_2", circle(400, 180, 36), "white", label="Bubble 2")
    return t


def toothpaste():
    t = Template("toothpaste", "Toothpaste", CAT)
    t.region("crimp", rect(140, 380, 90, 260, 10), "grey")
    tube = poly([(220, 370), (220, 650), (640, 600), (640, 420)], 30)
    t.region("tube", tube, "white")
    t.region("stripe", band([(300, 420), (300, 600)], 70, smooth=False).intersection(tube), "red")
    t.region("star", star(470, 510, 70), "skyblue")
    t.region("neck", rect(630, 450, 70, 120, 14), "white")
    t.region("cap", rect(690, 430, 110, 160, 30), "blue")
    t.region("paste", band([(800, 510), (870, 470), (880, 380), (820, 330), (760, 360)], 50), "skyblue")
    clipped_lines(t, rect(140, 380, 90, 260), [((150, y), (220, y)) for y in range(410, 640, 40)], 4, 7)
    return t


def soap():
    t = Template("soap", "Soap", CAT)
    t.region("dish", union(ellipse(500, 740, 360, 90), rect(170, 680, 660, 60, 26)), "skyblue")
    t.region("soap", rect(250, 470, 500, 260, 90), "pink")
    t.region("shine", lens((310, 530), 0, 120, 40), "white")
    for i, (x, y, r) in enumerate([(330, 360, 60), (470, 300, 46), (640, 330, 72), (560, 180, 40)]):
        t.region(f"bubble_{i + 1}", circle(x, y, r), "white", label=f"Bubble {i + 1}")
    face(t, 520, 590, 1.0)
    return t


def sponge():
    t = Template("sponge", "Sponge", CAT)
    t.region("scrubber", rect(230, 620, 540, 120, 40), "green")
    t.region("sponge", rect(230, 330, 540, 320, 50), "yellow")
    for i, (x, y, r) in enumerate([(300, 400, 30), (700, 420, 34), (330, 580, 30), (680, 580, 28)]):
        t.region(f"hole_{i + 1}", circle(x, y, r), "orange", label=f"Hole {i + 1}")
    for i, (x, y, r) in enumerate([(300, 230, 60), (440, 180, 46), (720, 230, 56)]):
        t.region(f"bubble_{i + 1}", circle(x, y, r), "white", label=f"Bubble {i + 1}")
    face(t, 500, 470, 1.1)
    return t


def towel():
    t = Template("towel", "Towel", CAT)
    t.region("rail", rect(100, 180, 800, 50, 24), "grey")
    t.region("hook_left", circle(130, 205, 50), "grey", label="Left hook")
    t.region("hook_right", circle(870, 205, 50), "grey", label="Right hook")
    towel_ = rect(230, 200, 540, 640, 20)
    parts = hbands(towel_, [620, 690])
    t.region("towel", parts[0], "skyblue")
    t.region("stripe", parts[1], "white")
    t.region("bottom", parts[2], "skyblue")
    t.region("duck", union(ellipse(500, 470, 100, 60), circle(550, 400, 50)), "yellow")
    t.region("beak", ellipse(605, 412, 36, 18), "orange")
    for x in range(260, 760, 40):
        t.line([(x, 840), (x, 880)], 8, smooth=False)
    t.eye(560, 390, 10)
    return t


def comb():
    t = Template("comb", "Comb", CAT)
    teeth = union(rect(160, 380, 680, 120, 30), *[rect(185 + 48 * k, 470, 26, 200, 12) for k in range(14)])
    t.region("comb", teeth, "purple")
    t.region("heart", _heart(500, 420, 40), "pink")
    t.region("clip_1", rotated(union(rect(160, 760, 260, 70, 34), circle(170, 795, 50)), -10, (290, 795)), "yellow", label="Hair clip 1")
    t.region("clip_2", rotated(union(rect(580, 760, 260, 70, 34), circle(830, 795, 50)), 10, (710, 795)), "skyblue", label="Hair clip 2")
    t.region("star", star(500, 210, 80), "yellow")
    return t


def hairbrush():
    t = Template("hairbrush", "Hairbrush", CAT)
    a = 30
    t.region("handle", rotated(rect(460, 560, 80, 360, 40), a), "pink")
    t.region("back", rotated(ellipse(500, 360, 200, 250), a), "pink")
    pad = rotated(ellipse(500, 360, 150, 195), a)
    t.region("pad", pad, "white")
    for dx in (-80, -27, 27, 80):
        for dy in (-120, -60, 0, 60, 120):
            if (dx / 140) ** 2 + (dy / 185) ** 2 < 0.8:
                x, y = rot_pts([(500 + dx, 360 + dy)], a)[0]
                t.dot(x, y, 11)
    t.region("bow", rotated(union(lens((500, 620), 160, 110, 60), lens((500, 620), 20, 110, 60), circle(500, 620, 24)), a), "purple")
    return t


def bubbles():
    t = Template("bubbles", "Bubbles", CAT)
    t.region("wand_handle", band([(150, 880), (320, 640)], 44, smooth=False), "red", label="Wand handle")
    t.region("wand_ring", annulus(360, 580, 90, 55), "red", label="Wand ring")
    for i, (x, y, r) in enumerate([(560, 420, 120), (760, 230, 90), (430, 180, 70), (800, 560, 70), (620, 720, 60), (250, 330, 55)]):
        t.region(f"bubble_{i + 1}", circle(x, y, r), ["skyblue", "pink", "purple", "lightgreen", "yellow", "skyblue"][i],
                 label=f"Bubble {i + 1}")
        t.arc(x, y, r * 0.65, 200, 250, 9)
    return t


def shampoo():
    t = Template("shampoo", "Shampoo", CAT)
    t.region("nozzle", band([(500, 180), (620, 160)], 40, smooth=False), "white")
    t.region("pump", rect(440, 140, 120, 80, 20), "white")
    t.region("neck", rect(460, 210, 80, 90, 10), "white")
    t.region("bottle", rect(310, 290, 380, 580, 90), "purple")
    t.region("label", rect(350, 440, 300, 300, 40), "white")
    t.region("drop", teardrop(500, 620, 60), "skyblue")
    for i, (x, y, r) in enumerate([(240, 380, 50), (760, 300, 60), (780, 480, 40)]):
        t.region(f"bubble_{i + 1}", circle(x, y, r), "white", label=f"Bubble {i + 1}")
    return t


def mirror_():
    t = Template("mirror", "Mirror", CAT)
    t.region("stand", poly([(420, 760), (580, 760), (640, 900), (360, 900)], 20), "brown")
    t.region("frame", ellipse(500, 420, 300, 380), "brown")
    t.region("glass", ellipse(500, 420, 240, 320), "skyblue")
    t.region("shine_1", lens((360, 380), -60, 160, 40), "white", label="Shine 1")
    t.region("shine_2", lens((420, 420), -60, 90, 34), "white", label="Shine 2")
    for i, (x, y) in enumerate([(500, 60), (210, 600), (790, 600)]):
        t.region(f"heart_{i + 1}", _heart(x, y, 40), "pink", label=f"Heart {i + 1}")
    return t


def sink():
    t = Template("sink", "Sink", CAT)
    t.region("mirror", ellipse(500, 160, 180, 120), "skyblue")
    t.region("tap", union(rect(475, 300, 50, 120, 14), band([(500, 310), (560, 300), (580, 360)], 40)), "grey")
    t.region("handle_left", ellipse(400, 380, 50, 30), "red", label="Hot tap")
    t.region("handle_right", ellipse(600, 380, 50, 30), "blue", label="Cold tap")
    t.region("basin", union(rect(170, 420, 660, 60, 26), ellipse(500, 470, 300, 120).intersection(halfplane_below(470))), "white")
    t.region("cabinet", rect(220, 560, 560, 340, 20), "skyblue")
    t.region("door_left", rect(250, 590, 240, 280, 16), "white", label="Left door")
    t.region("door_right", rect(510, 590, 240, 280, 16), "white", label="Right door")
    t.region("soap", rect(700, 340, 90, 80, 20), "pink")
    t.dot(465, 730, 16)
    t.dot(535, 730, 16)
    return t


def happy_tooth():
    t = Template("happy_tooth", "Happy Tooth", CAT)
    tooth = blob([(240, 330), (330, 180), (500, 230), (670, 180), (760, 330), (720, 560), (660, 840), (580, 850), (530, 650),
                  (470, 650), (420, 850), (340, 840), (280, 560)])
    t.region("tooth", tooth, "white")
    t.region("shine", lens((330, 300), -70, 130, 44), "skyblue")
    t.region("cheek_left", circle(380, 500, 40), "pink", label="Left cheek")
    t.region("cheek_right", circle(620, 500, 40), "pink", label="Right cheek")
    for i, (x, y, r) in enumerate([(150, 200, 70), (850, 220, 60), (820, 700, 50)]):
        t.region(f"sparkle_{i + 1}", star(x, y, r, n=4, r_in=r * 0.4), "yellow", label=f"Sparkle {i + 1}")
    face(t, 500, 430, 1.3)
    return t


def bunk_bed():
    t = Template("bunk_bed", "Bunk Bed", CAT)
    t.region("post_left", rect(140, 100, 70, 820, 26), "brown", label="Left post")
    t.region("post_right", rect(790, 100, 70, 820, 26), "brown", label="Right post")
    t.region("ladder", union(rect(640, 320, 30, 520, 10), rect(760, 320, 30, 520, 10),
                             *[rect(640, 380 + 110 * k, 150, 28, 10) for k in range(4)]), "orange")
    for i, y in enumerate((330, 730)):
        k = i + 1
        t.region(f"mattress_{k}", rect(200, y, 600, 70, 16), "white", label=f"Bed {k} mattress")
        t.region(f"blanket_{k}", rect(330, y - 50, 300, 90, 30), ["red", "blue"][i], label=f"Bed {k} blanket")
        t.region(f"pillow_{k}", ellipse(270, y - 20, 70, 45), "yellow", label=f"Bed {k} pillow")
        t.region(f"rail_{k}", rect(200, y + 60, 600, 50, 16), "brown", label=f"Bed {k} rail")
    return t


def crib():
    t = Template("crib", "Cot", CAT)
    t.region("mattress", rect(190, 600, 620, 80, 20), "white")
    t.region("blanket", rect(400, 540, 360, 110, 40), "pink")
    t.region("teddy", union(circle(300, 530, 70), circle(250, 470, 30), circle(350, 470, 30)), "brown")
    for k in range(7):
        x = 230 + 90 * k
        t.line([(x, 340), (x, 720)], 12, smooth=False)
    t.region("top_rail", rect(150, 300, 700, 60, 26), "yellow", label="Top rail")
    t.region("bottom_rail", rect(150, 700, 700, 60, 26), "yellow", label="Bottom rail")
    t.region("leg_left", rect(130, 250, 60, 650, 26), "yellow", label="Left leg")
    t.region("leg_right", rect(810, 250, 60, 650, 26), "yellow", label="Right leg")
    t.region("star", star(500, 170, 80), "yellow")
    t.eye(280, 520, 9)
    t.eye(320, 520, 9)
    return t


def pillow():
    t = Template("pillow", "Pillow", CAT)
    p = blob([(150, 350), (300, 300), (500, 330), (700, 300), (850, 350), (820, 520), (850, 690), (700, 720), (500, 690), (300, 720), (150, 690), (180, 520)])
    t.region("pillow", p, "skyblue")
    t.region("cheek_left", circle(380, 560, 40), "pink", label="Left cheek")
    t.region("cheek_right", circle(620, 560, 40), "pink", label="Right cheek")
    for i, (x, y, r) in enumerate([(200, 180, 60), (780, 160, 70), (500, 860, 60)]):
        t.region(f"star_{i + 1}", star(x, y, r), "yellow", label=f"Star {i + 1}")
    _sleepy_face(t, 500, 500, 1.3)
    return t


def storybook():
    t = Template("storybook", "Storybook", CAT)
    t.region("cover", poly([(100, 300), (500, 340), (900, 300), (900, 780), (500, 820), (100, 780)], 20), "red")
    t.region("page_left", poly([(140, 280), (330, 260), (490, 320), (490, 780), (330, 730), (140, 750)], 16), "white", label="Left page")
    t.region("page_right", poly([(860, 280), (670, 260), (510, 320), (510, 780), (670, 730), (860, 750)], 16), "white", label="Right page")
    t.region("moon", circle(310, 470, 90).difference(circle(350, 440, 80)), "yellow")
    t.region("star", star(680, 470, 80), "yellow")
    t.region("ribbon", poly([(480, 760), (520, 760), (520, 920), (500, 890), (480, 920)], 6), "blue")
    for y in (620, 670):
        t.line([(560, y), (800, y - 20)], 8, smooth=False)
        t.line([(200, y - 20), (440, y)], 8, smooth=False)
    return t


def night_light():
    t = Template("night_light", "Night Light", CAT)
    t.region("socket", rect(330, 520, 340, 340, 50), "white")
    t.region("plug", rect(400, 570, 200, 200, 40), "grey")
    t.region("moon", circle(500, 400, 200).difference(circle(580, 340, 170)), "yellow")
    t.region("light", circle(500, 400, 200).intersection(circle(580, 340, 170)), "white", label="Glow")
    for i, (x, y, r) in enumerate([(180, 200, 60), (820, 280, 60), (200, 560, 50), (820, 620, 50)]):
        t.region(f"star_{i + 1}", star(x, y, r), "yellow", label=f"Star {i + 1}")
    t.dot(470, 670, 14)
    t.dot(530, 670, 14)
    _sleepy_face(t, 420, 470, 0.8)
    return t


def alarm_clock():
    t = Template("alarm_clock", "Alarm Clock", CAT)
    t.region("bell_left", ellipse(290, 230, 110, 80, -35), "red", label="Left bell")
    t.region("bell_right", ellipse(710, 230, 110, 80, 35), "red", label="Right bell")
    t.region("hammer", union(rect(480, 150, 40, 100, 14), circle(500, 140, 40)), "grey")
    t.region("leg_left", band([(330, 760), (260, 880)], 50, smooth=False), "red", label="Left leg")
    t.region("leg_right", band([(670, 760), (740, 880)], 50, smooth=False), "red", label="Right leg")
    t.region("body", circle(500, 540, 310), "red")
    t.region("face", circle(500, 540, 245), "white")
    t.region("middle", circle(500, 540, 36), "red")
    for a in range(0, 360, 30):
        r = math.radians(a)
        t.line([(500 + 200 * math.cos(r), 540 + 200 * math.sin(r)), (500 + 225 * math.cos(r), 540 + 225 * math.sin(r))], 9, smooth=False)
    t.line([(500, 510), (500, 380)], 16, smooth=False)
    t.line([(470, 555), (380, 610)], 16, smooth=False)
    return t


def pajamas():
    t = Template("pajamas", "Pyjamas", CAT)
    t.region("leg_left", poly([(300, 560), (495, 560), (490, 920), (300, 920)], 20), "skyblue", label="Left leg")
    t.region("leg_right", poly([(700, 560), (505, 560), (510, 920), (700, 920)], 20), "skyblue", label="Right leg")
    t.region("sleeve_left", poly([(330, 140), (160, 260), (160, 520), (270, 520), (320, 330)], 30), "skyblue", label="Left sleeve")
    t.region("sleeve_right", poly([(670, 140), (840, 260), (840, 520), (730, 520), (680, 330)], 30), "skyblue", label="Right sleeve")
    t.region("top", poly([(320, 120), (680, 120), (690, 600), (310, 600)], 30), "skyblue")
    t.region("collar", union(poly([(380, 120), (500, 200), (400, 250)], 12), poly([(620, 120), (500, 200), (600, 250)], 12)), "white")
    for i, (x, y) in enumerate([(400, 380), (600, 470), (390, 760), (610, 820)]):
        t.region(f"star_{i + 1}", star(x, y, 50), "yellow", label=f"Star {i + 1}")
    t.region("moon", circle(600, 330, 55).difference(circle(625, 310, 45)), "yellow")
    for y in (260, 360, 460, 560):
        t.dot(500, y, 13)
    return t


def slippers():
    t = Template("slippers", "Bunny Slippers", CAT)
    for i, x in enumerate((300, 700)):
        k = i + 1
        t.region(f"ear_left_{k}", ellipse(x - 60, 260, 45, 120, -10), "pink", label=f"Slipper {k} left ear")
        t.region(f"ear_right_{k}", ellipse(x + 60, 260, 45, 120, 10), "pink", label=f"Slipper {k} right ear")
        t.region(f"slipper_{k}", ellipse(x, 580, 170, 280), "white", label=f"Slipper {k}")
        t.region(f"inside_{k}", ellipse(x, 700, 100, 150), "pink", label=f"Slipper {k} inside")
        t.eyes(x, 430, 80, 15)
        t.dot(x, 480, 14)
    return t


def sleep_mask():
    t = Template("sleep_mask", "Sleep Mask", CAT)
    t.region("strap", band([(150, 450), (100, 300), (500, 220), (900, 300), (850, 450)], 40), "purple")
    mask = union(ellipse(330, 480, 210, 160), ellipse(670, 480, 210, 160))
    t.region("mask", mask, "purple")
    t.region("trim", mask.difference(mask.buffer(-40)), "pink")
    for i, (x, y) in enumerate([(500, 720), (240, 760), (760, 760)]):
        t.region(f"star_{i + 1}", star(x, y, 50), "yellow", label=f"Star {i + 1}")
    for x in (330, 670):
        t.line([(x - 80, 470), (x, 520), (x + 80, 470)], 12)
        for d in (-60, 0, 60):
            t.line([(x + d, 515 - abs(d) * 0.3), (x + d * 1.2, 560 - abs(d) * 0.3)], 9, smooth=False)
    return t


def nightcap():
    t = Template("nightcap", "Nightcap", CAT)
    cap = poly([(200, 700), (420, 260), (650, 160), (830, 330), (700, 330), (560, 330), (800, 700)], 40)
    t.region("cap", cap, "blue")
    t.region("band", rect(170, 640, 660, 130, 50), "white")
    t.region("pompom", wavy(820, 380, 75, 0.1, 9), "white")
    for i, (x, y) in enumerate([(420, 480), (580, 560), (500, 360)]):
        t.region(f"star_{i + 1}", star(x, y, 45), "yellow", label=f"Star {i + 1}")
    return t


def hot_water_bottle():
    t = Template("hot_water_bottle", "Hot Water Bottle", CAT)
    t.region("stopper", rect(430, 90, 140, 90, 24), "blue")
    t.region("neck", rect(440, 170, 120, 110, 16), "red")
    t.region("bottle", rect(260, 250, 480, 640, 110), "red")
    t.region("cover", rect(260, 420, 480, 470, 110).intersection(rect(260, 250, 480, 640, 110)), "pink", label="Woolly cover")
    t.region("heart", _heart(500, 620, 100), "red")
    clipped_lines(t, rect(260, 420, 480, 60), [((x, 410), (x, 490)) for x in range(300, 720, 40)], 4, 7)
    return t


def baby_mobile():
    t = Template("baby_mobile", "Baby Mobile", CAT)
    t.region("hook", annulus(500, 85, 55, 22), "grey")
    t.region("bar", rect(170, 200, 660, 40, 20), "brown")
    t.line([(500, 140), (500, 200)], 8, smooth=False)
    items = [(220, 420, "star"), (390, 560, "moon"), (610, 560, "cloud"), (780, 420, "heart")]
    for x, y, _ in items:
        t.line([(x, 240), (x, y - 70)], 7, smooth=False)
    t.region("star", star(220, 420, 90), "yellow")
    t.region("moon", circle(390, 560, 90).difference(circle(430, 530, 75)), "yellow")
    t.region("cloud", _cloud(610, 560, 90), "white")
    t.region("heart", _heart(780, 410, 70), "pink")
    t.region("ball", circle(500, 760, 70), "skyblue")
    t.line([(500, 240), (500, 690)], 7, smooth=False)
    return t


def bath_mat():
    t = Template("bath_mat", "Bath Mat", CAT)
    mat = rect(120, 260, 760, 480, 120)
    for i, part in enumerate(hbands(mat, [380, 500, 620])):
        t.region(f"stripe_{i + 1}", part, "skyblue" if i % 2 == 0 else "white", label=f"Stripe {i + 1}")
    for i, (x, y, a) in enumerate([(380, 470, -10), (600, 520, 10)]):
        t.region(f"foot_{i + 1}", rotated(ellipse(x, y, 60, 100), a, (x, y)), "pink", label=f"Footprint {i + 1}")
    for x in range(160, 860, 50):
        t.line([(x, 750), (x, 800)], 8, smooth=False)
        t.line([(x, 200), (x, 250)], 8, smooth=False)
    return t


def milk_glass():
    t = Template("milk_glass", "Milk and Cookies", CAT)
    t.region("plate", ellipse(500, 830, 400, 90), "skyblue")
    glass = poly([(260, 180), (520, 180), (490, 800), (290, 800)], 20)
    t.region("glass", glass.intersection(halfplane_above(300)), "skyblue")
    t.region("milk", glass.intersection(halfplane_below(300)), "white")
    t.region("cookie_1", circle(680, 700, 140), "orange", label="Cookie 1")
    t.region("cookie_2", circle(760, 560, 110), "orange", label="Cookie 2")
    for x, y in [(640, 660), (720, 740), (610, 760), (760, 520), (800, 600)]:
        t.dot(x, y, 16)
    face(t, 390, 520, 1.0)
    return t


def sleepy_moon():
    t = Template("sleepy_moon", "Sleepy Moon", CAT)
    t.region("moon", circle(460, 520, 320).difference(circle(640, 400, 280)), "yellow")
    t.region("cap", poly([(260, 260), (420, 170), (600, 80), (520, 260)], 30), "blue")
    t.region("pompom", circle(600, 90, 50), "white")
    t.region("cap_band", band([(250, 270), (530, 250)], 50), "white")
    t.region("cheek", circle(280, 640, 40), "pink")
    for i, (x, y, r) in enumerate([(760, 700, 60), (860, 480, 45), (700, 860, 40)]):
        t.region(f"star_{i + 1}", star(x, y, r), "yellow", label=f"Star {i + 1}")
    t.sleepy_eye(250, 520, 60)
    t.smile(270, 700, 50, 16)
    return t


def dream_cloud():
    t = Template("dream_cloud", "Dream Cloud", CAT)
    t.region("cloud", _cloud(500, 520, 280), "white")
    t.region("sheep_body", union(*[circle(470 + 55 * math.cos(math.radians(a)), 560 + 40 * math.sin(math.radians(a)), 50) for a in range(0, 360, 60)]),
             "white", label="Sheep")
    t.region("sheep_head", ellipse(610, 520, 50, 40), "grey", label="Sheep head")
    t.region("leg_1", rect(430, 610, 30, 70, 12), "grey", label="Sheep leg 1")
    t.region("leg_2", rect(500, 610, 30, 70, 12), "grey", label="Sheep leg 2")
    t.region("star_1", star(230, 200, 60), "yellow", label="Star 1")
    t.region("star_2", star(800, 180, 50), "yellow", label="Star 2")
    t.region("moon", circle(150, 820, 70).difference(circle(180, 800, 60)), "yellow")
    for x, y, s in [(700, 300, 50), (780, 230, 38)]:
        t.line([(x, y), (x + s, y), (x, y + s), (x + s, y + s)], 10, smooth=False)
    return t


TEMPLATES = [
    bathtub, shower, toothbrush, toothpaste, soap, sponge, towel, comb, hairbrush, bubbles,
    shampoo, mirror_, sink, happy_tooth, bunk_bed, crib, pillow, storybook, night_light, alarm_clock,
    pajamas, slippers, sleep_mask, nightcap, hot_water_bottle, baby_mobile, bath_mat, milk_glass, sleepy_moon, dream_cloud,
]
