# Import libraries
import pyomo.environ as pyo
import numpy as np
import pandas as pd

# Import optimization model and input data
from .model import model
from .data import *

# ============================================================
# RESULTS
# ============================================================
# Operational results for MDO engines
sol_MDOEng_P = np.array([
    [
        sum(
            pyo.value(model.P_MDOEng[i, t, s])
            for s in model.segment_MDOEng
        )
        for i in model.MDOEng
    ]
    for t in model.time
])
# ON/OFF status for each MDO engine
sol_MDOEng_onoff = np.array([
    [
        sum(
            pyo.value(model.onoff_MDOEng[i, t, s])
            for s in model.segment_MDOEng
        )
        for i in model.MDOEng
    ]
    for t in model.time
])
# Fuel consumption for each MDO engine [kg]
sol_MDOEng_fuel = np.array([
    [
        sum(
            pyo.value(model.fuel_MDOEng[i, t, s])
            for s in model.segment_MDOEng
        )
        for i in model.MDOEng
    ]
    for t in model.time
])
# Startup cost for each MDO engine at each time step [€]
sol_MDOEng_startup_cost = np.array([
    [
        pyo.value(model.startup_MDOEng[i, t])
        * startup_cost_MDOEng[i]
        for i in model.MDOEng
    ]
    for t in model.time
])

# ============================================================
# CO2 EMISSIONS
# ============================================================
MDOEng_fuel = np.sum(sol_MDOEng_fuel, axis=0)
MDOEng_CO2 = np.array([MDOEng_fuel[i] * LHV_MDOEng[i] * (TtW_MDOEng[i] + WtT_MDOEng[i]) / 1000 for i in model.MDOEng])

# Installed MDO engines
Installed_MDOEng = np.array([ pyo.value(model.installed_MDOEng[i]) for i in model.MDOEng])

# ============================================================
# OBJECTIVE VALUES
# ============================================================
obj_fuel_cost_MDOEng = sum(MDOEng_fuel[i] * fuel_cost_MDOEng[i] for i in model.MDOEng)
obj_CO2_cost_MDOEng = sum(MDOEng_CO2[i] * CO2_cost / 1000 for i in model.MDOEng)
obj_startup_cost_MDOEng = np.sum(sol_MDOEng_startup_cost)
obj_CAPEX_MDOEng = np.array([Installed_MDOEng[i] * P_max_MDOEng[i] * k_cost_MDOEng[i] * CRF_MDOEng[i] for i in model.MDOEng])

# Annual results
MDOEng_fuel_annual = ntrip * MDOEng_fuel
MDOEng_CO2_annual = ntrip * MDOEng_CO2
obj_fuel_cost_MDOEng_annual = ntrip * obj_fuel_cost_MDOEng
obj_CO2_cost_MDOEng_annual = ntrip * obj_CO2_cost_MDOEng
obj_startup_cost_MDOEng_annual = ntrip * obj_startup_cost_MDOEng
obj_CAPEX_MDOEng_total = np.sum(obj_CAPEX_MDOEng)
# Annual maintenance cost [€/year]
obj_maintenance_cost_MDOEng_annual = ntrip * sum(sol_MDOEng_P[t, i] * time_step
    * M_cost_MDOEng[i]
    for t in model.time
    for i in model.MDOEng
)

# Check reconstructed objective value [€/year]
objective_check_MDOEng = (
    obj_fuel_cost_MDOEng_annual
    + obj_CO2_cost_MDOEng_annual
    + obj_maintenance_cost_MDOEng_annual
    + obj_startup_cost_MDOEng_annual
    + obj_CAPEX_MDOEng_total
    - pyo.value(model.objective)
)

# Total annual cost results [M€/year]
annual_cost_results = pd.DataFrame({
    "Cost Component": [
        "Fuel Cost",
        "CO2 Cost",
        "Maintenance Cost",
        "Startup Cost",
        "CAPEX",
        "Total Annual Cost"
    ],
    "Annual Cost [M€/year]": [
        obj_fuel_cost_MDOEng_annual / 1_000_000,
        obj_CO2_cost_MDOEng_annual / 1_000_000,
        obj_maintenance_cost_MDOEng_annual / 1_000_000,
        obj_startup_cost_MDOEng_annual / 1_000_000,
        obj_CAPEX_MDOEng_total / 1_000_000,
        pyo.value(model.objective) / 1_000_000
    ]
})

# Annual physical results [ton/year]
annual_physical_results = pd.DataFrame({
    "Result": [
        "Total Fuel Consumption",
        "Total CO2 Emissions"
    ],
    "Value": [
        np.sum(MDOEng_fuel_annual) / 1000,
        np.sum(MDOEng_CO2_annual) / 1000
    ],
    "Unit": [
        "ton/year",
        "ton CO2/year"
    ]
})

# Export results to Excel
with pd.ExcelWriter("Results.xlsx", engine="openpyxl") as writer:

    annual_cost_results.to_excel(
        writer,
        sheet_name="Results",
        index=False,
        startrow=1
    )

    annual_physical_results.to_excel(
        writer,
        sheet_name="Results",
        index=False,
        startrow=len(annual_cost_results) + 4
    )


def get_results():
        return annual_cost_results