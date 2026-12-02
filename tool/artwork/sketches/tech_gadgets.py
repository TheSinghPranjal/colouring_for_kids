"""Tech & Gadgets: screens, controllers and clever machines."""

from lib import Template, annulus, band, circle, ellipse, poly, rect, star, union
from sketches.kit import face, rotated, wavy

CAT = "tech_gadgets"


def _screen_picture(t, x, y, w, h, kind="sun", prefix=""):
    """A small happy picture on a screen (sun, heart or star)."""
    cx, cy = x + w / 2, y + h / 2
    s = min(w, h)
    if kind == "sun":
        t.region(f"{prefix}hill", ellipse(cx, y + h, w * 0.6, h * 0.35).intersection(rect(x, y, w, h)), "green", label="Hill")
        t.region(f"{prefix}sun", circle(cx + w * 0.22, cy - h * 0.15, s * 0.16), "yellow", label="Sun")
    elif kind == "heart":
        r = s * 0.16
        t.region(f"{prefix}heart", union(circle(cx - r * 0.55, cy - r * 0.2, r * 0.62), circle(cx + r * 0.55, cy - r * 0.2, r * 0.62),
                                         poly([(cx - r * 1.12, cy), (cx + r * 1.12, cy), (cx, cy + r * 1.2)], 4)), "red", label="Heart")
    else:
        t.region(f"{prefix}star", star(cx, cy, s * 0.28), "yellow", label="Star")


def tablet():
    t = Template("tablet", "Tablet", CAT)
    t.region("case", rect(160, 100, 680, 820, 60), "purple")
    t.region("screen", rect(210, 160, 580, 680, 24), "skyblue")
    _screen_picture(t, 210, 160, 580, 680, "sun")
    t.region("button", circle(500, 880, 22).buffer(6), "grey")
    t.region("cloud", wavy(380, 340, 90, 0.08, 9, ry=45), "white")
    return t


def laptop():
    t = Template("laptop", "Laptop", CAT)
    t.region("lid", rect(180, 140, 640, 440, 30), "grey")
    t.region("screen", rect(220, 180, 560, 360, 16), "skyblue")
    _screen_picture(t, 220, 180, 560, 360, "star")
    t.region("base", poly([(120, 600), (880, 600), (960, 760), (40, 760)], 20), "grey", label="Keyboard base")
    t.region("keys", union(*[rect(160 + c * 72, 620 + r * 40, 60, 30, 6) for r in range(2) for c in range(10)]), "white", label="Keys")
    t.region("pad", rect(420, 700, 160, 40, 10), "white", label="Touch pad")
    return t


def smartphone():
    t = Template("smartphone", "Phone", CAT)
    t.region("phone", rect(300, 80, 400, 840, 60), "black")
    t.region("screen", rect(330, 160, 340, 660, 20), "skyblue")
    for i, (x, y, c) in enumerate([(380, 220, "red"), (500, 220, "yellow"), (620, 220, "green"), (380, 340, "orange"), (500, 340, "pink"),
                                   (620, 340, "purple")]):
        t.region(f"app_{i + 1}", rect(x - 40, y - 40, 80, 80, 20), c, label=f"App {i + 1}")
    t.region("call", circle(500, 720, 50), "green", label="Call button")
    t.region("camera", circle(500, 118, 28), "grey")
    return t


def game_controller():
    t = Template("game_controller", "Game Controller", CAT)
    body = union(rect(220, 340, 560, 260, 120), ellipse(260, 560, 140, 200, 20), ellipse(740, 560, 140, 200, -20))
    t.region("body", body, "blue")
    t.region("dpad", union(rect(250, 420, 50, 140, 10), rect(205, 465, 140, 50, 10)), "black", label="Arrow pad")
    for i, (x, y, c) in enumerate([(720, 410, "green"), (780, 470, "red"), (660, 470, "blue"), (720, 530, "yellow")]):
        t.region(f"btn_{i + 1}", circle(x, y, 36), c, label=f"Button {i + 1}")
    t.region("sticks", union(circle(410, 560, 50), circle(590, 560, 50)), "grey", label="Thumb sticks")
    t.line([(500, 340), (500, 220), (580, 140)], 10)
    return t


def smart_watch():
    t = Template("smart_watch", "Smart Watch", CAT)
    t.region("strap_top", rect(390, 40, 220, 280, 40), "pink", label="Top strap")
    t.region("strap_bottom", rect(390, 680, 220, 280, 40), "pink", label="Bottom strap")
    t.region("case", rect(300, 260, 400, 480, 90), "grey")
    t.region("screen", rect(340, 300, 320, 400, 70), "black")
    t.region("heart", union(circle(470, 460, 44), circle(530, 460, 44), poly([(426, 474), (574, 474), (500, 560)], 6)), "red")
    t.region("crown", rect(700, 440, 40, 100, 14), "grey", label="Side button")
    t.line([(370, 620), (440, 620), (470, 580), (510, 660), (540, 620), (630, 620)], 9, smooth=False)
    return t


def drone():
    t = Template("drone", "Drone", CAT)
    t.region("arms", union(band([(240, 280), (760, 720)], 40, smooth=False), band([(760, 280), (240, 720)], 40, smooth=False)), "grey")
    for i, (x, y) in enumerate([(240, 280), (760, 280), (240, 720), (760, 720)]):
        t.region(f"rotor_{i + 1}", ellipse(x, y, 140, 40), "skyblue", label=f"Propeller {i + 1}")
    t.region("body", rect(380, 400, 240, 200, 50), "red")
    t.region("camera", circle(500, 640, 50), "black")
    t.region("light", circle(500, 470, 30), "green")
    t.region("cloud", wavy(200, 900, 120, 0.08, 9, ry=50), "white")
    return t


def printer():
    t = Template("printer", "Printer", CAT)
    t.region("paper_top", rect(300, 120, 400, 200, 10), "white", label="Paper")
    t.region("body", rect(140, 300, 720, 320, 40), "grey")
    t.region("panel", rect(620, 360, 180, 80, 16), "black", label="Control panel")
    t.region("light", circle(660, 510, 26), "green")
    t.region("tray", poly([(220, 620), (780, 620), (840, 760), (160, 760)], 16), "grey", label="Paper tray")
    t.region("printout", rect(300, 600, 400, 280, 10), "white", label="Printed page")
    t.region("rainbow", annulus(500, 820, 160, 120).intersection(rect(300, 600, 400, 220)), "red", label="Rainbow")
    t.region("sun", circle(620, 680, 40), "yellow")
    return t


def smart_speaker():
    t = Template("smart_speaker", "Smart Speaker", CAT)
    t.region("body", rect(330, 260, 340, 600, 120), "teal", label="Speaker")
    t.region("top", ellipse(500, 270, 170, 50), "black", label="Top")
    t.region("ring", annulus(500, 270, 140, 110).intersection(ellipse(500, 270, 170, 50)), "skyblue", label="Light ring")
    t.region("grille", rect(370, 400, 260, 380, 60), "grey")
    for i, (x, y) in enumerate([(200, 300), (800, 380), (180, 640)]):
        t.region(f"note_{i + 1}", union(circle(x, y, 40), rect(x + 26, y - 120, 20, 120)), ["pink", "yellow", "purple"][i], label=f"Music note {i + 1}")
    return t


def desktop_computer():
    t = Template("desktop_computer", "Computer", CAT)
    t.region("monitor", rect(160, 100, 680, 500, 30), "black")
    t.region("screen", rect(200, 140, 600, 420, 16), "skyblue")
    _screen_picture(t, 200, 140, 600, 420, "sun")
    t.region("stand", union(rect(460, 600, 80, 120), rect(340, 710, 320, 40, 16)), "grey")
    t.region("keyboard", rect(160, 800, 560, 100, 20), "white")
    t.region("mouse", ellipse(820, 850, 60, 80), "white", label="Mouse")
    return t


def computer_mouse():
    t = Template("computer_mouse", "Computer Mouse", CAT)
    t.region("cable", band([(500, 260), (520, 140), (640, 80), (900, 100)], 24), "grey")
    m = ellipse(500, 560, 240, 320)
    t.region("mouse", m, "blue")
    t.region("left", m.intersection(rect(250, 240, 245, 260)), "skyblue", label="Left button")
    t.region("right", m.intersection(rect(505, 240, 245, 260)), "skyblue", label="Right button")
    t.region("wheel", rect(480, 330, 40, 100, 20), "black", label="Scroll wheel")
    t.region("mat", rect(100, 820, 800, 120, 40), "purple", label="Mouse mat")
    return t


def usb_stick():
    t = Template("usb_stick", "Memory Stick", CAT)
    t.region("plug", rotated(rect(220, 420, 180, 160, 10), -30, (500, 500)), "grey", label="Plug")
    t.region("holes", rotated(union(rect(270, 460, 40, 30, 4), rect(310, 510, 40, 30, 4)), -30, (500, 500)), "black", label="Plug holes")
    t.region("body", rotated(rect(380, 380, 440, 240, 60), -30, (500, 500)), "orange", label="Stick")
    t.region("label", rotated(rect(480, 430, 240, 140, 20), -30, (500, 500)), "white")
    t.region("star", rotated(star(600, 500, 50), -30, (500, 500)), "yellow")
    return t


def phone_charger():
    t = Template("phone_charger", "Charger", CAT)
    t.region("plug", rect(180, 260, 240, 260, 40), "white")
    t.region("pins", union(rect(230, 180, 40, 100, 6), rect(330, 180, 40, 100, 6)), "grey")
    t.region("cable", band([(300, 520), (320, 700), (560, 760), (700, 620)], 30), "black")
    t.region("phone", rect(620, 300, 220, 400, 40), "black")
    t.region("screen", rect(640, 340, 180, 300, 16), "skyblue")
    t.region("battery", rect(690, 420, 80, 140, 10), "white")
    t.region("charge", rect(700, 470, 60, 80, 6), "green", label="Charge level")
    t.region("bolt", poly([(220, 600), (150, 720), (200, 720), (170, 840), (260, 690), (210, 690), (250, 600)], 8), "yellow")
    return t


def earbuds():
    t = Template("earbuds", "Earbuds", CAT)
    t.region("case", rect(260, 480, 480, 340, 120), "white")
    t.region("lid_line", rect(260, 560, 480, 30), "grey", label="Case lid")
    t.region("light", circle(500, 700, 20).buffer(8), "green")
    for i, (x, a) in enumerate([(340, -20), (660, 20)]):
        bud = rotated(union(circle(x, 300, 70), rect(x - 26, 300, 52, 170, 26)), a, (x, 300))
        t.region(f"bud_{i + 1}", bud, "white", label=f"Earbud {i + 1}")
        t.region(f"tip_{i + 1}", circle(x + (-40 if i == 0 else 40), 270, 34), "grey", label=f"Earbud tip {i + 1}")
    for x, y in [(160, 180), (840, 180)]:
        t.region(f"note_{x}", union(circle(x, y, 34), rect(x + 20, y - 100, 18, 100)), "pink", label="Music note")
    return t


def vr_headset():
    t = Template("vr_headset", "VR Headset", CAT)
    t.region("strap", band([(40, 420), (500, 260), (960, 420)], 70), "black")
    t.region("headset", rect(160, 340, 680, 340, 120), "white")
    t.region("visor", rect(200, 380, 600, 260, 90), "purple")
    t.region("stars", union(star(360, 500, 60), star(620, 480, 50), star(500, 580, 36)), "yellow")
    t.region("sparkles", union(star(140, 800, 50, 20, n=4), star(860, 800, 50, 20, n=4)), "skyblue")
    return t


def video_camera():
    t = Template("video_camera", "Video Camera", CAT)
    t.region("body", rect(200, 340, 460, 340, 40), "red")
    t.region("lens", union(rect(640, 400, 120, 220, 20), poly([(760, 400), (900, 330), (900, 690), (760, 620)], 14)), "black", label="Lens")
    t.region("reels", union(circle(310, 250, 100), circle(530, 250, 100)), "grey")
    t.region("hubs", union(circle(310, 250, 30), circle(530, 250, 30)), "black")
    t.region("screen", rect(240, 400, 200, 140, 16), "skyblue")
    t.region("light", circle(600, 400, 24).buffer(6), "green")
    t.region("tripod", union(band([(430, 680), (300, 960)], 30), band([(430, 680), (560, 960)], 30), band([(430, 680), (430, 960)], 30)), "grey")
    return t


def robot_vacuum():
    t = Template("robot_vacuum", "Robot Vacuum", CAT)
    t.region("floor", rect(-20, 700, 1040, 320), "brown")
    t.region("body", ellipse(480, 640, 320, 120), "grey")
    t.region("top", ellipse(480, 590, 280, 90), "black", label="Top")
    t.region("button", ellipse(480, 580, 70, 26), "green")
    t.region("bumper", ellipse(480, 640, 320, 120).difference(ellipse(480, 610, 320, 120)), "white", label="Bumper")
    t.region("crumbs", union(*[circle(x, y, 18) for x, y in [(860, 780), (900, 740), (820, 820), (940, 820)]]), "yellow")
    t.region("cat", union(ellipse(480, 440, 140, 80), circle(370, 400, 60), poly([(330, 370), (340, 300), (380, 350)]), poly([(400, 350), (420, 290), (440, 360)])),
             "orange", label="Cat passenger")
    t.eye(360, 395, 10)
    return t


def e_reader():
    t = Template("e_reader", "E-reader", CAT)
    t.region("case", rect(220, 80, 560, 840, 50), "green")
    t.region("screen", rect(270, 140, 460, 640, 16), "white")
    t.region("picture", rect(320, 190, 360, 220, 10), "skyblue")
    t.region("tree", union(circle(500, 300, 70), rect(486, 340, 28, 70)), "green", label="Tree picture")
    for y in range(470, 760, 50):
        t.line([(320, y), (680, y)], 8, smooth=False)
    t.region("button", rect(440, 820, 120, 50, 20), "grey")
    return t


def webcam():
    t = Template("webcam", "Webcam", CAT)
    t.region("monitor", rect(100, 360, 800, 560, 30), "black", label="Screen top")
    t.region("screen", rect(140, 400, 720, 520, 10), "skyblue")
    t.region("cam", rect(340, 160, 320, 200, 90), "white", label="Webcam")
    t.region("lens", circle(500, 260, 70), "black")
    t.region("shine", circle(480, 240, 20).buffer(6), "white")
    t.region("light", circle(620, 220, 18).buffer(8), "green")
    t.region("wave", union(circle(500, 700, 120), *[rect(380 + k * 60, 560, 40, 160, 20) for k in range(4)]), "peach", label="Waving hand")
    return t


def game_console():
    t = Template("game_console", "Games Console", CAT)
    t.region("tv", rect(100, 80, 800, 480, 30), "black", label="TV")
    t.region("screen", rect(140, 120, 720, 400, 16), "skyblue")
    t.region("platforms", union(rect(200, 420, 200, 40, 10), rect(500, 330, 200, 40, 10)), "green", label="Game platforms")
    t.region("hero", union(rect(260, 330, 60, 90, 16), circle(290, 310, 32)), "red", label="Game hero")
    t.region("coin", circle(600, 270, 34), "yellow")
    t.region("console", rect(260, 640, 480, 120, 30), "white")
    t.region("light", circle(680, 700, 20).buffer(6), "blue")
    t.region("pad", rect(380, 820, 240, 110, 50), "grey", label="Controller")
    return t


def handheld_game():
    t = Template("handheld_game", "Handheld Game", CAT)
    t.region("body", rect(260, 60, 480, 880, 70), "yellow")
    t.region("screen_frame", rect(310, 120, 380, 360, 30), "grey", label="Screen frame")
    t.region("screen", rect(350, 160, 300, 280, 10), "lightgreen")
    t.region("snake", band([(390, 400), (390, 260), (520, 260), (520, 360), (610, 360)], 30, smooth=False), "green", label="Game snake")
    t.region("dpad", union(rect(345, 560, 50, 150, 10), rect(295, 610, 150, 50, 10)), "black", label="Arrow pad")
    t.region("btn_a", circle(640, 590, 44), "red", label="A button")
    t.region("btn_b", circle(560, 660, 44), "red", label="B button")
    t.region("start", union(rect(420, 780, 70, 26, 13), rect(510, 780, 70, 26, 13)), "grey", label="Start buttons")
    return t


def tv_remote():
    t = Template("tv_remote", "TV Remote", CAT)
    t.region("remote", rect(340, 60, 320, 880, 100), "black")
    t.region("power", circle(500, 170, 46), "red", label="Power button")
    t.region("arrows", circle(500, 360, 110), "grey", label="Arrow ring")
    t.region("ok", circle(500, 360, 50), "white", label="OK button")
    for i in range(9):
        x = 410 + (i % 3) * 90
        y = 540 + (i // 3) * 90
        t.region(f"num_{i + 1}", circle(x, y, 32), "skyblue", label=f"Button {i + 1}")
    return t


def joystick():
    t = Template("joystick", "Joystick", CAT)
    t.region("base", poly([(200, 600), (800, 600), (880, 860), (120, 860)], 40), "black")
    t.region("stick", rect(470, 280, 60, 360, 20), "grey")
    t.region("ball", circle(500, 260, 120), "red", label="Ball top")
    t.region("buttons", union(circle(260, 720, 50), circle(740, 720, 50)), "yellow", label="Buttons")
    t.region("ring", ellipse(500, 620, 120, 40), "grey", label="Stick ring")
    return t


def satellite_dish():
    t = Template("satellite_dish", "Satellite Dish", CAT)
    t.region("roof", poly([(-20, 1020), (-20, 760), (500, 600), (1020, 760), (1020, 1020)], 10), "red")
    t.region("pole", rect(470, 520, 60, 200, 14), "grey")
    t.region("dish", rotated(ellipse(500, 420, 280, 160), -30, (500, 420)), "white", label="Dish")
    t.region("arm", band([(500, 440), (640, 240)], 22, smooth=False), "grey")
    t.region("receiver", circle(650, 230, 34), "black")
    t.region("stars", union(star(160, 160, 46), star(820, 120, 40)), "yellow")
    return t


def power_bank():
    t = Template("power_bank", "Power Bank", CAT)
    t.region("body", rect(300, 160, 400, 700, 60), "blue")
    t.region("lights", union(*[rect(380 + k * 70, 260, 50, 30, 10) for k in range(4)]), "green", label="Charge lights")
    t.region("bolt", poly([(530, 380), (400, 600), (480, 600), (450, 780), (600, 540), (520, 540), (580, 380)], 10), "yellow")
    t.region("port", rect(450, 820, 100, 30, 10), "black")
    t.region("cable", band([(500, 850), (500, 940), (800, 940)], 26, smooth=False), "white")
    return t


def coding_bot():
    t = Template("coding_bot", "Coding Robot", CAT)
    t.region("mat", rect(60, 700, 880, 260, 20), "white", label="Grid mat")
    t.region("path", union(rect(100, 760, 500, 80, 10), rect(520, 760, 80, 180, 10)), "yellow", label="Path")
    t.region("body", ellipse(500, 520, 260, 200), "orange")
    t.region("top", ellipse(500, 440, 200, 100), "white")
    t.region("arrows", union(poly([(500, 380), (440, 440), (560, 440)], 6), poly([(500, 500), (440, 440), (560, 440)], 6)), "green",
             label="Arrow buttons")
    t.region("wheels", union(circle(320, 660, 60), circle(680, 660, 60)), "black")
    t.eyes(500, 560, 140, 22)
    return t


def printer_3d():
    t = Template("printer_3d", "3D Printer", CAT)
    t.region("frame", union(rect(140, 120, 60, 760), rect(800, 120, 60, 760), rect(140, 120, 720, 60)), "black")
    t.region("base", rect(100, 820, 800, 100, 20), "grey")
    t.region("plate", rect(260, 720, 480, 40, 10), "white")
    t.region("model", union(rect(420, 560, 160, 170, 30), circle(500, 520, 70)), "orange", label="Printed toy")
    t.region("rail", rect(200, 340, 600, 40, 10), "grey")
    t.region("head", union(rect(440, 300, 120, 120, 16), poly([(470, 420), (530, 420), (500, 470)])), "blue", label="Print head")
    t.eyes(500, 520, 60, 10)
    return t


def projector():
    t = Template("projector", "Projector", CAT)
    t.region("beam", poly([(340, 640), (440, 300), (600, 470), (380, 700)], 10), "skyblue", label="Light beam")
    t.region("screen", rect(420, 80, 520, 400, 20), "white")
    t.region("picture", union(circle(680, 240, 80), ellipse(680, 440, 220, 70).intersection(rect(440, 360, 480, 100))), "yellow", label="Picture")
    t.region("projector", rect(80, 600, 340, 200, 40), "grey")
    t.region("lens", circle(380, 680, 60), "black")
    t.region("table", rect(40, 800, 440, 60, 16), "brown")
    return t


def arcade_machine():
    t = Template("arcade_machine", "Arcade Machine", CAT)
    t.region("cabinet", poly([(240, 60), (760, 60), (760, 940), (240, 940)], 30), "purple")
    t.region("marquee", rect(280, 100, 440, 110, 20), "yellow", label="Sign")
    t.region("screen", rect(300, 250, 400, 300, 20), "black")
    t.region("ghosty", union(circle(420, 400, 60), rect(360, 400, 120, 80)), "pink", label="Game ghost")
    t.region("dot_path", union(*[circle(x, 470, 16) for x in range(520, 700, 50)]), "yellow", label="Dots")
    t.region("panel", poly([(240, 600), (760, 600), (800, 720), (200, 720)], 20), "black", label="Control panel")
    t.region("controls", union(circle(380, 650, 36), circle(600, 650, 30), circle(680, 650, 30)), "red", label="Buttons")
    t.region("coin", rect(450, 800, 100, 60, 14), "orange", label="Coin slot")
    t.eyes(420, 390, 50, 10)
    return t


def wifi_router():
    t = Template("wifi_router", "Wi-Fi Router", CAT)
    t.region("antennas", union(rotated(rect(280, 260, 40, 320, 20), -15, (300, 580)), rotated(rect(680, 260, 40, 320, 20), 15, (700, 580))), "black")
    t.region("router", rect(160, 560, 680, 220, 50), "white")
    t.region("lights", union(*[circle(320 + k * 90, 670, 26) for k in range(5)]), "green", label="Lights")
    for k, r in enumerate((90, 160, 230)):
        t.region(f"wave_{k + 1}", annulus(500, 470, r + 24, r).intersection(poly([(500, 470), (200, 100), (800, 100)])), ["skyblue", "blue", "purple"][k],
                 label=f"Signal {k + 1}")
    t.region("dot", circle(500, 450, 30), "skyblue", label="Signal dot")
    return t


def stylus_pen():
    t = Template("stylus_pen", "Drawing Tablet", CAT)
    t.region("pad", rect(100, 200, 700, 560, 50), "black", label="Drawing pad")
    t.region("area", rect(160, 260, 580, 440, 20), "white", label="Drawing area")
    t.region("drawing", circle(450, 450, 110), "yellow", label="Drawing")
    t.region("pen", rotated(union(rect(720, 300, 50, 500, 25), poly([(720, 800), (770, 800), (745, 880)], 6)), 25, (745, 600)), "blue", label="Pen")
    face(t, 450, 450, 1.0)
    return t


TEMPLATES = [
    tablet, laptop, smartphone, game_controller, smart_watch, drone, printer, smart_speaker, desktop_computer, computer_mouse, usb_stick,
    phone_charger, earbuds, vr_headset, video_camera, robot_vacuum, e_reader, webcam, game_console, handheld_game, tv_remote, joystick,
    satellite_dish, power_bank, coding_bot, printer_3d, projector, arcade_machine, wifi_router, stylus_pen,
]
