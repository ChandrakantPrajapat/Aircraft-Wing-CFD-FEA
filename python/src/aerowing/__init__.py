"""Preliminary aerodynamic and wing-sizing utilities.

This package contains transparent, unit-aware engineering calculations for
educational and preliminary design use. It is not a certified design tool.
"""
from .atmosphere import Atmosphere, isa_troposphere
from .geometry import WingGeometry, trapezoidal_wing
from .aerodynamics import (
    induced_drag_coefficient,
    stall_speed,
    wing_area_from_lift,
)

__all__ = [
    "Atmosphere",
    "WingGeometry",
    "isa_troposphere",
    "trapezoidal_wing",
    "induced_drag_coefficient",
    "stall_speed",
    "wing_area_from_lift",
]
