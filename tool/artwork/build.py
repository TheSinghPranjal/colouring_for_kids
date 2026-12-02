"""Generates every coloring template into assets/coloring/.

Usage (from the project root, with shapely + pillow installed):
    python3 tool/artwork/build.py [--preview OUT_DIR] [category ...]

For each sketch this writes outline.svg, regions.json and template.json.
Thumbnails are rendered afterwards by the Flutter renderer itself:
    flutter test tool/render_thumbnails_test.dart

Pass category names to rebuild only those. The first ten categories carry
hand edits in their shipped regions.json (a few regions buried under the line
art were marked "fillable": false), so rebuilding them would undo that and
fail check_visible below; rebuild them only after fixing those sketches.
"""

import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from lib import INK, OUTLINE_WIDTH  # noqa: E402

# Each category lists the sketch modules (in tool/artwork/sketches/) that make
# up its thirty pictures, in catalogue order.
CATEGORIES = {
    "flowers_garden": ["flowers_garden", "flowers_garden_more"],
    "pets_farm": ["pets_farm", "pets_farm_more"],
    "wild_animals": ["wild_animals", "wild_animals_more"],
    "birds_insects": ["birds_insects", "birds_insects_more"],
    "underwater_world": ["underwater_world", "underwater_world_more"],
    "vehicles": ["vehicles", "vehicles_more"],
    "buildings_places": ["buildings_places", "buildings_places_more"],
    "fruits_vegetables": ["fruits_vegetables", "fruits_vegetables_more"],
    "sky_weather": ["sky_weather", "sky_weather_more"],
    "toys_imagination": ["toys_imagination", "toys_imagination_more"],
    "food_treats": ["food_treats"],
    "dino_world": ["dino_world"],
    "music_time": ["music_time"],
    "sports_games": ["sports_games"],
    "clothes_dressup": ["clothes_dressup"],
    "around_home": ["around_home"],
    "bath_bedtime": ["bath_bedtime"],
    "school_time": ["school_time"],
    "beach_summer": ["beach_summer"],
    "party_time": ["party_time"],
    "fairy_tales": ["fairy_tales"],
    "winter_fun": ["winter_fun"],
    "camping_outdoors": ["camping_outdoors"],
    "shapes_patterns": ["shapes_patterns"],
    "monsters_robots": ["monsters_robots"],
    "space_adventure": ["space_adventure"],
    "baby_animals": ["baby_animals"],
    "helpers_jobs": ["helpers_jobs"],
    "construction_site": ["construction_site"],
    "woodland_forest": ["woodland_forest"],
    "rainforest": ["rainforest"],
    "park_playground": ["park_playground"],
    "kitchen_baking": ["kitchen_baking"],
    "circus_fair": ["circus_fair"],
    "feelings_faces": ["feelings_faces"],
    "pirate_adventure": ["pirate_adventure"],
    "arts_crafts": ["arts_crafts"],
    "shop_market": ["shop_market"],
    "pond_river": ["pond_river"],
    "travel_time": ["travel_time"],
    "alphabet_abc": ["alphabet_abc"],
    "numbers_123": ["numbers_123"],
    "science_lab": ["science_lab"],
    "trains_railway": ["trains_railway"],
    "magical_creatures": ["magical_creatures"],
    "boats_ships": ["boats_ships"],
    "tech_gadgets": ["tech_gadgets"],
    "farm_harvest": ["farm_harvest"],
    "little_heroes": ["little_heroes"],
    "healthy_me": ["healthy_me"],
    "desert_savanna": ["desert_savanna"],
    "cute_food": ["cute_food"],
    "dance_show": ["dance_show"],
    "bird_friends": ["bird_friends"],
    "cars_roads": ["cars_roads"],
}
SKETCHES_PER_CATEGORY = 30

ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "coloring")


def preview(templates_built, path, size=300, cols=6):
    """Writes a contact sheet: each sketch demo-coloured, in a grid."""
    from PIL import Image, ImageDraw

    ss = 2
    cell = size * ss
    rows = (len(templates_built) + cols - 1) // cols
    sheet = Image.new("RGB", (cell * cols, cell * rows), "white")
    draw = ImageDraw.Draw(sheet)
    k = cell / 1000
    for i, (t, visible, outline_lines) in enumerate(templates_built):
        for row in (0,):
            ox, oy = (i % cols) * cell, (i // cols) * cell
            if row == 0:
                for _, vis, _, demo in visible:
                    from lib import PALETTE

                    for p in vis.geoms:
                        pts = [(ox + x * k, oy + y * k) for x, y in p.exterior.coords]
                        draw.polygon(pts, fill=PALETTE[demo])
            def stroke(coords, w):
                pts = [(ox + x * k, oy + y * k) for x, y in coords]
                width = max(1, int(w * k))
                draw.line(pts, fill=INK, width=width, joint="curve")
                for x, y in (pts[0], pts[-1]):
                    draw.ellipse([x - width / 2, y - width / 2, x + width / 2, y + width / 2], fill=INK)

            for line in outline_lines:
                stroke(line.coords, OUTLINE_WIDTH)
            for pts, w in t.lines:
                stroke(pts, w)
            for geom, colour in t.dots:
                for p in getattr(geom, "geoms", [geom]):
                    draw.polygon([(ox + x * k, oy + y * k) for x, y in p.exterior.coords], fill=colour)
            draw.text((ox + 10, oy + 10), f"{t.id} ({len(visible)})", fill="black")
    sheet = sheet.resize((size * cols, size * rows), Image.LANCZOS)
    sheet.save(path)


def check_visible(t, visible, outline_lines):
    """Every region must show a clear patch of colour past the line art
    (mirrors 'every fillable region is visible above the outline strokes')."""
    from shapely.geometry import LineString
    from shapely.ops import unary_union

    from lib import OUTLINE_WIDTH

    ink = [l.buffer(OUTLINE_WIDTH / 2 + 2, quad_segs=4) for l in outline_lines]
    ink += [LineString(pts).buffer(w / 2 + 2, quad_segs=4) for pts, w in t.lines if len(pts) > 1]
    ink += [g for g, _ in t.dots]
    ink = unary_union(ink)
    for rid, vis, _, _ in visible:
        clear = vis.difference(ink).area
        assert clear > 450, f"{t.id}/{rid} is hidden under the outline ({clear:.0f} clear)"


def main():
    args = sys.argv[1:]
    preview_dir = None
    if "--preview" in args:
        i = args.index("--preview")
        preview_dir = args[i + 1]
        del args[i : i + 2]
    cats = args or list(CATEGORIES)
    for cat in cats:
        factories = []
        for name in CATEGORIES[cat]:
            factories += importlib.import_module(f"sketches.{name}").TEMPLATES
        built = []
        for factory in factories:
            t = factory()
            assert t.category == cat, f"{t.id} has category {t.category}"
            visible, outline_lines = t.write(ROOT)
            # Same limits as test/template_validation_test.dart.
            assert 4 <= len(visible) <= 16, f"{t.id}: {len(visible)} regions (needs 4-16)"
            for rid, vis, _, _ in visible:
                assert vis.area > 1600, f"{t.id}/{rid} is too small ({vis.area:.0f})"
            check_visible(t, visible, outline_lines)
            smallest = min(visible, key=lambda v: v[1].area)
            print(
                f"{cat}/{t.id}: {len(visible)} regions, smallest "
                f"{smallest[0]}={smallest[1].area:.0f}"
            )
            built.append((t, visible, outline_lines))
        ids = [t.id for t, _, _ in built]
        assert len(set(ids)) == len(ids), f"{cat} has duplicate ids"
        assert len(built) == SKETCHES_PER_CATEGORY, f"{cat} has {len(built)} sketches, needs {SKETCHES_PER_CATEGORY}"
        if preview_dir:
            os.makedirs(preview_dir, exist_ok=True)
            preview(built, os.path.join(preview_dir, f"{cat}.png"))


if __name__ == "__main__":
    main()
