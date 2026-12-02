"""Magical Creatures: gentle, friendly beasts from storybooks and daydreams."""

import math

from lib import Template, annulus, band, circle, ellipse, lens, poly, rect, star, union
from sketches.kit import wave_strip, wavy
from sketches.people import kid

CAT = "magical_creatures"


def _stars(t, pts, r=46, colour="yellow", name="stars"):
    t.region(name, union(*[star(x, y, r) for x, y in pts]), colour, label="Stars")


def _wings(t, cx, cy, span, size, colour, name="wings", angle=35):
    t.region(name, union(lens((cx, cy), -180 + angle, span, size), lens((cx, cy), -angle, span, size)), colour, label="Wings")


def _dragon(t, cx, cy, s, body="green", belly="yellow", wing="orange", prefix="", spikes="orange", sleepy=False):
    """A chubby baby dragon sitting and facing the viewer."""
    p = prefix
    t.region(f"{p}tail", band([(cx + 120 * s, cy + 140 * s), (cx + 280 * s, cy + 160 * s), (cx + 330 * s, cy + 60 * s)], 60 * s), body, label="Tail")
    _wings(t, cx, cy - 40 * s, 260 * s, 150 * s, wing, f"{p}wings", 30)
    t.region(f"{p}body", ellipse(cx, cy + 60 * s, 170 * s, 190 * s), body, label="Dragon")
    t.region(f"{p}belly", ellipse(cx, cy + 90 * s, 100 * s, 140 * s), belly, label="Tummy")
    t.region(f"{p}feet", union(ellipse(cx - 100 * s, cy + 240 * s, 70 * s, 40 * s), ellipse(cx + 100 * s, cy + 240 * s, 70 * s, 40 * s)), body, label="Feet")
    t.region(f"{p}horns", union(lens((cx - 70 * s, cy - 250 * s), -110, 110 * s, 44 * s), lens((cx + 70 * s, cy - 250 * s), -70, 110 * s, 44 * s)), spikes,
             label="Horns")
    t.region(f"{p}head", ellipse(cx, cy - 170 * s, 150 * s, 120 * s), body, label="Head")
    if sleepy:
        t.sleepy_eye(cx - 55 * s, cy - 180 * s, 40 * s)
        t.sleepy_eye(cx + 55 * s, cy - 180 * s, 40 * s)
    else:
        t.eyes(cx, cy - 180 * s, 110 * s, 16 * s)
    t.smile(cx, cy - 130 * s, 60 * s, 20 * s)


def phoenix():
    t = Template("phoenix", "Phoenix", CAT)
    t.region("sun", circle(500, 520, 380), "yellow", label="Glow")
    t.region("tail", union(*[lens((500, 620), a, 360, 90) for a in (60, 90, 120)]), "red", label="Tail feathers")
    _wings(t, 500, 470, 400, 170, "orange", angle=20)
    t.region("body", ellipse(500, 520, 110, 160), "red", label="Body")
    t.region("crest", union(*[lens((500, 300), a, 140, 44) for a in (-120, -90, -60)]), "orange", label="Crest")
    t.region("head", circle(500, 330, 80), "red", label="Head")
    t.region("beak", poly([(470, 360), (530, 360), (500, 420)], 8), "yellow")
    t.eyes(500, 320, 70, 12)
    return t


def griffin():
    t = Template("griffin", "Griffin", CAT)
    t.region("rock", ellipse(500, 920, 460, 120), "grey", label="Rock")
    t.region("tail", band([(700, 760), (840, 700), (880, 580)], 34), "yellow", label="Lion tail")
    t.region("tail_tip", circle(880, 560, 50), "brown", label="Tail tuft")
    t.region("back_legs", union(rect(560, 700, 80, 180, 30), rect(660, 700, 80, 180, 30)), "yellow", label="Lion legs")
    t.region("wings", union(lens((560, 520), -150, 380, 150), lens((560, 520), -120, 360, 130)), "brown", label="Wings")
    t.region("body", ellipse(560, 680, 220, 130), "yellow", label="Lion body")
    t.region("chest", ellipse(380, 580, 120, 160), "white", label="Feathery chest")
    t.region("front_legs", union(rect(320, 700, 70, 180, 30), rect(410, 700, 70, 180, 30)), "orange", label="Eagle legs")
    t.region("head", circle(360, 400, 110), "white", label="Eagle head")
    t.region("beak", poly([(270, 390), (190, 440), (280, 460)], 14), "yellow")
    t.eye(370, 380, 16)
    return t


def gnome_friend():
    t = Template("gnome_friend", "Gnome Friend", CAT)
    t.region("grass", wave_strip(-10, 1010, 840, 1010, 14, 4), "green")
    t.region("hat", poly([(500, 80), (680, 420), (320, 420)], 40), "red", label="Pointy hat")
    t.region("face", circle(500, 460, 90), "peach", label="Face")
    t.region("beard", poly([(380, 470), (620, 470), (500, 740)], 50), "white", label="Beard")
    t.region("coat", poly([(360, 560), (640, 560), (700, 860), (300, 860)], 40), "blue", label="Coat")
    t.region("belt", rect(320, 740, 360, 40, 10), "black")
    t.region("boots", union(ellipse(410, 880, 80, 40), ellipse(590, 880, 80, 40)), "brown")
    t.region("nose", circle(500, 470, 30), "pink")
    t.region("mushroom", union(ellipse(840, 720, 100, 60).intersection(rect(740, 660, 200, 60)), rect(810, 710, 60, 140, 20)), "orange", label="Mushroom")
    t.eyes(500, 430, 70, 11)
    return t


def friendly_yeti():
    t = Template("friendly_yeti", "Friendly Yeti", CAT)
    t.region("snow", wave_strip(-10, 1010, 820, 1010, 14, 3), "white")
    t.region("mountain", poly([(-20, 840), (200, 400), (380, 840)], 20), "skyblue", label="Mountain")
    t.region("fur", union(ellipse(560, 600, 260, 300), circle(560, 320, 160), ellipse(320, 560, 70, 160), ellipse(800, 560, 70, 160)), "white", label="Yeti fur")
    t.region("face", ellipse(560, 340, 100, 90), "skyblue", label="Face")
    t.region("tummy", ellipse(560, 640, 150, 180), "skyblue", label="Tummy")
    t.region("feet", union(ellipse(450, 900, 100, 50), ellipse(670, 900, 100, 50)), "skyblue", label="Big feet")
    t.region("scarf", rect(430, 440, 260, 60, 30), "red")
    t.region("flakes", union(*[star(x, y, 40, 16, n=6) for x, y in [(160, 140), (860, 120), (900, 360)]]), "skyblue", label="Snowflakes")
    t.eyes(560, 330, 80, 14)
    t.smile(560, 370, 60, 20)
    return t


def forest_elf():
    t = Template("forest_elf", "Forest Elf", CAT)
    t.region("trees", union(circle(140, 300, 130), rect(120, 400, 40, 480), circle(880, 320, 120), rect(860, 420, 40, 460)), "green", label="Trees")
    t.region("ground", wave_strip(-10, 1010, 860, 1010, 12, 3), "lightgreen")
    k = kid(t, 500, 940, 1.0, top="green", bottom="brown", shoes="brown", arms="wave", hair="yellow", hair_style="none")
    hx, hy = k["head"]
    hr = k["head_r"]
    t.region("hat", poly([(hx - hr * 1.05, hy - hr * 0.45), (hx + hr * 1.05, hy - hr * 0.45), (hx + hr * 1.6, hy - hr * 2.4)], 20), "green", label="Elf hat")
    t.region("ears", union(poly([(hx - hr * 0.9, hy - hr * 0.25), (hx - hr * 2.0, hy - hr * 0.8), (hx - hr * 0.85, hy + hr * 0.4)], 10),
                           poly([(hx + hr * 0.9, hy - hr * 0.25), (hx + hr * 2.0, hy - hr * 0.8), (hx + hr * 0.85, hy + hr * 0.4)], 10)), "peach",
             label="Pointy ears")
    t.region("bell", circle(hx + hr * 1.6, hy - hr * 2.4, 34), "yellow", label="Hat bell")
    return t


def pixie():
    t = Template("pixie", "Pixie", CAT)
    t.region("flower", union(*[circle(500 + 170 * math.cos(math.radians(a)), 800 + 70 * math.sin(math.radians(a)), 90) for a in range(0, 360, 60)]), "pink",
             label="Flower")
    t.region("flower_middle", ellipse(500, 800, 130, 60), "yellow")
    _wings(t, 500, 480, 260, 160, "skyblue", angle=25)
    k = kid(t, 500, 790, 0.85, top="purple", bottom="purple", shoes="pink", arms="up", hair="orange", hair_style="bun", skirt=True)
    x, y = k["right_hand"]
    t.region("sparkles", union(star(x + 40, y - 60, 50, 20, n=4), star(160, 200, 40, 16, n=4), star(860, 220, 40, 16, n=4)), "yellow", label="Sparkles")
    return t


def baby_dragon():
    t = Template("baby_dragon", "Baby Dragon", CAT)
    _dragon(t, 460, 560, 1.0)
    t.region("ground", rect(-20, 860, 1040, 180), "lightgreen")
    t.region("smoke", union(circle(780, 300, 50), circle(850, 240, 40), circle(900, 180, 30)), "white", label="Smoke puffs")
    return t


def unicorn_foal():
    t = Template("unicorn_foal", "Baby Unicorn", CAT)
    t.region("grass", wave_strip(-10, 1010, 820, 1010, 14, 3), "lightgreen")
    t.region("legs", union(*[rect(x, 640, 56, 260, 26) for x in (360, 440, 620, 700)]), "white", label="Legs")
    t.region("tail", union(*[lens((760, 560), a, 220, 70) for a in (20, 50, 80)]), "pink", label="Tail")
    t.region("body", ellipse(540, 600, 230, 130), "white", label="Body")
    t.region("neck", band([(400, 560), (330, 400)], 110), "white", label="Neck")
    t.region("head", ellipse(300, 340, 120, 100), "white", label="Head")
    t.region("mane", union(*[circle(400 + dx, 300 + dy, 50) for dx, dy in [(0, 0), (30, 70), (50, 140), (20, -60)]]), "purple", label="Mane")
    t.region("horn", poly([(280, 250), (330, 250), (300, 80)], 12), "yellow", label="Horn")
    t.region("cheek", circle(260, 380, 30), "pink", label="Cheek")
    t.region("hooves", union(*[rect(x, 860, 56, 40, 10) for x in (360, 440, 620, 700)]), "skyblue", label="Hooves")
    t.eye(280, 330, 15)
    return t


def jackalope():
    t = Template("jackalope", "Jackalope", CAT)
    t.region("ground", wave_strip(-10, 1010, 820, 1010, 14, 3), "yellow")
    t.region("antlers", union(band([(420, 330), (380, 180), (300, 120)], 26), band([(390, 220), (460, 140)], 22), band([(560, 330), (600, 180), (680, 120)], 26),
                              band([(590, 220), (520, 140)], 22)), "brown", label="Antlers")
    t.region("ears", union(lens((450, 360), -120, 200, 70), lens((550, 360), -60, 200, 70)), "orange", label="Ears")
    t.region("body", ellipse(520, 700, 200, 160), "orange", label="Body")
    t.region("feet", union(ellipse(400, 860, 90, 34), ellipse(640, 860, 90, 34)), "orange", label="Feet")
    t.region("tail", circle(720, 720, 50), "white")
    t.region("head", circle(500, 460, 120), "orange", label="Head")
    t.region("muzzle", ellipse(500, 510, 60, 44), "white")
    t.region("nose", ellipse(500, 490, 22, 16).buffer(8), "pink")
    t.eyes(500, 440, 90, 14)
    return t


def cloud_whale():
    t = Template("cloud_whale", "Sky Whale", CAT)
    t.region("clouds", union(wavy(200, 880, 160, 0.08, 9, ry=70), wavy(800, 900, 180, 0.08, 9, ry=70)), "white", label="Clouds")
    t.region("tail", union(lens((800, 460), -40, 200, 90), lens((800, 460), 20, 200, 90)), "skyblue", label="Tail")
    t.region("whale", ellipse(480, 500, 340, 200), "skyblue", label="Whale")
    t.region("belly", ellipse(450, 600, 260, 90).intersection(ellipse(480, 500, 340, 200)), "white", label="Tummy")
    t.region("spout", union(band([(400, 300), (400, 180)], 30), circle(340, 160, 40), circle(460, 160, 40)), "skyblue", label="Water spout")
    t.region("cheek", circle(280, 520, 34), "pink")
    _stars(t, [(120, 140), (880, 160), (660, 120)])
    t.eye(260, 470, 15)
    t.smile(230, 540, 60, 20)
    return t


def rainbow_snail():
    t = Template("rainbow_snail", "Rainbow Snail", CAT)
    t.region("grass", wave_strip(-10, 1010, 820, 1010, 14, 3), "green")
    t.region("body", union(ellipse(500, 790, 360, 60), band([(220, 780), (190, 620)], 90)), "yellow", label="Snail body")
    for i, (r, c) in enumerate([(260, "red"), (200, "orange"), (140, "yellow"), (80, "green")]):
        ring = circle(560, 560, r).difference(circle(560, 560, r - 60)) if r > 80 else circle(560, 560, r)
        t.region(f"shell_{i + 1}", ring, c, label=f"Shell ring {i + 1}")
    t.region("feelers", union(band([(170, 560), (130, 440)], 18), band([(220, 560), (240, 440)], 18), circle(130, 430, 30), circle(240, 430, 30)), "yellow",
             label="Feelers")
    t.eye(180, 600, 13)
    t.smile(190, 650, 40, 14)
    return t


def moon_cat():
    t = Template("moon_cat", "Moon Cat", CAT)
    t.region("sky", rect(-20, -20, 1040, 1040), "darkblue", label="Night sky")
    t.region("moon", circle(500, 540, 330).difference(circle(640, 440, 280)), "yellow", label="Moon")
    t.region("cat", union(ellipse(560, 300, 140, 90), circle(440, 240, 80), poly([(380, 190), (390, 120), (430, 170)], 6), poly([(460, 170), (500, 110), (510, 180)], 6)),
             "purple", label="Sleepy cat")
    t.region("tail", band([(680, 300), (760, 380), (720, 460)], 34), "purple", label="Cat tail")
    _stars(t, [(140, 140), (860, 820), (820, 160), (180, 860)], 44)
    t.sleepy_eye(420, 240, 30)
    t.sleepy_eye(470, 240, 30)
    return t


def winged_kitten():
    t = Template("winged_kitten", "Winged Kitten", CAT)
    t.region("clouds", union(wavy(220, 860, 170, 0.08, 9, ry=70), wavy(780, 880, 160, 0.08, 9, ry=60)), "white", label="Clouds")
    _wings(t, 500, 520, 300, 150, "white", angle=25)
    t.region("tail", band([(620, 640), (760, 600), (800, 500)], 40), "orange", label="Tail")
    t.region("body", ellipse(500, 640, 150, 120), "orange", label="Body")
    t.region("ears", union(poly([(380, 330), (400, 200), (460, 300)], 10), poly([(540, 300), (600, 200), (620, 330)], 10)), "orange", label="Ears")
    t.region("head", circle(500, 400, 130), "orange", label="Head")
    t.region("muzzle", ellipse(500, 450, 60, 40), "white")
    t.region("nose", poly([(456, 414), (544, 414), (500, 470)], 8), "pink")
    t.eyes(500, 380, 100, 16)
    return t


def tooth_fairy():
    t = Template("tooth_fairy", "Tooth Fairy", CAT)
    t.region("night", rect(-20, -20, 1040, 1040), "darkblue", label="Night sky")
    t.region("moon", circle(820, 160, 80), "yellow")
    _wings(t, 400, 480, 240, 140, "skyblue", angle=25)
    k = kid(t, 400, 860, 0.8, top="pink", shoes="pink", arms="up", hair="brown", hair_style="bun", skirt=True)
    x, y = k["right_hand"]
    t.region("wand_star", star(x + 30, y - 70, 60), "yellow", label="Wand star")
    t.region("tooth", union(rect(700, 640, 160, 140, 40), rect(700, 740, 60, 120, 26), rect(800, 740, 60, 120, 26)), "white", label="Little tooth")
    t.eye(750, 700, 10)
    t.eye(810, 700, 10)
    return t


def merpup():
    t = Template("merpup", "Mer-puppy", CAT)
    t.region("sea", rect(-20, -20, 1040, 1040), "skyblue", label="Sea")
    t.region("bubbles", union(circle(820, 200, 50), circle(880, 320, 34), circle(760, 360, 26)), "white", label="Bubbles")
    t.region("tail", union(band([(500, 600), (600, 780), (720, 840)], 120), lens((720, 840), -20, 180, 120), lens((720, 840), 40, 180, 120)), "teal",
             label="Fish tail")
    t.region("body", ellipse(460, 560, 150, 130), "brown", label="Puppy body")
    t.region("ears", union(ellipse(320, 380, 50, 100), ellipse(560, 380, 50, 100)), "brown", label="Floppy ears")
    t.region("head", circle(440, 360, 120), "yellow", label="Head")
    t.region("nose", ellipse(440, 400, 30, 22), "black")
    t.region("shell", union(*[lens((600, 520), a, 90, 34) for a in (-150, -120, -90, -60, -30)]), "pink", label="Shell")
    t.eyes(440, 340, 90, 14)
    return t


def dragon_egg():
    t = Template("dragon_egg", "Dragon Egg", CAT)
    t.region("nest", union(ellipse(500, 860, 380, 110), *[ellipse(500 + dx, 800, 70, 24) for dx in (-280, -140, 140, 280)]), "brown", label="Nest")
    egg = ellipse(500, 560, 260, 330)
    t.region("egg_bottom", egg.intersection(poly([(200, 1000), (200, 620), (300, 560), (400, 640), (500, 560), (600, 640), (700, 560), (800, 620), (800, 1000)])),
             "purple", label="Egg")
    t.region("spots", union(circle(400, 760, 44), circle(600, 720, 50), circle(520, 840, 36)), "pink", label="Egg spots")
    t.region("dragon", ellipse(500, 460, 170, 140), "green", label="Peeking dragon")
    t.region("horns", union(lens((430, 340), -110, 100, 40), lens((570, 340), -70, 100, 40)), "orange", label="Horns")
    t.region("shell_top", ellipse(500, 250, 160, 70).intersection(rect(300, 160, 400, 110)), "purple", label="Shell hat")
    t.eyes(500, 440, 110, 16)
    t.smile(500, 500, 60, 20)
    return t


def sea_pony():
    t = Template("sea_pony", "Sea Pony", CAT)
    t.region("sea", rect(-20, -20, 1040, 1040), "skyblue", label="Sea")
    t.region("seaweed", union(band([(120, 1040), (80, 860), (140, 700), (100, 560)], 50), band([(900, 1040), (940, 860), (880, 700)], 50)), "green", label="Seaweed")
    t.region("tail", band([(520, 640), (600, 820), (520, 900), (460, 840)], 70), "teal", label="Curly tail")
    t.region("fins", union(lens((620, 500), 30, 180, 80), lens((540, 680), 120, 140, 60)), "pink", label="Fins")
    t.region("body", union(ellipse(500, 500, 140, 200), band([(440, 340), (380, 260)], 130)), "yellow", label="Sea pony")
    t.region("mane", union(*[circle(470 + dx, 260 + dy, 40) for dx, dy in [(0, 0), (40, 60), (60, 130)]]), "purple", label="Mane")
    t.region("snout", ellipse(290, 290, 80, 50), "yellow", label="Snout")
    t.eye(370, 250, 14)
    return t


def flying_pig():
    t = Template("flying_pig", "Flying Pig", CAT)
    t.region("clouds", union(wavy(220, 860, 170, 0.08, 9, ry=70), wavy(800, 200, 140, 0.08, 9, ry=60)), "white", label="Clouds")
    _wings(t, 520, 430, 260, 150, "white", angle=30)
    t.region("legs", union(*[rect(x, 600, 50, 130, 20) for x in (380, 450, 580, 650)]), "pink", label="Legs")
    t.region("tail", band([(740, 520), (800, 480), (790, 540), (840, 520)], 20), "pink", label="Curly tail")
    t.region("body", ellipse(520, 540, 230, 150), "pink", label="Pig")
    t.region("ears", union(poly([(260, 380), (300, 300), (340, 390)], 10), poly([(380, 380), (430, 300), (450, 400)], 10)), "pink", label="Ears")
    t.region("snout", ellipse(260, 520, 60, 50), "pink", label="Snout")
    t.eye(330, 450, 14)
    t.dot(245, 520, 10)
    t.dot(280, 520, 10)
    return t


def mushroom_sprite():
    t = Template("mushroom_sprite", "Mushroom Sprite", CAT)
    t.region("grass", wave_strip(-10, 1010, 820, 1010, 14, 3), "green")
    t.region("cap", ellipse(500, 420, 320, 220).intersection(rect(160, 180, 680, 260)), "red", label="Mushroom cap")
    t.region("spots", union(circle(360, 320, 46), circle(520, 260, 50), circle(660, 340, 46)), "white", label="Spots")
    t.region("stalk", rect(370, 420, 260, 420, 80), "white", label="Body")
    t.region("arms", union(band([(380, 600), (280, 520)], 40), band([(620, 600), (720, 520)], 40)), "white", label="Arms")
    t.region("cheeks", union(circle(430, 580, 26), circle(570, 580, 26)), "pink")
    t.region("leaf", lens((740, 520), -60, 200, 80), "lightgreen", label="Leaf umbrella")
    t.eyes(500, 540, 90, 14)
    t.smile(500, 590, 50, 18)
    return t


def lake_monster():
    t = Template("lake_monster", "Friendly Lake Monster", CAT)
    t.region("hills", wavy(500, 640, 600, 0.03, 4, ry=260).intersection(rect(-20, 300, 1040, 340)), "green", label="Hills")
    t.region("lake", rect(-20, 620, 1040, 420), "blue", label="Lake")
    t.region("humps", union(ellipse(560, 700, 100, 90).intersection(rect(440, 600, 240, 100)), ellipse(780, 700, 90, 80).intersection(rect(680, 600, 200, 100))),
             "teal", label="Humps")
    t.region("neck", band([(300, 700), (280, 480), (360, 340)], 100), "teal", label="Long neck")
    t.region("head", ellipse(400, 320, 120, 80), "teal", label="Head")
    t.region("spikes", union(*[poly([(x - 30, y), (x + 30, y), (x, y - 50)], 8) for x, y in [(240, 520), (230, 440), (270, 380)]]), "orange", label="Spikes")
    t.region("ripples", union(*[ellipse(x, 780, 90, 18) for x in (200, 680)]), "skyblue", label="Ripples")
    t.eye(420, 300, 14)
    t.smile(460, 340, 50, 16)
    return t


def friendly_giant():
    t = Template("friendly_giant", "Friendly Giant", CAT)
    t.region("hills", wave_strip(-10, 1010, 860, 1010, 14, 3), "green")
    t.region("house", union(rect(780, 760, 140, 120), poly([(760, 770), (850, 690), (940, 770)])), "red", label="Tiny house")
    t.region("tree", union(circle(120, 760, 70), rect(105, 800, 30, 80)), "lightgreen", label="Tiny tree")
    kid(t, 460, 990, 1.55, top="orange", bottom="brown", shoes="black", arms="wave", hair="brown", hair_style="short")
    return t


def wizard_owl():
    t = Template("wizard_owl", "Wizard Owl", CAT)
    t.region("branch", band([(-20, 840), (500, 820), (1020, 860)], 60), "brown")
    t.region("owl", ellipse(500, 600, 220, 260), "brown", label="Owl")
    t.region("belly", ellipse(500, 680, 140, 170), "yellow", label="Tummy")
    t.region("hat", poly([(300, 400), (700, 400), (500, 60)], 30), "purple", label="Wizard hat")
    t.region("hat_stars", union(star(480, 260, 46), star(560, 340, 34)), "yellow", label="Hat stars")
    t.region("face", union(circle(430, 480, 80), circle(570, 480, 80)), "white", label="Owl face")
    t.region("beak", poly([(470, 520), (530, 520), (500, 580)], 8), "orange")
    t.region("book", rect(620, 680, 220, 140, 14), "red", label="Spell book")
    t.eye(430, 480, 22)
    t.eye(570, 480, 22)
    return t


def centaur():
    t = Template("centaur", "Centaur", CAT)
    t.region("grass", wave_strip(-10, 1010, 860, 1010, 14, 3), "lightgreen")
    t.region("legs", union(*[rect(x, 640, 56, 280, 26) for x in (380, 460, 660, 740)]), "brown", label="Horse legs")
    t.region("tail", union(lens((800, 560), 30, 220, 80), lens((800, 560), 70, 200, 70)), "black", label="Tail")
    t.region("horse_body", ellipse(580, 600, 260, 140), "brown", label="Horse body")
    t.region("shirt", rect(320, 340, 180, 280, 60), "green", label="Shirt")
    t.region("arms", union(band([(340, 400), (240, 300), (220, 200)], 54), band([(480, 400), (580, 460)], 54)), "peach", label="Arms")
    t.region("head", circle(410, 260, 90), "peach", label="Head")
    t.region("hair", circle(410, 250, 100).intersection(rect(300, 140, 220, 80)), "black", label="Hair")
    t.region("hooves", union(*[rect(x, 880, 56, 40, 10) for x in (380, 460, 660, 740)]), "grey", label="Hooves")
    t.eyes(410, 260, 60, 11)
    t.smile(410, 300, 40, 14)
    return t


def cloud_sheep():
    t = Template("cloud_sheep", "Cloud Sheep", CAT)
    _stars(t, [(140, 140), (860, 160), (820, 820)], 44)
    t.region("rainbow", annulus(500, 980, 480, 430).intersection(rect(0, 0, 1000, 980)), "pink", label="Rainbow")
    t.region("legs", union(*[rect(x, 700, 44, 120, 20) for x in (380, 450, 560, 630)]), "grey", label="Legs")
    t.region("wool", union(*[circle(500 + dx, 560 + dy, 110) for dx, dy in [(-130, 0), (130, 0), (0, -80), (0, 70), (-70, 60), (70, 60), (-70, -60), (70, -60)]]),
             "white", label="Cloudy wool")
    t.region("face", ellipse(500, 560, 100, 110), "grey", label="Face")
    t.region("ears", union(ellipse(380, 500, 50, 24), ellipse(620, 500, 50, 24)), "grey", label="Ears")
    t.sleepy_eye(460, 550, 30)
    t.sleepy_eye(540, 550, 30)
    t.smile(500, 600, 40, 14)
    return t


def baby_kraken():
    t = Template("baby_kraken", "Baby Kraken", CAT)
    t.region("sea", rect(-20, -20, 1040, 1040), "blue", label="Sea")
    t.region("arms", union(*[band([(500 + dx, 560), (500 + dx * 1.6, 760), (500 + dx * 2.2, 860)], 60) for dx in (-160, -60, 60, 160)]), "purple",
             label="Wiggly arms")
    t.region("head", ellipse(500, 400, 250, 270), "purple", label="Kraken")
    t.region("spots", union(circle(380, 260, 40), circle(620, 280, 34), circle(500, 200, 30)), "pink", label="Spots")
    t.region("cheeks", union(circle(380, 470, 34), circle(620, 470, 34)), "pink")
    t.region("boat", poly([(700, 120), (960, 120), (920, 190), (740, 190)], 16), "yellow", label="Toy boat")
    t.region("bubbles", union(circle(180, 200, 46), circle(130, 330, 30)), "white", label="Bubbles")
    t.eyes(500, 420, 140, 22)
    t.smile(500, 490, 70, 22)
    return t


def star_bunny():
    t = Template("star_bunny", "Star Bunny", CAT)
    t.region("night", rect(-20, -20, 1040, 1040), "darkblue", label="Night sky")
    t.region("star", star(500, 560, 380, 190), "yellow", label="Big star")
    t.region("ears", union(ellipse(440, 260, 40, 110), ellipse(560, 260, 40, 110)), "white", label="Ears")
    t.region("bunny", union(circle(500, 420, 100), ellipse(500, 600, 120, 140)), "white", label="Bunny")
    t.region("ear_inside", union(ellipse(440, 260, 18, 70), ellipse(560, 260, 18, 70)).buffer(6), "pink", label="Inside ears")
    t.region("little_stars", union(star(140, 160, 46), star(860, 160, 46), star(160, 860, 40), star(860, 880, 40)), "yellow", label="Little stars")
    t.eyes(500, 410, 70, 12)
    t.smile(500, 450, 40, 14)
    return t


def fairy_ring():
    t = Template("fairy_ring", "Fairy Ring", CAT)
    t.region("grass", rect(-20, 400, 1040, 640), "green")
    t.region("moon", circle(820, 160, 80), "yellow")
    for i, a in enumerate(range(0, 360, 60)):
        x = 500 + 340 * math.cos(math.radians(a))
        y = 700 + 160 * math.sin(math.radians(a))
        t.region(f"mush_{i + 1}", union(ellipse(x, y - 40, 70, 50).intersection(rect(x - 80, y - 100, 160, 64)), rect(x - 20, y - 50, 40, 70, 14)),
                 ["red", "orange", "pink", "red", "orange", "pink"][i], label=f"Mushroom {i + 1}")
    t.region("fireflies", union(*[circle(x, y, 26).buffer(6) for x, y in [(300, 300), (500, 220), (680, 330), (500, 600)]]), "yellow", label="Fireflies")
    return t


def sleeping_dragon():
    t = Template("sleeping_dragon", "Sleepy Dragon", CAT)
    t.region("cave", rect(-20, -20, 1040, 1040), "grey", label="Cave")
    t.region("gold", union(*[ellipse(x, 900, 70, 30) for x in (180, 320, 680, 820)]), "yellow", label="Gold coins")
    _dragon(t, 480, 540, 1.0, body="purple", belly="pink", wing="skyblue", spikes="yellow", sleepy=True)
    t.region("zzz", union(circle(760, 240, 40), circle(840, 160, 54)), "white", label="Dream bubbles")
    return t


def gnome_home():
    t = Template("gnome_home", "Gnome Home", CAT)
    t.region("grass", wave_strip(-10, 1010, 820, 1010, 14, 3), "green")
    t.region("cap", ellipse(500, 400, 380, 260).intersection(rect(100, 120, 800, 290)), "red", label="Mushroom roof")
    t.region("spots", union(circle(320, 300, 50), circle(500, 210, 54), circle(680, 300, 50)), "white", label="Spots")
    t.region("house", rect(300, 400, 400, 440, 30), "white", label="Mushroom house")
    t.region("door", union(rect(440, 640, 120, 200), circle(500, 640, 60)), "brown")
    t.region("windows", union(circle(370, 520, 50), circle(630, 520, 50)), "yellow")
    t.region("path", poly([(440, 840), (560, 840), (640, 1020), (360, 1020)], 10), "grey", label="Path")
    t.region("flowers", union(*[circle(x, 820, 34) for x in (200, 800)]), "pink")
    return t


def dragon_rider():
    t = Template("dragon_rider", "Dragon Ride", CAT)
    t.region("clouds", union(wavy(180, 860, 160, 0.08, 9, ry=70), wavy(820, 820, 170, 0.08, 9, ry=70)), "white", label="Clouds")
    t.region("sun", circle(860, 140, 70), "yellow")
    t.region("wing", union(lens((600, 540), -70, 380, 170), lens((600, 540), -40, 320, 130)), "orange", label="Wing")
    t.region("tail", band([(700, 600), (860, 640), (940, 560)], 60), "green", label="Tail")
    t.region("body", ellipse(540, 600, 220, 110), "green", label="Dragon")
    t.region("neck", band([(360, 580), (260, 420)], 90), "green", label="Neck")
    t.region("head", ellipse(230, 380, 110, 80), "green", label="Dragon head")
    t.region("rider", rect(470, 360, 110, 170, 40), "blue", label="Rider")
    t.region("rider_head", circle(525, 310, 60), "peach", label="Rider face")
    t.region("helmet", circle(525, 300, 70).intersection(rect(450, 220, 150, 70)), "red", label="Helmet")
    t.eye(220, 360, 14)
    t.eyes(525, 315, 40, 8)
    return t


TEMPLATES = [
    phoenix, griffin, gnome_friend, friendly_yeti, forest_elf, pixie, baby_dragon, unicorn_foal, jackalope, cloud_whale, rainbow_snail, moon_cat,
    winged_kitten, tooth_fairy, merpup, dragon_egg, sea_pony, flying_pig, mushroom_sprite, lake_monster, friendly_giant, wizard_owl, centaur,
    cloud_sheep, baby_kraken, star_bunny, fairy_ring, sleeping_dragon, gnome_home, dragon_rider,
]
