"""A chunky stroke font (capital letters and digits) for letter and number sketches.

Each glyph is a list of strokes in a unit box (x 0..1 left to right, y 0..1 top
to bottom). `glyph_shape` thickens the strokes into one fillable shape and
`write_word` draws a word as thin outline strokes.
"""

import math

from shapely import affinity
from shapely.geometry import LineString
from shapely.ops import unary_union

from lib import QUAD, Template


def _arc(cx, cy, rx, ry, a0, a1, n=28):
    return [
        (cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
        for i in range(n + 1)
    ]


def _ring(cx, cy, rx, ry):
    return _arc(cx, cy, rx, ry, 0, 360, 48)


_P_BOWL = [(0, 0), (0.55, 0)] + _arc(0.55, 0.27, 0.42, 0.27, -90, 90) + [(0, 0.54)]

GLYPHS = {
    "A": [[(0, 1), (0.5, 0), (1, 1)], [(0.24, 0.6), (0.76, 0.6)]],
    "B": [
        [(0, 0), (0, 1)],
        [(0, 0), (0.5, 0)] + _arc(0.5, 0.25, 0.4, 0.25, -90, 90) + [(0, 0.5)],
        [(0, 0.5), (0.55, 0.5)] + _arc(0.55, 0.75, 0.45, 0.25, -90, 90) + [(0, 1)],
    ],
    "C": [_arc(0.55, 0.5, 0.5, 0.5, 45, 315)],
    "D": [[(0, 0), (0, 1)], [(0, 0), (0.4, 0)] + _arc(0.4, 0.5, 0.6, 0.5, -90, 90) + [(0, 1)]],
    "E": [[(1, 0), (0, 0), (0, 1), (1, 1)], [(0, 0.5), (0.8, 0.5)]],
    "F": [[(1, 0), (0, 0), (0, 1)], [(0, 0.5), (0.8, 0.5)]],
    "G": [_arc(0.55, 0.5, 0.5, 0.5, 0, 315), [(0.55, 0.5), (1.05, 0.5)]],
    "H": [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, 0.5), (1, 0.5)]],
    "I": [[(0.5, 0), (0.5, 1)], [(0.15, 0), (0.85, 0)], [(0.15, 1), (0.85, 1)]],
    "J": [[(0.3, 0), (1, 0)], [(0.75, 0), (0.75, 0.68)] + _arc(0.42, 0.68, 0.33, 0.32, 0, 180)],
    "K": [[(0, 0), (0, 1)], [(1, 0), (0, 0.58)], [(0.32, 0.4), (1, 1)]],
    "L": [[(0, 0), (0, 1), (0.9, 1)]],
    "M": [[(0, 1), (0, 0), (0.5, 0.62), (1, 0), (1, 1)]],
    "N": [[(0, 1), (0, 0), (1, 1), (1, 0)]],
    "O": [_ring(0.5, 0.5, 0.5, 0.5)],
    "P": [[(0, 1)] + _P_BOWL],
    "Q": [_ring(0.5, 0.5, 0.5, 0.5), [(0.62, 0.72), (1.02, 1.05)]],
    "R": [[(0, 1)] + _P_BOWL, [(0.38, 0.54), (1, 1)]],
    "S": [_arc(0.5, 0.25, 0.46, 0.25, -25, -270) + _arc(0.5, 0.75, 0.48, 0.25, -90, 155)[1:]],
    "T": [[(0, 0), (1, 0)], [(0.5, 0), (0.5, 1)]],
    "U": [[(0, 0), (0, 0.58)] + _arc(0.5, 0.58, 0.5, 0.42, 180, 0) + [(1, 0)]],
    "V": [[(0, 0), (0.5, 1), (1, 0)]],
    "W": [[(0, 0), (0.24, 1), (0.5, 0.36), (0.76, 1), (1, 0)]],
    "X": [[(0, 0), (1, 1)], [(1, 0), (0, 1)]],
    "Y": [[(0, 0), (0.5, 0.5), (1, 0)], [(0.5, 0.5), (0.5, 1)]],
    "Z": [[(0, 0), (1, 0), (0, 1), (1, 1)]],
    "0": [_ring(0.5, 0.5, 0.5, 0.5)],
    "1": [[(0.2, 0.22), (0.58, 0), (0.58, 1)], [(0.2, 1), (0.95, 1)]],
    "2": [_arc(0.5, 0.3, 0.46, 0.3, 195, 380) + [(0, 1), (1, 1)]],
    "3": [_arc(0.5, 0.26, 0.42, 0.26, 200, 450), _arc(0.5, 0.75, 0.48, 0.25, -90, 160)],
    "4": [[(0.72, 1), (0.72, 0), (0, 0.68), (1, 0.68)]],
    "5": [[(0.92, 0), (0.15, 0), (0.12, 0.45)] + _arc(0.5, 0.68, 0.46, 0.32, 225, 510)[1:]],
    "6": [_arc(0.55, 0.62, 0.5, 0.62, -60, -180), _ring(0.5, 0.7, 0.46, 0.3)],
    "7": [[(0, 0), (1, 0), (0.38, 1)]],
    "8": [_ring(0.5, 0.26, 0.38, 0.26), _ring(0.5, 0.74, 0.46, 0.26)],
    "9": [_ring(0.5, 0.3, 0.46, 0.3), _arc(0.45, 0.42, 0.51, 0.55, 0, 110)],
}

# Narrow glyphs sit in a slimmer box.
_WIDTH = {"I": 0.55, "1": 0.6, "J": 0.8}


def glyph_width(ch, h):
    return h * 0.72 * _WIDTH.get(ch, 1.0)


def _strokes(ch, x, y, h):
    w = glyph_width(ch, h)
    return [[(x + px * w, y + py * h) for px, py in stroke] for stroke in GLYPHS[ch]]


def glyph_shape(text, x, y, h, stroke, gap=None):
    """Thick fillable shape for `text` (letters/digits) with its top-left at x, y."""
    gap = gap if gap is not None else h * 0.18
    parts = []
    cx = x
    for ch in text:
        for pts in _strokes(ch, cx, y, h):
            parts.append(LineString(pts).buffer(stroke / 2, quad_segs=QUAD, cap_style=1, join_style=1))
        cx += glyph_width(ch, h) + gap
    return unary_union(parts)


def text_width(text, h, gap=None):
    gap = gap if gap is not None else h * 0.18
    return sum(glyph_width(c, h) for c in text) + gap * (len(text) - 1)


def write_word(t, word, cx, cy, max_w=820, max_h=110, width=10):
    """Writes `word` centred on cx, cy as thin outline strokes (spaces allowed)."""
    word = word.upper()
    h = max_h
    while text_width(word.replace(" ", "I"), h) > max_w:
        h *= 0.95
    x = cx - text_width(word.replace(" ", "I"), h) / 2
    gap = h * 0.18
    for ch in word:
        if ch != " ":
            for pts in _strokes(ch, x, cy - h / 2, h):
                t.lines.append((pts, width))
            x += glyph_width(ch, h) + gap
        else:
            x += glyph_width("I", h) + gap


def embed(t, factory, scale, cx, cy, min_area=2800, max_regions=12):
    """Copies another sketch into `t`, scaled about its centre and moved to cx, cy.

    Parts that would be too small for little fingers once shrunk (or that push
    the page past `max_regions`) stop being separate regions: their outline is
    kept as line art and they take the colour of whatever is underneath."""
    src = factory()
    visible, _, _ = src.build()
    by_size = sorted(visible, key=lambda v: -v[1].area)
    keep = {
        rid
        for rid, vis, _, _ in by_size[:max_regions]
        if vis.area * scale * scale >= min_area and vis.buffer(-12 / scale).area * scale * scale >= 1200
    }

    def tf(g):
        g = affinity.scale(g, scale, scale, origin=(500, 500))
        return affinity.translate(g, cx - 500, cy - 500)

    def tp(pts):
        return [(cx + (px - 500) * scale, cy + (py - 500) * scale) for px, py in pts]

    taken = {r[0] for r in t.regions}
    for rid, geom, label, demo in src.regions:
        if rid in keep:
            t.region(rid if rid not in taken else f"{src.id}_{rid}", tf(geom), demo, label=label)
    for rid, vis, _, _ in visible:
        if rid not in keep:
            for p in vis.geoms:
                t.lines.append((tp(p.exterior.coords), 7))
    for pts, w in src.lines:
        t.lines.append((tp(pts), max(6, w * scale * 1.15)))
    for geom, colour in src.dots:
        t.dots.append((tf(geom), colour))
    return src


__all__ = ["GLYPHS", "glyph_shape", "glyph_width", "text_width", "write_word", "embed", "Template"]
