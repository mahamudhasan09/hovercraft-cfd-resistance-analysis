# Resistance Analysis of a Passenger Hovercraft: CFD and Regression

![CFD](https://img.shields.io/badge/CFD-External%20Flow-2563eb)
![Rhino 3D](https://img.shields.io/badge/CAD-Rhino%203D-555555)
![SimScale](https://img.shields.io/badge/Solver%20Platform-SimScale-0078D4)
![Python](https://img.shields.io/badge/Calculations-Python-3776AB)

Undergraduate thesis research | Naval Architecture and Marine Engineering | BUET

<p align="center"><img src="visualizations/m_front_quarter.png" alt="Rhino model of the passenger hovercraft" width="520"></p>

## Research overview

This project is the preliminary design of a small amphibious passenger hovercraft for one pilot and three passengers at 20 knots. Its main aim is to compare the total resistance found by two methods at 5, 10, 15 and 20 knots:

- **Numerical method:** air drag from SimScale simulations, plus calculated momentum, wave-making and skirt drag.
- **Regression method:** an equation fitted to 25 published towing-tank measurements of an air cushion vehicle model.

At 20 knots the numerical method gives 688 N and the regression gives 651 N. Over the four speeds the regression is 5 to 15% lower.

[Geometry](geometry/) · [Simulation results](simulation%20results/) · [Results](results/) · [Calculations](calculation/)

## Rhino model

| Outside | Inside and machinery |
|---|---|
| ![Front view](visualizations/m_front_quarter.png) | ![Inside view](visualizations/m_inside.png) |

The hull is 4.0 m long and 2.0 m wide, and the loaded mass is 865 kg. The model has doors, windows, four seats, two 0.60 m lift fans, two engines, a 1.30 m ducted propeller, three rudders and safety equipment.

The simulated shape includes the hull, skirt, cabin, propeller duct and its supports, engines, shaft and rudders. Propeller blades, guards and small fittings were left out, and the propeller is not running in the simulation.

[Rhino model](geometry/Passenger_Hovercraft_Thesis.3dm) · [Simulated shape (STEP)](geometry/Hovercraft_CFD_Obstacle.stp) · [Simulated shape (Parasolid)](geometry/Hovercraft_CFD_Obstacle.x_t)

## Simulation setup

```mermaid
flowchart TD
 A[CAD geometry - Rhino 3D] --> B[External flow domain]
 B --> C[Mesh generation]
 C --> D[Boundary conditions]
 D --> E[CFD simulation - SimScale]
 E --> F[Convergence check]
 F --> G[Force extraction and resistance analysis]
```

| Item | Setting |
|---|---|
| Flow model | Steady, incompressible RANS |
| Turbulence model | k-omega SST |
| Domain | x from -24 to 16 m, y from -8 to 10 m, z from -3 to 9 m |
| Inlet | Velocity of 2.57, 5.14, 7.72 and 10.29 m/s in the negative X direction, at Max X |
| Outlet | Gauge pressure of 0 Pa, at Min X |
| Other outer faces | Symmetry |
| Craft surface | No-slip wall |
| Mesh | Standard mesher, fineness 7, about 1.3 million cells |
| Iterations | 1000 |

| Geometry in SimScale | Mesh |
|---|---|
| ![Geometry](simulation%20results/setup/Geometry%20in%20SimScale.png) | ![Mesh](simulation%20results/setup/Mesh.png) |

The air drag is the magnitude of the pressure and viscous forces on the craft in the flow direction, $D=|F_{p,x}+F_{v,x}|$.

## Air drag from the simulations

| Speed (kn) | Pressure drag (N) | Viscous drag (N) | Air drag (N) |
|---:|---:|---:|---:|
| 5 | 7.284 | 0.408 | 7.69 |
| 10 | 29.572 | 1.391 | 30.96 |
| 15 | 67.482 | 2.843 | 70.32 |
| 20 | 119.615 | 4.822 | 124.44 |

![Air drag](results/c_cfd.png)

[Download the air drag data](results/air_drag.csv)

## Mesh study at 20 knots

| Fineness | Cells (approx.) | Air drag (N) |
|---:|---:|---:|
| 3 | 709000 | 129.37 |
| 5 | 1200000 | 126.66 |
| 7 | 1300000 | 124.44 |

The drag changes by 1.8% between the last two meshes, so the fineness-7 result is close to mesh independent. No grid convergence index is claimed.

## Flow at 20 knots

| Side-view velocity | Top-view velocity |
|---|---|
| ![Side view](simulation%20results/20%20knots/Side-view%20velocity%2020%20knots.png) | ![Top view](simulation%20results/20%20knots/Top-view%20velocity%2020%20knots.png) |

![Side-view velocity close-up](simulation%20results/20%20knots/Side-view%20velocity%20close-up%2020%20knots.png)

The contours show a low-speed wake behind the cabin and the propeller duct.

| Surface pressure | Residuals |
|---|---|
| ![Surface pressure](simulation%20results/20%20knots/Surface%20pressure%2020%20knots.png) | ![Residuals](simulation%20results/20%20knots/Residuals%2020%20knots.png) |

The same set of pictures and the force data for each speed are in [5 knots](simulation%20results/5%20knots/), [10 knots](simulation%20results/10%20knots/), [15 knots](simulation%20results/15%20knots/) and [20 knots](simulation%20results/20%20knots/). The force data for the coarser meshes are in [mesh study](simulation%20results/mesh%20study/).

## Total resistance: numerical method and regression

| Speed (kn) | Air (N) | Momentum (N) | Wave-making (N) | Skirt (N) | Numerical total (N) | Regression (N) | Difference |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 7.7 | 23.3 | 125.0 | 816.3 | 972.3 | 870.8 | -10.4% |
| 10 | 31.0 | 46.6 | 504.1 | 262.2 | 843.8 | 717.8 | -14.9% |
| 15 | 70.3 | 69.9 | 282.1 | 223.6 | 645.9 | 608.3 | -5.8% |
| 20 | 124.4 | 93.2 | 184.7 | 285.8 | 688.1 | 651.3 | -5.4% |

![Total resistance from the two methods](results/c_compare.png)

![Parts of the numerical resistance](results/c_components.png)

The air drag comes from the simulations. At 20 knots it is about 18% of the total. The wave-making drag uses linear theory for a moving pressure patch, and the skirt drag is based on published model tests.

The regression equation is D/W = 0.02775 + 0.0003723 x + 0.5452 w + 0.3599/x, where x is the squared Froude number divided by the cushion loading p/(ρgL), and w is the theoretical wave drag divided by weight. It has R² = 0.92 for the 25 test points.

![Regression fit](results/c_reg_fit.png)

The two methods are not fully independent. Both use the same wave theory, and the skirt drag comes from the same model tests as the regression. The comparison shows consistency and does not replace a model test of this hull.

| Speed (kn) | Effective power, numerical (kW) | Effective power, regression (kW) |
|---:|---:|---:|
| 5 | 2.50 | 2.24 |
| 10 | 4.34 | 3.69 |
| 15 | 4.98 | 4.69 |
| 20 | 7.08 | 6.70 |

Effective power is resistance times speed. It is not the installed engine power.

[Download the total resistance data](results/total_resistance.csv)

## Calculation code

The [calculation](calculation/) folder has the Python code for the mass, cushion, resistance, regression, propulsion and stability calculations. It needs only standard Python. To run it, open that folder and use `python design.py`, which writes `results.json`.

## Repository navigation

| Folder | Contents |
| --- | --- |
| [geometry](geometry/) | Rhino model and the shape used in the simulations |
| [simulation results](simulation%20results/) | Setup pictures, and force data, residuals and flow pictures for each speed |
| [results](results/) | Air drag and total resistance data and charts |
| [calculation](calculation/) | Python code and full calculation results |
| [visualizations](visualizations/) | Pictures of the Rhino model |

## Research status and limitations

This is undergraduate thesis research and the results are preliminary.

- The simulation does not include the water surface, the lift air, the propeller blades or the propeller jet.
- The skirt drag and the regression depend on tests of a sidewall model with a lighter cushion loading.
- The air gap, efficiencies and several masses are assumed.
- No towing-tank test of this hull has been made.

## Technical references

- Sato, T. et al. (1986). [Fundamental study on marine air cushion vehicle](https://www.nmri.go.jp/service/repository_data/PNM13230201-00.pdf) (in Japanese). Report of Ship Research Institute, 23(2). Source of the model test data used in the regression.
- [SimScale documentation](https://www.simscale.com/docs/) for solver setup, boundary conditions and post-processing.
- [NASA NPARC Alliance: Verification and Validation tutorial](https://www.grc.nasa.gov/www/wind/valid/tutorial/tutorial.html) for numerical verification and grid convergence.
- [ITTC recommended procedures and guidelines](https://www.ittc.info/) for marine numerical verification.

The SimScale, NASA and ITTC links are general resources. None of these sources is experimental validation of this hovercraft.

## Author

**Md. Mahamudul Hasan Rabby**  
Department of Naval Architecture and Marine Engineering  
Bangladesh University of Engineering and Technology (BUET), Bangladesh
