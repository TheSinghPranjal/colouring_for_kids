"""A friendly child figure for sketches of kids doing things.

`kid` adds the figure's regions (hair, face, top, arms, hands, legs, shoes) in
back-to-front order and returns its key points so props can be placed in its
hands. Coordinates: `base` is the point between the feet.
"""

import math

from lib import band, circle, ellipse, poly, rect, union
from sketches.kit import rotated

ARMS = {
    # (left hand, right hand) offsets from the shoulders, before scaling.
    "down": ((-40, 230), (40, 230)),
    "up": ((-120, -230), (120, -230)),
    "out": ((-250, -10), (250, -10)),
    "wave": ((-40, 230), (150, -210)),
    "hips": ((-110, 110), (110, 110)),
    "forward": ((-150, 90), (150, 90)),
    "run": ((-180, -90), (160, 160)),
    "flex": ((-160, -170), (160, -170)),
    "hold": ((-70, 150), (70, 150)),
    "point": ((-40, 230), (230, -120)),
}

LEGS = {
    "stand": ((-45, 0), (45, 0)),
    "apart": ((-140, 0), (140, 0)),
    "run": ((-150, -40), (130, -10)),
    "kick": ((-45, 0), (200, -150)),
    "knees": ((-120, -20), (120, -20)),
    "tiptoe": ((-30, 0), (30, 0)),
}


def kid(
    t,
    cx,
    base,
    s=1.0,
    skin="peach",
    hair="brown",
    top="red",
    bottom="blue",
    shoes="black",
    arms="down",
    legs="stand",
    hair_style="short",
    skirt=False,
    prefix="",
    angle=0,
    happy=True,
):
    """Draws a child and returns {'head', 'left_hand', 'right_hand', 'neck', 'hips'}."""
    p = prefix
    hip_y = base - 170 * s
    sh_y = base - 360 * s
    head_c = (cx, base - 470 * s)
    hr = 105 * s

    def R(g):
        return rotated(g, angle, (cx, base - 300 * s)) if angle else g

    def RP(x, y):
        if not angle:
            return x, y
        a = math.radians(angle)
        ox, oy = cx, base - 300 * s
        dx, dy = x - ox, y - oy
        return ox + dx * math.cos(a) - dy * math.sin(a), oy + dx * math.sin(a) + dy * math.cos(a)

    if hair_style in ("long", "pigtails"):
        back = rect(cx - hr * 1.1, head_c[1] - hr * 0.3, hr * 2.2, hr * 1.55, hr * 0.5)
        if hair_style == "pigtails":
            back = union(circle(cx - hr * 1.15, head_c[1] + hr * 0.2, hr * 0.45), circle(cx + hr * 1.15, head_c[1] + hr * 0.2, hr * 0.45))
        t.region(f"{p}hair_back", R(back), hair, label="Hair")

    (lf, rf) = LEGS[legs]
    lfoot = (cx + lf[0] * s, base + lf[1] * s)
    rfoot = (cx + rf[0] * s, base + rf[1] * s)
    lhip, rhip = (cx - 42 * s, hip_y), (cx + 42 * s, hip_y)
    leg_geom = union(band([lhip, lfoot], 66 * s, smooth=False), band([rhip, rfoot], 66 * s, smooth=False))
    if skirt:
        t.region(f"{p}legs", R(leg_geom), skin, label="Legs")
    else:
        t.region(f"{p}legs", R(union(leg_geom, rect(cx - 90 * s, hip_y - 30 * s, 180 * s, 80 * s, 20 * s))), bottom, label="Trousers")
    t.region(f"{p}shoes", R(union(ellipse(lfoot[0] - 12 * s, lfoot[1], 52 * s, 30 * s), ellipse(rfoot[0] + 12 * s, rfoot[1], 52 * s, 30 * s))),
             shoes, label="Shoes")

    body = rect(cx - 92 * s, sh_y - 15 * s, 184 * s, hip_y - sh_y + 40 * s, 40 * s)
    if skirt:
        body = union(body, poly([(cx - 92 * s, hip_y - 30 * s), (cx + 92 * s, hip_y - 30 * s), (cx + 150 * s, hip_y + 80 * s),
                                 (cx - 150 * s, hip_y + 80 * s)], 18 * s))
    t.region(f"{p}top", R(body), top, label="Dress" if skirt else "Top")

    (la, ra) = ARMS[arms]
    lsh, rsh = (cx - 80 * s, sh_y + 20 * s), (cx + 80 * s, sh_y + 20 * s)
    lh = (lsh[0] + la[0] * s, lsh[1] + la[1] * s)
    rh = (rsh[0] + ra[0] * s, rsh[1] + ra[1] * s)

    def elbow(a, b, side):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        return (mx + side * 18 * s, my + 12 * s)

    arm_geom = union(band([lsh, elbow(lsh, lh, -1), lh], 54 * s), band([rsh, elbow(rsh, rh, 1), rh], 54 * s))
    t.region(f"{p}arms", R(arm_geom.difference(circle(*lh, 30 * s)).difference(circle(*rh, 30 * s))), top, label="Sleeves")
    t.region(f"{p}hands", R(union(circle(*lh, 34 * s), circle(*rh, 34 * s))), skin, label="Hands")

    t.region(f"{p}face", R(circle(*head_c, hr)), skin, label="Face")
    cap = circle(head_c[0], head_c[1] - hr * 0.12, hr * 1.06).difference(ellipse(head_c[0], head_c[1] + hr * 0.38, hr * 0.98, hr * 0.84))
    if hair_style == "bun":
        cap = union(cap, circle(head_c[0], head_c[1] - hr * 1.05, hr * 0.42))
    if hair_style == "curly":
        cap = union(cap, *[circle(head_c[0] + hr * math.cos(math.radians(a)), head_c[1] - hr * 0.1 + hr * math.sin(math.radians(a)) * 0.95,
                                  hr * 0.32) for a in range(190, 360, 34)])
    if hair_style != "none":  # "none": the head is covered by a hat or helmet drawn on top
        t.region(f"{p}hair", R(cap), hair, label="Hair")

    ex, ey = RP(head_c[0] - hr * 0.36, head_c[1] + hr * 0.2)
    fx, fy = RP(head_c[0] + hr * 0.36, head_c[1] + hr * 0.2)
    t.eye(ex, ey, 15 * s)
    t.eye(fx, fy, 15 * s)
    mx, my = RP(head_c[0], head_c[1] + hr * 0.5)
    if happy:
        t.smile(mx, my, 54 * s, 18 * s, max(7, 10 * s))
    return {
        "head": RP(*head_c),
        "head_r": hr,
        "left_hand": RP(*lh),
        "right_hand": RP(*rh),
        "neck": RP(cx, sh_y - 10 * s),
        "hips": RP(cx, hip_y),
        "feet": (RP(*lfoot), RP(*rfoot)),
    }


def mask_shape(head, hr):
    """An eye mask across the face of a kid drawn by `kid`."""
    x, y = head[0], head[1] + hr * 0.18
    return union(ellipse(x - hr * 0.38, y, hr * 0.36, hr * 0.26), ellipse(x + hr * 0.38, y, hr * 0.36, hr * 0.26),
                 rect(x - hr * 0.2, y - hr * 0.14, hr * 0.4, hr * 0.2))


def cape_shape(neck, s=1.0, sway=0, length=480):
    x, y = neck
    return poly([(x - 90 * s, y), (x + 90 * s, y), (x + 190 * s + sway, y + length * s), (x - 190 * s + sway, y + length * s)], 30 * s)
