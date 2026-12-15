# CFD-Based Aerodynamic Resistance Analysis of a Hovercraft

![CFD](https://img.shields.io/badge/CFD-External%20Flow-2563eb)
![Rhino 3D](https://img.shields.io/badge/CAD-Rhino%203D-555555)
![SimScale](https://img.shields.io/badge/Solver%20Platform-SimScale-0078D4)
![Status](https://img.shields.io/badge/Research-Ongoing-orange)

Undergraduate thesis research | Naval Architecture and Marine Engineering | BUET

<p align="center"><img src="visualizations/geometry_isometric.webp" alt="Rhino CAD model of the hovercraft" width="480"></p>

*Isometric view of the first CAD model, as used in the simulations.*

## Research overview

This project is the preliminary design of a small amphibious passenger hovercraft for one pilot and three passengers at 20 knots. Its main aim is to compare the total resistance found by two methods at 5, 10, 15 and 20 knots:

- **Numerical method:** air drag from SimScale simulations, plus calculated momentum, wave-making and skirt drag.
- **Regression method:** an equation fitted to 25 published towing-tank measurements of an air cushion vehicle model.

At 20 knots the numerical method gives 688 N and the regression gives 651 N. Over the four speeds the regression is 5 to 15% lower. These results use the updated geometry.

[Geometry](geometry/) · [Boundary conditions](boundary_conditions/) · [Convergence](convergence/) · [Simulation results](simulation%20results/) · [Calculations](calculation/) · [Results](results/)

## Updated Rhino model

| Outside | Inside and machinery |
|---|---|
| ![Updated model, front view](visualizations/m_front_quarter.png) | ![Updated model, inside view](visualizations/m_inside.png) |

The updated model adds doors, windows, seats, two 0.60 m lift fans, two engines, a 1.30 m ducted propeller, three rudders and safety equipment. The hull is 4.0 m long and 2.0 m wide, and the loaded mass is 865 kg.

The simulations were first run on the first model. They were then repeated on the updated geometry, which adds the propeller duct and its supports, the engines, the shaft and the rudders. Propeller blades, guards and small fittings were left out, and the propeller is not running in the simulation.

[Updated model](geometry/Passenger_Hovercraft_Thesis_updated.3dm) · [First model, as simulated](geometry/Passenger_Hovercraft_Thesis%202.3dm)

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

![Mesh cross-section](visualizations/mesh_cross_section_f7.webp)

*Longitudinal mesh cross-section, corrected 20-knot case, fineness 7.*

## Boundary conditions

| Inlet | Outlet |
| --- | --- |
| ![Inlet settings](boundary_conditions/Inlet%20Boundary%20Condition.JPG) | ![Outlet settings](boundary_conditions/Outlet%20Boundary%20Condition.JPG) |

## CFD results with the updated geometry

The same SimScale setup was used as for the first geometry. Only the shape changed. The final runs use fineness 7, with about 1.3 million cells.

| Speed (kn) | Pressure drag (N) | Viscous drag (N) | Air drag, updated (N) | Air drag, first geometry (N) | Change |
|---:|---:|---:|---:|---:|---:|
| 5 | 7.284 | 0.408 | 7.69 | 7.72 | -0.4% |
| 10 | 29.572 | 1.391 | 30.96 | 35.36 | -12.4% |
| 15 | 67.482 | 2.843 | 70.33 | 79.83 | -11.9% |
| 20 | 119.615 | 4.822 | 124.44 | 142.22 | -12.5% |

![Air drag with the updated geometry](results/c_cfd.png)

**Mesh study at 20 knots**

| Fineness | Cells (approx.) | Air drag (N) |
|---:|---:|---:|
| 3 | 709000 | 129.37 |
| 5 | 1200000 | 126.66 |
| 7 | 1300000 | 124.44 |

The drag changes by 1.8% between the last two meshes. With the first geometry it changed by 7.6%. At every mesh fineness the updated geometry gives less drag than the first geometry, so the drop comes from the shape and not from the mesh.

| Geometry in SimScale | Mesh |
|---|---|
| ![Geometry](simulation%20results/updated%20geometry/Geometry%20in%20SimScale%20updated.png) | ![Mesh](simulation%20results/updated%20geometry/Mesh%20view%20updated.png) |

**Flow at 20 knots**

| Side-view velocity | Top-view velocity |
|---|---|
| ![Side view](simulation%20results/updated%20geometry/Side-view%20velocity%20contour%2020%20knots%20updated.png) | ![Top view](simulation%20results/updated%20geometry/Top-view%20velocity%20contour%2020%20knots%20updated.png) |
| **Surface pressure** | **Residuals** |
| ![Surface pressure](simulation%20results/updated%20geometry/Surface%20pressure%2020%20knots%20updated.png) | ![Residuals](simulation%20results/updated%20geometry/Residuals%20plot%2020%20knots%20updated.png) |

The [updated geometry folder](simulation%20results/updated%20geometry/) has the force data, residuals, velocity contours, surface pressure and streamlines for 5, 10, 15 and 20 knots. The simulated shape is in [geometry/updated CFD geometry](geometry/updated%20CFD%20geometry/).

## First geometry: corrected CFD results

The sections below are the earlier simulations of the first geometry. They are kept for comparison.


All cases use bow-first relative airflow. The nominal fineness-7 meshes have different cell counts. Values below are final saved force-monitor magnitudes from the technical simulation report (8 December 2026, sections 6–7), not experimentally validated measurements.

| Speed (kn) | Cells (approx.) | Pressure drag (N) | Viscous drag (N) | Total drag (N) | Effective power (kW) |
|---:|---:|---:|---:|---:|---:|
| 5 | 719200 | 7.289 | 0.432 | 7.722 | 0.0199 |
| 10 | 748400 | 34.095 | 1.268 | 35.363 | 0.1819 |
| 15 | 748800 | 77.179 | 2.653 | 79.832 | 0.6160 |
| 20 | 748400 | 137.820 | 4.400 | 142.220 | 1.4633 |

![Resistance versus speed](results/speed_sweep.svg)

For negative-X relative airflow, resistance is the magnitude of the integrated X-directed pressure and viscous forces, $D=|F_{p,x}+F_{v,x}|$. Effective aerodynamic power is $P_E=DU$, with speed in m/s and power in W. This is not installed propulsion power.

![Effective aerodynamic power versus speed](results/effective_power.svg)

[Download corrected speed-sweep data](results/speed_sweep.csv)

## First geometry: flow visualization

All five CFD visualizations correspond to the researcher-confirmed corrected 20-knot, fineness-7 case.

| Longitudinal velocity contour | Horizontal velocity contour |
|---|---|
| ![Side velocity](visualizations/velocity_side_20kn.webp) | ![Top velocity](visualizations/velocity_top_20kn.webp) |

The contours show a downstream velocity deficit and flow deflection around the craft.

### Surface pressure

![Surface pressure](visualizations/surface_pressure_20kn.webp)

The bow exhibits elevated pressure relative to surrounding regions, consistent with deceleration of the incoming flow. Pressure loads account for approximately 96.9% of the final axial drag in this case.

### Velocity-colored streamlines

![Streamlines](visualizations/streamlines_20kn.webp)

Particle traces illustrate flow deflection and the lower-speed wake. These qualitative visualizations do not independently establish convergence, recirculation or experimental validity.

## First geometry: mesh sensitivity at 20 knots

| Fineness | Cells | Drag (N) |
|---:|---:|---:|
| 3 | ~128900 | 170.398 |
| 5 | 555806 | 153.875 |
| 7 | ~748400 | 142.220 |

![Mesh sensitivity](results/mesh_sensitivity.svg)

The medium-to-fine reduction is 7.57% relative to the medium mesh. Mesh independence is not demonstrated; no GCI or absolute error estimate is claimed.

## Total resistance: numerical method and regression

| Speed (kn) | Air (N) | Momentum (N) | Wave-making (N) | Skirt (N) | Numerical total (N) | Regression (N) | Difference |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 7.7 | 23.3 | 125.0 | 816.3 | 972.3 | 870.8 | -10.4% |
| 10 | 31.0 | 46.6 | 504.1 | 262.2 | 843.8 | 717.8 | -14.9% |
| 15 | 70.3 | 69.9 | 282.1 | 223.6 | 645.9 | 608.3 | -5.8% |
| 20 | 124.4 | 93.2 | 184.7 | 285.8 | 688.1 | 651.3 | -5.4% |

![Total resistance from the two methods](results/c_compare.png)

The air drag comes from the updated-geometry simulations. At 20 knots it is about 18% of the total. With the first geometry the numerical total at 20 knots was 706 N. The wave-making drag uses linear theory for a moving pressure patch, and the skirt drag is based on published model tests.

The regression equation is D/W = 0.02775 + 0.0003723 x + 0.5452 w + 0.3599/x, where x is the squared Froude number divided by the cushion loading p/(ρgL), and w is the theoretical wave drag divided by weight. It has R² = 0.92 for the 25 test points.

The two methods are not fully independent. Both use the same wave theory, and the skirt drag comes from the same model tests as the regression. The comparison shows consistency and does not replace a model test of this hull.

[Download the total resistance data](results/total_resistance.csv)

## Calculation code

The [calculation](calculation/) folder has the Python code for the mass, cushion, resistance, regression, propulsion and stability calculations. It needs only standard Python. To run it, open that folder and use `python design.py`, which writes `results.json`.

## Numerical setup and limitations

Steady incompressible external air flow; stationary craft; negative-X velocity at Max X, zero-gauge pressure at Min X, nominal symmetry on remaining far-field boundaries and no-slip body walls. Runs used 1000 pseudo-iterations. Earlier rear-first and incorrect-inlet cases are excluded from the corrected results. Mass balance, wall resolution, domain sensitivity and experimental validation remain outstanding. Cushion flow, water/free-surface effects, spray, skirt interactions and fan plume are excluded.

## Residual convergence

![Residual convergence plot](convergence/Residual_Convergence_Plot.JPG)

Residual histories are used alongside force histories to assess numerical convergence. A residual plot alone does not establish mesh independence or physical validation.

## Force extraction and resistance analysis

Force data, residual plots and flow pictures for each speed: [5 knots](simulation%20results/5%20knots/) · [10 knots](simulation%20results/10%20knots/) · [15 knots](simulation%20results/15%20knots/) · [20 knots, three meshes](simulation%20results/20%20knots/)

Each CSV contains pressure, viscous and total force components along the three coordinate axes. The corrected results use the magnitude of the final saved axial force; late-monitor averages are separate convergence diagnostics.

The corrected summary above is transcribed from the simulation audit; the [first uploaded CSV](simulation%20results/Forces%20and%20moments%20Chart.csv) is the 20-knot, fineness-5 case.

## Repository navigation

| Directory | Contents |
| --- | --- |
| [geometry](geometry/) | First and updated Rhino models, and the updated shape used in the simulations |
| [boundary_conditions](boundary_conditions/) | Inlet and outlet settings |
| [convergence](convergence/) | Residual history |
| [simulation results](simulation%20results/) | Force data, residuals and flow pictures for each speed, for both geometries |
| [visualizations](visualizations/) | CAD and CFD pictures, including the updated model |
| [results](results/) | Air drag, total resistance and regression data and plots |
| [calculation](calculation/) | Python code and full calculation results |

## Research status and limitations

This is undergraduate thesis research and the results are preliminary.

- The air drag changes by 1.8% between the last two meshes, so it is close to, but not fully, mesh independent.
- The simulation does not include the water surface, the lift air, the propeller blades or the propeller jet.
- The skirt drag and the regression depend on tests of a sidewall model with a lighter cushion loading.
- The air gap, efficiencies and several masses are assumed.
- No towing-tank test of this hull has been made.

## Technical references

- Sato, T. et al. (1986). [Fundamental study on marine air cushion vehicle](https://www.nmri.go.jp/service/repository_data/PNM13230201-00.pdf) (in Japanese). Report of Ship Research Institute, 23(2). Source of the model test data used in the regression.
- [SimScale documentation](https://www.simscale.com/docs/) — solver setup, boundary conditions and post-processing.
- [NASA NPARC Alliance: Verification and Validation tutorial](https://www.grc.nasa.gov/www/wind/valid/tutorial/tutorial.html) — numerical verification and grid convergence.
- [ITTC recommended procedures and guidelines](https://www.ittc.info/) — general marine engineering numerical verification context.

The SimScale, NASA and ITTC links are general resources. None of these sources is experimental validation of this hovercraft.

## Author

**Md. Mahamudul Hasan Rabby**  
Department of Naval Architecture and Marine Engineering  
Bangladesh University of Engineering and Technology (BUET), Bangladesh
