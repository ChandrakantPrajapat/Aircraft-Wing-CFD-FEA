# AeroWing — preliminary aerodynamics utilities

A small, dependency-free Python package for transparent preliminary calculations supporting the Aircraft-Wing-CFD-FEA project.

## Included
- ISA troposphere properties (0–11 km model domain).
- Trapezoidal wing planform geometry and mean aerodynamic chord.
- Lift-equation wing-area estimate.
- Density-aware stall-speed calculation.
- Classical induced-drag coefficient estimate.

## Run tests
From this directory:

```bash
python -m unittest discover -s tests -v
```

The package uses only the Python standard library.

## Example
```python
from aerowing import isa_troposphere, trapezoidal_wing, stall_speed

atmosphere = isa_troposphere(7000)
wing = trapezoidal_wing(area_m2=17.73, aspect_ratio=9.0, taper_ratio=0.4)
vs = stall_speed(
    weight_n=4500 * 9.80665,
    area_m2=wing.area_m2,
    cl_max=2.0,
    density_kg_m3=atmosphere.density_kg_m3,
)
print(wing)
print(f"Stall speed at 7 km: {vs:.2f} m/s")
```

## Scope and limitations
These are preliminary textbook relations, not a replacement for aircraft certification methods, higher-fidelity aerodynamics, structural substantiation or solver validation. The functions validate basic inputs but do not independently validate aircraft design assumptions. Units are explicit in names and must be respected.
