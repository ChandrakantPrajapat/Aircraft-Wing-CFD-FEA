# Integrated Aircraft Wing Aerodynamic & Structural Design

**A reproducible preliminary aircraft-wing design workflow using MATLAB, CATIA V5, and planned CFD/FEA verification.**

> **Project status:** Preliminary analytical sizing and CAD workflow are implemented. CFD and FEA solver validation remain planned/in progress. Numerical values in this repository are preliminary design outputs, not certified aircraft design data.

## Project objective

Develop a traceable workflow that connects preliminary wing sizing, airfoil definition, CAD geometry, spanwise aerodynamic loading, preliminary structural sizing, and downstream numerical verification.

The intended engineering chain is:

`Design inputs → MATLAB sizing → Airfoil coordinates → CATIA geometry → CFD → Structural FEA → Design review`

## Current design baseline

| Parameter | Baseline |
|---|---:|
| Maximum take-off mass | 4,500 kg |
| Cruise speed | 130 m/s |
| Cruise altitude | 7,000 m |
| Cruise lift coefficient | 0.50 |
| Aspect ratio | 9.0 |
| Taper ratio | 0.40 |
| Wing area | 17.73 m² (MATLAB output: 17.7298 m²) |
| Span | 12.63 m |
| Root chord | 2.005 m |
| Tip chord | 0.802 m |
| Mean aerodynamic chord | 1.489 m |
| Leading-edge sweep | 5° |
| Front / rear spar | 25% / 65% chord |
| Rib spacing | 0.50 m |
| Skin thickness | 3 mm |

See [aircraft configuration](01_Requirements/Aircraft_Configuration_v1.md) and [MATLAB workflow](03_MATLAB/MATLAB_Workflow.md). These are a project baseline and must be checked against governing requirements before design release.

## Methodology and implementation status

| Work package | Method / tools | Repository evidence | Status |
|---|---|---|---|
| Preliminary sizing | ISA atmosphere, lift equation, wing geometry, stall and drag estimates | `03_MATLAB/Scripts/01_Preliminary_Sizing`, `03_MATLAB/Functions` | Implemented; verification needed |
| Airfoil definition | NACA 4-digit equations, cosine-spaced coordinates | `03_MATLAB/Functions`, `04_CAD/00_Master_Skeleton/Airfoils` | Implemented; geometry checks needed |
| CAD geometry | CATIA V5 GSD / VBA point and spline workflow; STEP exchange | `04_CAD` | Geometry artifacts and workflow documentation present |
| Spanwise loads | Elliptical lift assumption; numerical integration | `03_MATLAB/Scripts/02_Aerodynamics`, `03_MATLAB/Scripts/03_Loads` | Preliminary analytical model |
| Preliminary structures | Beam idealisation, root bending, cap-area and web estimates | `03_MATLAB/Scripts/03_Loads`, `03_MATLAB/Scripts/04_Structures` | Preliminary only; assumptions require review |
| CFD | External aerodynamic flow, mesh independence, turbulence-model assessment, coefficient extraction | `05_CFD`; historical Workbench project/journal evidence from July 2026 | Initial geometry import and setup activity evidenced; no validated solver results claimed |
| FEA | Wing structural model, constraints, load transfer, stress/displacement and mesh convergence | `06_FEA` | Planned; solver evidence not yet documented |

## Repository map

- `01_Requirements/` — design baseline and configuration.
- `02_Research_Papers/` — background literature.
- `03_MATLAB/` — scripts, reusable functions, CSV results and plots.
- `04_CAD/` — CATIA master geometry, airfoil inputs, automation macros and CAD workflow notes.
- `05_CFD/` — CFD methodology and future solver evidence.
- `06_FEA/` — structural FEA methodology and future solver evidence.
- `07_Report/` — technical report material.
- `08_Presentation/` — presentation material.
- `09_Portfolio_Images/` — selected project visuals.
- `10_References/` — references.

## Reproducing the MATLAB workflow

1. Install MATLAB with support for the functions used by the scripts.
2. Clone this repository.
3. Open the MATLAB project under `03_MATLAB/` or add that directory and its subfolders to the MATLAB path.
4. Run scripts in sequence: preliminary sizing, airfoil generation, lift distribution, load analysis, and wing-box definition.
5. Compare regenerated CSVs and figures with the checked-in outputs.

The current scripts contain some hard-coded parameters and assumptions. A configuration-driven runner and automated numerical tests are planned; do not assume every script is currently a one-command reproducible pipeline.

## Selected existing outputs

- [Initial sizing results](03_MATLAB/Results/Aerodynamics/initial_sizing_results.csv)
- [Lift distribution](03_MATLAB/Results/Aerodynamics/lift_distribution.csv)
- [Structural load distribution](03_MATLAB/Results/Structures/structural_load_distribution.csv)
- [Preliminary spar sizing](03_MATLAB/Results/Structures/preliminary_spar_sizing.csv)
- [Lift distribution plot](03_MATLAB/Figures/Aerodynamics/lift_distribution.png)
- [Wing-box layout plot](03_MATLAB/Figures/Structures/wing_box_layout.png)

## Preliminary result snapshot

The currently committed MATLAB output reports a wing area of approximately 17.73 m², a span of 12.63 m, a root bending moment of approximately 397 kN·m and a preliminary spar-cap area estimate of 82.8 cm². These figures are repository outputs, not independently certified or validated. Load-factor definitions, load distribution, material allowables, section idealisation and sizing assumptions must be reconciled before treating these as final design values. The preliminary stall-speed helper uses sea-level density, consistent with a landing-stall estimate; the operating condition should be stated explicitly.

## Verification and limitations

- Analytical calculations are preliminary and depend on simplified assumptions.
- Elliptical lift distribution is an idealisation; it is not a substitute for a viscous 3D CFD solution.
- Preliminary spar sizing is not a detailed airframe structural substantiation.
- Historical ANSYS Workbench 2025 R2 project and Fluent setup journal evidence exists in a July 2026 commit, but the current main branch does not retain that project folder and the historical snapshot does not establish a converged solver result. No verified ANSYS Fluent or ANSYS Mechanical solver results are claimed in this revision.
- Before presenting CFD/FEA results, record geometry version, mesh statistics, boundary conditions, solver models, convergence history, force balance, material properties, constraints, load mapping and mesh-convergence evidence.
- Check units, coordinate conventions, trailing-edge closure, load-factor conventions and consistency between CAD and analysis geometry.

## Portfolio focus

This project demonstrates aerospace design integration: analytical sizing, airfoil geometry generation, CATIA automation workflows, aerodynamic loading, preliminary structural mechanics, engineering documentation and reproducible computational tooling.

**Author:** [ChandrakantPrajapat](https://github.com/ChandrakantPrajapat)  
**Repository:** [Aircraft-Wing-CFD-FEA](https://github.com/ChandrakantPrajapat/Aircraft-Wing-CFD-FEA)
