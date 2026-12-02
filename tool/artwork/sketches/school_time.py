"""School Time: things for learning, drawing and making."""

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

CAT = "school_time"


def pencil():
    t = Template("pencil", "Pencil", CAT)
    a = -40
    t.region("eraser", rotated(rect(80, 420, 120, 160, 50), a), "pink")
    t.region("ferrule", rotated(rect(180, 420, 80, 160, 10), a), "grey")
    body = rotated(rect(250, 420, 450, 160), a)
    t.region("body", body, "yellow")
    t.region("stripe", rotated(rect(250, 475, 450, 50), a), "orange")
    t.region("wood", rotated(poly([(690, 420), (890, 500), (690, 580)], 6), a), "peach")
    t.region("lead", rotated(poly([(820, 472), (900, 500), (820, 528)], 4), a), "black")
    face(t, *rot_pts([(470, 470)], a)[0], 0.9, smile=False)
    return t


def crayons():
    t = Template("crayons", "Crayons", CAT)
    for i, (x, c, top) in enumerate([(320, "red", 180), (450, "blue", 120), (580, "green", 160), (700, "yellow", 220)]):
        t.region(f"tip_{i + 1}", poly([(x - 45, top + 70), (x, top), (x + 45, top + 70)], 10), c, label=f"Crayon {i + 1} tip")
        t.region(f"crayon_{i + 1}", rect(x - 50, top + 60, 100, 400, 10), c, label=f"Crayon {i + 1}")
    box = poly([(220, 420), (800, 420), (770, 900), (250, 900)], 20)
    t.region("box", box, "orange")
    t.region("label", ellipse(510, 660, 190, 120), "white")
    t.region("star", star(510, 660, 80), "yellow")
    return t


def backpack():
    t = Template("backpack", "School Bag", CAT)
    t.region("handle", annulus(500, 200, 90, 50).intersection(halfplane_above(220)), "blue")
    t.region("strap_left", rect(180, 330, 70, 420, 30), "blue", label="Left strap")
    t.region("strap_right", rect(750, 330, 70, 420, 30), "blue", label="Right strap")
    t.region("bag", rect(220, 180, 560, 720, 130), "red")
    t.region("flap", union(rect(220, 180, 560, 280, 130).intersection(halfplane_above(400)), ellipse(500, 400, 280, 70)), "red")
    t.region("pocket", rect(310, 560, 380, 260, 60), "yellow")
    t.region("star", star(500, 680, 70), "red")
    t.region("buckle", rect(460, 420, 80, 80, 16), "grey")
    t.line([(330, 600), (670, 600)], 8, smooth=False)
    return t


def book():
    t = Template("book", "Book", CAT)
    t.region("pages", poly([(300, 220), (760, 160), (760, 800), (300, 860)], 10), "white")
    t.region("cover", poly([(230, 200), (700, 140), (700, 790), (230, 850)], 20), "blue")
    t.region("spine", poly([(230, 200), (300, 200), (300, 860), (230, 850)], 10), "darkblue")
    t.region("label", poly([(360, 280), (620, 250), (620, 400), (360, 430)], 16), "white")
    t.region("star", star(480, 600, 100), "yellow")
    for y in (310, 350):
        t.line([(390, y + 10), (590, y - 15)], 8, smooth=False)
    return t


def scissors():
    t = Template("scissors", "Scissors", CAT)
    t.region("blade_1", rotated(lens((500, 520), -90, 430, 90), 15, (500, 520)), "grey", label="Blade 1")
    t.region("blade_2", rotated(lens((500, 520), -90, 430, 90), -15, (500, 520)), "grey", label="Blade 2")
    t.region("handle_left", annulus(370, 720, 120, 65), "red", label="Left handle")
    t.region("handle_right", annulus(630, 720, 120, 65), "red", label="Right handle")
    t.region("arm_left", band([(440, 640), (500, 540)], 60, smooth=False), "red", label="Left arm")
    t.region("arm_right", band([(560, 640), (500, 540)], 60, smooth=False), "red", label="Right arm")
    t.region("pivot", circle(500, 520, 40), "yellow")
    return t


def ruler():
    t = Template("ruler", "Ruler", CAT)
    a = -20
    r = rotated(rect(100, 380, 800, 170, 20), a)
    t.region("ruler", r, "yellow")
    for k in range(15):
        x = 150 + 50 * k
        h = 60 if k % 2 == 0 else 35
        t.line(rot_pts([(x, 380), (x, 380 + h)], a), 8, smooth=False)
    t.region("protractor", circle(500, 870, 260).intersection(halfplane_above(860)), "skyblue")
    t.region("protractor_hole", circle(500, 860, 90).intersection(halfplane_above(860)), "white", label="Protractor middle")
    t.region("triangle", poly([(120, 860), (120, 600), (360, 860)], 16).difference(poly([(170, 820), (170, 720), (260, 820)], 6)), "green")
    return t


def globe():
    t = Template("globe", "Globe", CAT)
    t.region("base", ellipse(500, 880, 200, 50), "brown")
    t.region("stem", rect(470, 760, 60, 120, 16), "brown")
    t.region("arc", annulus(500, 430, 380, 340).intersection(poly([(500, 430), (0, 900), (0, 0), (500, -100), (500, 0)]).union(
        halfplane_below(760).intersection(halfplane_above(830)))), "grey")
    t.region("ocean", circle(500, 430, 310), "blue")
    t.region("land_1", blob([(330, 250), (430, 220), (480, 300), (420, 400), (350, 460), (300, 360)]), "green", label="Land 1")
    t.region("land_2", blob([(560, 380), (680, 330), (740, 450), (640, 560), (560, 500)]), "green", label="Land 2")
    t.region("land_3", blob([(380, 560), (470, 580), (460, 660), (370, 640)]), "green", label="Land 3")
    t.region("ice", ellipse(500, 140, 120, 30).intersection(circle(500, 430, 310)), "white")
    return t


def eraser():
    t = Template("eraser", "Rubber", CAT)
    for i, (x, y, c) in enumerate([(380, 520, "pink"), (680, 380, "skyblue")]):
        k = i + 1
        top = poly([(x - 200, y - 60), (x + 60, y - 160), (x + 200, y - 100), (x - 60, y)], 16)
        front = poly([(x - 200, y - 60), (x - 60, y), (x - 60, y + 140), (x - 200, y + 80)], 16)
        side = poly([(x - 60, y), (x + 200, y - 100), (x + 200, y + 40), (x - 60, y + 140)], 16)
        t.region(f"top_{k}", top, c, label=f"Rubber {k} top")
        t.region(f"front_{k}", front, c, label=f"Rubber {k} end")
        t.region(f"side_{k}", side, c, label=f"Rubber {k} side")
        t.region(f"sleeve_{k}", side.intersection(poly([(x + 20, y - 200), (x + 150, y - 260), (x + 150, y + 200), (x + 20, y + 260)])), "blue" if i == 0 else "red",
                 label=f"Rubber {k} sleeve")
    return t


def sharpener():
    t = Template("sharpener", "Sharpener", CAT)
    body = rect(260, 340, 480, 360, 60)
    t.region("body", body, "red")
    t.region("blade", rect(300, 380, 400, 80, 16), "grey")
    t.region("hole", circle(500, 590, 90), "black")
    t.region("ring", annulus(500, 590, 130, 90), "white")
    t.region("shaving_1", band([(200, 800), (260, 760), (320, 800), (380, 760)], 34), "peach", label="Shaving 1")
    t.region("shaving_2", band([(600, 820), (660, 780), (720, 820), (780, 780)], 34), "peach", label="Shaving 2")
    for x in (340, 400, 460, 540, 600, 660):
        t.dot(x, 420, 10)
    return t


def paint_palette():
    t = Template("paint_palette", "Paint Palette", CAT)
    pal = blob([(170, 500), (250, 270), (500, 180), (760, 250), (860, 470), (760, 720), (520, 800), (380, 700), (300, 760), (200, 680)])
    t.region("palette", pal.difference(ellipse(330, 600, 60, 50)), "brown")
    colours = ["red", "orange", "yellow", "green", "blue", "purple"]
    for i, (x, y) in enumerate([(320, 380), (470, 300), (630, 310), (750, 440), (680, 600), (520, 650)]):
        t.region(f"paint_{i + 1}", blob([(x - 55, y), (x - 20, y - 50), (x + 40, y - 40), (x + 55, y + 10), (x + 10, y + 50), (x - 40, y + 40)]),
                 colours[i], label=f"Paint {i + 1}")
    t.region("brush_handle", band([(540, 480), (900, 900)], 40, smooth=False), "orange", label="Brush handle")
    t.region("brush_tip", rotated(teardrop(500, 440, 40), -40, (500, 440)), "blue", label="Brush tip")
    return t


def paintbrush():
    t = Template("paintbrush", "Paintbrush", CAT)
    t.region("jar", rect(560, 520, 300, 380, 50), "skyblue")
    t.region("water", rect(560, 650, 300, 250, 50).intersection(rect(560, 520, 300, 380, 50)), "blue")
    t.region("brush_2", band([(640, 600), (780, 160)], 30, smooth=False), "green", label="Second brush")
    a = 35
    t.region("handle", rotated(rect(310, 80, 70, 420, 34), a, (345, 600)), "red")
    t.region("ferrule", rotated(rect(305, 490, 80, 100, 10), a, (345, 600)), "grey")
    t.region("bristles", rotated(teardrop(345, 640, 60, 1.9, 180), a, (345, 600)), "yellow")
    t.region("splat", wavy(260, 820, 110, 0.16, 7), "yellow")
    return t


def glue_stick():
    t = Template("glue_stick", "Glue Stick", CAT)
    t.region("cap", rect(360, 120, 280, 200, 60), "purple")
    t.region("tube", rect(370, 300, 260, 480, 30), "white")
    t.region("label", rect(370, 420, 260, 220), "pink")
    t.region("heart", union(circle(470, 520, 40), circle(530, 520, 40), poly([(430, 535), (570, 535), (500, 610)], 6)), "red")
    t.region("base", rect(350, 770, 300, 110, 30), "purple")
    t.region("paper", rotated(rect(620, 600, 280, 300, 10), 10, (760, 750)), "yellow")
    t.region("star", star(760, 760, 70), "red")
    return t


def notebook():
    t = Template("notebook", "Notebook", CAT)
    t.region("cover", rect(230, 120, 540, 760, 30), "green")
    t.region("label", rect(330, 260, 340, 160, 24), "white")
    t.region("band", rect(230, 700, 540, 80), "lightgreen")
    t.region("star", star(500, 560, 80), "yellow")
    for y in range(170, 860, 70):
        t.closed_line([(200, y), (230, y - 20), (260, y), (230, y + 20)], 9)
    for y in (310, 360):
        t.line([(370, y), (630, y)], 8, smooth=False)
    t.region("pencil", rotated(union(rect(760, 300, 60, 400, 10), poly([(760, 700), (820, 700), (790, 780)], 6)), 0), "yellow")
    return t


def calculator():
    t = Template("calculator", "Calculator", CAT)
    t.region("body", rect(250, 100, 500, 800, 60), "blue")
    t.region("screen", rect(300, 160, 400, 150, 20), "lightgreen")
    for r in range(4):
        for c in range(3):
            n = r * 3 + c + 1
            t.region(f"button_{n}", rect(300 + c * 140, 360 + r * 130, 110, 100, 26), "white" if c < 2 or r == 3 else "orange",
                     label=f"Button {n}")
    t.line([(560, 240), (600, 200), (600, 280)], 12, smooth=False)
    t.line([(640, 200), (680, 200), (650, 280)], 12, smooth=False)
    return t


def school_bus():
    t = Template("school_bus", "School Bus", CAT)
    t.region("body", rect(70, 300, 860, 380, 60), "yellow")
    t.region("hood", rect(780, 450, 180, 230, 40), "yellow")
    t.region("stripe", rect(70, 560, 890, 40), "black")
    for i in range(4):
        t.region(f"window_{i + 1}", rect(120 + 150 * i, 350, 120, 140, 16), "skyblue", label=f"Window {i + 1}")
    t.region("door", rect(720, 350, 100, 300, 14), "skyblue")
    t.region("light", circle(930, 520, 30), "orange")
    t.region("bumper", rect(60, 660, 920, 50, 24), "grey")
    t.region("wheel_1", circle(240, 720, 90), "black", label="Front wheel")
    t.region("wheel_2", circle(760, 720, 90), "black", label="Back wheel")
    t.region("hub_1", circle(240, 720, 40), "grey", label="Wheel middle 1")
    t.region("hub_2", circle(760, 720, 40), "grey", label="Wheel middle 2")
    return t


def lunchbox():
    t = Template("lunchbox", "Lunch Box", CAT)
    t.region("handle", annulus(500, 290, 130, 85).intersection(halfplane_above(300)), "red")
    t.region("box", rect(180, 380, 640, 470, 50), "red")
    t.region("lid", rect(170, 280, 660, 140, 50), "red")
    t.region("clasp", rect(460, 390, 80, 90, 16), "grey")
    t.region("sticker", circle(500, 650, 140), "white")
    t.region("apple", union(circle(470, 670, 70), circle(530, 670, 70)), "red")
    t.region("leaf", lens((505, 590), -60, 80, 40), "green")
    return t


def chalkboard():
    t = Template("chalkboard", "Chalkboard", CAT)
    t.region("leg_left", band([(260, 780), (200, 940)], 40, smooth=False), "brown", label="Left leg")
    t.region("leg_right", band([(740, 780), (800, 940)], 40, smooth=False), "brown", label="Right leg")
    t.region("frame", rect(110, 130, 780, 640, 20), "brown")
    t.region("board", rect(160, 180, 680, 540, 10), "green")
    t.region("tray", rect(130, 760, 740, 40, 14), "brown")
    t.region("chalk", rect(600, 720, 90, 40, 14), "white")
    t.region("eraser", rect(230, 710, 140, 50, 14), "blue")
    t.line([(220, 420), (270, 260), (320, 420)], 12, smooth=False)
    t.line([(240, 360), (300, 360)], 12, smooth=False)
    t.line([(370, 260), (370, 420), (420, 420), (440, 380), (420, 340), (370, 340), (420, 330), (430, 290), (410, 260), (370, 260)], 12, smooth=False)
    t.arc(540, 340, 75, 40, 320, 12)
    for x, y in [(650, 400), (720, 520), (600, 560)]:
        t.line([(x - 30, y), (x + 30, y)], 10, smooth=False)
        t.line([(x, y - 30), (x, y + 30)], 10, smooth=False)
    return t


def desk():
    t = Template("desk", "School Desk", CAT)
    t.region("leg_left", rect(220, 520, 50, 370, 20), "grey", label="Left leg")
    t.region("leg_right", rect(730, 520, 50, 370, 20), "grey", label="Right leg")
    t.region("shelf", rect(220, 560, 560, 110, 14), "brown")
    t.region("top", poly([(160, 480), (840, 480), (800, 560), (200, 560)], 14), "orange")
    t.region("book", rect(260, 380, 220, 100, 14), "blue")
    t.region("book_2", rect(280, 320, 180, 70, 14), "red", label="Second book")
    t.region("apple", union(circle(640, 410, 60), circle(690, 410, 60)), "red")
    t.region("leaf", lens((665, 345), -60, 70, 36), "green")
    return t


def abacus():
    t = Template("abacus", "Abacus", CAT)
    t.region("frame_top", rect(140, 160, 720, 60, 24), "brown", label="Top bar")
    t.region("frame_bottom", rect(140, 780, 720, 60, 24), "brown", label="Bottom bar")
    t.region("side_left", rect(120, 140, 60, 720, 24), "brown", label="Left side")
    t.region("side_right", rect(820, 140, 60, 720, 24), "brown", label="Right side")
    colours = ["red", "yellow", "blue"]
    for r, y in enumerate((330, 500, 670)):
        t.line([(180, y), (820, y)], 8, smooth=False)
        for b in range(4):
            x = 240 + 80 * b + (r * 60)
            t.region(f"bead_{r + 1}_{b + 1}", ellipse(x, y, 38, 55), colours[r], label=f"Row {r + 1} bead {b + 1}")
    return t


def magnifying_glass():
    t = Template("magnifying_glass", "Magnifying Glass", CAT)
    t.region("handle", band([(600, 600), (850, 880)], 80, smooth=False), "red")
    t.region("rim", circle(420, 420, 300), "black")
    t.region("glass", circle(420, 420, 240), "skyblue")
    t.region("bug", ellipse(420, 460, 120, 100), "red")
    t.region("bug_head", circle(420, 340, 60), "black")
    for i, (x, y) in enumerate([(370, 440), (470, 440), (420, 520)]):
        t.region(f"spot_{i + 1}", circle(x, y, 26), "black", label=f"Spot {i + 1}")
    t.line([(420, 360), (420, 560)], 9, smooth=False)
    t.region("shine", lens((260, 340), -60, 140, 40), "white")
    return t


def microscope():
    t = Template("microscope", "Microscope", CAT)
    t.region("base", rect(220, 820, 520, 90, 40), "grey")
    t.region("arm", band([(600, 820), (660, 600), (600, 380)], 100), "grey")
    t.region("stage", rect(280, 590, 360, 50, 16), "black")
    t.region("slide", rect(330, 565, 220, 30, 8), "skyblue")
    t.region("tube", rotated(rect(380, 160, 120, 380, 20), -20, (440, 350)), "white")
    t.region("eyepiece", rotated(rect(390, 90, 100, 100, 20), -20, (440, 350)), "blue")
    t.region("lens", rotated(rect(410, 520, 60, 70, 14), -20, (440, 350)), "blue")
    t.region("knob", circle(660, 560, 55), "blue")
    t.region("light", circle(460, 720, 50), "yellow")
    return t


def school_bell():
    t = Template("school_bell", "School Bell", CAT)
    t.region("rope", band([(500, 760), (480, 870), (520, 940)], 30), "brown")
    t.region("mount", rect(300, 100, 400, 70, 24), "brown")
    t.region("yoke", rect(470, 160, 60, 90, 14), "brown")
    t.region("clapper", circle(500, 720, 60), "grey")
    t.region("bell", union(poly([(300, 680), (360, 330), (640, 330), (700, 680)], 30), circle(500, 340, 140).intersection(halfplane_above(380))),
             "yellow")
    t.region("rim", rect(250, 640, 500, 80, 40), "orange")
    t.region("band", band([(320, 470), (680, 470)], 50, smooth=False).intersection(poly([(300, 680), (360, 330), (640, 330), (700, 680)])), "orange")
    for x in (180, 820):
        t.arc(500, 470, abs(x - 500), 160 if x < 500 else -20, 200 if x < 500 else 20, 10)
    return t


def pencil_case():
    t = Template("pencil_case", "Pencil Case", CAT)
    for i, (x, c, a) in enumerate([(340, "red", -15), (470, "blue", -5), (600, "green", 8)]):
        t.region(f"pencil_{i + 1}", rotated(union(rect(x - 30, 200, 60, 300, 8), poly([(x - 30, 200), (x + 30, 200), (x, 130)], 4)), a, (x, 500)),
                 c, label=f"Pencil {i + 1}")
    t.region("ruler", rotated(rect(660, 180, 70, 330, 8), 15, (695, 500)), "yellow")
    t.region("case", union(rect(150, 440, 700, 330, 120)), "purple")
    t.region("zip", rect(150, 440, 700, 60, 30).intersection(rect(150, 440, 700, 330, 120)), "pink")
    t.region("pull", union(circle(780, 540, 34), rect(765, 470, 30, 70, 10)), "yellow")
    t.region("star", star(500, 630, 80), "yellow")
    return t


def easel():
    t = Template("easel", "Easel", CAT)
    t.region("leg_back", band([(500, 100), (500, 900)], 40, smooth=False), "brown", label="Back leg")
    t.region("leg_left", band([(480, 100), (220, 920)], 50, smooth=False), "brown", label="Left leg")
    t.region("leg_right", band([(520, 100), (780, 920)], 50, smooth=False), "brown", label="Right leg")
    canvas = rect(230, 160, 540, 460, 10)
    t.region("canvas", canvas, "white")
    t.region("sun", circle(630, 270, 60), "yellow")
    t.region("hill", circle(400, 760, 280).intersection(canvas), "green")
    t.region("flower", union(*[circle(380 + 26 * math.cos(math.radians(a)), 430 + 26 * math.sin(math.radians(a)), 24) for a in range(0, 360, 72)]), "pink")
    t.region("tray", rect(200, 600, 600, 50, 16), "brown")
    t.region("paint", rect(560, 560, 70, 50, 14), "red")
    return t


def paper_clip():
    t = Template("paper_clip", "Paper Clip", CAT)
    t.region("paper_back", rotated(rect(230, 180, 500, 640, 10), -8), "white", label="Back paper")
    t.region("paper", rect(260, 180, 500, 640, 10), "yellow")
    for y in range(330, 760, 70):
        t.line([(310, y), (710, y)], 8, smooth=False)
    clip = band([(560, 380), (560, 110), (620, 60), (680, 110), (680, 440), (620, 500), (510, 440), (510, 140)], 34)
    t.region("clip", clip, "grey")
    t.region("heart", union(circle(440, 230, 40), circle(500, 230, 40), poly([(400, 245), (540, 245), (470, 320)], 6)), "red")
    return t


def clipboard():
    t = Template("clipboard", "Clipboard", CAT)
    t.region("board", rect(220, 140, 560, 780, 40), "brown")
    t.region("paper", rect(270, 230, 460, 640, 10), "white")
    t.region("clip", rect(380, 100, 240, 120, 30), "grey")
    for i, y in enumerate((320, 470, 620)):
        t.region(f"box_{i + 1}", rect(310, y - 40, 80, 80, 12), ["green", "yellow", "red"][i], label=f"Tick box {i + 1}")
        t.line([(430, y), (680, y)], 10, smooth=False)
    t.line([(320, 310), (345, 340), (385, 280)], 10, smooth=False)
    t.line([(320, 460), (345, 490), (385, 430)], 10, smooth=False)
    t.region("star", star(560, 770, 60), "yellow")
    return t


def graduation_cap():
    t = Template("graduation_cap", "Graduation Cap", CAT)
    t.region("cap", union(rect(300, 400, 400, 230, 30), ellipse(500, 630, 200, 60)), "black")
    t.region("board", poly([(500, 200), (900, 360), (500, 520), (100, 360)], 16), "black")
    t.region("top", poly([(500, 250), (780, 360), (500, 470), (220, 360)], 10), "blue")
    t.region("button", circle(500, 360, 46), "yellow")
    t.region("tassel_cord", band([(500, 360), (780, 420), (790, 600)], 22), "yellow", label="Tassel cord")
    t.region("tassel", poly([(760, 590), (820, 590), (850, 760), (730, 760)], 14), "yellow")
    t.region("scroll", rotated(rect(150, 760, 460, 110, 50), -8, (380, 815)), "white")
    t.region("ribbon", rotated(rect(350, 750, 60, 130, 10), -8, (380, 815)), "red")
    return t


def beaker():
    t = Template("beaker", "Science Flask", CAT)
    flask = union(rect(420, 150, 160, 300, 10), poly([(420, 420), (580, 420), (800, 840), (200, 840)], 40))
    t.region("flask", flask.intersection(halfplane_above(560)), "white")
    t.region("liquid", flask.intersection(halfplane_below(560)), "green")
    t.region("stopper", rect(400, 110, 200, 80, 24), "brown")
    for i, (x, y, r) in enumerate([(420, 700, 40), (560, 650, 30), (520, 770, 34)]):
        t.region(f"bubble_{i + 1}", circle(x, y, r), "lightgreen", label=f"Bubble {i + 1}")
    for i, (x, y, r) in enumerate([(700, 250, 50), (800, 140, 36), (300, 300, 40)]):
        t.region(f"pop_{i + 1}", circle(x, y, r), "lightgreen", label=f"Floating bubble {i + 1}")
    return t


def marker():
    t = Template("marker", "Felt-tip Pen", CAT)
    a = -35
    t.region("scribble", band([(520, 840), (610, 750), (690, 870), (780, 770), (870, 880)], 40), "purple")
    t.region("cap", rotated(rect(80, 420, 240, 150, 60), a), "purple")
    t.region("clip", rotated(rect(120, 390, 180, 40, 16), a), "purple")
    t.region("body", rotated(rect(300, 420, 400, 150, 20), a), "white")
    t.region("stripe", rotated(rect(420, 420, 80, 150), a), "purple")
    t.region("cone", rotated(poly([(690, 420), (820, 460), (820, 530), (690, 570)], 10), a), "grey")
    t.region("tip", rotated(rect(810, 470, 80, 50, 20), a), "purple")
    return t


def stapler():
    t = Template("stapler", "Stapler", CAT)
    t.region("base", rect(150, 640, 700, 100, 40), "black")
    t.region("arm", poly([(170, 600), (800, 450), (840, 520), (220, 680)], 40), "red")
    t.region("hinge", circle(220, 640, 70), "grey")
    t.region("head", rect(700, 450, 160, 90, 30), "grey")
    t.region("plate", rect(680, 640, 180, 40, 14), "grey")
    t.region("papers", rotated(rect(560, 760, 340, 120, 10), -5, (730, 820)), "white")
    t.line([(640, 790), (720, 785)], 9, smooth=False)
    return t


TEMPLATES = [
    pencil, crayons, backpack, book, scissors, ruler, globe, eraser, sharpener, paint_palette,
    paintbrush, glue_stick, notebook, calculator, school_bus, lunchbox, chalkboard, desk, abacus, magnifying_glass,
    microscope, school_bell, pencil_case, easel, paper_clip, clipboard, graduation_cap, beaker, marker, stapler,
]
