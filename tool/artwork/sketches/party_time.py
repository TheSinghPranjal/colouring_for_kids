"""Party Time: birthdays, presents and celebrations."""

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
    petal,
    poly,
    rect,
    star,
    teardrop,
    union,
)
from sketches.kit import clipped_lines, face, hbands, note_shape, rot_pts, rotated, sectors, vbands, wave_strip, wavy

CAT = "party_time"


def _heart(cx, cy, s):
    return union(circle(cx - 0.5 * s, cy, 0.55 * s), circle(cx + 0.5 * s, cy, 0.55 * s),
                 poly([(cx - 1.0 * s, cy + 0.2 * s), (cx + 1.0 * s, cy + 0.2 * s), (cx, cy + 1.25 * s)], 6))


def _drips(x0, x1, y, h, n):
    w = (x1 - x0) / n
    return union(rect(x0, y - h, x1 - x0, h + 10, 20), *[circle(x0 + w * (k + 0.5), y + (20 if k % 2 else 0), w * 0.45) for k in range(n)])


def birthday_cake():
    t = Template("birthday_cake", "Birthday Cake", CAT)
    t.region("plate", ellipse(500, 880, 400, 60), "white")
    t.region("bottom", rect(180, 600, 640, 270, 30), "pink", label="Bottom layer")
    t.region("bottom_icing", _drips(180, 820, 640, 50, 8), "white", label="Bottom icing")
    t.region("top", rect(280, 400, 440, 220, 30), "skyblue", label="Top layer")
    t.region("top_icing", _drips(280, 720, 440, 50, 6), "white", label="Top icing")
    for i, x in enumerate((370, 500, 630)):
        t.region(f"candle_{i + 1}", rect(x - 22, 250, 44, 160, 12), ["red", "yellow", "green"][i], label=f"Candle {i + 1}")
        t.region(f"flame_{i + 1}", teardrop(x, 210, 30), "orange", label=f"Flame {i + 1}")
    t.region("heart", _heart(500, 720, 60), "red")
    return t


def gift():
    t = Template("gift", "Present", CAT)
    t.region("box", rect(200, 420, 600, 450, 20), "blue")
    t.region("lid", rect(170, 340, 660, 120, 20), "blue")
    t.region("ribbon_down", rect(450, 340, 100, 530), "yellow", label="Ribbon")
    t.region("ribbon_across", rect(200, 600, 600, 80), "yellow", label="Ribbon across")
    t.region("loop_left", blob([(500, 330), (370, 200), (250, 230), (290, 330)]), "yellow", label="Left loop")
    t.region("loop_right", blob([(500, 330), (630, 200), (750, 230), (710, 330)]), "yellow", label="Right loop")
    t.region("knot", circle(500, 320, 50), "orange")
    for i, (x, y) in enumerate([(300, 520), (680, 520), (300, 770), (680, 770)]):
        t.region(f"star_{i + 1}", star(x, y, 50), "white", label=f"Star {i + 1}")
    return t


def party_hat():
    t = Template("party_hat", "Party Hat", CAT)
    cone = poly([(500, 160), (760, 800), (240, 800)], 20)
    t.region("hat", cone, "purple")
    for i, y in enumerate((400, 600)):
        t.region(f"stripe_{i + 1}", band([(150, y + 80), (850, y - 80)], 70, smooth=False).intersection(cone), "yellow", label=f"Stripe {i + 1}")
    t.region("brim", rect(200, 770, 600, 80, 40), "pink")
    t.region("pompom", wavy(500, 150, 70, 0.12, 10), "pink")
    for i, (x, y) in enumerate([(420, 520), (560, 360), (580, 700)]):
        t.region(f"dot_{i + 1}", circle(x, y, 28), "white", label=f"Spot {i + 1}")
    return t


def party_horn():
    t = Template("party_horn", "Party Blower", CAT)
    t.region("mouthpiece", rotated(rect(80, 470, 140, 60, 24), -20, (300, 500)), "red")
    cone = rotated(poly([(200, 470), (460, 430), (460, 570), (200, 530)], 10), -20, (300, 500))
    t.region("cone", cone, "yellow")
    t.region("stripe", rotated(rect(300, 440, 60, 130), -20, (300, 500)).intersection(cone), "red")
    curl = band([(450, 430), (650, 330), (800, 400), (780, 540), (650, 560), (640, 460), (720, 450)], 70)
    t.region("curl", curl, "pink")
    for i, (x, y, c) in enumerate([(240, 220, "blue"), (380, 150, "green"), (820, 180, "orange"), (300, 760, "purple"), (700, 760, "red")]):
        t.region(f"confetti_{i + 1}", rotated(rect(x - 35, y - 20, 70, 40, 10), 30 * i, (x, y)), c, label=f"Confetti {i + 1}")
    return t


def pinata():
    t = Template("pinata", "Piñata", CAT)
    t.line([(640, 40), (640, 200)], 8, smooth=False)
    t.region("tail", band([(220, 480), (140, 560)], 50), "pink")
    for i, x in enumerate((290, 420, 560, 690)):
        t.region(f"leg_{i + 1}", rect(x - 45, 620, 90, 230, 20), ["red", "yellow", "green", "blue"][i], label=f"Leg {i + 1}")
    body = rect(220, 400, 560, 260, 40)
    for i, part in enumerate(hbands(body, [490, 575])):
        t.region(f"body_{i + 1}", part, ["pink", "yellow", "skyblue"][i], label=f"Body stripe {i + 1}")
    t.region("neck", rect(620, 220, 140, 260, 20), "purple")
    t.region("ear", poly([(640, 220), (650, 90), (710, 220)], 10), "purple")
    t.region("head", rect(600, 190, 280, 140, 40), "orange")
    t.eye(700, 240, 16)
    t.dot(850, 270, 10)
    return t


def bunting():
    t = Template("bunting", "Bunting", CAT)
    colours = ["red", "yellow", "blue", "green", "pink", "orange", "purple", "skyblue"]
    for row, (y0, sag) in enumerate([(200, 80), (520, 80)]):
        pts = [(60 + 880 * k / 20, y0 + sag * math.sin(math.pi * k / 20)) for k in range(21)]
        t.line(pts, 10)
        for j in range(4):
            k = 2 + 5 * j
            x, y = pts[k]
            x2, y2 = pts[k + 3]
            idx = row * 4 + j
            t.region(f"flag_{idx + 1}", poly([(x, y + 8), (x2, y2 + 8), ((x + x2) / 2, y + 220)], 14), colours[idx], label=f"Flag {idx + 1}")
    return t


def invitation():
    t = Template("invitation", "Invitation", CAT)
    t.region("card", rotated(rect(280, 150, 440, 400, 20), -6), "white")
    t.region("balloon", union(ellipse(420, 300, 60, 75), poly([(405, 370), (435, 370), (420, 395)], 4)), "red")
    t.region("star", star(600, 320, 60), "yellow")
    t.region("envelope", rect(170, 400, 660, 440, 24), "pink")
    t.region("flap", poly([(170, 420), (830, 420), (500, 660)], 24), "pink")
    t.region("side_left", poly([(170, 440), (170, 840), (440, 640)], 10), "pink", label="Left fold")
    t.region("side_right", poly([(830, 440), (830, 840), (560, 640)], 10), "pink", label="Right fold")
    t.region("seal", _heart(500, 620, 55), "red")
    return t


def gift_bag():
    t = Template("gift_bag", "Gift Bag", CAT)
    t.region("tissue_1", lens((420, 380), -120, 260, 110), "pink", label="Tissue paper 1")
    t.region("tissue_2", lens((580, 380), -60, 260, 110), "skyblue", label="Tissue paper 2")
    t.region("handle_left", annulus(400, 380, 80, 50).intersection(halfplane_above(390)), "black", label="Left handle")
    t.region("handle_right", annulus(600, 380, 80, 50).intersection(halfplane_above(390)), "black", label="Right handle")
    t.region("bag", poly([(220, 380), (780, 380), (820, 880), (180, 880)], 20), "purple")
    t.region("band", rect(180, 460, 640, 80).intersection(poly([(220, 380), (780, 380), (820, 880), (180, 880)], 20)), "yellow")
    t.region("heart", _heart(500, 650, 100), "pink")
    t.region("tag", rotated(rect(720, 560, 120, 80, 16), 20, (780, 600)), "white")
    return t


def balloon_dog():
    t = Template("balloon_dog", "Balloon Dog", CAT)
    t.region("tail", ellipse(170, 360, 45, 110, -25), "red")
    t.region("leg_back_1", ellipse(240, 680, 60, 160, 10), "red", label="Back leg 1")
    t.region("leg_back_2", ellipse(340, 680, 60, 160, -10), "red", label="Back leg 2")
    t.region("leg_front_1", ellipse(580, 680, 60, 160, 10), "red", label="Front leg 1")
    t.region("leg_front_2", ellipse(680, 680, 60, 160, -10), "red", label="Front leg 2")
    t.region("body", ellipse(460, 480, 250, 75), "red")
    t.region("neck", ellipse(680, 380, 60, 130, 20), "red")
    t.region("ear_1", ellipse(660, 200, 50, 120, -20), "red", label="Ear 1")
    t.region("ear_2", ellipse(760, 200, 50, 120, 20), "red", label="Ear 2")
    t.region("head", circle(720, 290, 70), "red")
    t.region("snout", ellipse(840, 320, 100, 50), "red")
    for x, y, a in [(380, 450, -30), (660, 330, 70), (830, 300, -10)]:
        t.line([(x - 20, y), (x + 20, y - 20)], 9)
    return t


def magic_hat():
    t = Template("magic_hat", "Magic Hat", CAT)
    t.region("ear_left", ellipse(440, 260, 50, 150, -10), "white", label="Left ear")
    t.region("ear_right", ellipse(570, 260, 50, 150, 10), "white", label="Right ear")
    t.region("inner_left", ellipse(440, 260, 22, 100, -10), "pink", label="Left inner ear")
    t.region("inner_right", ellipse(570, 260, 22, 100, 10), "pink", label="Right inner ear")
    t.region("head", circle(505, 420, 110), "white", label="Bunny head")
    t.region("hat", rect(300, 460, 400, 350, 20), "black")
    t.region("band", rect(300, 700, 400, 70), "red")
    t.region("brim", ellipse(500, 470, 280, 60), "black")
    t.region("wand", band([(720, 820), (880, 560)], 40, smooth=False), "black")
    t.region("wand_tip", rotated(rect(850, 520, 60, 80, 10), 30, (880, 560)), "white", label="Wand tip")
    t.region("star", star(860, 400, 70), "yellow")
    t.eyes(505, 400, 80, 15)
    t.dot(505, 450, 12)
    return t


def paper_lantern():
    t = Template("paper_lantern", "Paper Lantern", CAT)
    t.line([(500, 20), (500, 130)], 8, smooth=False)
    t.region("top", rect(380, 120, 240, 80, 20), "yellow")
    body = ellipse(500, 470, 300, 290)
    for i, part in enumerate(hbands(body, [320, 420, 520, 620])):
        t.region(f"band_{i + 1}", part, "red" if i % 2 == 0 else "orange", label=f"Lantern stripe {i + 1}")
    t.region("bottom", rect(380, 740, 240, 80, 20), "yellow")
    t.region("tassel", poly([(470, 810), (530, 810), (570, 960), (430, 960)], 14), "red")
    return t


def fireworks():
    t = Template("fireworks", "Fireworks", CAT)
    for i, (x, y, r, c, n) in enumerate([(320, 330, 230, "red", 12), (720, 280, 170, "blue", 10), (640, 700, 190, "green", 12)]):
        k = i + 1
        t.region(f"burst_{k}", star(x, y, r, r * 0.55, n=n, r=8), c, label=f"Firework {k}")
        t.region(f"middle_{k}", circle(x, y, r * 0.35), "yellow", label=f"Firework {k} middle")
    for i, (x, y) in enumerate([(150, 760), (360, 860), (880, 520)]):
        t.region(f"sparkle_{i + 1}", star(x, y, 50, n=4, r_in=18), "yellow", label=f"Sparkle {i + 1}")
    return t


def party_mask():
    t = Template("party_mask", "Party Mask", CAT)
    t.region("stick", band([(780, 560), (880, 920)], 34, smooth=False), "black")
    for i, a in enumerate((-120, -95, -70)):
        t.region(f"feather_{i + 1}", lens((260, 400), a, 300, 90), ["pink", "purple", "skyblue"][i], label=f"Feather {i + 1}")
    mask = blob([(160, 450), (330, 360), (500, 430), (670, 360), (840, 450), (780, 600), (600, 620), (500, 540), (400, 620), (220, 600)])
    t.region("mask", mask, "purple")
    t.region("eye_left", ellipse(340, 500, 90, 50, -10), "white", label="Left eye hole")
    t.region("eye_right", ellipse(660, 500, 90, 50, 10), "white", label="Right eye hole")
    t.region("gem", star(500, 460, 40, n=4, r_in=20), "yellow")
    return t


def disco_ball():
    t = Template("disco_ball", "Disco Ball", CAT)
    t.line([(500, 30), (500, 200)], 8, smooth=False)
    t.region("cap", rect(450, 170, 100, 60, 14), "grey")
    ball = circle(500, 520, 320)
    for i, (x, y) in enumerate([(0, 0), (500, 0), (0, 520), (500, 520)]):
        t.region(f"quarter_{i + 1}", ball.intersection(rect(x, y, 500, 520)), "skyblue" if i in (0, 3) else "purple", label=f"Ball part {i + 1}")
    clipped_lines(t, ball, [((180, y), (820, y)) for y in range(280, 800, 80) if abs(y - 520) > 20]
                  + [((x, 200), (x, 840)) for x in range(260, 760, 80) if abs(x - 500) > 20], 6, 6)
    for i, (x, y, r) in enumerate([(130, 250, 60), (870, 330, 50), (850, 800, 60)]):
        t.region(f"sparkle_{i + 1}", star(x, y, r, n=4, r_in=r * 0.35), "yellow", label=f"Sparkle {i + 1}")
    return t


def confetti():
    t = Template("confetti", "Party Popper", CAT)
    popper = poly([(150, 870), (230, 920), (480, 560), (360, 480)], 20)
    t.region("popper", popper, "red")
    t.region("stripe", band([(240, 640), (380, 740)], 50, smooth=False).intersection(popper), "white")
    t.region("rim", rotated(ellipse(420, 520, 90, 35), 35, (420, 520)), "yellow")
    pieces = [(560, 400, "star"), (700, 260, "circle"), (420, 260, "rect"), (820, 480, "rect"), (600, 140, "circle"),
              (260, 340, "star"), (760, 650, "circle"), (870, 220, "star")]
    colours = ["yellow", "blue", "green", "pink", "purple", "orange", "skyblue", "red"]
    for i, (x, y, kind) in enumerate(pieces):
        geom = {"star": star(x, y, 50), "circle": circle(x, y, 34), "rect": rotated(rect(x - 40, y - 22, 80, 44, 10), 30, (x, y))}[kind]
        t.region(f"piece_{i + 1}", geom, colours[i], label=f"Confetti {i + 1}")
    return t


def cake_slice():
    t = Template("cake_slice", "Slice of Cake", CAT)
    t.region("plate", ellipse(500, 820, 400, 90), "white")
    side = poly([(200, 520), (720, 400), (720, 760), (200, 800)], 10)
    for i, part in enumerate(hbands(side, [600, 690])):
        t.region(f"layer_{i + 1}", part, ["peach", "pink", "peach"][i], label=f"Cake layer {i + 1}")
    t.region("end", poly([(720, 400), (840, 470), (840, 760), (720, 760)], 10), "peach", label="Cake end")
    t.region("top", poly([(200, 520), (720, 400), (840, 470), (330, 600)], 10), "white", label="Icing")
    t.region("strawberry", union(circle(560, 420, 60), poly([(510, 440), (610, 440), (560, 520)], 10)), "red")
    t.region("cream", union(circle(560, 350, 45), circle(520, 380, 40), circle(600, 380, 40)), "white")
    return t


def party_cup():
    t = Template("party_cup", "Party Cup", CAT)
    t.region("straw", band([(540, 240), (600, 80), (700, 60)], 40), "red")
    t.region("lid", rect(270, 220, 460, 80, 30), "white")
    cup = poly([(290, 290), (710, 290), (640, 880), (360, 880)], 20)
    for i, part in enumerate(vbands(cup, [390, 460, 540, 610])):
        t.region(f"stripe_{i + 1}", part, "blue" if i % 2 == 0 else "white", label=f"Cup stripe {i + 1}")
    t.region("star", star(500, 560, 80), "yellow")
    return t


def ribbon_bow():
    t = Template("ribbon_bow", "Ribbon Bow", CAT)
    t.region("tail_left", poly([(480, 520), (300, 880), (360, 850), (390, 930), (540, 540)], 16), "red", label="Left tail")
    t.region("tail_right", poly([(520, 520), (700, 880), (640, 850), (610, 930), (460, 540)], 16), "red", label="Right tail")
    for i, (a, l) in enumerate([(-160, 330), (-20, 330), (-120, 260), (-60, 260)]):
        t.region(f"loop_{i + 1}", petal((500, 460), a, l, 180), "red" if i < 2 else "pink", label=f"Loop {i + 1}")
    t.region("knot", circle(500, 460, 70), "red")
    return t


def music_box():
    t = Template("music_box", "Music Box", CAT)
    t.region("lid", poly([(200, 500), (800, 500), (760, 300), (240, 300)], 20), "pink")
    t.region("lid_inside", poly([(260, 480), (740, 480), (710, 340), (290, 340)], 14), "white", label="Inside lid")
    t.region("mirror", ellipse(500, 410, 120, 50), "skyblue")
    t.region("box", rect(180, 540, 640, 340, 30), "pink")
    t.region("front", rect(240, 600, 520, 220, 20), "white", label="Front panel")
    t.region("heart", _heart(500, 690, 60), "red")
    t.region("crank", union(rect(810, 680, 80, 30, 10), rect(860, 640, 30, 110, 10)), "yellow")
    t.region("dancer_skirt", poly([(450, 560), (550, 560), (500, 470)], 14), "purple", label="Dancer's skirt")
    t.region("dancer_head", circle(500, 440, 34), "peach", label="Dancer's head")
    t.region("note_1", note_shape(150, 380, 0.6), "purple", label="Note 1")
    t.region("note_2", note_shape(860, 360, 0.6), "blue", label="Note 2")
    return t


def candy_jar():
    t = Template("candy_jar", "Sweet Jar", CAT)
    t.region("knob", circle(500, 120, 50), "red")
    t.region("lid", rect(300, 150, 400, 90, 30), "red")
    jar = rect(240, 220, 520, 660, 120)
    t.region("jar", jar, "skyblue")
    sweets = [(360, 760, "red"), (480, 780, "yellow"), (620, 760, "green"), (420, 650, "purple"), (560, 660, "pink"), (330, 560, "orange")]
    for i, (x, y, c) in enumerate(sweets):
        t.region(f"sweet_{i + 1}", circle(x, y, 55), c, label=f"Sweet {i + 1}")
    t.region("label", rect(500, 470, 180, 120, 20), "white")
    t.region("heart", _heart(590, 520, 30), "red")
    return t


def cookie_jar():
    t = Template("cookie_jar", "Cookie Jar", CAT)
    t.region("knob", ellipse(500, 150, 60, 40), "brown")
    t.region("lid", ellipse(500, 230, 230, 70), "brown")
    t.region("jar", union(rect(230, 230, 540, 640, 120)), "white")
    t.region("cookie_1", circle(500, 460, 110), "orange", label="Cookie 1")
    t.region("cookie_2", circle(380, 670, 100), "orange", label="Cookie 2")
    t.region("cookie_3", circle(620, 680, 100), "orange", label="Cookie 3")
    for x, y in [(470, 430), (540, 490), (350, 650), (410, 700), (600, 650), (650, 710)]:
        t.dot(x, y, 16)
    t.region("band", rect(230, 280, 540, 60), "skyblue")
    return t


def tea_set():
    t = Template("tea_set", "Tea Set", CAT)
    t.region("handle", annulus(230, 450, 110, 70).intersection(rect(100, 300, 150, 300)), "skyblue")
    t.region("spout", poly([(500, 470), (620, 320), (660, 340), (560, 540)], 20), "skyblue")
    t.region("teapot", ellipse(360, 480, 190, 160), "skyblue")
    t.region("lid", ellipse(360, 330, 110, 35), "white")
    t.region("knob", circle(360, 290, 34), "skyblue")
    t.region("saucer", ellipse(700, 790, 190, 45), "white")
    t.region("cup_handle", annulus(830, 680, 60, 30).intersection(rect(820, 600, 100, 200)), "pink", label="Cup handle")
    t.region("cup", union(rect(590, 620, 240, 140, 0).intersection(halfplane_above(700)), ellipse(710, 700, 120, 80).intersection(halfplane_below(700))), "pink")
    t.region("tea", ellipse(710, 620, 120, 30), "brown")
    t.region("heart", _heart(360, 480, 50), "pink")
    t.region("tray", rect(100, 650, 450, 60, 20), "brown")
    return t


def cotton_candy():
    t = Template("cotton_candy", "Candyfloss", CAT)
    t.region("stick", rect(470, 560, 60, 380, 24), "white")
    t.region("cone", poly([(400, 580), (600, 580), (500, 800)], 14), "skyblue")
    floss = union(circle(500, 360, 180), circle(360, 420, 120), circle(640, 420, 120), circle(420, 250, 110), circle(580, 250, 110),
                  circle(500, 520, 120))
    t.region("floss", floss, "pink")
    t.region("swirl", circle(370, 470, 62), "purple")
    t.region("swirl_2", circle(610, 260, 62), "purple", label="Swirl 2")
    face(t, 500, 400, 1.0)
    return t


def circus_tent():
    t = Template("circus_tent", "Circus Tent", CAT)
    t.region("flag_pole", rect(485, 40, 30, 180, 10), "brown", label="Flag pole")
    t.region("flag", poly([(515, 40), (640, 80), (515, 120)], 8), "yellow")
    roof = poly([(500, 170), (870, 420), (130, 420)], 20)
    for i, part in enumerate(vbands(roof, [280, 400, 500, 600, 720])):
        t.region(f"roof_{i + 1}", part, "red" if i % 2 == 0 else "white", label=f"Roof stripe {i + 1}")
    walls = rect(170, 400, 660, 460)
    for i, part in enumerate(vbands(walls, [280, 390, 610, 720])):
        t.region(f"wall_{i + 1}", part, "red" if i % 2 == 0 else "white", label=f"Wall stripe {i + 1}")
    t.region("door", union(rect(400, 620, 200, 240), circle(500, 620, 100)), "yellow")
    t.region("trim", union(*[circle(150 + 70 * k, 420, 36) for k in range(11)]), "yellow")
    return t


def greeting_card():
    t = Template("greeting_card", "Greeting Card", CAT)
    t.region("inside", poly([(500, 180), (860, 120), (860, 820), (500, 860)], 14), "white", label="Inside")
    t.region("front", poly([(140, 140), (500, 180), (500, 860), (140, 830)], 14), "yellow")
    t.region("balloon_1", ellipse(270, 390, 70, 90), "red", label="Balloon 1")
    t.region("balloon_2", ellipse(390, 360, 70, 90), "blue", label="Balloon 2")
    t.region("heart", _heart(330, 650, 80), "pink")
    t.line([(270, 480), (300, 590)], 7)
    t.line([(390, 450), (360, 590)], 7)
    for y in (360, 450, 540):
        t.line([(560, y), (800, y - 20)], 8, smooth=False)
    t.region("star", star(690, 680, 70), "yellow")
    return t


def ticket():
    t = Template("ticket", "Tickets", CAT)
    for i, (cx, cy, a, c) in enumerate([(470, 380, -12, "yellow"), (540, 640, 8, "pink")]):
        k = i + 1
        shape = rect(cx - 320, cy - 140, 640, 280, 20)
        for sx in (-320, 320):
            shape = shape.difference(circle(cx + sx, cy, 50))
        stub = shape.intersection(rect(cx + 160, cy - 200, 300, 400))
        main = shape.difference(rect(cx + 160, cy - 200, 300, 400))
        t.region(f"ticket_{k}", rotated(main, a, (cx, cy)), c, label=f"Ticket {k}")
        t.region(f"stub_{k}", rotated(stub, a, (cx, cy)), c, label=f"Ticket {k} stub")
        t.region(f"star_{k}", rotated(star(cx - 80, cy, 80), a, (cx, cy)), "red", label=f"Ticket {k} star")
    return t


def cake_pop():
    t = Template("cake_pop", "Cake Pops", CAT)
    t.region("cup", poly([(270, 640), (730, 640), (680, 900), (320, 900)], 20), "skyblue")
    t.region("cup_band", rect(260, 620, 480, 70, 26), "blue")
    for i, (x, y, a, c) in enumerate([(320, 300, -20, "pink"), (500, 230, 0, "yellow"), (680, 300, 20, "purple")]):
        k = i + 1
        t.region(f"stick_{k}", rotated(rect(x - 16, y, 32, 430, 12), a, (x, 640)), "white", label=f"Stick {k}")
    for i, (x, y, a, c) in enumerate([(320, 300, -20, "pink"), (500, 230, 0, "yellow"), (680, 300, 20, "purple")]):
        k = i + 1
        cx, cy = rot_pts([(x, y)], a, (x, 640))[0]
        t.region(f"pop_{k}", circle(cx, cy, 110), c, label=f"Cake pop {k}")
        t.region(f"drizzle_{k}", band([(cx - 90, cy - 30), (cx - 30, cy - 70), (cx + 30, cy - 30), (cx + 90, cy - 70)], 30).intersection(circle(cx, cy, 110)),
                 "white", label=f"Cake pop {k} drizzle")
    return t


def puppet_show():
    t = Template("puppet_show", "Puppet Show", CAT)
    t.region("booth", rect(140, 170, 720, 760, 20), "red")
    t.region("sign", rect(260, 100, 480, 120, 40), "yellow")
    t.region("stage", rect(220, 280, 560, 360, 20), "skyblue")
    t.region("curtain_left", poly([(220, 280), (400, 280), (300, 640), (220, 640)], 10), "purple", label="Left curtain")
    t.region("curtain_right", poly([(780, 280), (600, 280), (700, 640), (780, 640)], 10), "purple", label="Right curtain")
    t.region("ear_left", circle(430, 430, 40), "brown", label="Puppet ear 1")
    t.region("ear_right", circle(570, 430, 40), "brown", label="Puppet ear 2")
    t.region("puppet", circle(500, 510, 100), "brown")
    t.region("puppet_body", rect(420, 590, 160, 60, 20), "green", label="Puppet body")
    t.region("ledge", rect(180, 630, 640, 70, 20), "yellow")
    t.region("star", star(500, 800, 70), "yellow")
    t.eyes(500, 495, 70, 13)
    t.smile(500, 540, 36, 12)
    return t


def bouncy_castle():
    t = Template("bouncy_castle", "Bouncy Castle", CAT)
    t.region("mat", rect(80, 780, 840, 120, 50), "blue")
    for i, x in enumerate((150, 780)):
        t.region(f"tower_{i + 1}", rect(x, 300, 140, 520, 60), "red", label=f"Tower {i + 1}")
        t.region(f"top_{i + 1}", circle(x + 70, 280, 90), "yellow", label=f"Tower {i + 1} top")
    t.region("wall", rect(270, 420, 520, 380, 40), "yellow")
    for i, x in enumerate((330, 470, 610)):
        t.region(f"bump_{i + 1}", circle(x + 50, 420, 60), "red", label=f"Wall bump {i + 1}")
    t.region("door", union(rect(420, 600, 180, 200), circle(510, 600, 90)), "skyblue")
    t.region("flag", poly([(220, 140), (220, 60), (330, 100)], 10), "green")
    t.line([(220, 140), (220, 200)], 10, smooth=False)
    return t


def cupcake_tower():
    t = Template("cupcake_tower", "Cupcake Stand", CAT)
    t.region("pole", rect(480, 180, 40, 660, 14), "grey")
    for i, (y, w) in enumerate([(840, 380), (590, 300), (340, 220)]):
        t.region(f"plate_{i + 1}", ellipse(500, y, w, 40), "white", label=f"Plate {i + 1}")
    cupcakes = [(340, 840, "pink"), (660, 840, "skyblue"), (380, 590, "yellow"), (620, 590, "purple"), (500, 340, "red")]
    for i, (x, y, c) in enumerate(cupcakes):
        k = i + 1
        t.region(f"cake_{k}", poly([(x - 70, y - 100), (x + 70, y - 100), (x + 55, y - 20), (x - 55, y - 20)], 10), "orange",
                 label=f"Cupcake {k}")
        t.region(f"icing_{k}", union(ellipse(x, y - 110, 85, 45), circle(x, y - 150, 45)), c, label=f"Cupcake {k} icing")
    return t


TEMPLATES = [
    birthday_cake, gift, party_hat, party_horn, pinata, bunting, invitation, gift_bag, balloon_dog, magic_hat,
    paper_lantern, fireworks, party_mask, disco_ball, confetti, cake_slice, party_cup, ribbon_bow, music_box, candy_jar,
    cookie_jar, tea_set, cotton_candy, circus_tent, greeting_card, ticket, cake_pop, puppet_show, bouncy_castle, cupcake_tower,
]
