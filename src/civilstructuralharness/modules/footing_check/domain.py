"""Linear soil pressure under a rigid rectangular footing. Pure: kN, m, kPa; no formatting.

x runs along the length B, y along the width L. Mx turns about x (it loads the footing along y), My about y.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Check:
    vertical_kn: float  # factored column load plus the weight of the footing and of the soil over it
    ex_m: float
    ey_m: float
    q_max_kpa: object  # None when the pressure needs a contact analysis the method does not cover
    contact: str  # "full", "partial" (one eccentricity outside the kern), "biaxial_partial", "uplift"
    overturning_x: object  # safety factor about each axis; None when there is no moment
    overturning_y: object
    sliding: object  # safety factor; None when there is no horizontal force


def combine(cases, factors):
    """Sum of the factored load cases: (N, Mx, My, Hx, Hy)."""
    totals = [0.0] * 5
    for name, factor in factors.items():
        for i, value in enumerate(cases[name]):
            totals[i] += factor * value
    return tuple(totals)


def check(footing, loads):
    n, mx, my, hx, hy = loads
    weight = footing.length_m * footing.width_m * footing.depth_m * footing.concrete_kn_m3 + \
        footing.length_m * footing.width_m * footing.soil_cover_m * footing.soil_kn_m3
    v = n + weight
    mx_base, my_base = mx + hy * footing.depth_m, my + hx * footing.depth_m  # horizontal forces act at the top
    if v <= 0:
        return Check(v, 0.0, 0.0, None, "uplift", None, None, None)
    ex, ey = my_base / v, mx_base / v
    b, l = footing.length_m, footing.width_m
    kern = abs(ex) / b + abs(ey) / l
    if kern <= 1 / 6:
        q, contact = v / (b * l) * (1 + 6 * abs(ex) / b + 6 * abs(ey) / l), "full"
    elif ex == 0 or ey == 0:
        e, along, across = (abs(ex), b, l) if ey == 0 else (abs(ey), l, b)
        q, contact = (2 * v / (3 * across * (along / 2 - e)), "partial") if e < along / 2 else (None, "uplift")
    else:
        q, contact = None, "biaxial_partial"
    over_x = v * l / 2 / abs(mx_base) if mx_base else None
    over_y = v * b / 2 / abs(my_base) if my_base else None
    horizontal = (hx ** 2 + hy ** 2) ** 0.5
    sliding = footing.friction * v / horizontal if horizontal else None
    return Check(v, ex, ey, q, contact, over_x, over_y, sliding)
