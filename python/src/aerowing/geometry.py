"""Trapezoidal planform geometry."""
from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class WingGeometry:
    area_m2: float
    span_m: float
    root_chord_m: float
    tip_chord_m: float
    mean_aerodynamic_chord_m: float
    taper_ratio: float
    aspect_ratio: float


def trapezoidal_wing(area_m2: float, aspect_ratio: float, taper_ratio: float) -> WingGeometry:
    """Calculate span, root/tip chord and MAC for a straight trapezoidal wing."""
    values = (area_m2, aspect_ratio, taper_ratio)
    if not all(math.isfinite(v) for v in values):
        raise ValueError("Inputs must be finite.")
    if area_m2 <= 0 or aspect_ratio <= 0:
        raise ValueError("Area and aspect ratio must be positive.")
    if not 0 < taper_ratio <= 1:
        raise ValueError("Taper ratio must be in the interval (0, 1].")

    span = math.sqrt(aspect_ratio * area_m2)
    root = 2.0 * area_m2 / (span * (1.0 + taper_ratio))
    tip = taper_ratio * root
    mac = (2.0 / 3.0) * root * (
        (1.0 + taper_ratio + taper_ratio**2) / (1.0 + taper_ratio)
    )
    return WingGeometry(area_m2, span, root, tip, mac, taper_ratio, aspect_ratio)
