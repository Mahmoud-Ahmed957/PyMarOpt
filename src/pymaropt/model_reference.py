# ============================================================
#        PyMarOpt - Maritime Operations Optimization
#             Core optimization model
# ============================================================

# Import libraries
import pyomo.environ as pyo
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Create optimization model
model = pyo.ConcreteModel()

# demand load
demand = pd.read_excel("input_data/Electric_demand.xlsx")
n_time_steps = len(demand)          # Determine optimization horizon
P_demand = demand["Prop.Demand [kW]"]
#
#
#
# Model settings input data
Model_settings = pd.read_excel(
    "input_data/Model_settings.xlsx",
    header=1
)
Model_settings = Model_settings.set_index("Item")
ntrip = int(Model_settings.loc["ntrip", "Value"])                       # Number of trips per year
time_step = float(Model_settings.loc["Time step [h]", "Value"])         # Time-step duration [h]
ship_life = int(Model_settings.loc["ship LT [year]", "Value"])          # Ship lifetime [years]
CO2_cost = float(Model_settings.loc["CO2 cost [€/tCO2]", "Value"])      # Emission cost €/ton
n_segments_MDOEng = int(Model_settings.loc["MDOEng segments", "Value"]) # Number of MDOEng linear segments

#
#
# Fuel properties input data
Fuel_properties = pd.read_excel(
    "input_data/Fuel_properties.xlsx",
    header=1
)
Fuel_properties = Fuel_properties.set_index("Fuel Name")
#
#
#
# MDOEng input data
MDOEng = pd.read_excel("input_data/Power_units.xlsx",sheet_name="MDOEng",header=1)
n_MDOEng = len(MDOEng)                                         # Determine number of power units
P_max_MDOEng = MDOEng["Pow.MAX [kW]"]                          # Extract max power unit
P_min_MDOEng = MDOEng["Pow.MIN[kW]"]                           # Extract min power unit
eta_max_MDOEng = MDOEng["Eff.Pmax [-]"]                        # Extract max eff.
M_cost_MDOEng = MDOEng["Mcost  [€/kWh]"]                       # Extract OPEX
k_cost_MDOEng = MDOEng["kcost [€/kW]"]                         # Extract CAPEX
startup_cost_MDOEng = MDOEng["S.up cost [€/startup]"]          # Extract start up cost
life_MDOEng = MDOEng["Useful Life [y]"]                        # Useful life [years]
discount_rate_MDOEng = MDOEng["Discount Rate"]                 # Discount rate [-]
supplier_MDOEng = MDOEng["Supplier"]                           # Engine manufacturer
model_name_MDOEng = MDOEng["Model"]                            # Engine model
fuel_type_MDOEng = MDOEng["Fuel Type"]                         # Fuel type
LHV_MDOEng = fuel_type_MDOEng.map(Fuel_properties["LHV [MJ/kg]"])
fuel_cost_MDOEng = fuel_type_MDOEng.map(Fuel_properties["Fuel Cost [€/kg]"])
TtW_MDOEng = fuel_type_MDOEng.map(Fuel_properties["TtW [gCO2/MJ]"])
WtT_MDOEng = fuel_type_MDOEng.map(Fuel_properties["WtT [gCO2/MJ]"])
eff_coeff_MDOEng = MDOEng["nor Eff. coeff"].apply(
    lambda x: [float(value) for value in x.split(";")]) # convert eff. coef into number.
CRF_MDOEng = (discount_rate_MDOEng
    * (1 + discount_rate_MDOEng) ** life_MDOEng
    / ((1 + discount_rate_MDOEng) ** life_MDOEng - 1))
#
#
# MDOEng piecewise linearization
power_breakpoints_MDOEng = [
    np.linspace(
        P_min_MDOEng[i],
        P_max_MDOEng[i],
        n_segments_MDOEng + 1
    )
    for i in range(n_MDOEng)
]
normalized_load_MDOEng = [
    power_breakpoints_MDOEng[i] / P_max_MDOEng[i]
    for i in range(n_MDOEng)
]
normalized_efficiency_MDOEng = [
    np.polyval(
        eff_coeff_MDOEng[i],
        normalized_load_MDOEng[i]
    )
    for i in range(n_MDOEng)
]
efficiency_MDOEng = [
    eta_max_MDOEng[i] * normalized_efficiency_MDOEng[i]
    for i in range(n_MDOEng)
]
fuel_consumption_MDOEng = [
    (power_breakpoints_MDOEng[i] * 3.6) /
    (LHV_MDOEng[i] * efficiency_MDOEng[i])
    for i in range(n_MDOEng)
]
# Calculate slope of each fuel-consumption segment
a_MDOEng = [
    np.diff(fuel_consumption_MDOEng[i]) /
    np.diff(power_breakpoints_MDOEng[i])
    for i in range(n_MDOEng)
]
# Calculate intercept of each fuel-consumption segment
b_MDOEng = [
    fuel_consumption_MDOEng[i][:-1] -
    a_MDOEng[i] * power_breakpoints_MDOEng[i][:-1]
    for i in range(n_MDOEng)
]
#
#
#
# ============================================================
#                        Pyomo Sets
# ============================================================
model.MDOEng = pyo.RangeSet(0, n_MDOEng - 1)
model.time = pyo.RangeSet(0, n_time_steps - 1)
model.segment_MDOEng = pyo.RangeSet(0, n_segments_MDOEng - 1)
#
#
#
# ============================================================
# Decision Variables
# ============================================================
model.P_MDOEng = pyo.Var(
    model.MDOEng,
    model.time,
    model.segment_MDOEng,
    domain=pyo.NonNegativeReals
)
model.onoff_MDOEng = pyo.Var(
    model.MDOEng,
    model.time,
    model.segment_MDOEng,
    domain=pyo.Binary
)
model.fuel_MDOEng = pyo.Var(
    model.MDOEng,
    model.time,
    model.segment_MDOEng,
    domain=pyo.NonNegativeReals
)
model.startup_MDOEng = pyo.Var(
    model.MDOEng,
    model.time,
    domain=pyo.Binary
)
model.installed_MDOEng = pyo.Var(
    model.MDOEng,
    domain=pyo.Binary
)
#
#
#
# ============================================================
# Constraints
# ============================================================
# Lower power limit for each piecewise segment
def power_lower_rule_MDOEng(model, i, t, s):
    return model.P_MDOEng[i, t, s] >= (
        power_breakpoints_MDOEng[i][s]
        * model.onoff_MDOEng[i, t, s]
    )

model.power_lower_MDOEng = pyo.Constraint(
    model.MDOEng,
    model.time,
    model.segment_MDOEng,
    rule=power_lower_rule_MDOEng
)
# Upper power limit for each piecewise segment
def power_upper_rule_MDOEng(model, i, t, s):
    return model.P_MDOEng[i, t, s] <= (
        power_breakpoints_MDOEng[i][s + 1]
        * model.onoff_MDOEng[i, t, s]
    )

model.power_upper_MDOEng = pyo.Constraint(
    model.MDOEng,
    model.time,
    model.segment_MDOEng,
    rule=power_upper_rule_MDOEng
)
# Fuel consumption for each piecewise segment
def fuel_consumption_rule_MDOEng(model, i, t, s):
    return model.fuel_MDOEng[i, t, s] == time_step * (
        a_MDOEng[i][s] * model.P_MDOEng[i, t, s]
        + b_MDOEng[i][s] * model.onoff_MDOEng[i, t, s]
    )

model.fuel_consumption_constraint_MDOEng = pyo.Constraint(
    model.MDOEng,
    model.time,
    model.segment_MDOEng,
    rule=fuel_consumption_rule_MDOEng
)
# Maximum one active piecewise segment per engine and time step
def one_segment_rule_MDOEng(model, i, t):
    return sum(
        model.onoff_MDOEng[i, t, s]
        for s in model.segment_MDOEng
    ) <= 1

model.one_segment_MDOEng = pyo.Constraint(
    model.MDOEng,
    model.time,
    rule=one_segment_rule_MDOEng
)
# Engine can operate only if it is installed
def installed_rule_MDOEng(model, i, t):
    return sum(
        model.onoff_MDOEng[i, t, s]
        for s in model.segment_MDOEng
    ) <= model.installed_MDOEng[i]

model.installed_constraint_MDOEng = pyo.Constraint(
    model.MDOEng,
    model.time,
    rule=installed_rule_MDOEng
)
# Startup constraint
def startup_rule_MDOEng(model, i, t):

    # First time step: assume engine was initially OFF
    if t == model.time.first():
        return model.startup_MDOEng[i, t] >= sum(
            model.onoff_MDOEng[i, t, s]
            for s in model.segment_MDOEng
        )

    # Other time steps
    return model.startup_MDOEng[i, t] >= (
        sum(
            model.onoff_MDOEng[i, t, s]
            for s in model.segment_MDOEng
        )
        -
        sum(
            model.onoff_MDOEng[i, t - 1, s]
            for s in model.segment_MDOEng
        )
    )
# Apply the startup rule to every engine and every time step
model.startup_constraint_MDOEng = pyo.Constraint(
    model.MDOEng,
    model.time,
    rule=startup_rule_MDOEng
)
#
#
#
# ============================================================
# General Constraints
# ============================================================
# Propulsion power balance
def propulsion_balance_rule(model, t):
    return sum(
        model.P_MDOEng[i, t, s]
        for i in model.MDOEng
        for s in model.segment_MDOEng
    ) >= P_demand[t]

model.propulsion_balance = pyo.Constraint(
    model.time,
    rule=propulsion_balance_rule
)
#
#
#
# ============================================================
# Objective Function
# ============================================================

# Annual fuel cost [€/year]
annual_fuel_cost_MDOEng = ntrip * sum(
    model.fuel_MDOEng[i, t, s] * fuel_cost_MDOEng[i]
    for i in model.MDOEng
    for t in model.time
    for s in model.segment_MDOEng
)
# Annual emission cost [€/year]
annual_emission_cost_MDOEng = ntrip * sum(
    model.fuel_MDOEng[i, t, s]
    * LHV_MDOEng[i]
    * (TtW_MDOEng[i] + WtT_MDOEng[i])
    / 1_000_000
    * CO2_cost
    for i in model.MDOEng
    for t in model.time
    for s in model.segment_MDOEng
)
# Annual maintenance cost [€/year]
annual_maintenance_cost_MDOEng = ntrip * sum(
    model.P_MDOEng[i, t, s]
    * time_step
    * M_cost_MDOEng[i]
    for i in model.MDOEng
    for t in model.time
    for s in model.segment_MDOEng
)
# Annual startup cost [€/year]
annual_startup_cost_MDOEng = ntrip * sum(
    model.startup_MDOEng[i, t]
    * startup_cost_MDOEng[i]
    for i in model.MDOEng
    for t in model.time
)
# Annualized investment cost [€/year]
annual_investment_cost_MDOEng = sum(
    model.installed_MDOEng[i]
    * P_max_MDOEng[i]
    * k_cost_MDOEng[i]
    * CRF_MDOEng[i]
    for i in model.MDOEng
)
# Total annual cost [€/year]
total_annual_cost = (
    annual_fuel_cost_MDOEng
    + annual_emission_cost_MDOEng
    + annual_maintenance_cost_MDOEng
    + annual_startup_cost_MDOEng
    + annual_investment_cost_MDOEng
)
model.objective = pyo.Objective(
    expr=total_annual_cost,
    sense=pyo.minimize
)
#
#
#
# ============================================================
# Model Check
# ============================================================
print("PyMarOpt model built successfully.")
solver = pyo.SolverFactory("highs")
results = solver.solve(model, tee=True)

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
print(objective_check_MDOEng)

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
#
#
#
# ============================================================
# FIGURES AND VISUALIZATION
# ============================================================
# Propulsion demand
time = np.arange(n_time_steps) * time_step

plt.figure()

plt.step(
    time,
    P_demand / 1000,
    where="post",
    label="Propulsion Demand"
)

plt.xlabel("Time [h]")
plt.ylabel("Power [MW]")
plt.title("Propulsion Demand")
plt.legend()
plt.grid(True)

# Propulsion power balance
plt.figure()
# Demand: positive
plt.bar(
    time,
    P_demand / 1000,
    width=time_step * 0.9,
    label="Propulsion Demand"
)

# MDO engines: negative and stacked
bottom = np.zeros(n_time_steps)

for i in model.MDOEng:
    engine_power = -sol_MDOEng_P[:, i] / 1000

    plt.bar(
        time,
        engine_power,
        width=time_step * 0.9,
        bottom=bottom,
        label=f"MDO Engine {i + 1}"
    )

    bottom += engine_power

plt.xlabel("Time [h]")
plt.ylabel("Power [MW]")
plt.title("Propulsion Power Balance")
plt.legend()
plt.grid(True)

# MDO engine operation
plt.figure()

bottom = np.zeros(n_time_steps)

for i in model.MDOEng:
    engine_power = sol_MDOEng_P[:, i] / 1000

    plt.bar(
        time,
        engine_power,
        width=time_step * 0.9,
        bottom=bottom,
        label=f"MDO Engine {i + 1}"
    )

    bottom += engine_power

plt.xlabel("Time [h]")
plt.ylabel("Power [MW]")
plt.title("MDO Engine Operation")
plt.legend()
plt.grid(True)

plt.show()