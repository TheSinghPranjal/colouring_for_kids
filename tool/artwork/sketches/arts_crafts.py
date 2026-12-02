"""Arts & Crafts: making, sewing, painting, gluing and creating."""

import math

from lib import (
    Template,
    annulus,
    band,
    blob,
    circle,
    ellipse,
    lens,
    petal,
    poly,
    rect,
    star,
    union,
)
from sketches.kit import face, hbands, rotated, sectors, vbands, wave_strip, wavy, wedge

CAT = "arts_crafts"


def _heart(cx, cy, s):
    return union(circle(cx - s * 0.5, cy, s * 0.55), circle(cx + s * 0.5, cy, s * 0.55),
                 poly([(cx - s * 1.02, cy + s * 0.2), (cx + s * 1.02, cy + s * 0.2), (cx, cy + s * 1.2)], s * 0.1))


def _flower(cx, cy, r, n=5):
    return union(*[petal((cx, cy), i * 360 / n - 90, r, r * 0.7) for i in range(n)])


def yarn_ball():
    t = Template("yarn_ball", "Ball of Wool", CAT)
    t.region("loose_yarn", band([(640, 700), (760, 820), (900, 760), (940, 900)], 30), "pink", label="Loose wool")
    t.region("needle_1", rotated(union(rect(430, 80, 30, 400, 12), circle(445, 80, 36)), -30, (445, 400)), "blue", label="Needle 1")
    t.region("needle_2", rotated(union(rect(430, 80, 30, 400, 12), circle(445, 80, 36)), 20, (445, 400)), "yellow", label="Needle 2")
    t.region("ball", circle(450, 500, 280), "pink")
    for k in range(5):
        t.arc(450, 500, 280 - 50 * k, 200 + k * 10, 330 + k * 10)
    for k in range(4):
        t.arc(600 - 40 * k, 360 + 30 * k, 200, 100, 200)
    t.region("kitten_paw", union(ellipse(160, 860, 90, 60), circle(110, 810, 26), circle(160, 795, 26), circle(210, 810, 26)), "orange",
             label="Kitten paw")
    return t


def knitting():
    t = Template("knitting", "Knitting", CAT)
    t.region("needle_left", rotated(union(rect(230, 120, 30, 600, 12), circle(245, 120, 34)), -25, (245, 600)), "blue", label="Needle 1")
    t.region("needle_right", rotated(union(rect(740, 120, 30, 600, 12), circle(755, 120, 34)), 25, (755, 600)), "blue", label="Needle 2")
    scarf = rect(280, 360, 440, 360, 30)
    for i, part in enumerate(hbands(scarf, [480, 600])):
        t.region(f"stripe_{i + 1}", part, ["red", "white", "red"][i], label=f"Scarf stripe {i + 1}")
    t.region("ball", circle(780, 820, 130), "red", label="Wool ball")
    t.arc(780, 820, 90, 200, 340)
    t.arc(780, 820, 50, 200, 340)
    for y in range(390, 720, 40):
        for x in range(320, 700, 60):
            t.line([(x, y), (x + 20, y + 20), (x + 40, y)], 6)
    return t


def sewing_machine():
    t = Template("sewing_machine", "Sewing Machine", CAT)
    t.region("base", rect(120, 760, 760, 120, 30), "grey")
    t.region("body", union(rect(180, 260, 160, 520, 40), rect(180, 260, 600, 160, 60)), "pink")
    t.region("head", rect(620, 260, 200, 330, 40), "pink")
    t.region("needle_bar", rect(690, 580, 40, 130, 10), "grey")
    t.region("wheel", circle(240, 340, 90), "white")
    t.region("spool", union(rect(420, 180, 80, 90, 14)), "red", label="Thread spool")
    t.region("fabric", poly([(420, 700), (900, 680), (920, 780), (440, 790)], 10), "skyblue")
    t.region("light", circle(700, 460, 40), "yellow")
    t.line([(500, 225), (720, 300), (710, 580)], 6)
    return t


def buttons():
    t = Template("buttons", "Buttons", CAT)
    bs = [(260, 280, 130, "red", 4), (630, 260, 150, "blue", 2), (420, 600, 160, "yellow", 4), (780, 620, 110, "green", 2),
          (200, 800, 90, "purple", 2), (650, 870, 80, "pink", 4)]
    for i, (x, y, r, c, holes) in enumerate(bs):
        t.region(f"button_{i + 1}", circle(x, y, r), c, label=f"Button {i + 1}")
        t.lines.append((list(circle(x, y, r * 0.72).exterior.coords), 6))
        offs = [(-1, -1), (1, -1), (-1, 1), (1, 1)] if holes == 4 else [(-1, 0), (1, 0)]
        for dx, dy in offs:
            t.dot(x + dx * r * 0.22, y + dy * r * 0.22, r * 0.09)
    return t


def thread_spool():
    t = Template("thread_spool", "Cotton Reel", CAT)
    t.region("top", ellipse(450, 230, 230, 70), "brown")
    t.region("thread", rect(260, 230, 380, 480), "purple")
    t.region("bottom", ellipse(450, 720, 230, 70), "brown")
    t.region("loose", band([(640, 400), (760, 520), (720, 700), (850, 850)], 26), "purple", label="Loose thread")
    t.region("needle", rotated(union(rect(820, 120, 30, 340, 10), ellipse(835, 140, 22, 40)), 20, (835, 300)), "grey")
    for y in range(280, 700, 50):
        t.line([(270, y), (630, y + 15)], 6, smooth=False)
    return t


def paint_tube():
    t = Template("paint_tube", "Paint Tube", CAT)
    a = -25
    tube = poly([(220, 360), (620, 300), (640, 560), (220, 500)], 20)
    t.region("tube", rotated(tube, a, (500, 500)), "white")
    t.region("label", rotated(rect(300, 360, 240, 130, 14), a, (500, 500)), "blue")
    t.region("crimp", rotated(rect(170, 350, 70, 170, 10), a, (500, 500)), "grey")
    t.region("cap", rotated(rect(640, 380, 120, 120, 20), a, (500, 500)), "black")
    t.region("paint", blob([(420, 700), (560, 650), (720, 700), (760, 800), (620, 880), (440, 860)]), "blue", label="Paint blob")
    t.region("brush", rotated(union(rect(780, 200, 40, 360, 14), lens((800, 560), 90, 120, 60)), 15, (800, 400)), "brown")
    return t


def paint_pots():
    t = Template("paint_pots", "Paint Pots", CAT)
    colours = ["red", "yellow", "blue", "green", "purple", "orange"]
    for i in range(6):
        x = 200 + (i % 3) * 300
        y = 340 + (i // 3) * 330
        k = i + 1
        t.region(f"pot_{k}", rect(x - 110, y, 220, 200, 30), "white", label=f"Pot {k}")
        t.region(f"paint_{k}", ellipse(x, y + 10, 110, 40), colours[i], label=f"Paint {k}")
    t.region("brush", rotated(union(rect(470, 60, 30, 260, 10), lens((485, 320), 90, 90, 46)), 30, (485, 200)), "brown")
    return t


def clay_pot():
    t = Template("clay_pot", "Clay Pot", CAT)
    pot = union(ellipse(500, 560, 280, 290).intersection(rect(200, 360, 600, 460)), rect(330, 220, 340, 180, 40))
    t.region("pot", pot, "orange")
    t.region("rim", ellipse(500, 230, 200, 50), "brown")
    t.region("band", rect(200, 560, 600, 70).intersection(pot), "brown")
    for i, x in enumerate((350, 500, 650)):
        t.region(f"dot_{i + 1}", circle(x, 720, 40), "yellow", label=f"Pattern dot {i + 1}")
    t.region("hand_left", ellipse(130, 640, 70, 120, -10), "peach", label="Left hand")
    t.region("hand_right", ellipse(870, 640, 70, 120, 10), "peach", label="Right hand")
    return t


def origami_crane():
    t = Template("origami_crane", "Paper Bird", CAT)
    t.region("wing_left", poly([(500, 520), (160, 240), (440, 600)]), "pink", label="Left wing")
    t.region("wing_right", poly([(500, 520), (860, 220), (560, 600)]), "purple", label="Right wing")
    t.region("body", poly([(300, 640), (500, 500), (700, 640), (500, 720)]), "pink")
    t.region("neck", poly([(320, 640), (200, 380), (260, 380), (380, 620)]), "purple")
    t.region("head", poly([(200, 380), (140, 400), (260, 380)]).buffer(16), "pink")
    t.region("tail", poly([(680, 640), (860, 470), (760, 640)]), "purple")
    t.region("table", rect(-20, 800, 1040, 220), "brown")
    return t


def paper_chain():
    t = Template("paper_chain", "Paper Chain", CAT)
    colours = ["red", "orange", "yellow", "green", "blue", "purple"]
    for i in range(6):
        x = 130 + i * 150
        y = 420 + 120 * math.sin(i * 0.9)
        ring = annulus(x, y, 90, 50) if i % 2 == 0 else ellipse(x, y, 50, 95).difference(ellipse(x, y, 20, 62))
        t.region(f"link_{i + 1}", ring, colours[i], label=f"Chain link {i + 1}")
    t.region("scissors", union(annulus(280, 820, 60, 30), annulus(420, 820, 60, 30)), "red", label="Scissor handles")
    t.region("blades", poly([(340, 800), (560, 700), (580, 730), (360, 830)], 6), "grey")
    return t


def bead_necklace():
    t = Template("bead_necklace", "Bead Necklace", CAT)
    colours = ["red", "orange", "yellow", "green", "blue", "purple", "pink"]
    k = 0
    for i in range(12):
        a = math.radians(10 + i * 14.5)
        x, y = 500 + 330 * math.cos(a), 250 + 330 * math.sin(a)
        shape = circle(x, y, 40) if i % 2 == 0 else rotated(rect(x - 42, y - 32, 84, 64, 14), math.degrees(a), (x, y))
        k += 1
        t.region(f"bead_{k}", shape, colours[i % len(colours)], label=f"Bead {k}")
    t.region("heart", _heart(500, 640, 80), "red", label="Heart bead")
    t.region("bowl", ellipse(500, 900, 240, 70), "skyblue", label="Bead bowl")
    return t


def glitter_jar():
    t = Template("glitter_jar", "Glitter Jar", CAT)
    t.region("lid", rect(330, 160, 340, 100, 30), "purple")
    jar = rect(290, 250, 420, 620, 80)
    t.region("jar", jar, "skyblue")
    for i, (x, y, r) in enumerate([(400, 400, 60), (580, 470, 70), (450, 620, 70), (600, 740, 60), (380, 780, 50)]):
        t.region(f"sparkle_{i + 1}", star(x, y, r, r * 0.35, n=4, r=4), "yellow" if i % 2 else "pink", label=f"Sparkle {i + 1}")
    t.region("label", rect(350, 540, 300, 50, 10), "white")
    t.region("star_out", star(800, 220, 70), "yellow", label="Star")
    return t


def stencil():
    t = Template("stencil", "Stencil", CAT)
    sheet = rect(140, 160, 720, 640, 30)
    t.region("sheet", sheet.difference(star(320, 360, 120)).difference(_heart(660, 330, 100)).difference(circle(500, 620, 110)), "green",
             label="Stencil sheet")
    t.region("star", star(320, 360, 120), "yellow")
    t.region("heart", _heart(660, 330, 100), "red")
    t.region("circle", circle(500, 620, 110), "blue")
    t.region("sponge", rect(700, 780, 200, 140, 30), "yellow")
    return t


def sticker_sheet():
    t = Template("sticker_sheet", "Sticker Sheet", CAT)
    t.region("sheet", rect(140, 100, 720, 820, 40), "white")
    stickers = [(star(310, 280, 110), "yellow"), (_heart(680, 260, 90), "red"), (circle(320, 560, 110), "orange"),
                (union(circle(690, 520, 80), circle(630, 600, 70), circle(750, 600, 70)), "green"),
                (wavy(330, 800, 100, 0.1, 9, ry=70), "skyblue"), (rect(580, 720, 200, 150, 30), "purple")]
    for i, (g, c) in enumerate(stickers):
        t.region(f"sticker_{i + 1}", g, c, label=f"Sticker {i + 1}")
    face(t, 320, 560, 1.0)
    return t


def pom_poms():
    t = Template("pom_poms", "Pom-poms", CAT)
    for i, (x, y, r, c) in enumerate([(300, 330, 150, "pink"), (680, 300, 130, "yellow"), (500, 620, 170, "blue"), (220, 760, 110, "green"),
                                       (800, 720, 120, "purple")]):
        t.region(f"pompom_{i + 1}", wavy(x, y, r, 0.08, 18), c, label=f"Pom-pom {i + 1}")
    t.eyes(500, 600, 90, 18)
    t.smile(500, 650, 50, 16)
    return t


def felt_pens():
    t = Template("felt_pens", "Felt-tip Pens", CAT)
    colours = ["red", "orange", "yellow", "green", "blue", "purple"]
    for i, c in enumerate(colours):
        x = 170 + i * 135
        k = i + 1
        t.region(f"pen_{k}", rect(x - 45, 330, 90, 520, 30), "white", label=f"Pen {k}")
        t.region(f"cap_{k}", rect(x - 50, 200, 100, 170, 34), c, label=f"Pen {k} lid")
    return t


def pottery_wheel():
    t = Template("pottery_wheel", "Pottery Wheel", CAT)
    t.region("stand", poly([(300, 700), (700, 700), (760, 920), (240, 920)], 30), "blue")
    t.region("wheel", ellipse(500, 680, 300, 70), "grey")
    t.region("vase", union(ellipse(500, 500, 150, 170), rect(440, 300, 120, 120, 20)), "orange")
    t.region("rim", ellipse(500, 300, 90, 30), "brown")
    t.region("hand_left", ellipse(300, 520, 80, 50, 20), "peach", label="Left hand")
    t.region("hand_right", ellipse(700, 520, 80, 50, -20), "peach", label="Right hand")
    t.arc(500, 680, 340, 160, 200, ry=100)
    t.arc(500, 680, 340, -20, 20, ry=100)
    return t


def paper_bag_puppet():
    t = Template("paper_bag_puppet", "Paper Bag Puppet", CAT)
    t.region("bag", rect(260, 160, 480, 760, 20), "brown")
    t.region("flap", rect(260, 160, 480, 240, 20), "brown", label="Puppet head")
    t.region("ear_left", circle(250, 180, 70), "orange", label="Left ear")
    t.region("ear_right", circle(750, 180, 70), "orange", label="Right ear")
    t.region("mouth", ellipse(500, 410, 180, 50).intersection(rect(300, 400, 400, 70)), "red")
    t.region("tongue", ellipse(500, 440, 70, 28), "pink")
    t.region("bow_tie", union(poly([(500, 560), (380, 500), (380, 620)]), poly([(500, 560), (620, 500), (620, 620)]), circle(500, 560, 34)),
             "yellow", label="Bow tie")
    t.region("button_1", circle(500, 700, 40), "blue", label="Button 1")
    t.region("button_2", circle(500, 820, 40), "blue", label="Button 2")
    t.eyes(500, 270, 160, 30)
    return t


def handprint():
    t = Template("handprint", "Handprint Art", CAT)
    t.region("paper", rect(100, 80, 800, 840, 20), "white")
    palm = union(ellipse(500, 650, 170, 160), ellipse(300, 560, 52, 130, -40))
    fingers = [ellipse(380 + 80 * k, 400 - (40 if k in (1, 2) else 0), 48, 150) for k in range(4)]
    t.region("hand", union(palm, *fingers), "orange", label="Handprint")
    t.region("sun", circle(780, 220, 70), "yellow")
    t.eyes(500, 650, 110, 20)
    t.smile(500, 710, 60, 20)
    t.region("grass", wave_strip(100, 900, 840, 920, 10, 6), "green")
    return t


def rainbow_painting():
    t = Template("rainbow_painting", "Rainbow Painting", CAT)
    t.region("frame", rect(80, 120, 840, 720, 20), "brown")
    t.region("paper", rect(130, 170, 740, 620), "white")
    colours = ["red", "orange", "yellow", "green", "blue", "purple"]
    for i, c in enumerate(colours):
        r_out = 330 - i * 45
        t.region(f"band_{i + 1}", annulus(500, 760, r_out, r_out - 45).intersection(rect(130, 170, 740, 590)), c, label=f"Rainbow {i + 1}")
    t.region("cloud_left", wavy(240, 720, 90, 0.08, 8, ry=60), "white", label="Left cloud")
    t.region("cloud_right", wavy(760, 720, 90, 0.08, 8, ry=60), "white", label="Right cloud")
    t.region("easel_leg", rect(470, 840, 60, 140, 14), "brown", label="Stand")
    return t


def sketchbook():
    t = Template("sketchbook", "Sketchbook", CAT)
    t.region("cover", rect(120, 180, 760, 680, 30), "blue")
    t.region("page", rect(160, 220, 680, 600, 20), "white")
    t.region("rings", rect(150, 140, 700, 60, 20), "grey", label="Spiral")
    t.region("house", union(rect(240, 480, 200, 180, 10), poly([(220, 490), (340, 360), (460, 490)], 10)), "red", label="Drawn house")
    t.region("sun", circle(700, 340, 70), "yellow", label="Drawn sun")
    t.region("tree", union(circle(640, 520, 80), rect(625, 580, 30, 120)), "green", label="Drawn tree")
    t.region("pencil", rotated(union(rect(700, 700, 260, 50, 10), poly([(700, 700), (640, 725), (700, 750)])), -30, (800, 725)), "yellow")
    for x in range(190, 830, 60):
        t.dot(x, 170, 12, "#FFFFFF")
    return t


def craft_box():
    t = Template("craft_box", "Craft Box", CAT)
    t.region("lid", rotated(rect(160, 120, 680, 160, 20), -8, (500, 200)), "purple")
    t.region("box", rect(160, 430, 680, 440, 30), "purple")
    t.region("label", rect(330, 600, 340, 160, 20), "white")
    t.region("label_star", star(500, 680, 60), "yellow", label="Label star")
    t.region("ribbon", band([(240, 430), (300, 330), (380, 420)], 50), "pink")
    t.region("brush", rotated(union(rect(470, 220, 40, 220, 14), lens((490, 220), -90, 80, 40)), 10, (490, 330)), "brown")
    t.region("scissors", union(annulus(650, 360, 46, 22), annulus(730, 360, 46, 22)), "red", label="Scissors")
    return t


def paper_crown():
    t = Template("paper_crown", "Paper Crown", CAT)
    crown = poly([(150, 380), (290, 560), (370, 300), (500, 520), (630, 300), (710, 560), (850, 380), (820, 760), (180, 760)], 16)
    t.region("crown", crown, "yellow")
    t.region("band", rect(160, 640, 680, 120).intersection(crown), "orange")
    for i, (x, y, c) in enumerate([(370, 330, "red"), (630, 330, "blue")]):
        t.region(f"jewel_{i + 1}", circle(x, y, 40), c, label=f"Pom-pom {i + 1}")
    t.region("star", star(500, 560, 60), "pink")
    for i, x in enumerate((280, 500, 720)):
        t.region(f"gem_{i + 1}", circle(x, 700, 36), ["green", "purple", "green"][i], label=f"Jewel {i + 1}")
    return t


def tissue_flower():
    t = Template("tissue_flower", "Tissue Paper Flower", CAT)
    t.region("stem", band([(500, 600), (500, 950)], 30, smooth=False), "green")
    t.region("leaf", lens((500, 800), -30, 200, 80), "green")
    t.region("petals_back", _flower(500, 400, 260, 6), "pink", label="Outer petals")
    t.region("petals_middle", rotated(_flower(500, 400, 180, 6), 30, (500, 400)), "purple", label="Middle petals")
    t.region("petals_front", _flower(500, 400, 110, 5), "pink", label="Inner petals")
    t.region("centre", circle(500, 400, 46), "yellow", label="Flower middle")
    return t


def pencil_pot():
    t = Template("pencil_pot", "Pencil Pot", CAT)
    colours = ["red", "yellow", "blue", "green", "orange"]
    for i, c in enumerate(colours):
        a = -24 + i * 12
        pencil = union(rect(470, 140, 60, 420, 6), poly([(470, 140), (500, 60), (530, 140)]))
        t.region(f"pencil_{i + 1}", rotated(pencil, a, (500, 600)), c, label=f"Pencil {i + 1}")
    t.region("pot", poly([(300, 480), (700, 480), (670, 880), (330, 880)], 30), "blue")
    t.region("band", rect(300, 600, 400, 80).intersection(poly([(300, 480), (700, 480), (670, 880), (330, 880)], 30)), "white")
    t.region("heart", _heart(500, 740, 50), "red")
    return t


def chalk_sticks():
    t = Template("chalk_sticks", "Chalk", CAT)
    t.region("ground", rect(-20, -20, 1040, 1040), "grey", label="Pavement")
    t.region("drawn_sun", circle(250, 250, 110), "yellow", label="Chalk sun")
    t.region("drawn_flower", _flower(700, 300, 120), "pink", label="Chalk flower")
    t.region("flower_middle", circle(700, 300, 50), "orange", label="Flower middle")
    for i, (c, y) in enumerate([("red", 640), ("blue", 720), ("green", 800)]):
        t.region(f"chalk_{i + 1}", rotated(rect(300, y, 300, 60, 28), -10 + i * 8, (450, y + 30)), c, label=f"Chalk {i + 1}")
    t.region("bucket", rect(720, 640, 180, 220, 30), "orange")
    for a in range(0, 360, 45):
        r = math.radians(a)
        t.line([(250 + 140 * math.cos(r), 250 + 140 * math.sin(r)), (250 + 190 * math.cos(r), 250 + 190 * math.sin(r))], 10)
    return t


def playdough():
    t = Template("playdough", "Play Dough", CAT)
    t.region("tub_1", rect(100, 620, 220, 260, 30), "red", label="Tub 1")
    t.region("tub_2", rect(700, 620, 220, 260, 30), "blue", label="Tub 2")
    t.region("snake", band([(280, 480), (380, 420), (480, 480), (580, 420), (680, 480)], 70), "green", label="Dough snake")
    t.region("ball", circle(500, 720, 100), "yellow", label="Dough ball")
    t.region("star", star(500, 220, 110, 55, r=20), "pink", label="Dough star")
    t.region("roller", rotated(rect(100, 180, 300, 70, 34), -20, (250, 215)), "orange", label="Little roller")
    face(t, 500, 720, 0.8)
    return t


def weaving():
    t = Template("weaving", "Weaving", CAT)
    t.region("frame", rect(140, 140, 720, 720, 30), "brown")
    inner = rect(200, 200, 600, 600)
    for i, part in enumerate(hbands(inner, [320, 440, 560, 680])):
        t.region(f"row_{i + 1}", part, ["red", "yellow", "blue", "green", "purple"][i], label=f"Woven row {i + 1}")
    for x in range(250, 800, 80):
        for y in range(230, 800, 120):
            t.line([(x, y), (x, y + 50)], 9, smooth=False)
    return t


def paper_snowflake():
    t = Template("paper_snowflake", "Paper Snowflake", CAT)
    flake = star(500, 500, 400, 260, n=8, r=20)
    for k in range(8):
        a = math.radians(-90 + k * 45)
        flake = flake.difference(circle(500 + 250 * math.cos(a), 500 + 250 * math.sin(a), 50))
        b = math.radians(-67.5 + k * 45)
        flake = flake.difference(poly([(500 + 140 * math.cos(b), 500 + 140 * math.sin(b)),
                                       (500 + 230 * math.cos(b - 0.15), 500 + 230 * math.sin(b - 0.15)),
                                       (500 + 230 * math.cos(b + 0.15), 500 + 230 * math.sin(b + 0.15))]))
    t.region("snowflake", flake.difference(circle(500, 500, 110)), "skyblue")
    t.region("middle", star(500, 500, 110, 60, n=8, r=10), "white")
    for k in range(8):
        a = math.radians(-90 + k * 45)
        t.region(f"hole_{k + 1}", circle(500 + 250 * math.cos(a), 500 + 250 * math.sin(a), 50), "blue", label=f"Hole {k + 1}")
    return t


def tape_roll():
    t = Template("tape_roll", "Sticky Tape", CAT)
    t.region("dispenser", poly([(140, 520), (760, 520), (860, 700), (760, 800), (140, 800)], 30), "red")
    t.region("tape", circle(420, 480, 220), "skyblue", label="Tape roll")
    t.region("core", circle(420, 480, 110), "white")
    t.region("strip", poly([(600, 560), (860, 600), (850, 650), (600, 610)]), "skyblue", label="Tape strip")
    t.region("teeth", poly([(840, 590), (900, 600), (880, 680)], 6), "grey")
    t.region("heart", _heart(420, 470, 40), "pink")
    return t


TEMPLATES = [
    yarn_ball, knitting, sewing_machine, buttons, thread_spool, paint_tube, paint_pots, clay_pot, origami_crane, paper_chain,
    bead_necklace, glitter_jar, stencil, sticker_sheet, pom_poms, felt_pens, pottery_wheel, paper_bag_puppet, handprint,
    rainbow_painting, sketchbook, craft_box, paper_crown, tissue_flower, pencil_pot, chalk_sticks, playdough, weaving,
    paper_snowflake, tape_roll,
]
