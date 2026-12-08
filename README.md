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

## Corrected CFD results

All cases use bow-first relative airflow. The nominal fineness-7 meshes have different cell counts. Values below are final saved force-monitor magnitudes from the technical simulation report (8 December 2026, sections 6–7), not experimentally validated measurements.

| Speed (kn) | Cells (approx.) | Pressure drag (N) | Viscous drag (N) | Total drag (N) | Effective power (kW) |
|---:|---:|---:|---:|---:|---:|
| 5 | 719200 | 7.289 | 0.432 | 7.722 | 0.0199 |
| 10 | 748400 | 34.095 | 1.268 | 35.363 | 0.1819 |
| 15 | 748800 | 77.179 | 2.653 | 79.832 | 0.6160 |
| 20 | 748400 | 137.820 | 4.400 | 142.220 | 1.4633 |

![Resistance versus speed](results/speed_sweep.svg)

For negative-X relative airflow, resistance is the magnitude of the integrated X-directed pressure and viscous forces, $D=|F_{p,x}+F_{v,x}|$. Effective aerodynamic power is $P_E=DU$, with speed in m/s and power in W. This is not installed propulsion power.

## Mesh sensitivity at 20 knots

| Fineness | Cells | Drag (N) |
|---:|---:|---:|
| 3 | ~128900 | 170.398 |
| 5 | 555806 | 153.875 |
| 7 | ~748400 | 142.220 |

![Mesh sensitivity](results/mesh_sensitivity.svg)

The medium-to-fine reduction is 7.57% relative to the medium mesh. Mesh independence is not demonstrated; no GCI or absolute error estimate is claimed.

## Numerical setup and limitations

Steady incompressible external air flow; stationary craft; negative-X velocity at Max X, zero-gauge pressure at Min X, nominal symmetry on remaining far-field boundaries and no-slip body walls. Runs used 1000 pseudo-iterations. Earlier rear-first and incorrect-inlet cases are excluded from the corrected results. Full residual histories, mass balance, wall resolution, domain sensitivity and experimental validation remain outstanding. Cushion flow, water/free-surface effects, spray, skirt interactions and fan plume are excluded.

## Residual convergence

![Residual convergence plot](convergence/Residual_Convergence_Plot.JPG)

Residual histories are used alongside force histories to assess numerical convergence. A residual plot alone does not establish mesh independence or physical validation.

## Force extraction and resistance analysis

[Download forces and moments CSV](simulation%20results/Forces%20and%20moments%20Chart.csv)

The uploaded CSV contains pressure, viscous and total force components along the three coordinate axes. Aerodynamic resistance will be evaluated using the component aligned with the incoming flow, with the sign convention and averaging interval documented before reporting final values.

The corrected summary above is transcribed from the simulation audit; the original CSV link is retained as historical evidence.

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
