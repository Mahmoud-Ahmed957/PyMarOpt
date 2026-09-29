# PyMarOpt

**PyMarOpt (Python Maritime Optimization)** is an open-source Python framework for the design and operational optimization of shipboard energy systems.

PyMarOpt provides a flexible optimization environment for evaluating different onboard energy technologies, their operation, fuel consumption, emissions, and economic performance under time-varying ship energy demands.

The framework is developed in Python using **Pyomo** for mathematical optimization and currently uses the **HiGHS** solver.
## PyMarOpt Framework

![PyMarOpt Framework](docs/figures/pymaropt_framework.png)
## Optimization Scope

The current version of PyMarOpt focuses on the optimal design and operation of shipboard propulsion power systems.

PyMarOpt determines:

- Which candidate power units should be installed onboard.
- The optimal operating power of each installed unit over the ship operating profile.
- The operating status and startup of each power unit.
- Fuel consumption based on part-load efficiency characteristics using piecewise linearization.
- Fuel and maintenance costs.
- Startup costs.
- Annualized investment costs (CAPEX).
- Well-to-Wake (WtW) CO₂ emissions and associated emission costs.

The optimization minimizes the total annual cost while ensuring that the ship propulsion power demand is satisfied at every time step.

## Installation

### Requirements

PyMarOpt requires **Python 3.11 or later**. The main dependencies are:

- Pyomo
- HiGHS (`highspy`)
- NumPy
- pandas
- openpyxl
- Matplotlib

### Install from GitHub

PyMarOpt can be installed directly from the GitHub repository using pip:

```bash
pip install git+https://github.com/mahmoudnaser400-collab/PyMarOpt.git
```

Alternatively, for development, clone the repository and install it in editable mode:

```bash
git clone https://github.com/mahmoudnaser400-collab/PyMarOpt.git
cd PyMarOpt
pip install -e .
```
## Input Data

PyMarOpt uses Excel-based input files to provide a simple and accessible way to define the ship energy system and optimization settings.

The current version uses four main input files:

- **`Electric_demand.xlsx`** — defines the time-dependent ship propulsion power demand.
- **`Power_units.xlsx`** — contains the technical and economic characteristics of the candidate onboard power units.
- **`Fuel_properties.xlsx`** — contains fuel properties, including lower heating value, fuel cost, and emission factors.
- **`Model_settings.xlsx`** — contains general optimization settings such as the number of annual trips, time-step duration, ship lifetime, piecewise-linearization settings, and CO₂ cost.

Users can modify the values in these Excel files according to the ship and technologies being investigated without modifying the optimization model itself.
## Usage

PyMarOpt provides a simple Python interface for building, solving, analyzing, and visualizing the optimization model.

First, import PyMarOpt:

```python
import pymaropt as pmo
```

Create the optimization model:

```python
model = pmo.Model()
```

Solve the optimization problem:

```python
model.solve()
```

Display the optimization results:

```python
model.results()
```

Visualize the results:

```python
model.plot()
```

The complete workflow can therefore be executed as:

```python
import pymaropt as pmo

model = pmo.Model()
model.solve()
model.results()
model.plot()
```