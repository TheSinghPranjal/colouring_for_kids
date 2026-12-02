"""Dance & Show: dancing, the stage, costumes and putting on a show."""

from lib import Template, annulus, band, circle, ellipse, lens, poly, rect, star, union
from sketches.kit import note_shape, rotated, wavy
from sketches.people import kid

CAT = "dance_show"


def _curtains(t, colour="red"):
    t.region("curtain_left", poly([(-20, -20), (220, -20), (150, 300), (60, 1020), (-20, 1020)], 20), colour, label="Left curtain")
    t.region("curtain_right", poly([(1020, -20), (780, -20), (850, 300), (940, 1020), (1020, 1020)], 20), colour, label="Right curtain")
    t.region("pelmet", union(rect(-20, -20, 1040, 90), *[circle(60 + k * 125, 70, 62) for k in range(8)]), "yellow", label="Curtain top")


def _stage(t, colour="brown"):
    t.region("stage", rect(-20, 860, 1040, 160), colour, label="Stage")


def ballerina():
    t = Template("ballerina", "Ballerina", CAT)
    _curtains(t, "pink")
    _stage(t)
    k = kid(t, 500, 860, 1.05, top="pink", shoes="pink", arms="up", legs="tiptoe", hair="brown", hair_style="bun", skirt=True)
    t.region("tutu", ellipse(500, k["hips"][1] + 10, 210, 60), "white", label="Tutu")
    return t


def tap_dancer():
    t = Template("tap_dancer", "Tap Dancer", CAT)
    _stage(t)
    t.region("spot", ellipse(500, 900, 300, 60), "yellow", label="Spotlight")
    k = kid(t, 500, 890, 1.05, top="purple", bottom="black", shoes="black", arms="out", legs="kick", hair="black", hair_style="curly")
    t.region("hat", union(rect(k["head"][0] - 75, k["head"][1] - 230, 150, 140, 14), ellipse(k["head"][0], k["head"][1] - 90, 140, 28)), "black",
             label="Top hat")
    t.region("bow", union(poly([(500, 525), (425, 480), (425, 570)], 10), poly([(500, 525), (575, 480), (575, 570)], 10)), "red", label="Bow tie")
    for x, y in [(160, 760), (820, 600)]:
        t.region(f"note_{x}", note_shape(x, y, 1.2), "yellow", label="Music note")
    return t


def hip_hop_dancer():
    t = Template("hip_hop_dancer", "Street Dancer", CAT)
    t.region("wall", rect(-20, -20, 1040, 860), "grey")
    t.region("bricks", union(*[rect(40 + (r % 2) * 120 + c * 240, 60 + r * 120, 200, 90, 10) for r in range(3) for c in range(4)]).intersection(
        rect(0, 0, 1000, 420)), "orange", label="Bricks")
    t.region("floor", rect(-20, 860, 1040, 160), "black")
    k = kid(t, 500, 900, 1.0, top="green", bottom="blue", shoes="white", arms="point", legs="apart", hair_style="none")
    hx, hy = k["head"]
    t.region("cap", union(circle(hx, hy - 30, 100).intersection(rect(hx - 110, hy - 140, 220, 90)), ellipse(hx + 90, hy - 50, 80, 20)), "red")
    return t


def theatre_masks():
    t = Template("theatre_masks", "Theatre Masks", CAT)
    t.region("ribbon", band([(150, 860), (500, 760), (850, 860)], 40), "red")
    t.region("mask_left", rotated(union(ellipse(370, 470, 230, 280)), -12, (370, 470)), "yellow", label="Happy mask")
    t.region("mask_right", rotated(union(ellipse(640, 470, 230, 280)), 12, (640, 470)), "skyblue", label="Surprised mask")
    t.region("eyes_left", union(rotated(ellipse(300, 400, 50, 34), -12, (370, 470)), rotated(ellipse(440, 400, 50, 34), -12, (370, 470))), "white",
             label="Happy eyes")
    t.region("eyes_right", union(rotated(ellipse(570, 400, 50, 40), 12, (640, 470)), rotated(ellipse(710, 400, 50, 40), 12, (640, 470))), "white",
             label="Surprised eyes")
    t.region("mouth_right", ellipse(660, 600, 60, 70), "white", label="Surprised mouth")
    t.line([(270, 560), (370, 640), (460, 540)], 12)
    return t


def stage_lights():
    t = Template("stage_lights", "Stage Lights", CAT)
    t.region("bar", rect(40, 80, 920, 50, 20), "black")
    cols = ["red", "yellow", "blue"]
    for i, x in enumerate((200, 500, 800)):
        t.region(f"beam_{i + 1}", poly([(x - 40, 260), (x + 40, 260), (x + 190, 860), (x - 190, 860)], 10), cols[i], label=f"Light beam {i + 1}")
        t.region(f"lamp_{i + 1}", rotated(rect(x - 70, 120, 140, 160, 30), 0), "grey", label=f"Lamp {i + 1}")
    _stage(t)
    return t


def karaoke():
    t = Template("karaoke", "Singing Star", CAT)
    _curtains(t, "purple")
    _stage(t)
    kid(t, 500, 880, 1.0, top="yellow", shoes="yellow", arms="wave", hair="black", hair_style="long", skirt=True)
    t.region("mic_stand", rect(640, 470, 26, 400, 10), "grey", label="Mic stand")
    t.region("mic", union(circle(653, 440, 40)), "black", label="Microphone")
    for x, y in [(260, 380), (760, 320)]:
        t.region(f"note_{x}", note_shape(x, y, 1.2), "pink", label="Music note")
    return t


def show_ticket():
    t = Template("show_ticket", "Show Ticket", CAT)
    tk = rect(80, 280, 840, 440, 30).difference(circle(80, 500, 60)).difference(circle(920, 500, 60))
    t.region("ticket", tk, "orange")
    t.region("stub", rect(700, 280, 220, 440).intersection(tk), "yellow", label="Ticket stub")
    t.region("star", star(400, 500, 140), "red")
    t.region("sparkle_1", star(200, 390, 60, 24, n=4), "white", label="Sparkle 1")
    t.region("sparkle_2", star(590, 630, 60, 24, n=4), "white", label="Sparkle 2")
    for y in range(310, 700, 40):
        t.line([(700, y), (700, y + 20)], 7, smooth=False)
    t.line([(760, 420), (860, 420)], 9, smooth=False)
    t.line([(760, 500), (860, 500)], 9, smooth=False)
    t.line([(760, 580), (860, 580)], 9, smooth=False)
    return t


def magician():
    t = Template("magician", "Magician", CAT)
    _stage(t)
    t.region("cape", poly([(380, 430), (620, 430), (720, 860), (280, 860)], 30), "purple")
    k = kid(t, 500, 870, 1.0, top="black", bottom="black", shoes="black", arms="point", hair_style="none")
    hx, hy = k["head"]
    t.region("hat", union(rect(hx - 75, hy - 260, 150, 170, 14), ellipse(hx, hy - 90, 150, 30)), "black", label="Top hat")
    t.region("hat_band", rect(hx - 75, hy - 140, 150, 40), "red", label="Hat band")
    rx, ry = k["right_hand"]
    t.region("wand", rotated(rect(rx - 10, ry - 160, 24, 170, 10), 30, (rx, ry)), "black", label="Wand")
    t.region("sparkles", union(star(rx + 110, ry - 140, 50, 20, n=4), star(rx + 40, ry - 230, 40, 16, n=4)), "yellow")
    t.region("rabbit", union(ellipse(200, 760, 70, 80), lens((180, 690), -100, 110, 36), lens((220, 690), -80, 110, 36)), "white", label="Bunny")
    return t


def marionette():
    t = Template("marionette", "String Puppet", CAT)
    t.region("bar", rect(250, 60, 500, 40, 16), "brown", label="Control bar")
    for x in (290, 420, 580, 710):
        t.line([(x, 100), (x, 480 if x in (290, 710) else 300)], 6, smooth=False)
    kid(t, 500, 900, 0.95, top="red", bottom="yellow", shoes="black", arms="out", legs="kick", hair="orange", hair_style="pigtails")
    return t


def costume_trunk():
    t = Template("costume_trunk", "Dress-up Trunk", CAT)
    t.region("lid", poly([(140, 420), (860, 420), (900, 200), (100, 200)], 30), "brown")
    t.region("feather", lens((420, 420), -100, 320, 100), "pink", label="Feather boa")
    t.region("crown", poly([(520, 420), (540, 300), (590, 360), (630, 290), (670, 360), (720, 300), (740, 420)], 10), "yellow")
    t.region("box", rect(120, 420, 760, 440, 30), "brown", label="Trunk")
    t.region("band", rect(120, 560, 760, 60), "yellow", label="Trunk band")
    t.region("lock", rect(460, 540, 80, 100, 16), "grey")
    t.region("scarf", band([(300, 440), (240, 620), (300, 780)], 70), "blue")
    t.region("star", star(700, 720, 70), "yellow")
    return t


def tap_shoes():
    t = Template("tap_shoes", "Tap Shoes", CAT)
    for i, (x, y) in enumerate([(120, 300), (440, 560)]):
        k = i + 1
        shoe = union(rect(x, y + 70, 460, 150, 70), rect(x, y, 190, 220, 50), ellipse(x + 380, y + 120, 90, 80))
        t.region(f"shoe_{k}", shoe, "black", label=f"Shoe {k}")
        t.region(f"strap_{k}", rect(x + 120, y + 40, 80, 40, 14), "red", label=f"Shoe {k} strap")
        t.region(f"tap_{k}", rect(x + 300, y + 210, 160, 40, 14), "grey", label=f"Shoe {k} tap")
        t.region(f"heel_{k}", rect(x - 10, y + 210, 120, 40, 14), "grey", label=f"Shoe {k} heel tap")
    t.region("note", note_shape(760, 220, 1.6), "yellow", label="Music note")
    return t


def disco_dancer():
    t = Template("disco_dancer", "Disco Dancer", CAT)
    t.region("floor", union(*[rect(-20 + c * 210, 800 + (c % 2) * 0, 210, 220) for c in range(5)]), "purple", label="Dance floor")
    t.region("ball", circle(500, 130, 100), "grey", label="Disco ball")
    for x in (420, 500, 580):
        t.line([(x, 50), (x, 210)], 7, smooth=False)
    kid(t, 500, 900, 1.0, top="orange", bottom="yellow", shoes="pink", arms="point", legs="apart", hair="brown", hair_style="curly")
    for x, y in [(160, 400), (840, 460)]:
        t.region(f"sparkle_{x}", star(x, y, 60, 24, n=4), "yellow", label="Sparkle")
    return t


def ribbon_dancer():
    t = Template("ribbon_dancer", "Ribbon Dancer", CAT)
    t.region("mat", rect(-20, 880, 1040, 140), "skyblue", label="Mat")
    k = kid(t, 400, 900, 1.0, top="teal", shoes="peach", arms="wave", legs="tiptoe", hair="black", hair_style="bun", skirt=True)
    rx, ry = k["right_hand"]
    t.region("ribbon", band([(rx, ry), (rx + 150, ry - 120), (rx + 300, ry), (rx + 380, ry + 200), (rx + 260, ry + 360), (rx + 380, ry + 520)], 50),
             "pink", label="Ribbon")
    return t


def cheerleader():
    t = Template("cheerleader", "Cheerleader", CAT)
    t.region("grass", rect(-20, 860, 1040, 160), "green")
    k = kid(t, 500, 900, 1.05, top="red", shoes="white", arms="up", hair="yellow", hair_style="pigtails", skirt=True)
    for name, (x, y), c in [("pom_left", k["left_hand"], "yellow"), ("pom_right", k["right_hand"], "yellow")]:
        t.region(name, star(x, y - 110, 85, 55, n=14, r=8), c, label="Pom-pom")
    t.region("star", star(500, k["neck"][1] + 110, 50), "white", label="Top star")
    return t


def dance_studio():
    t = Template("dance_studio", "Dance Studio", CAT)
    t.region("wall", rect(-20, -20, 1040, 760), "pink")
    t.region("mirror", rect(80, 100, 840, 520, 20), "skyblue")
    t.region("barre", rect(40, 560, 920, 40, 20), "brown", label="Barre")
    t.region("floor", rect(-20, 740, 1040, 300), "orange", label="Floor")
    t.region("shoes", union(ellipse(300, 860, 80, 34), ellipse(420, 860, 80, 34)), "pink", label="Ballet shoes")
    t.region("bag", rect(640, 760, 220, 160, 30), "purple", label="Dance bag")
    t.region("speaker", rect(820, 300, 100, 160, 20), "black")
    return t


def theatre_seats():
    t = Template("theatre_seats", "Theatre Seats", CAT)
    t.region("stage", rect(-20, -20, 1040, 360), "darkblue")
    t.region("curtain", union(*[rect(40 + k * 140, -20, 100, 360, 40) for k in range(7)]), "red", label="Curtain")
    for r in range(2):
        for c in range(4):
            i = r * 4 + c + 1
            x = 70 + c * 230 + (r * 0)
            y = 450 + r * 250
            t.region(f"seat_{i}", union(rect(x, y, 170, 170, 40), rect(x - 10, y + 150, 190, 60, 20)), "red" if (r + c) % 2 == 0 else "purple",
                     label=f"Seat {i}")
    t.region("popcorn", union(rect(420, 880, 100, 100, 10), *[circle(430 + k * 30, 880, 26) for k in range(4)]), "yellow")
    return t


def curtain_call():
    t = Template("curtain_call", "Taking a Bow", CAT)
    _stage(t)
    t.region("curtain", union(rect(-20, -20, 1040, 90), *[circle(60 + k * 125, 70, 62) for k in range(8)]), "red", label="Curtain")
    kid(t, 380, 880, 0.85, top="blue", bottom="black", shoes="black", arms="down", hair="black", prefix="a_")
    kid(t, 640, 880, 0.85, top="pink", shoes="pink", arms="down", hair="orange", hair_style="bun", skirt=True, prefix="b_")
    return t


def folk_dancers():
    t = Template("folk_dancers", "Dancing in a Circle", CAT)
    t.region("grass", rect(-20, 860, 1040, 160), "green")
    t.region("sun", circle(500, 150, 90), "yellow")
    kid(t, 300, 900, 0.85, top="red", bottom="blue", shoes="black", arms="out", hair="brown", prefix="a_")
    kid(t, 700, 900, 0.85, top="yellow", shoes="red", arms="out", hair="black", hair_style="bun", skirt=True, prefix="b_")
    return t


def ice_dancer():
    t = Template("ice_dancer", "Ice Dancer", CAT)
    t.region("ice", rect(-20, 820, 1040, 200), "skyblue", label="Ice")
    for x, y in [(160, 200), (840, 260), (720, 120)]:
        t.region(f"flake_{x}", star(x, y, 50, 20, n=6), "white", label="Snowflake")
    k = kid(t, 500, 860, 1.0, top="purple", shoes="white", arms="out", legs="kick", hair="yellow", hair_style="bun", skirt=True)
    t.region("blades", union(rect(k["feet"][0][0] - 80, k["feet"][0][1] + 26, 150, 34, 14), rect(k["feet"][1][0] - 60, k["feet"][1][1] + 26, 150, 34, 14)),
             "grey", label="Skate blades")
    return t


def breakdancer():
    t = Template("breakdancer", "Break Dancer", CAT)
    t.region("mat", rect(-20, 860, 1040, 160), "grey", label="Mat")
    t.region("boombox", union(rect(700, 700, 260, 160, 30), annulus(830, 700, 90, 60).intersection(rect(700, 600, 260, 100))), "red", label="Boom box")
    t.region("speakers", union(circle(770, 780, 50), circle(890, 780, 50)), "black")
    kid(t, 380, 760, 0.85, top="yellow", bottom="blue", shoes="white", arms="out", legs="apart", hair="black", angle=180)
    return t


def dance_mat():
    t = Template("dance_mat", "Dance Mat", CAT)
    t.region("mat", rect(120, 120, 760, 760, 40), "purple", label="Mat")
    arrows = {"up": (500, 260, 0), "right": (740, 500, 90), "down": (500, 740, 180), "left": (260, 500, 270)}
    for i, (name, (x, y, a)) in enumerate(arrows.items()):
        pad = rect(x - 110, y - 110, 220, 220, 30)
        t.region(f"pad_{name}", pad, "white", label=f"{name.capitalize()} pad")
        arrow = rotated(poly([(x, y - 80), (x + 80, y + 10), (x + 30, y + 10), (x + 30, y + 80), (x - 30, y + 80), (x - 30, y + 10), (x - 80, y + 10)], 10),
                        a, (x, y))
        t.region(f"arrow_{name}", arrow, ["red", "yellow", "green", "blue"][i], label=f"{name.capitalize()} arrow")
    t.region("middle", star(500, 500, 90), "yellow", label="Middle star")
    return t


def music_speaker():
    t = Template("music_speaker", "Party Speaker", CAT)
    t.region("box", rect(260, 120, 480, 760, 50), "black", label="Speaker")
    t.region("woofer", circle(500, 600, 170), "grey", label="Big speaker")
    t.region("woofer_middle", circle(500, 600, 70), "darkblue", label="Big speaker middle")
    t.region("tweeter", circle(500, 290, 90), "grey", label="Small speaker")
    for i, (x, y) in enumerate([(150, 300), (850, 420), (140, 720)]):
        t.region(f"note_{i + 1}", note_shape(x, y, 1.2), ["pink", "yellow", "skyblue"][i], label=f"Music note {i + 1}")
    return t


def dressing_room():
    t = Template("dressing_room", "Dressing Room Mirror", CAT)
    t.region("wall", rect(-20, -20, 1040, 700), "pink")
    t.region("frame", rect(200, 80, 600, 560, 40), "yellow", label="Mirror frame")
    t.region("mirror", rect(260, 140, 480, 440, 30), "skyblue")
    for x, y in [(230, 110), (500, 110), (770, 110), (230, 360), (770, 360), (230, 610), (500, 610), (770, 610)]:
        t.lines.append((list(circle(x, y, 22).exterior.coords), 8))
    t.region("table", rect(100, 680, 800, 80, 20), "brown")
    t.region("table_front", rect(140, 760, 720, 240), "brown", label="Drawers")
    t.region("brush", union(ellipse(300, 650, 60, 30), rect(330, 640, 120, 22, 10)), "purple", label="Brush")
    t.region("lipstick_pot", rect(600, 600, 80, 80, 16), "red", label="Pot")
    t.region("star", star(500, 360, 120), "yellow", label="Star sticker")
    return t


def talent_show():
    t = Template("talent_show", "Talent Show", CAT)
    _curtains(t, "purple")
    _stage(t)
    t.region("banner", poly([(240, 160), (760, 160), (720, 260), (760, 360), (240, 360), (280, 260)], 10), "yellow")
    t.region("star", star(500, 260, 80), "red")
    k = kid(t, 500, 880, 0.75, top="green", bottom="blue", shoes="black", arms="out", hair="brown", hair_style="curly")
    for i, (x, y) in enumerate([(k["left_hand"][0] - 30, k["left_hand"][1] - 80), (k["right_hand"][0] + 30, k["right_hand"][1] - 80),
                                (500, k["head"][1] - 220)]):
        t.region(f"ball_{i + 1}", circle(x, y, 42), ["red", "yellow", "blue"][i], label=f"Juggling ball {i + 1}")
    return t


def lion_dance():
    t = Template("lion_dance", "Lion Dance", CAT)
    t.region("body", poly([(420, 400), (900, 460), (940, 760), (420, 720)], 60), "yellow", label="Lion body")
    t.region("fringe", union(*[circle(440 + k * 60, 730, 34) for k in range(9)]), "red", label="Fringe")
    t.region("legs", union(rect(560, 740, 70, 180, 30), rect(780, 740, 70, 180, 30)), "red", label="Legs")
    t.region("mane", wavy(320, 440, 250, 0.1, 14), "red", label="Mane")
    t.region("head", ellipse(320, 450, 200, 180), "yellow", label="Lion head")
    t.region("horn", poly([(300, 270), (330, 180), (360, 270)], 10), "orange")
    t.region("eyes", union(ellipse(250, 400, 50, 40), ellipse(390, 400, 50, 40)), "white", label="Eyes")
    t.region("mouth", ellipse(320, 540, 110, 50), "red", label="Mouth")
    t.dot(255, 405, 18)
    t.dot(395, 405, 18)
    return t


def conga_line():
    t = Template("conga_line", "Party Dance", CAT)
    t.region("floor", rect(-20, 880, 1040, 140), "yellow")
    t.region("garland", band([(-20, 100), (250, 170), (500, 100), (750, 170), (1020, 100)], 30), "green", label="Garland")
    kid(t, 280, 900, 0.75, top="red", bottom="blue", shoes="black", arms="up", hair="black", prefix="a_")
    kid(t, 720, 900, 0.75, top="purple", shoes="pink", arms="up", legs="apart", hair="orange", hair_style="bun", skirt=True, prefix="b_")
    return t


def tambourine_dancer():
    t = Template("tambourine_dancer", "Tambourine Dance", CAT)
    t.region("grass", rect(-20, 880, 1040, 140), "lightgreen")
    k = kid(t, 450, 900, 1.05, top="orange", shoes="brown", arms="wave", legs="tiptoe", hair="black", hair_style="long", skirt=True)
    rx, ry = k["right_hand"]
    t.region("tambourine", annulus(rx + 30, ry - 60, 100, 70), "yellow", label="Tambourine")
    t.region("skin", circle(rx + 30, ry - 60, 70), "white", label="Tambourine skin")
    t.region("ribbons", union(band([(rx - 60, ry - 20), (rx - 140, ry + 120)], 26), band([(rx - 40, ry), (rx - 60, ry + 160)], 26)), "red",
             label="Ribbons")
    return t


def microphone_star():
    t = Template("microphone_star", "Shining Star", CAT)
    t.region("star", star(500, 470, 430, 220), "yellow", label="Big star")
    t.region("cheeks", union(circle(380, 540, 40), circle(620, 540, 40)), "pink", label="Cheeks")
    t.region("mic", union(circle(720, 640, 60), rotated(rect(700, 670, 40, 200, 16), -20, (720, 670))), "grey", label="Microphone")
    for x, y in [(160, 160), (840, 160)]:
        t.region(f"note_{x}", note_shape(x, y, 1.0), "pink", label="Music note")
    t.eyes(500, 450, 170, 24)
    t.smile(500, 540, 120, 40)
    return t


def marching_drummer():
    t = Template("marching_drummer", "Marching Drummer", CAT)
    t.region("road", rect(-20, 880, 1040, 140), "grey")
    t.region("flag", poly([(150, 150), (330, 200), (150, 250)]), "red")
    t.region("pole", rect(135, 150, 30, 730, 10), "brown", label="Flag pole")
    k = kid(t, 560, 900, 1.0, top="red", bottom="blue", shoes="black", arms="forward", legs="kick", hair_style="none")
    hx, hy = k["head"]
    t.region("hat", union(rect(hx - 80, hy - 230, 160, 150, 20), rect(hx - 100, hy - 100, 200, 30, 10)), "blue", label="Band hat")
    t.region("plume", lens((hx, hy - 230), -90, 120, 50), "yellow", label="Plume")
    t.region("drum", rect(hx - 130, k["hips"][1] - 90, 260, 150, 40), "yellow", label="Drum")
    t.region("drum_band", rect(hx - 130, k["hips"][1] - 40, 260, 40), "red", label="Drum band")
    return t


def shadow_puppets():
    t = Template("shadow_puppets", "Shadow Puppets", CAT)
    t.region("wall", rect(-20, -20, 1040, 1040), "darkblue")
    t.region("light", poly([(80, 980), (200, 980), (900, 100), (300, 100)], 10), "yellow", label="Torch light")
    t.region("bunny", union(ellipse(600, 600, 170, 120), circle(470, 500, 90), lens((450, 430), -105, 220, 70), lens((500, 430), -75, 220, 70),
                            circle(770, 560, 40)), "black", label="Bunny shadow")
    t.region("bird", union(ellipse(380, 260, 90, 40), lens((380, 250), -150, 160, 60), lens((380, 250), -30, 160, 60)), "black", label="Bird shadow")
    t.region("torch", rotated(rect(60, 880, 200, 70, 20), -40, (160, 915)), "red", label="Torch")
    t.region("moon", circle(860, 860, 70), "white")
    return t


TEMPLATES = [
    ballerina, tap_dancer, hip_hop_dancer, theatre_masks, stage_lights, karaoke, show_ticket, magician, marionette, costume_trunk,
    tap_shoes, disco_dancer, ribbon_dancer, cheerleader, dance_studio, theatre_seats, curtain_call, folk_dancers, ice_dancer, breakdancer,
    dance_mat, music_speaker, dressing_room, talent_show, lion_dance, conga_line, tambourine_dancer, microphone_star, marching_drummer,
    shadow_puppets,
]
