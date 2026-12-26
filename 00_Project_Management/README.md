# Project management

## Project objective

Develop a traceable preliminary design and analysis of a subsonic commuter-aircraft wing, connecting MATLAB sizing, CATIA geometry, CFD, structural FEA and technical reporting.

## Work-package status

| Work package | Status | Exit evidence |
|---|---|---|
| Aircraft baseline | Defined / frozen v1 | Controlled configuration and assumptions |
| MATLAB preliminary sizing | Implemented; verification/refactor required | Reproducible calculations and tests |
| Airfoil coordinate generation | Implemented | Validated root/tip coordinate exports |
| CATIA airfoil workflow | Documented as working | Native CAD geometry and quality checks |
| Wing master geometry | Artifacts exist; verification pending | Revision-controlled watertight export |
| CFD | Historical Workbench setup evidence; solver validation pending | Mesh, setup, convergence and coefficients |
| FEA | Planned / evidence pending | Mechanical solution, load balance and convergence |
| Python package | Initial implementation; CI tests passing | Documented API, expanded test coverage |
| Final report | Incomplete | Reviewed engineering report |
| Portfolio presentation | Incomplete | Curated visuals and case study |

## Engineering change control

- Do not silently alter the frozen v1 geometry or baseline values.
- Identify each analysis with geometry revision, configuration revision, load case and software version.
- Separate assumptions, calculated outputs, solver results and validation evidence.
- Never replace missing solver evidence with illustrative plots.
- Keep development changes on a feature branch until engineering review.

## Immediate sequence

1. Execute corrected MATLAB load analysis and verify the exported data.
2. Reconcile elliptical-load and simplified spar-sizing bending moments.
3. Consolidate duplicated aircraft inputs.
4. Verify CATIA wing geometry and STEP export.
5. Restore/complete CFD evidence.
6. Define FEA load transfer and validate Mechanical results.
7. Finalize report and recruiter case study.
