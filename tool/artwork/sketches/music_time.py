"""Music Time: instruments and things that make music."""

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
    union,
)
from sketches.kit import clipped_lines, face, hbands, note_shape, rot_pts, rotated, sectors, vbands, wave_strip, wavy

CAT = "music_time"


def _strings(t, top, bottom, xs_top, xs_bottom, angle=0, width=6):
    for xt, xb in zip(xs_top, xs_bottom):
        t.line(rot_pts([(xt, top), (xb, bottom)], angle), width, smooth=False)


def guitar():
    t = Template("guitar", "Guitar", CAT)
    a = -30
    t.region("headstock", rotated(rect(445, 20, 110, 130, 30), a), "brown")
    t.region("neck", rotated(rect(470, 130, 60, 260), a), "brown")
    body = union(circle(500, 690, 205), circle(500, 450, 150))
    t.region("body", rotated(body, a), "orange")
    t.region("pickguard", rotated(lens((430, 600), -60, 170, 80), a), "brown")
    t.region("sound_hole", rotated(circle(500, 520, 62), a), "black", label="Sound hole")
    t.region("bridge", rotated(rect(430, 740, 140, 45, 20), a), "brown")
    _strings(t, 150, 750, (480, 493, 507, 520), (470, 490, 510, 530), a)
    for k in range(3):
        for side in (-1, 1):
            x, y = rot_pts([(500 + side * 70, 50 + 35 * k)], a)[0]
            t.dot(x, y, 12)
    return t


def violin():
    t = Template("violin", "Violin", CAT)
    a = 35
    body = union(ellipse(500, 400, 150, 140), ellipse(500, 650, 180, 160), rect(400, 400, 200, 250))
    body = body.difference(circle(330, 525, 70)).difference(circle(670, 525, 70))
    t.region("bow_stick", band([(130, 880), (900, 120)], 26, smooth=False), "brown", label="Bow")
    t.region("bow_frog", rotated(rect(150, 820, 110, 60, 16), -45, (205, 850)), "black", label="Bow handle")
    t.region("body", rotated(body, a), "orange")
    t.region("chinrest", rotated(ellipse(560, 760, 70, 40), a), "black")
    t.region("tailpiece", rotated(poly([(470, 600), (530, 600), (550, 760), (450, 760)], 16), a), "black")
    t.region("fingerboard", rotated(rect(470, 140, 60, 420, 20), a), "black")
    t.region("scroll", rotated(circle(500, 120, 50), a), "brown")
    for side in (-1, 1):
        t.line(rot_pts([(500 + 70 * side, 490), (500 + 85 * side, 540), (500 + 70 * side, 590)], a), 9)
    return t


def trumpet():
    t = Template("trumpet", "Trumpet", CAT)
    t.region("loop", band([(330, 560), (650, 560), (690, 620), (650, 670), (330, 670), (300, 620), (330, 560)], 44), "yellow")
    t.region("mouthpiece", rect(80, 470, 110, 50, 20), "grey")
    t.region("pipe", rect(170, 460, 470, 70, 30), "yellow")
    t.region("bell", poly([(620, 480), (870, 330), (870, 660), (620, 520)], 20), "yellow")
    t.region("bell_rim", ellipse(880, 495, 50, 170), "orange", label="Bell rim")
    for i, x in enumerate((340, 420, 500)):
        t.region(f"valve_{i + 1}", rect(x, 370, 60, 220, 20), "orange", label=f"Valve {i + 1}")
        t.region(f"button_{i + 1}", ellipse(x + 30, 345, 48, 32), "white", label=f"Button {i + 1}")
    return t


def flute():
    t = Template("flute", "Flute", CAT)
    t.region("note_1", note_shape(260, 390, 0.9), "purple", label="Note 1")
    t.region("note_2", note_shape(700, 330, 1.0), "pink", label="Note 2")
    tube = rect(60, 520, 880, 120, 50)
    for i, part in enumerate(vbands(tube, [290, 700])):
        t.region(["head", "body", "foot"][i], part, ["grey", "skyblue", "grey"][i], label=["Head joint", "Body", "Foot joint"][i])
    t.region("lip_plate", ellipse(170, 580, 60, 40), "white", label="Lip plate")
    for i, x in enumerate((380, 470, 560, 650, 790, 870)):
        t.region(f"key_{i + 1}", circle(x, 580, 36), "white", label=f"Key {i + 1}")
    return t


def saxophone():
    t = Template("saxophone", "Saxophone", CAT)
    t.region("neck", band([(580, 220), (520, 120), (420, 100)], 50), "yellow")
    t.region("mouthpiece", ellipse(390, 100, 60, 32), "black")
    t.region("body", band([(580, 200), (590, 560), (540, 760), (420, 790), (330, 700)], 120), "yellow")
    t.region("bell", poly([(380, 720), (250, 520), (400, 470), (430, 660)], 26), "yellow")
    t.region("bell_rim", ellipse(320, 490, 110, 50, -20), "orange", label="Bell rim")
    for i, y in enumerate((300, 400, 500, 600)):
        t.region(f"key_{i + 1}", circle(590, y, 38), "white", label=f"Key {i + 1}")
    return t


def tambourine():
    t = Template("tambourine", "Tambourine", CAT)
    t.region("ribbon_1", band([(380, 800), (330, 900), (380, 960)], 40), "pink", label="Ribbon 1")
    t.region("ribbon_2", band([(620, 800), (680, 900), (620, 960)], 40), "purple", label="Ribbon 2")
    t.region("frame", annulus(500, 480, 330, 250), "orange")
    t.region("skin", circle(500, 480, 250), "white")
    t.region("star", star(500, 480, 120), "yellow")
    for i in range(6):
        a = math.radians(i * 60)
        t.region(f"jingle_{i + 1}", ellipse(500 + 290 * math.cos(a), 480 + 290 * math.sin(a), 56, 36, i * 60 + 90), "grey",
                 label=f"Jingle {i + 1}")
    return t


def maracas():
    t = Template("maracas", "Maracas", CAT)
    for i, (x, sgn, c) in enumerate([(380, -1, "red"), (620, 1, "yellow")]):
        a = 20 * sgn
        k = i + 1
        t.region(f"handle_{k}", rotated(rect(x - 30, 500, 60, 380, 28), a, (x, 500)), "brown", label=f"Handle {k}")
        head = rotated(ellipse(x, 340, 150, 190), a, (x, 500))
        t.region(f"head_{k}", head, c, label=f"Maraca {k}")
        t.region(f"stripe_{k}_1", rotated(band([(x - 160, 300), (x + 160, 300)], 50, smooth=False), a, (x, 500)).intersection(head),
                 "green", label=f"Maraca {k} stripe 1")
        t.region(f"stripe_{k}_2", rotated(band([(x - 160, 420), (x + 160, 420)], 50, smooth=False), a, (x, 500)).intersection(head),
                 "white", label=f"Maraca {k} stripe 2")
    return t


def harp():
    t = Template("harp", "Harp", CAT)
    t.region("base", rect(200, 840, 520, 80, 30), "brown")
    t.region("column", rect(210, 150, 80, 720, 36), "brown")
    t.region("neck", band([(240, 170), (420, 120), (580, 230), (760, 230), (820, 170)], 70), "brown")
    t.region("soundboard", poly([(290, 860), (380, 860), (820, 220), (770, 190)], 24), "orange")
    t.region("knob", circle(830, 160, 50), "yellow")
    t.region("flower", union(*[circle(250 + 30 * math.cos(math.radians(a)), 470 + 30 * math.sin(math.radians(a)), 30)
                               for a in range(0, 360, 72)]), "pink")
    for k in range(7):
        x = 330 + 65 * k
        top = 160 + 0.35 * abs(x - 560) if x > 420 else 150
        bottom = 860 - (x - 290) * 1.55
        if bottom > top + 30:
            t.line([(x, top + 25), (x, bottom - 10)], 6, smooth=False)
    return t


def accordion():
    t = Template("accordion", "Accordion", CAT)
    t.region("strap", band([(330, 260), (500, 180), (670, 260)], 36), "brown")
    t.region("left_end", rect(130, 260, 170, 480, 30), "red", label="Left end")
    bellows = rect(290, 290, 420, 420)
    for i, part in enumerate(vbands(bellows, [360, 430, 500, 570, 640])):
        t.region(f"fold_{i + 1}", part, "white" if i % 2 else "skyblue", label=f"Fold {i + 1}")
    t.region("right_end", rect(700, 260, 170, 480, 30), "red", label="Right end")
    for i, y in enumerate((330, 450, 570)):
        t.region(f"key_{i + 1}", rect(740, y, 90, 80, 16), "white", label=f"Key {i + 1}")
    t.dot(215, 400, 20)
    t.dot(215, 500, 20)
    t.dot(215, 600, 20)
    return t


def banjo():
    t = Template("banjo", "Banjo", CAT)
    t.region("headstock", rect(440, 40, 120, 140, 40), "brown")
    t.region("neck", rect(470, 160, 60, 380), "brown")
    t.region("rim", circle(500, 680, 250), "orange")
    t.region("head", circle(500, 680, 200), "white", label="Drum head")
    t.region("bridge", rect(440, 740, 120, 30, 10), "brown")
    t.region("tailpiece", poly([(460, 840), (540, 840), (520, 910), (480, 910)], 12), "grey")
    _strings(t, 170, 850, (482, 494, 506, 518), (480, 493, 507, 520))
    for a in range(0, 360, 30):
        r = math.radians(a)
        t.dot(500 + 225 * math.cos(r), 680 + 225 * math.sin(r), 9)
    return t


def ukulele():
    t = Template("ukulele", "Ukulele", CAT)
    a = 30
    t.region("headstock", rotated(rect(450, 60, 100, 110, 30), a), "brown")
    t.region("neck", rotated(rect(460, 150, 80, 270), a), "brown")
    t.region("body", rotated(union(circle(500, 680, 170), circle(500, 480, 125)), a), "yellow")
    t.region("sound_hole", rotated(circle(500, 560, 50), a), "black", label="Sound hole")
    t.region("bridge", rotated(rect(440, 720, 120, 40, 16), a), "brown")
    cx, cy = rot_pts([(590, 700)], a)[0]
    for i in range(5):
        ang = math.radians(i * 72 - 90)
        t.region(f"petal_{i + 1}", circle(cx + 42 * math.cos(ang), cy + 42 * math.sin(ang), 32), "pink", label=f"Petal {i + 1}")
    t.region("flower_middle", circle(cx, cy, 26), "orange", label="Flower middle")
    _strings(t, 170, 730, (492, 497, 503, 508), (480, 493, 507, 520), a)
    return t


def cello():
    t = Template("cello", "Cello", CAT)
    t.region("floor", ellipse(500, 940, 300, 40), "brown")
    t.region("endpin", band([(500, 840), (500, 935)], 40, smooth=False), "grey")
    body = union(ellipse(500, 470, 190, 170), ellipse(500, 700, 220, 190), rect(370, 470, 260, 230))
    body = body.difference(circle(300, 590, 80)).difference(circle(700, 590, 80))
    t.region("body", body, "brown")
    t.region("tailpiece", poly([(465, 680), (535, 680), (555, 840), (445, 840)], 16), "black")
    t.region("fingerboard", rect(470, 120, 60, 520, 20), "black")
    t.region("scroll", circle(500, 90, 55), "brown")
    t.region("bridge", rect(440, 640, 120, 30, 10), "yellow")
    for side in (-1, 1):
        t.line([(500 + 90 * side, 550), (500 + 105 * side, 600), (500 + 90 * side, 660)], 9)
    return t


def trombone():
    t = Template("trombone", "Trombone", CAT)
    t.region("slide", band([(150, 560), (750, 560), (830, 620), (750, 680), (150, 680)], 40, smooth=False), "yellow")
    t.region("slide_end", rect(780, 545, 90, 150, 40), "orange", label="Slide end")
    t.region("mouthpiece", rect(110, 520, 70, 70, 20), "grey")
    t.region("tube", band([(170, 430), (560, 430)], 50, smooth=False), "yellow")
    t.region("bell", poly([(160, 430), (40, 300), (40, 560)], 18).union(rect(150, 400, 90, 60, 20)), "yellow")
    t.region("bell_rim", ellipse(50, 430, 40, 140), "orange", label="Bell rim")
    t.region("brace", rect(300, 420, 40, 280, 14), "orange")
    t.region("note", note_shape(640, 330, 0.9), "blue")
    return t


def tuba():
    t = Template("tuba", "Tuba", CAT)
    t.region("bell", poly([(430, 360), (330, 110), (670, 110), (570, 360)], 24), "yellow")
    t.region("bell_rim", ellipse(500, 110, 180, 50), "orange", label="Bell rim")
    t.region("body", annulus(500, 620, 260, 130), "yellow")
    t.region("middle", circle(500, 620, 130), "white", label="Middle")
    for i, x in enumerate((420, 480, 540)):
        t.region(f"valve_{i + 1}", rect(x, 470, 50, 180, 16), "orange", label=f"Valve {i + 1}")
    t.region("mouthpiece", band([(250, 520), (160, 450)], 40), "grey")
    face(t, 500, 280, 0.9)
    return t


def harmonica():
    t = Template("harmonica", "Harmonica", CAT)
    t.region("note_1", note_shape(300, 330, 0.9), "red", label="Note 1")
    t.region("note_2", note_shape(640, 280, 0.8), "green", label="Note 2")
    body = rect(110, 420, 780, 300, 50)
    top, mid, bottom = hbands(body, [520, 640])
    t.region("top_cover", top, "grey", label="Top cover")
    t.region("middle", mid, "blue")
    t.region("bottom_cover", bottom, "grey", label="Bottom cover")
    for i in range(6):
        t.region(f"hole_{i + 1}", rect(175 + 115 * i, 545, 75, 70, 14), "black", label=f"Hole {i + 1}")
    return t


def triangle():
    t = Template("triangle", "Triangle", CAT)
    tri = poly([(500, 220), (830, 820), (170, 820)], 30)
    frame = tri.difference(poly([(500, 340), (730, 760), (270, 760)], 10)).difference(rect(170, 300, 90, 80))
    t.region("frame", frame, "grey", label="Triangle")
    t.region("striker", band([(700, 500), (930, 300)], 34, smooth=False), "grey")
    t.region("handle", band([(880, 345), (950, 285)], 50, smooth=False), "red")
    t.region("note_1", note_shape(160, 280, 0.8), "purple", label="Note 1")
    t.region("note_2", note_shape(780, 200, 0.6, flag=False), "pink", label="Note 2")
    t.line([(500, 220), (500, 90)], 8, smooth=False)
    t.closed_line([(500, 70), (530, 100), (500, 130), (470, 100)], 8)
    return t


def cymbals():
    t = Template("cymbals", "Cymbals", CAT)
    for i, (cx, a) in enumerate([(320, -25), (680, 25)]):
        k = i + 1
        t.region(f"strap_{k}", rotated(rect(cx - 40, 270, 80, 110, 30), a, (cx, 500)), "red", label=f"Strap {k}")
        t.region(f"cymbal_{k}", rotated(ellipse(cx, 500, 230, 110), a, (cx, 500)), "yellow", label=f"Cymbal {k}")
        t.region(f"ring_{k}", rotated(ellipse(cx, 500, 140, 64), a, (cx, 500)), "orange", label=f"Cymbal {k} ring")
        t.region(f"bell_{k}", rotated(ellipse(cx, 450, 60, 60), a, (cx, 500)), "yellow", label=f"Cymbal {k} middle")
    t.region("spark_1", star(500, 230, 70), "yellow", label="Sparkle 1")
    t.region("spark_2", star(500, 780, 60), "yellow", label="Sparkle 2")
    return t


def bongos():
    t = Template("bongos", "Bongos", CAT)
    t.region("block", rect(420, 540, 160, 90, 20), "brown")
    for i, (x, rx, h) in enumerate([(300, 170, 380), (700, 140, 330)]):
        k = i + 1
        top = 380
        t.region(f"drum_{k}", poly([(x - rx, top), (x + rx, top), (x + rx * 0.75, top + h), (x - rx * 0.75, top + h)], 30),
                 "orange", label=f"Drum {k}")
        t.region(f"band_{k}", band([(x - rx, top + h * 0.45), (x + rx, top + h * 0.45)], 60, smooth=False).intersection(
            poly([(x - rx, top), (x + rx, top), (x + rx * 0.75, top + h), (x - rx * 0.75, top + h)])), "red", label=f"Drum {k} band")
        t.region(f"skin_{k}", ellipse(x, top, rx + 10, 55), "white", label=f"Drum {k} top")
    return t


def hand_bell():
    t = Template("hand_bell", "Hand Bell", CAT)
    t.region("handle", rect(450, 100, 100, 230, 45), "red")
    t.region("clapper", circle(500, 820, 60), "grey")
    t.region("bell", union(poly([(310, 760), (370, 420), (630, 420), (690, 760)], 30), circle(500, 440, 140).intersection(halfplane_above(470))),
             "yellow")
    t.region("collar", rect(400, 270, 200, 80, 30), "orange")
    t.region("rim", rect(260, 730, 480, 80, 40), "orange")
    t.region("band", band([(340, 560), (660, 560)], 50, smooth=False).intersection(poly([(310, 760), (370, 420), (630, 420), (690, 760)])),
             "orange", label="Stripe")
    for x in (220, 780):
        t.line([(x, 500), (x + (40 if x < 500 else -40), 470)], 10)
        t.line([(x - 10, 600), (x + (-40 if x < 500 else 40), 600)], 10)
    return t


def music_notes():
    t = Template("music_notes", "Music Notes", CAT)
    for y in (300, 360, 420, 480, 540):
        t.line([(60, y + 200), (940, y + 120)], 7, smooth=False)
    pair = union(ellipse(220, 760, 62, 46, -20), ellipse(440, 720, 62, 46, -20), band([(270, 750), (270, 470)], 28, smooth=False),
                 band([(490, 710), (490, 430)], 28, smooth=False))
    t.region("pair", pair, "red", label="Double note")
    t.region("beam", poly([(256, 450), (504, 410), (504, 470), (256, 510)], 6), "red")
    t.region("note_1", note_shape(640, 640, 1.2), "blue", label="Note 1")
    t.region("note_2", note_shape(830, 520, 1.0, flag=False), "green", label="Note 2")
    t.region("star_1", star(160, 240, 70), "yellow", label="Star 1")
    t.region("star_2", star(780, 160, 60), "yellow", label="Star 2")
    t.region("heart", union(circle(430, 210, 50), circle(500, 210, 50), poly([(385, 235), (545, 235), (465, 320)], 10)), "pink")
    return t


def microphone():
    t = Template("microphone", "Microphone", CAT)
    t.region("cable", band([(500, 860), (520, 930), (650, 950), (800, 900)], 30), "black")
    t.region("handle", poly([(430, 480), (570, 480), (540, 880), (460, 880)], 30), "black")
    t.region("ring", rect(410, 440, 180, 70, 30), "red")
    head = circle(500, 300, 180)
    t.region("head", head, "grey")
    clipped_lines(t, head, [((300, y), (700, y)) for y in range(180, 440, 55)] + [((x, 100), (x, 500)) for x in range(360, 660, 55)], 10, 7)
    t.region("button", rect(470, 600, 60, 90, 20), "red")
    t.region("star_1", star(190, 250, 70), "yellow", label="Star 1")
    t.region("star_2", star(820, 400, 60), "yellow", label="Star 2")
    return t


def headphones():
    t = Template("headphones", "Headphones", CAT)
    t.region("headband", annulus(500, 520, 340, 280).intersection(halfplane_above(560)), "purple")
    t.region("cushion_band", annulus(500, 520, 290, 250).intersection(halfplane_above(330)), "pink", label="Soft band")
    for i, x in enumerate((180, 820)):
        side = ["left", "right"][i]
        t.region(f"{side}_cup", rect(x - 90, 470, 180, 290, 70), "purple", label=f"{side.capitalize()} ear cup")
        t.region(f"{side}_cushion", rect(x + (40 if i == 0 else -90), 500, 50, 230, 24), "pink", label=f"{side.capitalize()} cushion")
        t.region(f"{side}_star", star(x - (15 if i == 0 else -15), 615, 55), "yellow", label=f"{side.capitalize()} star")
    t.region("note", note_shape(480, 760, 0.8), "blue")
    return t


def radio():
    t = Template("radio", "Radio", CAT)
    t.region("antenna", band([(640, 300), (820, 80)], 24, smooth=False), "grey")
    t.region("antenna_tip", circle(820, 80, 30), "red", label="Antenna tip")
    t.region("handle", band([(320, 320), (340, 220), (660, 220), (680, 320)], 40), "black")
    t.region("body", rect(150, 300, 700, 480, 70), "red")
    t.region("speaker", circle(340, 560, 150), "grey")
    for x in range(250, 440, 45):
        for y in range(470, 660, 45):
            if (x - 340) ** 2 + (y - 560) ** 2 < 115 ** 2:
                t.dot(x, y, 9)
    t.region("display", rect(560, 400, 230, 120, 20), "yellow")
    t.region("knob_1", circle(610, 640, 50), "white", label="Knob 1")
    t.region("knob_2", circle(740, 640, 50), "white", label="Knob 2")
    t.region("foot_1", rect(220, 770, 100, 50, 16), "black", label="Foot 1")
    t.region("foot_2", rect(680, 770, 100, 50, 16), "black", label="Foot 2")
    t.line([(590, 470), (640, 430), (690, 470), (740, 430)], 8)
    return t


def record_player():
    t = Template("record_player", "Record Player", CAT)
    t.region("base", rect(110, 480, 780, 340, 40), "brown")
    t.region("front", rect(110, 760, 780, 90, 30), "orange")
    t.region("record", ellipse(440, 560, 270, 110), "black")
    t.region("label", ellipse(440, 560, 90, 38), "red")
    t.region("arm", band([(780, 520), (760, 620), (600, 610)], 30), "grey")
    t.region("arm_base", circle(780, 530, 50), "grey", label="Arm base")
    t.region("knob", circle(820, 805, 30), "white")
    t.region("note_1", note_shape(260, 330, 0.9), "blue", label="Note 1")
    t.region("note_2", note_shape(620, 260, 0.8), "purple", label="Note 2")
    return t


def keyboard():
    t = Template("keyboard", "Keyboard", CAT)
    t.region("body", rect(80, 320, 840, 420, 40), "black")
    t.region("screen", rect(400, 360, 200, 70, 14), "skyblue")
    t.region("button_1", circle(180, 395, 32), "red", label="Button 1")
    t.region("button_2", circle(280, 395, 32), "yellow", label="Button 2")
    for i in range(7):
        t.region(f"white_key_{i + 1}", rect(120 + 110 * i, 470, 100, 240, 12), "white", label=f"White key {i + 1}")
    for i, k in enumerate((0, 1, 3, 4, 5)):
        t.region(f"black_key_{i + 1}", rect(195 + 110 * k, 470, 60, 140, 10), "black", label=f"Black key {i + 1}")
    return t


def recorder():
    t = Template("recorder", "Recorder", CAT)
    a = -35
    t.region("head", rotated(rect(440, 80, 120, 220, 50), a), "pink")
    t.region("window", rotated(rect(470, 220, 60, 50, 10), a), "white")
    t.region("body", rotated(rect(450, 290, 100, 420, 30), a), "white")
    t.region("foot", rotated(poly([(450, 700), (550, 700), (580, 900), (420, 900)], 24), a), "pink")
    for y in (360, 430, 500, 570, 640):
        x, yy = rot_pts([(500, y)], a)[0]
        t.dot(x, yy, 17)
    t.region("note_1", note_shape(700, 560, 0.9), "blue", label="Note 1")
    t.region("note_2", note_shape(820, 330, 0.7), "green", label="Note 2")
    return t


def french_horn():
    t = Template("french_horn", "French Horn", CAT)
    t.region("coil", annulus(430, 450, 260, 180), "yellow")
    t.region("inner_coil", annulus(430, 450, 140, 90), "yellow", label="Inner coil")
    t.region("bell", poly([(560, 640), (840, 830), (900, 640), (620, 560)], 24), "yellow")
    t.region("bell_rim", ellipse(870, 735, 70, 140, 20), "orange", label="Bell rim")
    for i, x in enumerate((360, 430, 500)):
        t.region(f"valve_{i + 1}", rect(x - 25, 320, 50, 130, 16), "orange", label=f"Valve {i + 1}")
    t.region("mouthpiece", band([(200, 300), (120, 200)], 36), "grey")
    t.region("middle", circle(430, 450, 90), "white")
    return t


def castanets():
    t = Template("castanets", "Castanets", CAT)
    for i, (x, a) in enumerate([(330, -15), (670, 15)]):
        k = i + 1
        t.region(f"loop_{k}", rotated(annulus(x, 290, 60, 30), a, (x, 500)), "red", label=f"String {k}")
        t.region(f"back_{k}", rotated(ellipse(x, 510, 175, 210), a, (x, 500)), "brown", label=f"Castanet {k} back")
        t.region(f"front_{k}", rotated(ellipse(x, 540, 150, 180), a, (x, 500)), "orange", label=f"Castanet {k}")
        t.region(f"spot_{k}", rotated(circle(x, 560, 60), a, (x, 500)), "yellow", label=f"Castanet {k} spot")
    return t


def metronome():
    t = Template("metronome", "Metronome", CAT)
    t.region("base", rect(220, 820, 560, 80, 30), "brown")
    t.region("body", poly([(270, 840), (420, 140), (580, 140), (730, 840)], 30), "brown")
    t.region("face", poly([(340, 760), (450, 230), (550, 230), (660, 760)], 20), "yellow")
    t.region("arm", band([(500, 760), (620, 260)], 30, smooth=False), "grey")
    t.region("weight", rotated(rect(540, 380, 90, 80, 14), 14, (585, 420)), "red")
    t.region("knob", circle(500, 760, 45), "grey")
    for y in range(320, 720, 80):
        t.line([(470, y), (530, y)], 7, smooth=False)
    return t


def music_stand():
    t = Template("music_stand", "Music Stand", CAT)
    t.region("leg_1", band([(500, 760), (300, 930)], 30, smooth=False), "black", label="Leg 1")
    t.region("leg_2", band([(500, 760), (700, 930)], 30, smooth=False), "black", label="Leg 2")
    t.region("pole", rect(480, 480, 40, 300, 14), "black")
    t.region("tray", rect(170, 160, 660, 380, 30), "grey")
    t.region("ledge", rect(150, 500, 700, 60, 24), "black")
    t.region("page_left", rect(220, 190, 270, 300, 14), "white", label="Left page")
    t.region("page_right", rect(510, 190, 270, 300, 14), "white", label="Right page")
    for x0 in (240, 530):
        for y in (240, 340, 440):
            t.line([(x0, y), (x0 + 230, y)], 6, smooth=False)
    for x, y in [(300, 230), (390, 250), (590, 330), (690, 420), (330, 430)]:
        t.shape_detail(ellipse(x, y, 18, 13, -20))
        t.line([(x + 15, y - 4), (x + 15, y - 60)], 6, smooth=False)
    return t


TEMPLATES = [
    guitar, violin, trumpet, flute, saxophone, tambourine, maracas, harp, accordion, banjo,
    ukulele, cello, trombone, tuba, harmonica, triangle, cymbals, bongos, hand_bell, music_notes,
    microphone, headphones, radio, record_player, keyboard, recorder, french_horn, castanets, metronome, music_stand,
]
