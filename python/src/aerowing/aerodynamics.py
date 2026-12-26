"""Basic aerodynamic coefficients and lift-based sizing."""
from __future__ import annotations

import math


def wing_area_from_lift(weight_n: float, density_kg_m3: float,
                        speed_m_s: float, lift_coefficient: float) -> float:
    """Wing area from W = 0.5 rho V² S CL."""
    values = (weight_n, density_kg_m3, speed_m_s, lift_coefficient)
    if not all(math.isfinite(v) for v in values):
        raise ValueError("Inputs must be finite.")
    if min(values) <= 0:
        raise ValueError("Weight, density, speed and lift coefficient must be positive.")
    return weight_n / (0.5 * density_kg_m3 * speed_m_s**2 * lift_coefficient)


def stall_speed(weight_n: float, area_m2: float,
                cl_max: float, density_kg_m3: float) -> float:
    """Stall speed at the supplied atmospheric density."""
    values = (weight_n, area_m2, cl_max, density_kg_m3)
    if not all(math.isfinite(v) for v in values):
        raise ValueError("Inputs must be finite.")
    if min(values) <= 0:
        raise ValueError("All inputs must be positive.")
    return math.sqrt(2.0 * weight_n / (density_kg_m3 * area_m2 * cl_max))


def induced_drag_coefficient(lift_coefficient: float,
                             aspect_ratio: float,
                             oswald_efficiency: float) -> float:
    """Estimate CDi using the classical finite-wing relation."""
    values = (lift_coefficient, aspect_ratio, oswald_efficiency)
    if not all(math.isfinite(v) for v in values):
        raise ValueError("Inputs must be finite.")
    if aspect_ratio <= 0 or not 0 < oswald_efficiency <= 1:
        raise ValueError("Aspect ratio must be positive and efficiency in (0, 1].")
    return lift_coefficient**2 / (math.pi * aspect_ratio * oswald_efficiency)
