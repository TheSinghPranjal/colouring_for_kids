"""Healthy Me: washing, eating well, moving, resting and feeling good."""

from lib import Template, annulus, band, circle, ellipse, lens, poly, rect, star, union
from sketches.kit import face, rotated, wave_strip, wavy
from sketches.people import kid

CAT = "healthy_me"


def _heart(cx, cy, s):
    return union(circle(cx - s * 0.5, cy, s * 0.55), circle(cx + s * 0.5, cy, s * 0.55),
                 poly([(cx - s * 1.02, cy + s * 0.2), (cx + s * 1.02, cy + s * 0.2), (cx, cy + s * 1.2)], s * 0.1))


def _bubbles(t, pts, colour="skyblue", name="bubbles"):
    t.region(name, union(*[circle(x, y, r) for x, y, r in pts]), colour, label="Bubbles")


def washing_hands():
    t = Template("washing_hands", "Washing Hands", CAT)
    t.region("wall", rect(-20, -20, 1040, 640), "skyblue")
    t.region("sink", union(rect(160, 600, 680, 120, 30), ellipse(500, 720, 300, 120).intersection(rect(200, 700, 600, 200))), "white")
    t.region("tap", union(rect(470, 340, 60, 140, 20), rect(470, 340, 140, 50, 20)), "grey")
    t.region("water", rect(560, 390, 46, 200, 20), "skyblue", label="Water")
    t.region("hand_left", union(ellipse(470, 600, 90, 60, -20), *[ellipse(400 + k * 25, 545 - k * 6, 18, 48, -20) for k in range(4)]), "peach",
             label="Left hand")
    t.region("hand_right", union(ellipse(650, 600, 90, 60, 20), *[ellipse(600 + k * 25, 545 + k * 6, 18, 48, 20) for k in range(4)]), "peach",
             label="Right hand")
    _bubbles(t, [(380, 470, 40), (450, 420, 30), (720, 450, 36), (760, 380, 26), (300, 400, 26)])
    t.region("soap", rect(200, 520, 140, 80, 30), "pink")
    return t


def brushing_teeth():
    t = Template("brushing_teeth", "Brushing Teeth", CAT)
    t.region("mirror", ellipse(500, 420, 380, 400), "skyblue")
    k = kid(t, 500, 985, 1.15, top="green", hair="black", hair_style="curly", arms="hold", happy=False)
    hx, hy = k["head"]
    t.region("mouth", ellipse(hx - 10, hy + 72, 62, 34), "red", label="Mouth")
    t.region("brush", rotated(union(rect(hx + 20, hy + 55, 260, 30, 14), rect(hx + 20, hy + 40, 70, 26, 8)), -10, (hx, hy + 70)), "blue",
             label="Toothbrush")
    t.region("foam", union(circle(hx - 30, hy + 50, 22), circle(hx + 10, hy + 40, 20), circle(hx - 60, hy + 70, 18)), "white")
    return t


def healthy_plate():
    t = Template("healthy_plate", "Healthy Plate", CAT)
    t.region("mat", rect(40, 120, 920, 760, 60), "yellow", label="Place mat")
    t.region("plate", circle(500, 500, 330), "white")
    t.region("rice", wavy(380, 390, 110, 0.06, 10), "white", label="Rice")
    t.region("broccoli", union(circle(600, 360, 60), circle(660, 410, 56), circle(580, 430, 50), rect(600, 430, 40, 80, 14)), "green")
    t.region("carrots", union(*[rotated(ellipse(390 + k * 50, 620, 20, 70), 20, (390 + k * 50, 620)) for k in range(3)]), "orange")
    t.region("tomato", circle(640, 600, 70), "red")
    t.region("fork", union(rect(110, 260, 34, 480, 14), *[rect(100 + k * 22, 200, 14, 90, 6) for k in range(3)]), "grey")
    t.region("cup", rect(820, 220, 110, 160, 26), "skyblue", label="Water cup")
    return t


def fruit_bowl():
    t = Template("fruit_bowl", "Fruit Bowl", CAT)
    t.region("banana", lens((260, 430), -25, 420, 120), "yellow")
    t.region("grapes", union(*[circle(640 + dx, 360 + dy, 46) for dx, dy in [(0, 0), (-46, 40), (46, 40), (0, 80), (-30, 120), (30, 120)]]),
             "purple")
    t.region("orange", circle(470, 400, 110), "orange")
    t.region("apple", union(circle(330, 470, 90), circle(400, 470, 90)), "red")
    t.region("pear", union(circle(600, 520, 100), circle(600, 420, 60)), "lightgreen")
    t.region("bowl", ellipse(500, 560, 380, 260).intersection(rect(100, 540, 800, 300)), "blue")
    t.region("rim", ellipse(500, 560, 390, 50), "skyblue")
    t.region("table", rect(-20, 840, 1040, 180), "brown")
    return t


def glass_of_water():
    t = Template("glass_of_water", "Glass of Water", CAT)
    t.region("glass", poly([(300, 200), (700, 200), (650, 880), (350, 880)], 30), "white", label="Glass")
    t.region("water", poly([(316, 400), (684, 400), (650, 864), (350, 864)], 24), "skyblue")
    t.region("lemon", union(circle(660, 230, 90)).difference(rect(560, 230, 200, 120)), "yellow", label="Lemon slice")
    t.region("straw", band([(460, 820), (520, 200), (600, 120)], 34), "red")
    _bubbles(t, [(420, 600, 30), (560, 520, 24), (480, 740, 22)], "white")
    t.region("drop", union(circle(160, 640, 60), poly([(108, 616), (212, 616), (160, 520)], 8)), "skyblue", label="Water drop")
    face(t, 500, 640, 1.0)
    return t


def morning_stretch():
    t = Template("morning_stretch", "Morning Stretch", CAT)
    t.region("window", rect(80, 80, 340, 380, 20), "skyblue")
    t.region("sun", circle(250, 260, 90), "yellow")
    t.region("rug", ellipse(560, 920, 400, 70), "purple")
    kid(t, 600, 920, 1.15, top="yellow", bottom="blue", shoes="peach", arms="up", hair="brown", hair_style="bun")
    return t


def tree_pose():
    t = Template("tree_pose", "Tree Pose", CAT)
    t.region("mat", rect(200, 880, 600, 60, 30), "teal", label="Yoga mat")
    t.region("plant", union(ellipse(860, 640, 70, 150), rect(820, 760, 80, 120, 16)), "green")
    kid(t, 500, 900, 1.15, top="pink", bottom="purple", shoes="peach", arms="up", legs="knees", hair="black", hair_style="bun")
    return t


def jogging():
    t = Template("jogging", "Going for a Run", CAT)
    t.region("path", wave_strip(-10, 1010, 860, 1010, 10, 4), "brown")
    t.region("grass", rect(-20, 600, 1040, 270), "green")
    t.region("tree", union(circle(150, 450, 110), rect(130, 520, 40, 200)), "lightgreen")
    kid(t, 560, 900, 1.05, top="orange", bottom="blue", shoes="red", arms="run", legs="run", hair="brown", hair_style="pigtails")
    return t


def bike_ride():
    t = Template("bike_ride", "Bike Ride", CAT)
    t.region("road", rect(-20, 900, 1040, 120), "grey")
    t.region("wheel_back", annulus(260, 790, 130, 100), "black", label="Back wheel")
    t.region("wheel_front", annulus(760, 790, 130, 100), "black", label="Front wheel")
    t.region("frame", band([(260, 790), (430, 610), (650, 610), (760, 790)], 34, smooth=False), "red")
    t.region("bars", band([(650, 610), (680, 480), (760, 470)], 28), "grey")
    k = kid(t, 470, 760, 0.75, top="green", bottom="blue", shoes="yellow", arms="forward", legs="knees", hair_style="none")
    t.region("helmet", circle(k["head"][0], k["head"][1] - 20, 90).intersection(rect(0, 0, 1000, k["head"][1] - 10)), "orange")
    return t


def swimming():
    t = Template("swimming", "Swimming", CAT)
    t.region("pool", rect(-20, -20, 1040, 1040), "skyblue", label="Pool")
    t.region("lane", rect(-20, 200, 1040, 40), "red", label="Lane rope")
    t.region("water_top", wave_strip(-10, 1010, 520, 600, 14, 6), "blue", label="Ripples")
    t.region("arm_up", band([(560, 520), (680, 370), (760, 360)], 60), "peach", label="Arm")
    t.region("head", circle(480, 500, 100), "peach")
    t.region("cap", circle(480, 480, 108).intersection(rect(300, 340, 400, 140)), "yellow", label="Swim cap")
    t.region("goggles", union(circle(440, 510, 34), circle(520, 510, 34)), "green")
    t.region("float", annulus(200, 760, 120, 60), "orange", label="Float ring")
    t.region("splash", union(circle(800, 400, 30), circle(840, 330, 24), circle(760, 320, 22)), "white")
    return t


def skipping():
    t = Template("skipping", "Skipping", CAT)
    t.region("ground", rect(-20, 900, 1040, 120), "green")
    t.region("rope", annulus(500, 560, 420, 395).difference(rect(0, 560, 1000, 500)), "red", label="Rope")
    kid(t, 500, 880, 1.05, top="purple", bottom="pink", shoes="white", arms="out", legs="tiptoe", hair="orange", hair_style="pigtails", skirt=True)
    return t


def sleeping_well():
    t = Template("sleeping_well", "Sleeping Well", CAT)
    t.region("wall", rect(-20, -20, 1040, 620), "darkblue")
    t.region("moon", circle(820, 180, 90).difference(circle(860, 150, 80)), "yellow")
    t.region("stars", union(star(200, 150, 40), star(420, 100, 34), star(600, 220, 30)), "yellow")
    t.region("bed", rect(80, 560, 840, 240, 30), "brown")
    t.region("pillow", ellipse(250, 560, 140, 70), "white")
    t.region("face", circle(260, 520, 80), "peach")
    t.region("blanket", rect(330, 500, 570, 200, 40), "pink")
    t.region("hair", circle(260, 505, 86).intersection(rect(170, 400, 200, 70)), "brown")
    t.region("legs", union(rect(100, 790, 50, 120), rect(850, 790, 50, 120)), "brown", label="Bed legs")
    t.sleepy_eye(230, 530, 36)
    t.sleepy_eye(290, 530, 36)
    return t


def sun_safety():
    t = Template("sun_safety", "Sun Safety", CAT)
    t.region("sun", circle(140, 140, 90), "yellow")
    t.region("sand", rect(-20, 860, 1040, 160), "yellow")
    k = kid(t, 500, 900, 1.05, top="red", bottom="blue", shoes="yellow", arms="hold", hair_style="none")
    hx, hy = k["head"]
    t.region("hat", union(ellipse(hx, hy - 50, 190, 40), ellipse(hx, hy - 90, 110, 80).intersection(rect(hx - 120, hy - 180, 240, 100))), "green",
             label="Sun hat")
    t.region("bottle", rect(760, 620, 110, 220, 30), "orange", label="Sun cream")
    t.region("cap", rect(785, 580, 60, 50, 12), "white", label="Bottle cap")
    t.region("glasses", union(ellipse(hx - 38, hy + 20, 36, 26), ellipse(hx + 38, hy + 20, 36, 26)), "black", label="Sunglasses")
    return t


def tissue_sneeze():
    t = Template("tissue_sneeze", "Catch That Sneeze", CAT)
    t.region("box", rect(620, 620, 300, 200, 20), "skyblue", label="Tissue box")
    t.region("box_tissue", poly([(720, 620), (760, 520), (820, 620)], 16), "white", label="Tissue")
    k = kid(t, 380, 950, 1.05, top="blue", bottom="green", shoes="black", arms="hold", hair="black", hair_style="curly", happy=False)
    hx, hy = k["head"]
    t.region("tissue", union(ellipse(hx, hy + 70, 90, 60)), "white", label="Tissue")
    t.region("bin", poly([(130, 760), (270, 760), (250, 950), (150, 950)], 16), "grey", label="Bin")
    return t


def veggie_basket():
    t = Template("veggie_basket", "Veggie Basket", CAT)
    t.region("leek", band([(300, 520), (220, 120)], 80), "lightgreen")
    t.region("carrot", union(poly([(380, 520), (460, 520), (430, 150)], 20), lens((430, 160), -100, 120, 50)), "orange")
    t.region("cabbage", circle(600, 440, 130), "green")
    t.region("eggplant", ellipse(760, 440, 80, 130, 20), "purple")
    t.region("pepper", union(circle(480, 470, 80)), "red")
    t.region("basket", poly([(120, 500), (880, 500), (800, 880), (200, 880)], 30), "brown")
    t.region("handle", annulus(500, 500, 400, 360).intersection(rect(0, 80, 1000, 420)), "brown")
    for x in range(240, 780, 90):
        t.line([(x, 540), (x + (500 - x) * 0.1, 860)], 8, smooth=False)
    return t


def salad_bowl():
    t = Template("salad_bowl", "Salad Bowl", CAT)
    t.region("lettuce", wavy(500, 420, 300, 0.06, 12, ry=140), "lightgreen")
    for i, (x, y) in enumerate([(380, 380), (560, 340), (650, 440)]):
        t.region(f"tomato_{i + 1}", circle(x, y, 50), "red", label=f"Tomato {i + 1}")
    t.region("cucumber", union(circle(470, 440, 46), circle(300, 460, 44)), "green", label="Cucumber")
    t.region("bowl", ellipse(500, 480, 360, 300).intersection(rect(100, 480, 800, 400)), "orange")
    t.region("spoon", rotated(union(rect(750, 120, 40, 360, 14), ellipse(770, 120, 60, 80)), 20, (770, 300)), "brown")
    return t


def smoothie():
    t = Template("smoothie", "Fruit Smoothie", CAT)
    t.region("glass", poly([(320, 260), (680, 260), (640, 900), (360, 900)], 30), "pink", label="Smoothie")
    t.region("top", ellipse(500, 270, 190, 50), "white", label="Froth")
    t.region("straw", band([(560, 300), (600, 100), (680, 60)], 34), "green")
    t.region("strawberry", union(circle(330, 270, 70), poly([(264, 280), (396, 280), (330, 380)], 20)), "red")
    t.region("orange", circle(680, 260, 80).difference(rect(600, 260, 200, 100)), "orange", label="Orange slice")
    t.region("banana", lens((150, 760), -60, 220, 70), "yellow")
    face(t, 500, 600, 1.1)
    return t


def lunch_box():
    t = Template("lunch_box", "Healthy Lunch", CAT)
    t.region("box", rect(80, 200, 840, 620, 50), "teal", label="Lunch box")
    t.region("sandwich", poly([(140, 280), (460, 280), (140, 600)], 20), "yellow")
    t.region("filling", band([(150, 600), (470, 280)], 30, smooth=False), "green", label="Lettuce")
    t.region("apple", union(circle(620, 360, 80), circle(680, 360, 80)), "red")
    t.region("carrots", union(*[rect(520 + k * 70, 520, 40, 220, 20) for k in range(4)]), "orange", label="Carrot sticks")
    t.region("grapes", union(*[circle(260 + dx, 690 + dy, 40) for dx, dy in [(0, 0), (60, 0), (120, 0), (30, 60), (90, 60)]]), "purple")
    t.region("handle", annulus(500, 200, 140, 100).intersection(rect(300, 40, 400, 160)), "grey")
    return t


def doctor_checkup():
    t = Template("doctor_checkup", "Doctor Check-up", CAT)
    t.region("wall", rect(-20, -20, 1040, 700), "lightgreen")
    t.region("chart", rect(700, 100, 220, 300, 16), "white", label="Height chart")
    k = kid(t, 400, 930, 1.05, top="orange", bottom="blue", shoes="green", arms="down", hair="brown", hair_style="long")
    t.region("bear", union(circle(780, 640, 90), circle(720, 560, 34), circle(840, 560, 34), ellipse(780, 800, 100, 110)), "brown",
             label="Teddy patient")
    t.region("bandage", rotated(rect(730, 760, 110, 40, 14), -20, (785, 780)), "peach", label="Plaster")
    t.region("heart", _heart(k["neck"][0], k["neck"][1] + 120, 40), "red", label="Heart sticker")
    t.eyes(780, 630, 50, 9)
    return t


def happy_heart():
    t = Template("happy_heart", "Happy Heart", CAT)
    t.region("heart", _heart(500, 380, 360), "red")
    t.region("cheek_left", circle(330, 560, 50), "pink", label="Left cheek")
    t.region("cheek_right", circle(670, 560, 50), "pink", label="Right cheek")
    t.region("arm_left", band([(160, 600), (60, 480), (90, 360)], 50), "red", label="Left arm")
    t.region("arm_right", band([(840, 600), (940, 480), (910, 360)], 50), "red", label="Right arm")
    t.region("sparkle", star(500, 120, 60, 24, n=4), "yellow")
    t.eyes(500, 470, 180, 26)
    t.smile(500, 560, 120, 40)
    return t


def strong_muscles():
    t = Template("strong_muscles", "Strong Muscles", CAT)
    t.region("sun", circle(860, 140, 80), "yellow")
    kid(t, 500, 930, 1.15, top="red", bottom="black", shoes="white", arms="flex", hair="black", hair_style="curly")
    return t


def drinking_milk():
    t = Template("drinking_milk", "Glass of Milk", CAT)
    t.region("table", rect(-20, 800, 1040, 220), "brown")
    t.region("glass", poly([(380, 300), (620, 300), (600, 800), (400, 800)], 20), "white", label="Milk")
    t.region("carton", union(rect(660, 380, 220, 420, 16), poly([(660, 390), (770, 300), (880, 390)], 10)), "skyblue", label="Milk carton")
    t.region("cow_spot", ellipse(770, 560, 60, 40), "black", label="Cow spot")
    t.region("cookie", circle(220, 700, 110), "orange")
    for x, y in [(190, 660), (250, 720), (200, 750)]:
        t.dot(x, y, 14)
    face(t, 500, 520, 1.0)
    return t


def nature_walk():
    t = Template("nature_walk", "Nature Walk", CAT)
    t.region("hills", wave_strip(-10, 1010, 640, 1010, 30, 2), "green")
    t.region("path", poly([(420, 1000), (580, 1000), (540, 640), (480, 640)], 10), "yellow")
    t.region("tree", union(circle(160, 420, 120), rect(140, 500, 40, 200)), "lightgreen")
    t.region("sun", circle(840, 150, 80), "yellow")
    k = kid(t, 720, 920, 0.95, top="green", bottom="brown", shoes="black", arms="point", hair="black", hair_style="short")
    t.region("bag", rect(k["neck"][0] - 130, k["neck"][1] + 40, 80, 150, 20), "orange", label="Backpack")
    t.region("butterfly", union(ellipse(420, 220, 50, 34, -20), ellipse(480, 220, 50, 34, 20)), "purple")
    return t


def breakfast_table():
    t = Template("breakfast_table", "Breakfast Time", CAT)
    t.region("table", rect(-20, 640, 1040, 380), "brown")
    t.region("cloth", rect(100, 640, 800, 120), "red", label="Table cloth")
    t.region("bowl", ellipse(330, 560, 180, 140).intersection(rect(150, 560, 360, 160)), "blue", label="Cereal bowl")
    t.region("cereal", wavy(330, 560, 170, 0.06, 10, ry=40).intersection(rect(150, 500, 360, 60)), "yellow", label="Porridge")
    t.region("berries", union(circle(290, 520, 26), circle(350, 515, 26), circle(410, 525, 24)), "purple", label="Berries")
    t.region("cup", rect(560, 470, 140, 170, 30), "white", label="Juice cup")
    t.region("juice", rect(570, 500, 120, 120, 20), "orange", label="Juice")
    t.region("egg", union(ellipse(800, 520, 70, 90), rect(750, 580, 100, 60, 10)), "white", label="Boiled egg")
    t.region("egg_cup", rect(750, 580, 100, 60, 10), "yellow", label="Egg cup")
    return t


def jumping_jacks():
    t = Template("jumping_jacks", "Star Jumps", CAT)
    t.region("floor", rect(-20, 900, 1040, 120), "teal")
    for i, (x, y) in enumerate([(130, 200), (870, 220)]):
        t.region(f"star_{i + 1}", star(x, y, 70), "yellow", label=f"Star {i + 1}")
    kid(t, 500, 900, 1.1, top="orange", bottom="purple", shoes="white", arms="up", legs="apart", hair="black", hair_style="bun")
    return t


def calm_breathing():
    t = Template("calm_breathing", "Calm Breathing", CAT)
    t.region("cushion", ellipse(500, 880, 300, 70), "purple")
    t.region("cloud", wavy(500, 180, 230, 0.06, 10, ry=90), "white")
    kid(t, 500, 880, 1.05, top="teal", bottom="blue", shoes="peach", arms="hips", legs="knees", hair="brown", hair_style="bun", happy=True)
    for x in (120, 880):
        t.line([(x, 560), (x + (40 if x < 500 else -40), 520), (x, 480), (x + (40 if x < 500 else -40), 440)], 9)
    return t


def clean_teeth_smile():
    t = Template("clean_teeth_smile", "Sparkly Smile", CAT)
    t.region("lips", ellipse(500, 520, 380, 220), "red")
    t.region("teeth_top", rect(200, 410, 600, 110, 30), "white", label="Top teeth")
    t.region("teeth_bottom", rect(240, 530, 520, 100, 30), "white", label="Bottom teeth")
    t.region("sparkle_1", star(820, 300, 70, 26, n=4), "yellow", label="Sparkle 1")
    t.region("sparkle_2", star(180, 720, 60, 24, n=4), "yellow", label="Sparkle 2")
    t.region("brush", rotated(union(rect(560, 140, 340, 50, 20), rect(560, 110, 110, 40, 10)), -15, (700, 160)), "blue", label="Toothbrush")
    for x in (350, 500, 650):
        t.line([(x, 420), (x, 512)], 8, smooth=False)
        t.line([(x, 538), (x, 620)], 8, smooth=False)
    return t


def hair_brushing():
    t = Template("hair_brushing", "Brushing Hair", CAT)
    t.region("mirror", rect(560, 100, 360, 500, 40), "skyblue")
    k = kid(t, 380, 980, 1.25, top="pink", bottom="blue", shoes="black", arms="wave", hair="yellow", hair_style="long", skirt=True)
    rx, ry = k["right_hand"]
    t.region("brush", union(ellipse(rx + 20, ry - 70, 50, 70), rect(rx - 10, ry - 20, 40, 100, 14)), "purple", label="Hairbrush")
    return t


def water_bottle_kid():
    t = Template("water_bottle_kid", "Drink Your Water", CAT)
    t.region("ground", rect(-20, 900, 1040, 120), "green")
    t.region("sun", circle(860, 140, 80), "yellow")
    k = kid(t, 440, 920, 1.1, top="yellow", bottom="green", shoes="red", arms="wave", hair="brown", hair_style="curly")
    rx, ry = k["right_hand"]
    t.region("bottle", rect(rx - 40, ry - 210, 80, 230, 26), "skyblue", label="Water bottle")
    t.region("bottle_cap", rect(rx - 30, ry - 250, 60, 50, 14), "blue", label="Bottle cap")
    return t


def tidy_up():
    t = Template("tidy_up", "Tidy Up Time", CAT)
    t.region("floor", rect(-20, 860, 1040, 160), "brown")
    t.region("toy_box", rect(560, 600, 380, 280, 30), "red", label="Toy box")
    t.region("ball", circle(680, 560, 70), "yellow")
    t.region("blocks", union(rect(800, 500, 100, 100, 14), rect(820, 420, 80, 80, 12)), "blue")
    k = kid(t, 300, 900, 1.05, top="green", bottom="blue", shoes="black", arms="forward", hair="black", hair_style="short")
    rx, ry = k["right_hand"]
    t.region("teddy", union(circle(rx + 40, ry - 50, 50), ellipse(rx + 40, ry + 30, 50, 60)), "orange", label="Teddy")
    return t


TEMPLATES = [
    washing_hands, brushing_teeth, healthy_plate, fruit_bowl, glass_of_water, morning_stretch, tree_pose, jogging, bike_ride, swimming,
    skipping, sleeping_well, sun_safety, tissue_sneeze, veggie_basket, salad_bowl, smoothie, lunch_box, doctor_checkup, happy_heart,
    strong_muscles, drinking_milk, nature_walk, breakfast_table, jumping_jacks, calm_breathing, clean_teeth_smile, hair_brushing,
    water_bottle_kid, tidy_up,
]
