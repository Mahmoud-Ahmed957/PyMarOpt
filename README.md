# PyMarOpt

**PyMarOpt (Python Maritime Optimization)** is an open-source Python framework for the design and operational optimization of shipboard energy systems.

PyMarOpt provides a flexible optimization environment for evaluating different onboard energy technologies, their operation, fuel consumption, emissions, and economic performance under time-varying ship energy demands.

The framework is developed in Python using **Pyomo** for mathematical optimization and currently uses the **HiGHS** solver.
## PyMarOpt Framework

![PyMarOpt Framework](docs/figures/pymaropt_framework.png)
## Optimization Scope

PyMarOpt is a mixed-integer linear programming (MILP) framework for the optimal design and operation of integrated shipboard energy systems.

The framework considers four shipboard energy demands:

- **Propulsion demand:** Power required for ship propulsion.
- **Electrical demand:** Electricity required for onboard auxiliary services.
- **Thermal demand:** Heat required for onboard thermal applications.
- **Cooling demand:** Cooling required for onboard refrigeration and air-conditioning systems.

### Energy Technologies

PyMarOpt supports the following technologies:

- **MainEng:** Main Engines
- **AuxEng:** Auxiliary Engines
- **FC:** Fuel Cells
- **BESS:** Battery Energy Storage Systems
- **FB:** Fired Boilers
- **WHRE:** Waste Heat Recovery Equipment
- **HP:** Heat Pumps
- **ORC:** Organic Rankine Cycle
- **COMP:** Compressor Chillers
- **ABCH:** Absorption Chillers

Each technology can be enabled or disabled according to the energy system configuration being investigated.

### Optimization Objectives

PyMarOpt determines:

- The optimal selection and installation of candidate energy technologies.
- The optimal operating power of each installed unit over the ship operating profile.
- The operating status and startup decisions of applicable technologies.
- Fuel consumption based on part-load performance characteristics.
- Electrical, thermal, and cooling energy balances.
- Fuel costs and Well-to-Wake (WtW) CO₂ emissions and associated costs.
- Maintenance and startup costs.
- Annualized investment costs (CAPEX).

The optimization minimizes the **total annualized cost of the shipboard energy system**, subject to energy balance equations, technology operating constraints, and equipment capacity limitations.

## Installation

### Requirements

PyMarOpt requires **Python 3.11 or later**.

The main Python dependencies are:

- Pyomo — Mathematical optimization framework
- HiGHS (`highspy`) — Open-source optimization solver
- NumPy — Numerical calculations
- pandas — Data processing
- openpyxl — Excel input/output
- Matplotlib — Results visualization

These dependencies are automatically installed when installing PyMarOpt using `pip`.

**Optimization Solvers**

PyMarOpt supports two optimization solvers:

- **HiGHS:** Open-source solver installed automatically with PyMarOpt.
- **Gurobi:** Optional commercial optimization solver that requires a separate installation and an appropriate license.

The solver can be selected through the model configuration.

### Install from GitHub

PyMarOpt can be installed directly from the GitHub repository using pip:

```bash
pip install git+https://github.com/Mahmoud-Ahmed957/PyMarOpt.git
```

Alternatively, for development, clone the repository and install it in editable mode:

```bash
git clone https://github.com/Mahmoud-Ahmed957/PyMarOpt.git
cd PyMarOpt
pip install -e .

```
## Input Data

PyMarOpt uses Excel-based input files to define ship energy demands, candidate energy technologies, fuel properties, and optimization settings.

The framework uses four main input files, located in the `input_data/` directory:

- **`Demand_profile.xlsx`** — Contains the time-dependent ship energy demands, including:
  - Propulsion demand [kW]
  - Electrical demand [kW]
  - Thermal demand [kW]
  - Cooling demand [kW]

- **`Power_units.xlsx`** — Defines the technical and economic characteristics of candidate onboard energy technologies, including equipment capacities, operating performance, investment costs, and other technology-specific parameters.

- **`Fuel_properties.xlsx`** — Contains fuel characteristics, including lower heating values, fuel prices, and emission factors used to calculate fuel consumption, emissions, and associated costs.

- **`Model_settings.xlsx`** — Contains general optimization parameters, such as the number of annual trips, simulation time step, ship lifetime, technology activation settings, and economic assumptions.

Users can modify the input data to investigate different ship configurations, operating profiles, and technology combinations without changing the underlying optimization equations.

The input files must retain the expected worksheet names, column names, and data structure to ensure compatibility with the PyMarOpt data-loading module.
## Usage

PyMarOpt provides a Python-based workflow for optimizing shipboard energy systems, extracting optimization results, and visualizing system operation.

### Run the Optimization

After installing PyMarOpt, navigate to the project root directory containing the `input_data/` folder.

The optimization model can be executed using:

```bash
python -c "from pymaropt.model import solve_model; solve_model()"
```

### Generate Optimization Results

To solve the model and extract the optimization results:

```bash
python -c "from pymaropt.model import solve_model; solve_model(); import pymaropt.result"
```

The results module generates `Results.xlsx`, containing annual fuel consumption, CO₂ emissions, and economic performance indicators for the available technologies.

### Generate Plots

To solve the model, extract results, and generate operational plots:

```bash
python -c "from pymaropt.model import solve_model; solve_model(); import pymaropt.result; from pymaropt.plotting import plot_results; plot_results()"
```

The visualization module includes:

- Ship propulsion, electrical, thermal, and cooling demand profiles.
- Electrical power balance.
- Thermal power balance.
- Cooling power balance.
- Individual technology operation profiles.
- BESS charging, discharging, and State of Charge (SoC).

### Solver Configuration

PyMarOpt supports HiGHS and Gurobi through Pyomo. The solver is selected through the model configuration.

A compatible solver must be installed and accessible in the Python environment before running the optimization.

### Important Notes

- Run the commands from the project root directory so PyMarOpt can locate the Excel input files.
- When running directly from the source repository without installing the package, set `PYTHONPATH` to `src`.
- Close `Results.xlsx` before running the results extraction to avoid file-access errors.
- The optimization is solved before extracting results or generating plots. Running these commands separately therefore repeats the optimization.
```