"""Small shared helpers for the sketch modules added with the second wave of
categories (food_treats, dino_world, ...)."""

import math

from shapely.geometry import LineString, Polygon, box

from lib import DETAIL_WIDTH, arc_pts, ellipse


def wedge(cx, cy, r, a0, a1, n=32):
    """A pie slice from angle a0 to a1 (degrees, 0 = right, 90 = down)."""
    return Polygon([(cx, cy)] + arc_pts(cx, cy, r, a0, a1, n)).buffer(0)


def sectors(cx, cy, r, n, rot=-90):
    step = 360 / n
    return [wedge(cx, cy, r, rot + i * step, rot + (i + 1) * step) for i in range(n)]


def vbands(geom, xs):
    """Splits a shape into vertical bands at the given x positions."""
    x0, y0, x1, y1 = geom.bounds
    cuts = [x0 - 1] + list(xs) + [x1 + 1]
    return [geom.intersection(box(a, y0 - 1, b, y1 + 1)) for a, b in zip(cuts, cuts[1:])]


def hbands(geom, ys):
    """Splits a shape into horizontal bands at the given y positions."""
    x0, y0, x1, y1 = geom.bounds
    cuts = [y0 - 1] + list(ys) + [y1 + 1]
    return [geom.intersection(box(x0 - 1, a, x1 + 1, b)) for a, b in zip(cuts, cuts[1:])]


def wavy(cx, cy, r, amp, waves, n=180, ry=None):
    """A closed wavy ring (cloud / frosting / splash edge)."""
    ry = ry if ry is not None else r
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + amp * math.sin(waves * a)
        pts.append((cx + r * k * math.cos(a), cy + ry * k * math.sin(a)))
    return Polygon(pts).buffer(0)


def wave_strip(x0, x1, y_top, y_bottom, amp, waves, n=120):
    """A horizontal strip whose top and bottom edges wave (lettuce, icing)."""
    top = []
    bottom = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        s = math.sin(waves * 2 * math.pi * i / n)
        top.append((x, y_top + amp * s))
        bottom.append((x, y_bottom + amp * s))
    return Polygon(top + bottom[::-1]).buffer(0)


def clipped_lines(t, geom, segments, inset=12, width=DETAIL_WIDTH):
    """Adds straight detail strokes, trimmed to sit inside `geom`."""
    inner = geom.buffer(-inset)
    for a, b in segments:
        part = LineString([a, b]).intersection(inner)
        for g in getattr(part, "geoms", [part]):
            if g.length > 8 and g.geom_type == "LineString":
                t.line(list(g.coords), width, smooth=False)


def face(t, cx, cy, s=1.0, smile=True):
    """A small happy face (two shiny eyes and a smile)."""
    t.eyes(cx, cy, 90 * s, 17 * s)
    if smile:
        t.smile(cx, cy + 42 * s, 46 * s, 16 * s)


def seed(t, cx, cy, rx=14, ry=8, rot=0):
    """A little outlined seed / sesame mark (detail only)."""
    e = ellipse(cx, cy, rx, ry, rot)
    pts = list(e.exterior.coords)
    t.lines.append((pts, 7))


def rotated(geom, angle, origin=(500, 500)):
    from shapely import affinity

    return affinity.rotate(geom, angle, origin=origin)


def rot_pts(points, angle, origin=(500, 500)):
    a = math.radians(angle)
    ox, oy = origin
    c, s = math.cos(a), math.sin(a)
    return [(ox + (x - ox) * c - (y - oy) * s, oy + (x - ox) * s + (y - oy) * c) for x, y in points]


def note_shape(x, y, s=1.0, flag=True):
    """A musical note: oval head at (x, y) with a stem (and a flag)."""
    from lib import band, lens, union

    head = ellipse(x, y, 52 * s, 40 * s, -20)
    stem = band([(x + 42 * s, y - 10 * s), (x + 42 * s, y - 190 * s)], 26 * s, smooth=False)
    parts = [head, stem]
    if flag:
        parts.append(lens((x + 42 * s, y - 190 * s), 55, 120 * s, 46 * s))
    return union(*parts)
