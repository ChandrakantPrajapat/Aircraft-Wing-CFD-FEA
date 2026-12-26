# Structural finite element analysis (FEA)

## Status

**Planned / evidence pending.** The repository currently does not contain a verified ANSYS Mechanical solution or sufficient solver evidence to claim completed structural validation.

## Objective

Assess the preliminary wing structure under traceable aerodynamic and inertial load cases, and quantify stress, deformation, reactions and relevant structural margins.

## Intended workflow

1. Freeze the CAD geometry revision and coordinate system.
2. Define material properties from an identified alloy/temper and traceable source.
3. Decide shell/solid idealisation and element types based on skin, spars, ribs and joints.
4. Generate a mesh and record quality metrics.
5. Define physically justified wing-root attachment constraints and load cases.
6. Transfer pressure from CFD where available, or use a clearly identified analytical load distribution.
7. Solve and check reaction-force/moment equilibrium.
8. Review displacement, principal/von Mises stress, strain, local buckling and critical load paths as appropriate.
9. Perform mesh-convergence studies and document limitations.

## Required evidence before claiming completion

- Native Workbench/Mechanical project and version.
- Geometry revision and material specification.
- Mesh statistics, element types and quality metrics.
- Boundary conditions and load-case definitions.
- Solver convergence and reaction balance.
- Stress/displacement/strain plots with units and legend ranges.
- Mesh-independence evidence.
- Engineering interpretation and margins.

## Preliminary structural calculations

The MATLAB repository includes preliminary root shear, bending and spar-cap/web estimates. These are analytical sizing estimates, not a substitute for FEA or structural substantiation. The load idealisation used for each reported bending moment must be stated; see `00_Project_Management/TECHNICAL_AUDIT_2026-12.md`.
