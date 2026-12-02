"""Desert & Savanna: sunny sands, wide grasslands and the animals that live there."""

import math

from lib import Template, band, circle, ellipse, lens, poly, rect, star, union
from sketches.kit import rotated, wave_strip, wavy

CAT = "desert_savanna"


def _sand(t, y=760, colour="yellow"):
    t.region("sand", wave_strip(-10, 1010, y, 1010, 16, 3), colour)


def _sun(t, x=860, y=140, r=80):
    t.region("sun", circle(x, y, r), "orange" if r > 100 else "yellow")


def _acacia(t, cx, base, s=1.0, name="tree"):
    t.region(f"{name}_trunk", union(band([(cx, base), (cx, base - 260 * s), (cx - 80 * s, base - 360 * s)], 34 * s),
                                    band([(cx, base - 220 * s), (cx + 90 * s, base - 350 * s)], 28 * s)), "brown", label="Trunk")
    t.region(f"{name}_top", ellipse(cx, base - 390 * s, 230 * s, 70 * s), "green", label="Tree top")


def _beast(t, cx, cy, s, body, legs=None, head=None, prefix="", leg_len=200, neck=None):
    """A friendly four-legged animal facing left. Returns the head centre."""
    legs = legs or body
    head = head or body
    t.region(f"{prefix}legs", union(*[rect(cx + dx * s, cy + 40 * s, 44 * s, leg_len * s, 18 * s) for dx in (-170, -100, 70, 130)]), legs, label="Legs")
    t.region(f"{prefix}body", ellipse(cx, cy, 230 * s, 120 * s), body, label="Body")
    hx, hy = cx - 230 * s, cy - (neck or 90) * s
    t.region(f"{prefix}head", ellipse(hx, hy, 90 * s, 80 * s), head, label="Head")
    return hx, hy


def meerkat():
    t = Template("meerkat", "Meerkat", CAT)
    _sun(t)
    _sand(t, 800)
    t.region("mound", ellipse(500, 860, 300, 110), "orange", label="Sand mound")
    t.region("hole", ellipse(500, 830, 130, 40), "brown", label="Burrow")
    t.region("body", union(ellipse(500, 600, 110, 230), rect(400, 600, 200, 230, 60)), "brown", label="Meerkat")
    t.region("belly", ellipse(500, 650, 60, 150), "yellow", label="Tummy")
    t.region("head", ellipse(500, 330, 90, 80), "brown")
    t.region("eye_patches", union(ellipse(465, 320, 28, 22), ellipse(535, 320, 28, 22)), "black", label="Eye patches")
    t.region("paws", union(ellipse(440, 480, 30, 50), ellipse(560, 480, 30, 50)), "brown", label="Paws")
    t.region("nose", ellipse(500, 380, 22, 16).buffer(6), "black")
    t.eye(465, 318, 9)
    t.eye(535, 318, 9)
    return t


def warthog():
    t = Template("warthog", "Warthog", CAT)
    _sun(t)
    _sand(t, 780, "lightgreen")
    t.region("tail", band([(730, 520), (840, 400), (890, 430)], 40), "grey")
    hx, hy = _beast(t, 520, 560, 1.0, "grey", leg_len=180, neck=20)
    t.region("mane", lens((380, 450), 0, 260, 50), "brown", label="Mane")
    t.region("snout", rect(hx - 150, hy - 20, 110, 90, 30), "pink", label="Snout")
    t.region("tusks", union(lens((hx - 110, hy - 10), -120, 90, 30), lens((hx - 60, hy - 10), -110, 80, 30)), "white", label="Tusks")
    t.region("ears", lens((hx + 10, hy - 70), -60, 90, 50), "grey", label="Ear")
    t.eye(hx - 20, hy - 20, 11)
    return t


def gazelle():
    t = Template("gazelle", "Gazelle", CAT)
    _sun(t, 150, 140)
    _sand(t, 820, "lightgreen")
    t.region("legs", union(*[band([(x, 600), (x + d, 900)], 30) for x, d in [(420, -20), (480, 10), (640, 10), (700, 40)]]), "orange", label="Legs")
    t.region("tail", band([(740, 520), (790, 580)], 34), "black")
    t.region("body", ellipse(560, 540, 200, 100), "orange", label="Body")
    t.region("neck", band([(420, 510), (360, 340)], 80), "orange", label="Neck")
    t.region("horns", union(band([(330, 250), (300, 140), (330, 70)], 22), band([(380, 250), (380, 140), (420, 80)], 22)), "black", label="Horns")
    t.region("ears", union(lens((320, 280), -150, 90, 40), lens((400, 280), -30, 90, 40)), "orange", label="Ears")
    t.region("head", ellipse(340, 320, 70, 60), "orange", label="Head")
    t.region("nose", ellipse(290, 350, 26, 20), "black")
    t.eye(345, 305, 11)
    return t


def wildebeest():
    t = Template("wildebeest", "Wildebeest", CAT)
    _sun(t)
    _sand(t, 800, "yellow")
    t.region("tail", band([(760, 500), (820, 620)], 24), "black")
    hx, hy = _beast(t, 540, 560, 1.0, "grey", head="grey", neck=40, leg_len=200)
    t.region("mane", lens((380, 430), -10, 220, 60), "black", label="Mane")
    t.region("beard", lens((hx + 20, hy + 90), 90, 120, 50), "black", label="Beard")
    t.region("horns", union(band([(hx - 30, hy - 60), (hx - 100, hy - 120), (hx - 70, hy - 170)], 26),
                            band([(hx + 30, hy - 60), (hx + 100, hy - 120), (hx + 80, hy - 170)], 26)), "white", label="Horns")
    t.region("muzzle", ellipse(hx - 40, hy + 40, 60, 40), "black", label="Nose")
    t.eye(hx, hy - 10, 11)
    return t


def fennec_fox():
    t = Template("fennec_fox", "Fennec Fox", CAT)
    t.region("night", rect(-20, -20, 1040, 700), "darkblue", label="Evening sky")
    t.region("stars", union(*[star(x, y, 50) for x, y in [(130, 140), (860, 120), (760, 300)]]), "yellow")
    _sand(t, 620, "yellow")
    t.region("tail", lens((640, 860), -10, 300, 110), "orange", label="Fluffy tail")
    t.region("tail_tip", ellipse(910, 810, 50, 40), "white", label="Tail tip")
    t.region("body", ellipse(520, 800, 190, 130), "orange")
    t.region("ears", union(lens((420, 480), -125, 300, 150), lens((580, 480), -55, 300, 150)), "orange", label="Big ears")
    t.region("ear_inside", union(lens((415, 470), -125, 220, 80), lens((585, 470), -55, 220, 80)), "pink", label="Inner ears")
    t.region("head", ellipse(500, 560, 150, 120), "orange", label="Head")
    t.region("muzzle", ellipse(500, 620, 80, 50), "white")
    t.region("nose", ellipse(500, 598, 34, 24), "black")
    t.eye(440, 540, 13)
    t.eye(560, 540, 13)
    return t


def desert_tortoise():
    t = Template("desert_tortoise", "Desert Tortoise", CAT)
    _sun(t)
    _sand(t, 760)
    t.region("legs", union(*[rect(x, 740, 70, 110, 30) for x in (300, 420, 580, 680)]), "grey", label="Legs")
    t.region("head", union(ellipse(200, 680, 90, 70), rect(220, 650, 120, 70, 30)), "grey", label="Head")
    shell = ellipse(500, 680, 260, 200).intersection(rect(240, 460, 520, 300))
    t.region("shell", shell, "brown", label="Shell")
    t.region("rim", rect(230, 730, 540, 50, 24), "orange", label="Shell rim")
    t.region("plates", union(*[poly([(x - 60, y - 34), (x, y - 70), (x + 60, y - 34), (x + 60, y + 34), (x, y + 70), (x - 60, y + 34)], 10)
                               for x, y in [(400, 620), (520, 560), (620, 650)]]), "yellow", label="Shell patches")
    t.region("flower", union(*[circle(860 + dx, 700 + dy, 30) for dx, dy in [(-30, 0), (30, 0), (0, -30), (0, 30)]]), "pink", label="Desert flower")
    t.eye(180, 665, 11)
    return t


def oasis():
    t = Template("oasis", "Oasis", CAT)
    _sun(t)
    _sand(t, 560)
    t.region("pool", ellipse(500, 820, 360, 120), "skyblue", label="Water pool")
    for i, (x, lean) in enumerate([(240, -1), (760, 1)]):
        t.region(f"trunk_{i + 1}", band([(x, 760), (x + lean * 30, 520), (x + lean * 90, 300)], 40), "brown", label=f"Palm trunk {i + 1}")
        tx = x + lean * 90
        t.region(f"leaves_{i + 1}", union(*[lens((tx, 300), a, 230, 70) for a in (-170, -130, -50, -10, -90)]), "green", label=f"Palm leaves {i + 1}")
    t.region("dates", union(circle(330, 330, 24).buffer(8), circle(670, 330, 24).buffer(8)), "orange", label="Dates")
    t.region("duck", union(ellipse(500, 820, 60, 34), circle(470, 780, 28)), "white", label="Duck")
    return t


def sand_dunes():
    t = Template("sand_dunes", "Sand Dunes", CAT)
    _sun(t, 760, 220, 130)
    t.region("dune_back", wavy(300, 1200, 800, 0.04, 3, ry=640), "orange", label="Back dune")
    t.region("dune_front", wave_strip(-10, 1010, 720, 1010, 70, 1.5), "yellow", label="Front dune")
    t.region("ripples", union(*[band([(x, y), (x + 120, y - 20), (x + 240, y)], 14) for x, y in [(100, 840), (560, 860), (320, 940)]]).buffer(12), "orange",
             label="Sand ripples")
    t.region("bird", union(lens((240, 300), -20, 120, 40), lens((330, 300), 200, 120, 40)), "brown", label="Bird")
    return t


def baobab_tree():
    t = Template("baobab_tree", "Baobab Tree", CAT)
    _sun(t, 150, 140)
    _sand(t, 820, "lightgreen")
    t.region("trunk", poly([(380, 860), (360, 400), (420, 300), (580, 300), (640, 400), (620, 860)], 50), "brown")
    t.region("branches", union(band([(420, 320), (300, 200), (220, 220)], 40), band([(500, 310), (500, 160)], 40), band([(580, 320), (700, 200), (780, 220)], 40)),
             "brown", label="Branches")
    t.region("leaves", union(circle(220, 200, 80), circle(500, 140, 90), circle(780, 200, 80)), "green")
    t.region("hole", ellipse(500, 600, 50, 80), "black", label="Tree hole")
    t.region("bird", union(circle(500, 520, 34), lens((520, 520), 20, 70, 26)), "yellow", label="Little bird")
    t.region("grass", union(*[lens((x, 860), a, 100, 26) for x in (200, 800) for a in (-120, -90, -60)]), "green", label="Grass")
    return t


def acacia_tree():
    t = Template("acacia_tree", "Acacia Tree", CAT)
    _sun(t, 760, 260, 130)
    _sand(t, 780, "yellow")
    _acacia(t, 420, 820, 1.4, "tree")
    t.region("giraffe_neck", band([(820, 800), (800, 520), (760, 400)], 50), "yellow", label="Giraffe neck")
    t.region("giraffe_head", ellipse(740, 380, 60, 40), "yellow", label="Giraffe head")
    t.region("spots", union(circle(810, 650, 22), circle(800, 540, 20)), "brown", label="Giraffe spots")
    t.eye(740, 370, 9)
    return t


def termite_mound():
    t = Template("termite_mound", "Termite Mound", CAT)
    _sun(t)
    _sand(t, 820)
    t.region("mound", (poly([(260, 880), (380, 300), (460, 200), (520, 320), (560, 260), (620, 400), (740, 880)], 40)), "orange", label="Termite tower")
    t.region("holes", union(ellipse(460, 560, 30, 40), ellipse(560, 700, 30, 40), ellipse(420, 760, 26, 34)), "brown", label="Holes")
    t.region("aardvark_nose", union(ellipse(860, 780, 140, 90), rect(700, 760, 160, 50, 24)), "pink", label="Sniffing aardvark")
    t.region("ears", lens((900, 690), -70, 120, 50), "pink", label="Ear")
    t.eye(850, 760, 11)
    return t


def jackrabbit():
    t = Template("jackrabbit", "Jackrabbit", CAT)
    _sun(t, 150, 140)
    _sand(t, 800)
    t.region("cactus", union(rect(780, 400, 90, 440, 44), rect(700, 520, 60, 160, 30), rect(700, 620, 120, 50, 20), rect(900, 460, 60, 160, 30),
                             rect(850, 560, 100, 50, 20)), "green", label="Cactus")
    t.region("ears", union(lens((380, 470), -100, 300, 70), lens((440, 470), -75, 300, 70)), "brown", label="Long ears")
    t.region("ear_inside", union(lens((376, 440), -100, 220, 34), lens((446, 440), -75, 220, 34)), "pink", label="Inside ears")
    t.region("body", ellipse(480, 700, 180, 130), "brown")
    t.region("feet", union(ellipse(380, 830, 90, 30), ellipse(560, 830, 90, 30)), "brown", label="Feet")
    t.region("tail", circle(660, 700, 40), "white")
    t.region("head", ellipse(400, 520, 100, 90), "brown", label="Head")
    t.region("nose", circle(320, 540, 16).buffer(8), "pink")
    t.eye(380, 500, 12)
    return t


def roadrunner():
    t = Template("roadrunner", "Roadrunner", CAT)
    _sun(t)
    _sand(t, 820)
    t.region("dust", union(circle(840, 800, 50), circle(920, 760, 40), circle(900, 840, 34)), "white", label="Dust clouds")
    t.region("tail", lens((680, 440), -20, 320, 70), "blue", label="Tail")
    t.region("legs", union(band([(460, 620), (380, 820)], 22), band([(520, 620), (620, 820)], 22)), "orange")
    t.region("body", ellipse(500, 520, 180, 110), "brown")
    t.region("belly", ellipse(460, 580, 110, 50), "white", label="Tummy")
    t.region("crest", union(lens((360, 260), -110, 140, 40), lens((380, 260), -80, 130, 40)), "blue", label="Crest")
    t.region("head", circle(340, 360, 80), "brown", label="Head")
    t.region("beak", poly([(280, 350), (130, 380), (280, 400)], 10), "grey")
    t.region("eye_patch", circle(340, 340, 30), "orange", label="Eye patch")
    t.eye(340, 340, 12)
    return t


def aardvark():
    t = Template("aardvark", "Aardvark", CAT)
    t.region("night", rect(-20, -20, 1040, 760), "darkblue", label="Night sky")
    t.region("moon", circle(820, 160, 80), "yellow")
    _sand(t, 760, "orange")
    t.region("tail", band([(760, 640), (900, 760)], 40), "pink")
    hx, hy = _beast(t, 560, 620, 0.9, "pink", neck=10, leg_len=160)
    t.region("snout", rect(hx - 230, hy - 10, 200, 70, 30), "pink", label="Long snout")
    t.region("ears", union(lens((hx + 20, hy - 100), -80, 180, 60), lens((hx + 60, hy - 100), -50, 180, 60)), "pink", label="Ears")
    t.region("ants", union(*[ellipse(x, 900, 24, 14) for x in (140, 220, 300)]), "black", label="Ants")
    t.eye(hx, hy - 10, 11)
    return t


def safari_jeep():
    t = Template("safari_jeep", "Safari Jeep", CAT)
    _sun(t, 150, 140)
    _sand(t, 800)
    t.region("roof", rect(260, 260, 480, 40, 16), "green", label="Roof")
    t.region("poles", union(rect(290, 300, 24, 160), rect(690, 300, 24, 160)), "black")
    t.region("body", union(rect(160, 460, 700, 220, 30), rect(160, 400, 220, 80, 20)), "green", label="Jeep")
    t.region("window", rect(200, 410, 140, 60, 10), "skyblue")
    t.region("stripes", union(*[rect(420 + k * 120, 500, 60, 140, 10) for k in range(3)]), "yellow", label="Stripes")
    t.region("wheels", union(circle(300, 700, 80), circle(720, 700, 80)), "black")
    t.region("spare", circle(880, 560, 60), "black", label="Spare wheel")
    t.region("explorer", circle(520, 400, 50), "peach", label="Explorer")
    t.region("explorer_hat", union(ellipse(520, 360, 80, 20), circle(520, 350, 40).intersection(rect(480, 300, 80, 50))), "yellow", label="Hat")
    t.eyes(520, 400, 36, 7)
    return t


def safari_hat():
    t = Template("safari_hat", "Safari Hat", CAT)
    t.region("brim", ellipse(500, 640, 400, 110), "yellow", label="Brim")
    t.region("crown", ellipse(500, 460, 240, 220).intersection(rect(260, 240, 480, 400)), "yellow", label="Hat top")
    t.region("band", rect(260, 540, 480, 70, 10).intersection(ellipse(500, 460, 260, 240)), "brown", label="Hat band")
    t.region("feather", lens((700, 440), -60, 260, 70), "red")
    t.region("binoculars", union(circle(380, 860, 70), circle(560, 860, 70), rect(420, 830, 100, 40)), "black")
    t.region("lenses", union(circle(380, 860, 36), circle(560, 860, 36)), "skyblue")
    return t


def watering_hole():
    t = Template("watering_hole", "Watering Hole", CAT)
    _sun(t)
    _sand(t, 600, "yellow")
    t.region("water", ellipse(500, 820, 440, 150), "skyblue", label="Water")
    t.region("elephant", union(ellipse(240, 600, 160, 120), circle(120, 520, 90), band([(70, 560), (60, 700), (110, 760)], 46)), "grey", label="Elephant")
    t.region("ear", ellipse(170, 520, 60, 80), "grey", label="Elephant ear")
    t.region("zebra", union(ellipse(800, 560, 130, 70), *[rect(x, 580, 34, 160, 14) for x in (700, 750, 840, 880)],
                            band([(700, 540), (640, 680)], 60), ellipse(630, 710, 44, 60)), "white", label="Zebra")
    t.region("stripes", union(*[rect(x, 500, 30, 110, 12) for x in (760, 830, 890)]), "black", label="Zebra stripes")
    t.region("bird", union(ellipse(500, 300, 60, 30), circle(450, 280, 24)), "pink", label="Flying bird")
    t.eye(100, 500, 10)
    return t


def savanna_sunset():
    t = Template("savanna_sunset", "Savanna Sunset", CAT)
    t.region("sky", rect(-20, -20, 1040, 700), "orange", label="Sunset sky")
    t.region("sun", circle(500, 560, 220), "yellow", label="Big sun")
    t.region("band_1", rect(-20, 200, 1040, 60, 30).difference(circle(500, 560, 220)), "pink", label="Cloud stripe")
    t.region("ground", rect(-20, 680, 1040, 360), "brown")
    _acacia(t, 260, 720, 1.0, "tree")
    t.region("giraffe", union(ellipse(800, 600, 90, 50), *[rect(x, 610, 22, 100, 8) for x in (730, 770, 830, 860)], band([(740, 590), (700, 420)], 34),
                              ellipse(684, 410, 44, 26)), "black", label="Giraffe")
    t.region("birds", union(lens((600, 240), -20, 90, 30), lens((660, 240), 200, 90, 30)), "black", label="Birds")
    return t


def prickly_pear():
    t = Template("prickly_pear", "Prickly Pear", CAT)
    _sun(t, 150, 140)
    _sand(t, 820)
    pads = [(500, 640, 140, 200, 0), (330, 420, 100, 150, -30), (670, 420, 100, 150, 30), (500, 300, 90, 130, 0)]
    for i, (x, y, rx, ry, a) in enumerate(pads):
        t.region(f"pad_{i + 1}", rotated(ellipse(x, y, rx, ry), a, (x, y)), "green", label=f"Cactus pad {i + 1}")
    t.region("fruit", union(ellipse(260, 300, 40, 50), ellipse(740, 300, 40, 50), ellipse(500, 160, 40, 50)), "pink", label="Fruit")
    t.region("flower", union(*[circle(560 + dx, 200 + dy, 26) for dx, dy in [(-24, 0), (24, 0), (0, -24), (0, 24)]]), "yellow", label="Flower")
    t.region("pot", poly([(340, 820), (660, 820), (620, 960), (380, 960)], 16), "orange", label="Pot")
    return t


def tumbleweed():
    t = Template("tumbleweed", "Tumbleweed", CAT)
    _sun(t)
    _sand(t, 780)
    t.region("weed", circle(420, 640, 180), "brown", label="Tumbleweed")
    t.region("wind", union(band([(640, 520), (900, 520), (950, 470)], 26), band([(640, 640), (940, 640)], 26), band([(640, 760), (900, 760), (940, 810)], 26)),
             "skyblue", label="Wind")
    t.region("rock", ellipse(820, 880, 130, 60), "grey")
    t.region("lizard", union(ellipse(820, 810, 80, 26), circle(740, 800, 24), band([(900, 810), (970, 800)], 18)), "green", label="Lizard")
    for a in range(0, 180, 30):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        t.line([(420 - 160 * c, 640 - 160 * s), (420 + 160 * c, 640 + 160 * s)], 8)
    return t


def desert_flower():
    t = Template("desert_flower", "Desert Bloom", CAT)
    _sand(t, 820)
    _sun(t, 150, 140)
    t.region("cactus", union(rect(400, 360, 200, 520, 100), rect(260, 500, 100, 220, 50), rect(300, 640, 140, 70, 30), rect(640, 440, 100, 220, 50),
                             rect(560, 580, 140, 70, 30)), "green", label="Cactus")
    t.region("flower", union(*[rotated(ellipse(500, 270, 40, 90), a, (500, 340)) for a in (-60, -30, 0, 30, 60)]), "pink", label="Flower")
    t.region("flower_middle", circle(500, 330, 40), "yellow")
    t.region("bud_1", ellipse(310, 470, 36, 50), "red", label="Bud")
    t.region("bud_2", ellipse(690, 410, 36, 50), "orange", label="Bud 2")
    t.region("bee", ellipse(800, 300, 50, 34), "yellow", label="Bee")
    return t


def balloon_safari():
    t = Template("balloon_safari", "Balloon Safari", CAT)
    _sand(t, 780, "yellow")
    _acacia(t, 760, 860, 0.9, "tree")
    t.region("balloon", union(circle(380, 320, 230), poly([(200, 440), (560, 440), (440, 620), (320, 620)], 30)), "red", label="Balloon")
    t.region("stripes", ellipse(380, 360, 70, 260).intersection(circle(380, 320, 230)), "yellow", label="Balloon stripe")
    t.region("basket", rect(310, 680, 140, 110, 16), "brown")
    t.line([(330, 610), (330, 680)], 8, smooth=False)
    t.line([(430, 610), (430, 680)], 8, smooth=False)
    t.region("elephant", union(ellipse(760, 900, 120, 70), circle(660, 860, 60), band([(620, 880), (610, 960)], 34)), "grey", label="Baby elephant")
    t.region("elephant_ear", ellipse(690, 860, 40, 54), "pink", label="Elephant ear")
    t.eye(640, 850, 9)
    _sun(t)
    return t


def camel_caravan():
    t = Template("camel_caravan", "Camel Train", CAT)
    _sun(t, 160, 160, 110)
    _sand(t, 700)
    for i, (x, y, s) in enumerate([(300, 640, 1.0), (720, 560, 0.75)]):
        p = f"camel_{i + 1}_"
        t.region(p + "legs", union(*[rect(x + dx * s, y + 40 * s, 34 * s, 230 * s, 14 * s) for dx in (-120, -60, 60, 110)]), "orange", label="Camel legs")
        t.region(p + "body", union(ellipse(x, y, 170 * s, 90 * s), circle(x - 40 * s, y - 70 * s, 80 * s)), "orange", label=f"Camel {i + 1}")
        t.region(p + "neck", union(band([(x - 140 * s, y), (x - 200 * s, y - 120 * s)], 50 * s), ellipse(x - 230 * s, y - 140 * s, 60 * s, 40 * s)), "orange",
                 label=f"Camel {i + 1} head")
        t.region(p + "rug", rect(x - 100 * s, y - 60 * s, 140 * s, 80 * s, 16 * s), "red" if i == 0 else "purple", label=f"Saddle rug {i + 1}")
        t.eye(x - 230 * s, y - 150 * s, 9)
    return t


def dung_beetle():
    t = Template("dung_beetle", "Rolling Beetle", CAT)
    _sun(t)
    _sand(t, 760)
    t.region("ball", circle(360, 640, 180), "brown", label="Ball")
    t.region("legs", union(band([(560, 640), (490, 560)], 32), band([(600, 690), (560, 790)], 32), band([(680, 690), (730, 790)], 32),
                           band([(540, 600), (510, 490)], 32)), "black", label="Legs")
    t.region("body", ellipse(640, 620, 110, 80), "green", label="Beetle")
    t.region("head", circle(550, 590, 50), "green")
    t.line([(640, 545), (640, 695)], 9, smooth=False)
    t.eye(540, 580, 10)
    return t


def weaver_nest():
    t = Template("weaver_nest", "Weaver Bird Nest", CAT)
    t.region("branch", band([(-20, 200), (400, 240), (1020, 180)], 40), "brown")
    t.region("leaves", union(lens((200, 200), -60, 140, 50), lens((760, 190), -120, 140, 50)), "green")
    t.region("nest", union(ellipse(480, 470, 160, 200), band([(480, 270), (480, 230)], 30)), "yellow", label="Nest")
    t.region("door", ellipse(480, 640, 60, 50), "black", label="Door")
    t.region("bird", union(ellipse(760, 520, 90, 60), circle(690, 470, 48)), "yellow", label="Weaver bird")
    t.region("mask", circle(690, 470, 32), "black", label="Face mask")
    t.region("beak", poly([(650, 460), (590, 476), (650, 492)], 6).buffer(6), "grey")
    t.region("wing", lens((780, 520), 0, 140, 50), "green")
    t.region("grass", union(*[lens((x, 960), a, 120, 30) for x in (200, 500, 800) for a in (-120, -90, -60)]), "green", label="Grass")
    return t


def leopard():
    t = Template("leopard", "Leopard", CAT)
    t.region("branch", band([(-20, 640), (500, 600), (1020, 660)], 70), "brown")
    t.region("leaves", union(circle(120, 400, 110), circle(880, 380, 120)), "green")
    t.region("tail", band([(700, 620), (760, 780), (720, 900)], 40), "yellow")
    t.region("body", ellipse(560, 540, 220, 90), "yellow", label="Leopard")
    t.region("legs", union(band([(400, 580), (380, 700)], 44), band([(700, 580), (720, 700)], 44)), "yellow", label="Dangling legs")
    t.region("head", circle(330, 480, 100), "yellow", label="Head")
    t.region("ears", union(circle(260, 400, 34), circle(400, 400, 34)), "yellow", label="Ears")
    t.region("spots", union(*[circle(x, y, 28) for x, y in [(500, 500), (580, 550), (660, 490), (720, 570)]]), "black", label="Spots")
    t.region("muzzle", ellipse(330, 520, 50, 34), "white")
    t.sleepy_eye(290, 470, 20)
    t.sleepy_eye(370, 470, 20)
    return t


def secretary_bird():
    t = Template("secretary_bird", "Secretary Bird", CAT)
    _sun(t)
    _sand(t, 860, "yellow")
    t.region("legs", union(band([(460, 600), (430, 900)], 26), band([(540, 600), (580, 900)], 26)), "orange", label="Long legs")
    t.region("body", ellipse(520, 480, 150, 130), "grey", label="Body")
    t.region("wings", lens((580, 500), 20, 260, 100), "black", label="Wings")
    t.region("crest", union(*[lens((380, 230), a, 140, 30) for a in (160, 190, 210)]), "black", label="Crest")
    t.region("head", circle(400, 260, 60), "grey", label="Head")
    t.region("face", circle(390, 260, 34), "orange", label="Orange face")
    t.region("beak", poly([(350, 270), (290, 300), (360, 300)], 6).buffer(6), "grey")
    t.eye(395, 255, 11)
    return t


def mongoose():
    t = Template("mongoose", "Mongoose", CAT)
    _sun(t, 150, 140)
    _sand(t, 800)
    t.region("rock", ellipse(700, 820, 240, 120), "grey")
    t.region("tail", band([(560, 700), (760, 640), (880, 700)], 50), "brown")
    t.region("body", ellipse(460, 600, 110, 200), "brown", label="Mongoose")
    t.region("head", ellipse(420, 380, 90, 70), "brown", label="Head")
    t.region("nose", ellipse(340, 400, 24, 18).buffer(6), "pink")
    t.region("ears", union(circle(400, 320, 26), circle(470, 330, 26)), "brown", label="Ears")
    t.region("bands", union(*[rect(380, y, 160, 26, 10) for y in (560, 640, 720)]).intersection(ellipse(460, 600, 110, 200)), "black",
             label="Stripes")
    t.eye(400, 370, 11)
    return t


def buffalo():
    t = Template("buffalo", "Buffalo", CAT)
    _sun(t)
    _sand(t, 800, "lightgreen")
    t.region("tail", band([(770, 500), (850, 650)], 38), "black")
    hx, hy = _beast(t, 560, 560, 1.05, "brown", neck=10, leg_len=180)
    t.region("horns", union(band([(hx - 20, hy - 70), (hx - 160, hy - 60), (hx - 180, hy - 140)], 40),
                            band([(hx + 20, hy - 70), (hx + 160, hy - 60), (hx + 180, hy - 140)], 40)), "grey", label="Horns")
    t.region("muzzle", ellipse(hx, hy + 50, 60, 40), "grey", label="Nose")
    t.region("bird", union(ellipse(560, 400, 50, 30), circle(520, 380, 24)), "yellow", label="Oxpecker bird")
    t.eye(hx - 30, hy - 10, 10)
    t.eye(hx + 30, hy - 10, 10)
    return t


def desert_camp():
    t = Template("desert_camp", "Desert Camp", CAT)
    t.region("night", rect(-20, -20, 1040, 680), "darkblue", label="Night sky")
    t.region("moon", circle(820, 140, 70).difference(circle(850, 120, 60)), "yellow")
    t.region("stars", union(*[star(x, y, 46) for x, y in [(140, 120), (360, 220), (560, 100), (680, 300)]]), "yellow", label="Stars")
    _sand(t, 640, "orange")
    t.region("tent", poly([(140, 820), (380, 460), (620, 820)], 20), "red")
    t.region("door", poly([(330, 820), (380, 620), (430, 820)], 10), "yellow", label="Tent door")
    t.region("logs", union(rotated(rect(680, 820, 200, 40, 16), 15, (780, 840)), rotated(rect(680, 820, 200, 40, 16), -15, (780, 840))), "brown")
    t.region("fire", union(lens((780, 730), -90, 200, 100), lens((740, 760), -110, 130, 60), lens((820, 760), -70, 130, 60)), "orange", label="Campfire")
    return t


TEMPLATES = [
    meerkat, warthog, gazelle, wildebeest, fennec_fox, desert_tortoise, oasis, sand_dunes, baobab_tree, acacia_tree, termite_mound, jackrabbit,
    roadrunner, aardvark, safari_jeep, safari_hat, watering_hole, savanna_sunset, prickly_pear, tumbleweed, desert_flower, balloon_safari,
    camel_caravan, dung_beetle, weaver_nest, leopard, secretary_bird, mongoose, buffalo, desert_camp,
]
