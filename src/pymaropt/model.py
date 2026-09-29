# ============================================================
#        PyMarOpt - Maritime Operations Optimization
#             Core optimization model
# ============================================================

# Import libraries
import pyomo.environ as pyo
import numpy as np

# Import input data
from .data import *

# Create optimization model
model = pyo.ConcreteModel()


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
def solve_model():
    solver = pyo.SolverFactory("highs")
    results = solver.solve(model, tee=True)
    return results