"""Bird Friends: garden, pet and wild birds from around the world."""

from lib import Template, annulus, band, circle, ellipse, lens, poly, rect, union
from sketches.kit import wave_strip, wavy
from sketches.people import kid

CAT = "bird_friends"


def _branch(t, y=760, colour="brown"):
    t.region("branch", band([(-20, y + 20), (400, y), (1020, y + 30)], 60), colour)
    t.region("leaves", union(lens((820, y + 20), -60, 160, 70), lens((880, y + 25), -20, 150, 60), lens((160, y + 20), -120, 150, 60)), "green")


def bird(t, cx=500, cy=520, s=1.0, body="brown", belly="peach", wing=None, head=None, beak="orange", beak_kind="cone", tail="fan",
         tail_colour=None, crest=None, crest_colour=None, cheek=None, cap=None, legs=True, mask=None):
    """A friendly side-view bird facing left; returns the head centre."""
    wing = wing or body
    head = head or body
    tail_colour = tail_colour or wing
    hx, hy, hr = cx - 140 * s, cy - 100 * s, 95 * s
    if legs:
        for dx in (-30, 40):
            t.line([(cx + dx * s, cy + 100 * s), (cx + dx * s - 10 * s, cy + 210 * s)], 12, smooth=False)
            t.line([(cx + dx * s - 50 * s, cy + 215 * s), (cx + dx * s + 30 * s, cy + 215 * s)], 12, smooth=False)
    tails = {
        "fan": lambda: poly([(cx + 120 * s, cy - 10 * s), (cx + 330 * s, cy - 120 * s), (cx + 350 * s, cy + 40 * s), (cx + 130 * s, cy + 60 * s)], 30 * s),
        "short": lambda: poly([(cx + 120 * s, cy - 20 * s), (cx + 260 * s, cy - 80 * s), (cx + 270 * s, cy + 30 * s), (cx + 120 * s, cy + 50 * s)], 20 * s),
        "up": lambda: poly([(cx + 110 * s, cy), (cx + 200 * s, cy - 250 * s), (cx + 270 * s, cy - 230 * s), (cx + 160 * s, cy + 40 * s)], 30 * s),
        "long": lambda: poly([(cx + 120 * s, cy - 10 * s), (cx + 470 * s, cy + 60 * s), (cx + 460 * s, cy + 120 * s), (cx + 120 * s, cy + 60 * s)], 20 * s),
        "fork": lambda: union(lens((cx + 120 * s, cy), -15, 330 * s, 70 * s), lens((cx + 120 * s, cy + 20 * s), 20, 330 * s, 70 * s)),
    }
    t.region("tail", tails[tail](), tail_colour)
    t.region("body", ellipse(cx, cy, 170 * s, 125 * s, -10), body)
    if belly:
        t.region("belly", ellipse(cx - 40 * s, cy + 40 * s, 120 * s, 85 * s, -10).intersection(ellipse(cx, cy, 170 * s, 125 * s, -10)), belly)
    t.region("wing", ellipse(cx + 40 * s, cy - 10 * s, 120 * s, 70 * s, -15), wing)
    if crest:
        shapes = {
            "spike": lambda: poly([(hx - 30 * s, hy - 70 * s), (hx + 20 * s, hy - 210 * s), (hx + 70 * s, hy - 50 * s)], 14 * s),
            "fan": lambda: union(*[lens((hx + 10 * s, hy - 60 * s), a, 150 * s, 40 * s) for a in (-120, -95, -70, -45)]),
            "curl": lambda: band([(hx, hy - 80 * s), (hx + 40 * s, hy - 180 * s), (hx + 110 * s, hy - 170 * s)], 40 * s),
        }
        t.region("crest", shapes[crest](), crest_colour or head)
    t.region("head", circle(hx, hy, hr), head)
    if cap:
        t.region("cap", circle(hx, hy, hr).intersection(rect(hx - hr, hy - hr, 2 * hr, hr * 0.75)), cap)
    if mask:
        t.region("mask", ellipse(hx - 10 * s, hy + 5 * s, 80 * s, 34 * s), mask)
    if cheek:
        t.region("cheek", circle(hx + 15 * s, hy + 35 * s, 34 * s), cheek)
    beaks = {
        "cone": lambda: poly([(hx - 80 * s, hy - 15 * s), (hx - 170 * s, hy + 15 * s), (hx - 80 * s, hy + 35 * s)], 10 * s),
        "hook": lambda: union(ellipse(hx - 95 * s, hy + 20 * s, 40 * s, 45 * s)),
        "long": lambda: poly([(hx - 80 * s, hy - 10 * s), (hx - 300 * s, hy + 30 * s), (hx - 80 * s, hy + 35 * s)], 10 * s),
        "curve": lambda: band([(hx - 85 * s, hy + 10 * s), (hx - 190 * s, hy + 50 * s), (hx - 250 * s, hy + 130 * s)], 30 * s),
        "big": lambda: poly([(hx - 70 * s, hy - 30 * s), (hx - 230 * s, hy + 10 * s), (hx - 70 * s, hy + 50 * s)], 14 * s),
    }
    t.region("beak", beaks[beak_kind](), beak)
    t.eye(hx - 30 * s, hy - 10 * s, 15 * s)
    return hx, hy


def sparrow():
    t = Template("sparrow", "Sparrow", CAT)
    _branch(t)
    bird(t, body="brown", belly="peach", wing="orange", head="brown", cap="grey", beak="black", tail="short")
    return t


def blue_tit():
    t = Template("blue_tit", "Blue Tit", CAT)
    _branch(t)
    bird(t, body="lightgreen", belly="yellow", wing="blue", head="white", cap="blue", beak="black", tail="short", tail_colour="blue")
    return t


def cardinal():
    t = Template("cardinal", "Cardinal", CAT)
    t.region("snow", wave_strip(-10, 1010, 860, 1010, 10, 4), "white")
    _branch(t, 740)
    bird(t, body="red", belly=None, wing="red", head="red", crest="spike", beak="orange", mask="black", tail="fan")
    return t


def goldfinch():
    t = Template("goldfinch", "Goldfinch", CAT)
    t.region("thistle", union(circle(160, 170, 70), poly([(110, 200), (210, 200), (160, 300)], 10)), "purple")
    _branch(t)
    bird(t, body="peach", belly="white", wing="black", head="white", mask="red", beak="peach", tail="fork", tail_colour="black")
    return t


def bluebird():
    t = Template("bluebird", "Bluebird", CAT)
    t.region("sky", rect(-20, -20, 1040, 680), "skyblue")
    _branch(t)
    bird(t, body="blue", belly="orange", wing="darkblue", head="blue", beak="black", tail="short")
    return t


def kookaburra():
    t = Template("kookaburra", "Kookaburra", CAT)
    _branch(t)
    bird(t, s=1.05, body="brown", belly="white", wing="brown", head="white", cap="brown", mask="brown", beak="grey", beak_kind="big", tail="fan",
         tail_colour="orange")
    return t


def pelican():
    t = Template("pelican", "Pelican", CAT)
    t.region("sea", wave_strip(-10, 1010, 760, 1010, 14, 5), "blue")
    t.region("post", rect(580, 640, 90, 380, 16), "brown")
    t.region("body", ellipse(620, 520, 200, 140, -10), "white")
    t.region("wing", ellipse(670, 500, 150, 80, -10), "grey")
    t.region("neck", band([(500, 470), (430, 330), (440, 220)], 80), "white")
    t.region("head", circle(440, 210, 80), "white")
    t.region("pouch", poly([(390, 230), (110, 270), (200, 360), (380, 300)], 30), "orange", label="Beak pouch")
    t.region("beak_top", poly([(380, 200), (90, 250), (380, 240)], 10), "yellow", label="Beak")
    t.region("fish", union(ellipse(240, 300, 50, 26), poly([(280, 300), (310, 280), (310, 320)])), "skyblue")
    t.eye(440, 190, 14)
    return t


def magpie():
    t = Template("magpie", "Magpie", CAT)
    t.region("grass", rect(-20, 800, 1040, 220), "green")
    bird(t, body="black", belly="white", wing="blue", head="black", beak="black", tail="long", tail_colour="black")
    t.region("coin", circle(220, 760, 50), "yellow", label="Shiny button")
    return t


def wren():
    t = Template("wren", "Wren", CAT)
    t.region("ivy", union(*[lens((x, y), a, 160, 90) for x, y, a in [(150, 300, -30), (850, 250, -150), (900, 600, 180), (120, 650, 0)]]), "green")
    _branch(t)
    bird(t, s=0.95, body="brown", belly="peach", wing="orange", head="brown", beak="black", tail="up")
    return t


def budgie():
    t = Template("budgie", "Budgie", CAT)
    t.region("cage", annulus(500, 500, 460, 430), "grey", label="Cage ring")
    t.region("swing", rect(200, 760, 600, 40, 16), "brown", label="Perch")
    bird(t, cy=540, body="lightgreen", belly="yellow", wing="green", head="yellow", beak="grey", beak_kind="hook", tail="long", tail_colour="blue",
         cheek="blue", legs=True)
    return t


def lovebirds():
    t = Template("lovebirds", "Lovebirds", CAT)
    t.region("branch", band([(-20, 760), (500, 730), (1020, 760)], 60), "brown")
    t.region("heart", union(circle(470, 200, 60), circle(530, 200, 60), poly([(412, 220), (588, 220), (500, 320)], 10)), "red")
    for i, (x, colour, flip) in enumerate([(300, "green", 1), (700, "lightgreen", -1)]):
        k = i + 1
        t.region(f"body_{k}", ellipse(x, 600, 120, 140), colour, label=f"Bird {k} body")
        t.region(f"face_{k}", circle(x + flip * 40, 460, 85), "orange", label=f"Bird {k} face")
        t.region(f"beak_{k}", ellipse(x + flip * 120, 480, 34, 40), "red", label=f"Bird {k} beak")
        t.region(f"wing_{k}", ellipse(x - flip * 40, 620, 70, 100), "blue" if k == 1 else "teal", label=f"Bird {k} wing")
        t.eye(x + flip * 60, 450, 13)
    return t


def cockatiel():
    t = Template("cockatiel", "Cockatiel", CAT)
    _branch(t)
    bird(t, body="grey", belly="white", wing="white", head="yellow", crest="curl", crest_colour="yellow", cheek="orange", beak="grey",
         beak_kind="hook", tail="long", tail_colour="grey")
    return t


def canary():
    t = Template("canary", "Canary", CAT)
    t.region("note", union(circle(180, 260, 50), rect(212, 120, 22, 150)), "black", label="Music note")
    _branch(t)
    bird(t, body="yellow", belly="white", wing="yellow", head="yellow", beak="orange", tail="short")
    return t


def dove():
    t = Template("dove", "Dove", CAT)
    t.region("sky", rect(-20, -20, 1040, 1040), "skyblue")
    t.region("cloud", wavy(780, 820, 180, 0.07, 9, ry=80), "white")
    t.region("wing_back", lens((520, 480), -70, 380, 160), "white", label="Back wing")
    t.region("body", ellipse(500, 520, 220, 110), "white")
    t.region("tail", poly([(680, 520), (880, 440), (880, 620)], 20), "white")
    t.region("wing_front", lens((480, 500), -110, 380, 160), "white", label="Front wing")
    t.region("head", circle(300, 460, 80), "white")
    t.region("beak", poly([(240, 438), (145, 470), (240, 502)], 8), "orange")
    t.region("leaf", union(lens((170, 480), 120, 140, 50), lens((160, 500), 150, 120, 44)), "green", label="Olive leaves")
    t.eye(290, 445, 13)
    return t


def swallow():
    t = Template("swallow", "Swallow", CAT)
    t.region("sky", rect(-20, -20, 1040, 1040), "skyblue")
    t.region("sun", circle(830, 180, 90), "yellow")
    t.region("wing_top", lens((520, 480), -150, 420, 110), "darkblue", label="Top wing")
    t.region("tail", union(lens((620, 500), 20, 340, 60), lens((620, 520), 50, 320, 60)), "darkblue")
    t.region("body", ellipse(480, 510, 180, 80, 10), "darkblue")
    t.region("belly", ellipse(450, 550, 140, 40, 10), "white")
    t.region("wing_bottom", lens((460, 520), 140, 380, 100), "blue", label="Bottom wing")
    t.region("face", circle(330, 470, 70), "red")
    t.region("cap", circle(330, 470, 70).intersection(rect(260, 390, 140, 50)), "darkblue")
    t.region("beak", poly([(270, 460), (220, 475), (270, 490)], 6).buffer(8), "black")
    t.eye(320, 460, 12)
    return t


def pheasant():
    t = Template("pheasant", "Pheasant", CAT)
    t.region("field", rect(-20, 760, 1040, 260), "yellow")
    bird(t, body="orange", belly="brown", wing="brown", head="green", mask="red", beak="yellow", tail="long", tail_colour="brown")
    return t


def quail():
    t = Template("quail", "Quail", CAT)
    t.region("grass", rect(-20, 800, 1040, 220), "lightgreen")
    bird(t, body="brown", belly="peach", wing="grey", head="brown", crest="curl", crest_colour="black", mask="white", beak="black", tail="short")
    for x in (200, 300, 780):
        t.region(f"chick_{x}", union(circle(x, 780, 50), circle(x - 40, 740, 30)), "yellow", label="Chick")
    return t


def emu():
    t = Template("emu", "Emu", CAT)
    t.region("ground", rect(-20, 880, 1040, 140), "orange")
    t.region("legs", union(rect(500, 620, 40, 280, 14), rect(600, 620, 40, 280, 14)), "grey")
    t.region("body", wavy(580, 520, 220, 0.06, 16, ry=170), "brown")
    t.region("neck", band([(460, 460), (380, 300), (390, 170)], 70), "blue")
    t.region("head", circle(390, 160, 70), "grey")
    t.region("beak", poly([(335, 135), (225, 170), (335, 205)], 10), "black")
    t.region("bush", wavy(850, 820, 120, 0.08, 9, ry=70), "green")
    t.region("sun", circle(140, 140, 80), "yellow")
    t.eye(380, 145, 13)
    return t


def scarlet_ibis():
    t = Template("scarlet_ibis", "Scarlet Ibis", CAT)
    t.region("water", wave_strip(-10, 1010, 820, 1010, 12, 5), "skyblue")
    t.line([(560, 620), (560, 860)], 12, smooth=False)
    t.line([(620, 620), (640, 860)], 12, smooth=False)
    t.region("body", ellipse(600, 520, 190, 120, -10), "red")
    t.region("wing", ellipse(640, 500, 140, 70, -15), "pink")
    t.region("neck", band([(470, 480), (400, 360), (420, 250)], 60), "red")
    t.region("head", circle(420, 240, 65), "red")
    t.region("beak", band([(360, 240), (260, 290), (200, 380)], 28), "pink")
    t.region("lily", circle(180, 880, 80), "green")
    t.eye(410, 225, 12)
    return t


def hoopoe():
    t = Template("hoopoe", "Hoopoe", CAT)
    t.region("ground", rect(-20, 820, 1040, 200), "lightgreen")
    bird(t, body="orange", belly="peach", wing="black", head="orange", crest="fan", crest_colour="orange", beak="black", beak_kind="curve",
         tail="short", tail_colour="black")
    return t


def bee_eater():
    t = Template("bee_eater", "Bee-eater", CAT)
    _branch(t)
    bird(t, body="teal", belly="skyblue", wing="green", head="orange", mask="black", cheek="yellow", beak="black", beak_kind="long",
         tail="long", tail_colour="green")
    t.region("bee", union(ellipse(200, 260, 50, 34), lens((200, 240), -60, 70, 30), lens((200, 240), -120, 70, 30)), "yellow", label="Bee")
    return t


def oriole():
    t = Template("oriole", "Oriole", CAT)
    t.region("orange_slice", circle(820, 400, 100), "orange", label="Orange slice")
    _branch(t)
    bird(t, body="orange", belly="yellow", wing="black", head="black", beak="grey", tail="fan", tail_colour="black")
    return t


def albatross():
    t = Template("albatross", "Albatross", CAT)
    t.region("sea", wave_strip(-10, 1010, 760, 1010, 16, 6), "blue")
    t.region("wing_left", lens((480, 420), 195, 470, 90), "black", label="Left wing")
    t.region("wing_right", lens((520, 420), -15, 470, 90), "black", label="Right wing")
    t.region("body", ellipse(500, 440, 160, 70), "white")
    t.region("head", circle(380, 410, 60), "white")
    t.region("beak", poly([(335, 395), (215, 430), (335, 458)], 8), "yellow")
    t.region("tail", poly([(640, 430), (720, 400), (720, 470)], 10), "grey")
    t.region("cloud", wavy(200, 160, 120, 0.08, 9, ry=55), "white")
    t.eye(370, 400, 11)
    return t


def blackbird():
    t = Template("blackbird", "Blackbird", CAT)
    t.region("grass", rect(-20, 800, 1040, 220), "green")
    bird(t, body="black", belly=None, wing="black", head="black", beak="orange", tail="fan")
    t.region("worm", band([(150, 820), (220, 790), (290, 830), (350, 800)], 34), "pink")
    return t


def starling():
    t = Template("starling", "Starling", CAT)
    _branch(t)
    bird(t, body="purple", belly="green", wing="darkblue", head="purple", beak="yellow", tail="short")
    for x, y in [(400, 500), (480, 560), (560, 480), (620, 560), (450, 620)]:
        t.dot(x, y, 9, "#FFFFFF")
    return t


def mandarin_duck():
    t = Template("mandarin_duck", "Mandarin Duck", CAT)
    t.region("water", wave_strip(-10, 1010, 640, 1010, 14, 5), "skyblue")
    t.region("body", ellipse(540, 600, 240, 120), "orange")
    t.region("sail", poly([(560, 520), (650, 400), (700, 540)], 20), "orange", label="Wing sail")
    t.region("chest", ellipse(380, 600, 90, 100), "purple")
    t.region("wing", ellipse(600, 600, 140, 60), "brown")
    t.region("head", circle(330, 430, 100), "green")
    t.region("face", ellipse(320, 450, 70, 50), "white", label="Face stripe")
    t.region("beak", ellipse(220, 460, 50, 24), "red")
    t.eye(300, 440, 13)
    return t


def lyrebird():
    t = Template("lyrebird", "Lyrebird", CAT)
    t.region("ground", rect(-20, 860, 1040, 160), "brown")
    t.region("tail", union(*[lens((560, 620), a, 420, 60) for a in (-120, -100, -80, -60, -40)]), "orange", label="Tail feathers")
    t.region("tail_edges", union(band([(560, 620), (430, 360), (300, 280), (260, 380)], 40), band([(560, 620), (760, 360), (880, 280), (920, 380)], 40)),
             "brown", label="Tail edges")
    t.region("body", ellipse(500, 680, 140, 110), "brown")
    t.region("head", circle(390, 590, 70), "brown")
    t.region("beak", poly([(330, 585), (270, 600), (330, 615)], 6).buffer(8), "black")
    t.eye(385, 580, 12)
    t.line([(470, 780), (460, 870)], 12, smooth=False)
    t.line([(530, 780), (540, 870)], 12, smooth=False)
    return t


def dancing_crane():
    t = Template("dancing_crane", "Dancing Crane", CAT)
    t.region("snow", rect(-20, 860, 1040, 160), "white")
    t.region("sun", circle(820, 180, 100), "red")
    t.line([(480, 620), (440, 860)], 12, smooth=False)
    t.line([(540, 620), (600, 860)], 12, smooth=False)
    t.region("wing_left", lens((480, 480), 200, 380, 140), "white", label="Left wing")
    t.region("wing_right", lens((540, 480), -40, 380, 140), "white", label="Right wing")
    t.region("tail", union(lens((560, 560), 30, 160, 70), lens((560, 570), 60, 150, 60)), "black")
    t.region("body", ellipse(510, 540, 140, 90), "white")
    t.region("neck", band([(440, 490), (380, 360), (400, 220)], 50), "black")
    t.region("head", circle(400, 200, 55), "white")
    t.region("crown", circle(400, 200, 55).intersection(rect(340, 140, 120, 45)), "red")
    t.region("beak", poly([(355, 188), (235, 225), (355, 242)], 8), "yellow")
    t.eye(390, 195, 11)
    return t


def bird_feeder():
    t = Template("bird_feeder", "Bird Feeder", CAT)
    t.region("roof", poly([(260, 300), (500, 140), (740, 300)], 20), "red")
    t.region("feeder", rect(320, 290, 360, 360, 20), "skyblue", label="Seed box")
    t.region("seeds", rect(340, 470, 320, 160, 14), "yellow")
    t.region("tray", rect(240, 640, 520, 50, 20), "brown")
    t.region("pole", rect(470, 690, 60, 330, 14), "brown", label="Pole")
    t.line([(500, 40), (500, 150)], 10, smooth=False)
    for i, (x, c) in enumerate([(300, "red"), (700, "blue")]):
        t.region(f"bird_{i + 1}", union(ellipse(x, 600, 70, 50), circle(x + (-60 if i == 0 else 60), 560, 40)), c, label=f"Bird {i + 1}")
        t.eye(x + (-70 if i == 0 else 70), 550, 9)
    return t


def birdwatching():
    t = Template("birdwatching", "Birdwatching", CAT)
    t.region("hill", wave_strip(-10, 1010, 800, 1010, 20, 2), "green")
    t.region("tree", union(circle(820, 300, 150), rect(800, 400, 40, 420)), "lightgreen")
    t.region("bird", union(ellipse(820, 260, 50, 34), circle(780, 240, 26)), "red", label="Little bird")
    k = kid(t, 350, 930, 1.0, top="orange", bottom="brown", shoes="black", arms="hold", hair="black", hair_style="curly")
    hx, hy = k["head"]
    t.region("binoculars", union(rect(hx - 70, hy - 10, 60, 90, 20), rect(hx + 10, hy - 10, 60, 90, 20), rect(hx - 20, hy + 20, 40, 30)), "black",
             label="Binoculars")
    return t


TEMPLATES = [
    sparrow, blue_tit, cardinal, goldfinch, bluebird, kookaburra, pelican, magpie, wren, budgie, lovebirds, cockatiel, canary, dove,
    swallow, pheasant, quail, emu, scarlet_ibis, hoopoe, bee_eater, oriole, albatross, blackbird, starling, mandarin_duck, lyrebird,
    dancing_crane, bird_feeder, birdwatching,
]
