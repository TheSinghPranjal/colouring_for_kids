"""ABC Letters: one page per capital letter with a picture to match, plus alphabet fun."""

import importlib

from lib import Template, circle, poly, rect, star, union
from sketches.glyphs import embed, glyph_shape, glyph_width, write_word

CAT = "alphabet_abc"

# For each letter, the picture to pair it with: (module, factory name, word).
PAIRS = {
    "A": ("fruits_vegetables", "apple", "Apple"),
    "B": ("birds_insects", "butterfly", "Butterfly"),
    "C": ("pets_farm", "cat", "Cat"),
    "D": ("pets_farm", "dog", "Dog"),
    "E": ("wild_animals", "elephant", "Elephant"),
    "F": ("pets_farm", "frog", "Frog"),
    "G": ("wild_animals", "giraffe", "Giraffe"),
    "H": ("buildings_places", "house", "House"),
    "I": ("food_treats", "ice_cream_cone", "Ice Cream"),
    "J": ("underwater_world", "jellyfish", "Jellyfish"),
    "K": ("sky_weather", "kite", "Kite"),
    "L": ("wild_animals", "lion", "Lion"),
    "M": ("sky_weather", "moon", "Moon"),
    "N": ("underwater_world", "narwhal", "Narwhal"),
    "O": ("birds_insects", "owl", "Owl"),
    "P": ("birds_insects", "penguin", "Penguin"),
    "Q": ("school_time", "quilt", "Quilt"),
    "R": ("pets_farm", "rabbit", "Rabbit"),
    "S": ("sky_weather", "sun", "Sun"),
    "T": ("wild_animals", "tiger", "Tiger"),
    "U": ("fairy_tales", "unicorn", "Unicorn"),
    "V": ("music_time", "violin", "Violin"),
    "W": ("underwater_world", "whale", "Whale"),
    "X": ("music_time", "xylophone", "Xylophone"),
    "Y": ("arts_crafts", "yarn_ball", "Yarn"),
    "Z": ("wild_animals", "zebra", "Zebra"),
}

_LETTER_COLOURS = ["red", "orange", "yellow", "green", "blue", "purple", "pink", "teal"]


def _factory(module, name):
    # Factories live in the category modules; fall back to a search so a pair
    # still resolves if a sketch moves between modules.
    import build

    try:
        return getattr(importlib.import_module(f"sketches.{module}"), name)
    except (ImportError, AttributeError):
        for mods in build.CATEGORIES.values():
            for m in mods:
                mod = importlib.import_module(f"sketches.{m}")
                if hasattr(mod, name):
                    return getattr(mod, name)
        raise


def _letter_page(letter):
    module, name, word = PAIRS[letter]

    def make():
        t = Template(f"letter_{letter.lower()}", f"{letter} is for {word}", CAT)
        t.region("card", rect(20, 20, 960, 960, 50), "white", label="Card")
        t.region("strip", rect(70, 760, 860, 180, 50), "yellow", label="Word strip")
        h = 500
        w = glyph_width(letter, h)
        t.region("letter", glyph_shape(letter, 250 - w / 2, 150, h, 120), _LETTER_COLOURS[ord(letter) % len(_LETTER_COLOURS)],
                 label=f"Letter {letter}")
        embed(t, _factory(module, name), 0.56, 712, 405)
        write_word(t, word.replace("-", " "), 500, 850, max_w=760, max_h=110)
        return t

    make.__name__ = f"letter_{letter.lower()}"
    return make


def alphabet_train():
    t = Template("alphabet_train", "Alphabet Train", CAT)
    t.region("track", rect(-20, 800, 1040, 50), "brown")
    t.region("engine", union(rect(660, 420, 300, 330, 30), rect(600, 560, 80, 190)), "red")
    t.region("cab_window", rect(720, 470, 120, 100, 16), "skyblue", label="Cab window")
    t.region("chimney", rect(860, 320, 70, 110, 14), "black")
    for i, (x, ch, c) in enumerate([(60, "A", "yellow"), (240, "B", "green"), (420, "C", "blue")]):
        t.region(f"wagon_{i + 1}", rect(x, 520, 160, 230, 20), c, label=f"Wagon {ch}")
        t.region(f"letter_{i + 1}", glyph_shape(ch, x + 80 - glyph_width(ch, 130) / 2, 570, 130, 42), "white", label=f"Letter {ch}")
    for x in (140, 320, 500, 700, 880):
        t.region(f"wheel_{x}", circle(x, 780, 46), "black", label="Wheel")
    return t


def letter_magnets():
    t = Template("letter_magnets", "Letter Magnets", CAT)
    t.region("fridge", rect(180, 40, 640, 940, 50), "white")
    t.region("door_line", rect(180, 330, 640, 30), "grey", label="Door gap")
    t.region("handle", rect(720, 440, 40, 220, 16), "grey")
    for i, (ch, x, y, c) in enumerate([("C", 240, 110, "red"), ("A", 410, 120, "yellow"), ("T", 570, 100, "blue"), ("D", 240, 420, "green"),
                                       ("O", 405, 430, "orange"), ("G", 565, 415, "purple")]):
        t.region(f"magnet_{ch}", glyph_shape(ch, x, y, 150, 48), c, label=f"Magnet {ch}")
    t.region("drawing", rect(300, 690, 300, 220, 10), "skyblue", label="Drawing")
    t.region("drawing_sun", circle(450, 790, 60), "yellow", label="Drawing sun")
    return t


def abc_book():
    t = Template("abc_book", "ABC Book", CAT)
    t.region("cover", poly([(80, 220), (500, 280), (920, 220), (920, 820), (500, 880), (80, 820)], 20), "blue", label="Book cover")
    t.region("page_left", poly([(120, 250), (490, 300), (490, 840), (120, 790)], 10), "white", label="Left page")
    t.region("page_right", poly([(510, 300), (880, 250), (880, 790), (510, 840)], 10), "white", label="Right page")
    t.region("letter_a", glyph_shape("A", 200, 380, 300, 70), "red", label="Letter A")
    t.region("letter_b", glyph_shape("B", 600, 380, 300, 70), "green", label="Letter B")
    t.region("bookmark", poly([(470, 860), (530, 860), (530, 980), (500, 950), (470, 980)], 6), "red")
    t.region("star", star(500, 130, 80), "yellow")
    return t


def letter_blocks():
    t = Template("letter_blocks", "Letter Blocks", CAT)
    t.region("floor", rect(-20, 860, 1040, 160), "brown")
    blocks = [(150, 600, "A", "red", "yellow"), (420, 600, "B", "blue", "white"), (690, 600, "C", "green", "yellow"),
              (285, 340, "D", "yellow", "red"), (555, 340, "E", "purple", "white"), (420, 80, "F", "orange", "blue")]
    for x, y, ch, c, lc in blocks:
        t.region(f"block_{ch}", rect(x, y, 250, 250, 24), c, label=f"Block {ch}")
        t.region(f"letter_{ch}", glyph_shape(ch, x + 125 - glyph_width(ch, 150) / 2, y + 50, 150, 44), lc, label=f"Letter {ch}")
    return t


TEMPLATES = [_letter_page(ch) for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"] + [alphabet_train, letter_magnets, abc_book, letter_blocks]
