# Engineering audit and development register — 2026-12

## Purpose

This document records a code- and repository-based review of the preliminary wing design workflow. It separates verified repository evidence from proposed work. It is not a design substantiation or certification report.

## Current baseline

The project baseline describes a nine-seat twin-engine turboprop commuter aircraft:
- MTOW: 4,500 kg; payload: 970 kg.
- Cruise: 130 m/s at 7,000 m; target cruise CL: 0.50.
- AR: 9; taper: 0.40; preliminary wing area: 17.73 m².
- Span: 12.63 m; root/tip chords: 2.005/0.802 m; MAC: 1.489 m.
- Leading-edge sweep: 5°.
- Limit load factors: +3.8 / −1.52; positive ultimate factor: 5.7.
- Wing box baseline: front/rear spars at 25%/65% chord; rib spacing 0.5 m; skin thickness 3 mm.
- Aluminium is the current primary structure concept; alloy and allowables must be formally selected and traced.

The configuration file calls this baseline frozen on 2026-05-16. Changes should be managed as revisions rather than silent edits.

## Evidence inventory

### MATLAB
Tracked code includes preliminary sizing, NACA airfoil generation, elliptical lift distribution, half-wing shear/bending integration, preliminary spar sizing, wing-box layout, helper functions, CSV outputs and plots.

### CATIA
Tracked assets include CATPart, CATShape and STEP geometry, root/tip airfoil coordinate files, Excel/VBA automation workbooks, CATScript/VBA material and workflow notes, and a detailed airfoil import manual. The documented MATLAB → CSV → Excel/VBA → CATIA GSD point/spline process is described as working. The master wing surface and its geometric quality still require CAD-side verification.

### ANSYS
A historical commit dated 2026-07-06 titled “Sample Geometry Creation and ANSYS CFD Fluent” added an ANSYS Workbench 2025 R2 project file, a journal showing STEP geometry import and entry into meshing/Fluent setup, and references to project mesh files. The committed historical snapshot did not include sufficient solver output, convergence history, force coefficients or report evidence to establish a completed validated CFD run. Those Workbench files are not present in the current main tree. Preserve the historical evidence, but do not describe CFD as completed until the native project and result evidence are restored and reviewed.

### FEA
The current `06_FEA/README.md` was empty at audit time. No verified Mechanical solution, load transfer, mesh convergence, stress or displacement results are established by the current tracked main branch.

## Technical findings and corrections

### 1. Preliminary sizing
The main sizing script uses ISA density at 7,000 m and the cruise lift equation:
`S = W / (0.5 rho V^2 CL)`.
The stored result is approximately 17.7298 m². The sea-level density in `stall_speed.m` is not automatically an error: the script labels the result as landing stall speed, for which sea-level density is a reasonable preliminary assumption. The operating condition and density must be stated explicitly in the final report.

### 2. Lift distribution
The full-span elliptical lift distribution integrates to approximately aircraft weight. The MATLAB workflow reports 44,128 N against 44,145 N, about 0.038% difference. This is a useful numerical integration check, not a validation of the assumed elliptical loading against CFD.

### 3. Shear/bending script and CSV export
The original half-wing script integrated using descending span coordinates. This produced negative shear values while `Root_Shear = max(V)` selected the near-zero tip value rather than the root magnitude. The original CSV export transposed each 500-element vector, creating a one-row, 2,000-column file with suffixed variable names rather than 500 spanwise rows.

The development branch corrects both issues: shear and bending are reported positive under the selected convention, and the table is built from the original column vectors. The corrected MATLAB script must still be executed in MATLAB to regenerate and verify the CSV and plots; GitHub CI does not execute MATLAB.

Expected order-of-magnitude checks for the existing 1g elliptical half-wing model:
- Root shear: approximately W/2 = 22.07 kN.
- Root bending moment: approximately W b/(3 pi) = 59.16 kN m.
- The values should converge as spanwise discretization is refined.

### 4. Structural sizing consistency
The separate preliminary spar sizing script uses:
`M_root = n_ultimate W b / 8`,
which gives approximately 397.3 kN m. The ideal elliptical load integration gives:
`M_root = n_ultimate W b/(3 pi)`,
approximately 337.2 kN m for the same load factor and baseline. The Wb/8 estimate is about 17.8% higher and may be retained as a conservative simplified load idealisation, but the report must explicitly explain the load distribution used. Do not mix these two values as though they came from the same load model.

The spar-cap area calculation is a preliminary couple-force estimate, not a detailed spar section design. The number of caps, actual section geometry, shear flow, local buckling, crippling, joints, fatigue, damage tolerance and load paths remain to be assessed. Web thickness from a simple average shear stress estimate is also preliminary.

### 5. Configuration control
Hard-coded values are duplicated between MATLAB scripts. The next engineering refactor should establish one configuration file and use it consistently across sizing, lift, structural loads, CAD exports and Python. Record units and load-case identifiers with every result.

### 6. NACA/CAD geometry
The CAD airfoil workflow documents 100-point cosine-spaced coordinates, trailing-edge closure and a working GSD/VBA spline import. Verify root/tip coordinate scaling, chord, station, sweep, twist (if any), coordinate axes, trailing-edge closure and loft surface continuity in CATIA before CFD export. A visually smooth spline alone does not establish watertight CFD geometry.

### 7. CFD evidence required
For a defensible CFD case, archive:
- Geometry revision and watertightness checks.
- Domain dimensions and boundary-condition locations.
- Mesh counts, quality metrics, inflation layers and y+ evidence.
- Fluid properties at the selected flight condition.
- Mach and Reynolds numbers, angle of attack, turbulence model and solver settings.
- Residual histories and stable lift/drag monitor histories.
- Force coefficient definitions, reference area/chord, coordinate axes and force balance.
- Mesh-independence and comparison against a suitable analytical or experimental reference.

### 8. FEA evidence required
For a defensible structural case, archive:
- Geometry revision, material specification and traceable properties.
- Element types, mesh quality and mesh-convergence study.
- Supports/constraints that represent the real attachment/load path.
- Load cases and their source; pressure mapping from CFD or justified analytical loads.
- Stress, displacement, strain, reaction-force balance and failure/buckling checks.
- Assumptions and limitations, including idealised joints and shell/solid modelling choices.

## Development priorities

### P0 — correctness and traceability
1. Execute the corrected MATLAB load script and regenerate 500-row output.
2. Reconcile 1g, limit and ultimate load cases and the two root-moment idealisations.
3. Consolidate configuration inputs and units.
4. Validate airfoil/wing geometry and CAD-to-CFD export.

### P1 — solver evidence
1. Restore and inspect the historical ANSYS Workbench project or create a clean version-controlled solver case.
2. Complete CFD setup and archive converged results.
3. Build a Mechanical model with traceable loads and material data.
4. Complete mesh-convergence and force/reaction balance checks.

### P2 — portfolio packaging
1. Replace placeholder README files with accurate stage status.
2. Add selected screenshots and result plots with captions and parameter metadata.
3. Publish a concise technical report and limitations.
4. Expand the Python package and CI without presenting it as a substitute for MATLAB/ANSYS validation.

## Branch policy

The portfolio upgrade and MATLAB correction are on `portfolio/flagship-upgrade`. They have not been merged into `main`. Review and run the MATLAB correction locally before merging.
