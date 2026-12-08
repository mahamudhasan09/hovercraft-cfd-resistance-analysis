# CFD-Based Aerodynamic Resistance Analysis of a Hovercraft

![CFD](https://img.shields.io/badge/CFD-External%20Flow-2563eb)
![Rhino 3D](https://img.shields.io/badge/CAD-Rhino%203D-555555)
![SimScale](https://img.shields.io/badge/Solver%20Platform-SimScale-0078D4)
![Status](https://img.shields.io/badge/Research-Ongoing-orange)

Undergraduate thesis research | Naval Architecture and Marine Engineering | BUET

## Research overview

This project investigates hovercraft aerodynamic resistance using three-dimensional external-flow CFD. The objectives are to quantify resistance at different inlet velocities, examine pressure and velocity distributions, and assess mesh sensitivity.

[Geometry](geometry/) · [Boundary conditions](boundary_conditions/) · [Convergence](convergence/) · [Simulation results](simulation%20results/)

## Computational methodology

```mermaid
flowchart TD
 A[CAD geometry - Rhino 3D] --> B[External flow domain]
 B --> C[Mesh generation]
 C --> D[Boundary conditions]
 D --> E[CFD simulation - SimScale]
 E --> F[Convergence assessment]
 F --> G[Force extraction and resistance analysis]
```

## Computational mesh

![Mesh inspection](simulation%20results/Mesh%20Inspection.JPG)

*Uploaded mesh inspection screenshot.*

## Boundary conditions

| Inlet | Outlet |
| --- | --- |
| ![Inlet settings](boundary_conditions/Inlet%20Boundary%20Condition.JPG) | ![Outlet settings](boundary_conditions/Outlet%20Boundary%20Condition.JPG) |

## Simulation cases

| Inlet velocity | Mesh fineness | Approximate cell count |
| --- | ---: | ---: |
| 5 knots | 7 | 719,200 |
| 20 knots | 7 | 748,400 |

These are reported case settings; additional cases and mesh sensitivity checks are ongoing.

## Residual convergence

![Residual convergence plot](convergence/Residual_Convergence_Plot.JPG)

Residual histories are used alongside force histories to assess numerical convergence. A residual plot alone does not establish mesh independence or physical validation.

## Force extraction and resistance analysis

[Download forces and moments CSV](simulation%20results/Forces%20and%20moments%20Chart.csv)

The uploaded CSV contains pressure, viscous and total force components along the three coordinate axes. Aerodynamic resistance will be evaluated using the component aligned with the incoming flow, with the sign convention and averaging interval documented before reporting final values.

The resistance-versus-speed plot will be added after case identification and numerical verification.

## Repository navigation

| Directory | Contents |
| --- | --- |
| [geometry](geometry/) | CAD geometry and supporting files |
| [boundary_conditions](boundary_conditions/) | Inlet and outlet settings |
| [convergence](convergence/) | Residual history |
| [simulation results](simulation%20results/) | Mesh inspection and force data |

## Research status and limitations

This is ongoing undergraduate thesis research. Solver and turbulence-model settings, domain dimensions, mesh sensitivity, force averaging, validation and academic references will be documented as the analysis progresses. Results are preliminary; no final resistance or validation claim is made here.

## Author

**Md. Mahamudul Hasan Rabby**  
Department of Naval Architecture and Marine Engineering  
Bangladesh University of Engineering and Technology (BUET), Bangladesh
