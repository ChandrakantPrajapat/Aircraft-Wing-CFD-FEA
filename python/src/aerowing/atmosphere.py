"""Standard-atmosphere calculations for the troposphere."""
from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Atmosphere:
    temperature_k: float
    pressure_pa: float
    density_kg_m3: float
    speed_of_sound_m_s: float


def isa_troposphere(
    altitude_m: float,
    *,
    temperature_sl_k: float = 288.15,
    pressure_sl_pa: float = 101325.0,
    lapse_rate_k_m: float = 0.0065,
    gas_constant_j_kg_k: float = 287.05287,
    gamma: float = 1.4,
    gravity_m_s2: float = 9.80665,
) -> Atmosphere:
    """Return ISA properties for a 0–11 km troposphere model."""
    values = (altitude_m, temperature_sl_k, pressure_sl_pa, lapse_rate_k_m,
              gas_constant_j_kg_k, gamma, gravity_m_s2)
    if not all(math.isfinite(v) for v in values):
        raise ValueError("All inputs must be finite.")
    if not 0.0 <= altitude_m <= 11000.0:
        raise ValueError("Troposphere model is limited to 0–11,000 m.")
    if temperature_sl_k <= 0 or pressure_sl_pa <= 0 or lapse_rate_k_m <= 0:
        raise ValueError("Sea-level temperature, pressure and lapse rate must be positive.")
    if gas_constant_j_kg_k <= 0 or gamma <= 1 or gravity_m_s2 <= 0:
        raise ValueError("Gas constant and gravity must be positive; gamma must exceed 1.")

    temperature = temperature_sl_k - lapse_rate_k_m * altitude_m
    if temperature <= 0:
        raise ValueError("Calculated atmospheric temperature is non-positive.")
    exponent = gravity_m_s2 / (gas_constant_j_kg_k * lapse_rate_k_m)
    pressure = pressure_sl_pa * (temperature / temperature_sl_k) ** exponent
    density = pressure / (gas_constant_j_kg_k * temperature)
    sound_speed = math.sqrt(gamma * gas_constant_j_kg_k * temperature)
    return Atmosphere(temperature, pressure, density, sound_speed)
