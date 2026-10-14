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
# Operational results for MainEng engines
if active_MainEng == 1:
    # Power output for each Main engine [kW]
    sol_MainEng_P = np.array([
        [
            sum(
                pyo.value(model.P_MainEng[i, t, s])
                for s in model.segment_MainEng
            )
            for i in model.MainEng
        ]
        for t in model.time
    ])
    # ON/OFF status for each Main engine
    sol_MainEng_onoff = np.array([
        [
            sum(
                pyo.value(model.onoff_MainEng[i, t, s])
                for s in model.segment_MainEng
            )
            for i in model.MainEng
        ]
        for t in model.time
    ])
    # Fuel consumption for each Main engine [kg]
    sol_MainEng_fuel = np.array([
        [
            sum(
                pyo.value(model.fuel_MainEng[i, t, s])
                for s in model.segment_MainEng
            )
            for i in model.MainEng
        ]
        for t in model.time
    ])
    # Startup cost for each Main engine at each time step [€]
    sol_MainEng_startup_cost = np.array([
        [
            pyo.value(model.startup_MainEng[i, t])
            * startup_cost_MainEng[i]
            for i in model.MainEng
        ]
        for t in model.time
    ])

    # MainEng recoverable exhaust thermal power [kW]
    sol_MainEng_exhaust = np.array([
        [
            sum(pyo.value(model.P_exhaust_th_MainEng[i, t, s])
                for s in model.segment_MainEng)
            for i in model.MainEng
        ]
        for t in model.time
    ])
    # MainEng installation status
    sol_MainEng_installed = np.array([
        pyo.value(model.installed_MainEng[i])
        for i in model.MainEng
    ])

# Operational results for auxiliary engines
if active_AuxEng == 1:
    # Power output for each auxiliary engine [kW]
    sol_AuxEng_P = np.array([
        [
            sum(
                pyo.value(model.P_AuxEng[i, t, s])
                for s in model.segment_AuxEng
            )
            for i in model.AuxEng
        ]
        for t in model.time
    ])
    # ON/OFF status for each auxiliary engine
    sol_AuxEng_onoff = np.array([
        [
            sum(
                pyo.value(model.onoff_AuxEng[i, t, s])
                for s in model.segment_AuxEng
            )
            for i in model.AuxEng
        ]
        for t in model.time
    ])
    # Fuel consumption for each auxiliary engine [kg]
    sol_AuxEng_fuel = np.array([
        [
            sum(
                pyo.value(model.fuel_AuxEng[i, t, s])
                for s in model.segment_AuxEng
            )
            for i in model.AuxEng
        ]
        for t in model.time
    ])
    # Startup cost for each auxiliary engine at each time step [€]
    sol_AuxEng_startup_cost = np.array([
        [
            pyo.value(model.startup_AuxEng[i, t])
            * startup_cost_AuxEng[i]
            for i in model.AuxEng
        ]
        for t in model.time
    ])
    # AuxEng recoverable exhaust thermal power [kW]
    sol_AuxEng_exhaust = np.array([
        [
            sum(pyo.value(model.P_exhaust_th_AuxEng[i, t, s])
                for s in model.segment_AuxEng)
            for i in model.AuxEng
        ]
        for t in model.time
    ])
    # AuxEng installation status
    sol_AuxEng_installed = np.array([
        pyo.value(model.installed_AuxEng[i])
        for i in model.AuxEng
    ])

# Operational results for Fuel Cells (FC)
if active_FC == 1:
    # Power output for each fuel cell [kW]
    sol_FC_P = np.array([
        [
            sum(
                pyo.value(model.P_FC[i, t, s])
                for s in model.segment_FC
            )
            for i in model.FC
        ]
        for t in model.time
    ])
    # ON/OFF status for each fuel cell
    sol_FC_onoff = np.array([
        [
            sum(
                pyo.value(model.onoff_FC[i, t, s])
                for s in model.segment_FC
            )
            for i in model.FC
        ]
        for t in model.time
    ])
    # Fuel consumption for each fuel cell [kg]
    sol_FC_fuel = np.array([
        [
            sum(
                pyo.value(model.fuel_FC[i, t, s])
                for s in model.segment_FC
            )
            for i in model.FC
        ]
        for t in model.time
    ])
    # Startup cost for each fuel cell at each time step [€]
    sol_FC_startup_cost = np.array([
        [
            pyo.value(model.startup_FC[i, t])
            * startup_cost_FC[i]
            for i in model.FC
        ]
        for t in model.time
    ])
    # FC installation status
    sol_FC_installed = np.array([
        pyo.value(model.installed_FC[i])
        for i in model.FC
    ])

# Operational results for Battery Energy Storage System (BESS)
if active_BESS == 1:
    # Charging power [kW]
    sol_BESS_P_charge = np.array([
        [
            sum(pyo.value(model.P_charge_BESS[i, t, s])
                for s in model.segment_BESS)
            for i in model.BESS
        ]
        for t in model.time
    ])
    # Discharging power [kW]
    sol_BESS_P_discharge = np.array([
        [
            sum(pyo.value(model.P_discharge_BESS[i, t, s])
                for s in model.segment_BESS)
            for i in model.BESS
        ]
        for t in model.time
    ])
    # Charging power transferred into battery storage [kW]
    sol_BESS_P_charge_system = np.array([
        [
            sum(pyo.value(model.P_charge_system_BESS[i, t, s])
                for s in model.segment_BESS)
            for i in model.BESS
        ]
        for t in model.time
    ])
    # Discharging power withdrawn from battery storage [kW]
    sol_BESS_P_discharge_system = np.array([
        [
            sum(pyo.value(model.P_discharge_system_BESS[i, t, s])
                for s in model.segment_BESS)
            for i in model.BESS
        ]
        for t in model.time
    ])
    # Battery stored energy [kWh]
    sol_BESS_SOC = np.array([
        [
            pyo.value(model.SOC_BESS[i, t])
            for i in model.BESS
        ]
        for t in model.time
    ])
    # Battery state of charge [%]
    sol_BESS_SOC_percent = np.array([
        [
            100 * pyo.value(model.SOC_BESS[i, t])
            / capacity_BESS.iloc[i]
            if capacity_BESS.iloc[i] > 0 else 0
            for i in model.BESS
        ]
        for t in model.time
    ])
    # Charging ON/OFF status
    sol_BESS_onoff_charge = np.array([
        [
            sum(pyo.value(model.onoff_charge_BESS[i, t, s])
                for s in model.segment_BESS)
            for i in model.BESS
        ]
        for t in model.time
    ])
    # Discharging ON/OFF status
    sol_BESS_onoff_discharge = np.array([
        [
            sum(pyo.value(model.onoff_discharge_BESS[i, t, s])
                for s in model.segment_BESS)
            for i in model.BESS
        ]
        for t in model.time
    ])
    # Installation status
    sol_BESS_installed = np.array([
        pyo.value(model.installed_BESS[i])
        for i in model.BESS
    ])

# Helper function for segmented operational results
def extract_segmented(variable, units, segments):
    return np.array([
        [
            sum(pyo.value(variable[i, t, s]) for s in segments)
            for i in units
        ]
        for t in model.time
    ])
def extract_installed(variable, units):
    return np.array([
        pyo.value(variable[i])
        for i in units
    ])

# Fired Boiler (FB)
if active_FB == 1:
    # Thermal power output [kW]
    sol_FB_Q = extract_segmented(
        model.Q_FB, model.FB, model.segment_FB
    )
    # ON/OFF status
    sol_FB_onoff = extract_segmented(
        model.onoff_FB, model.FB, model.segment_FB
    )
    # Fuel consumption [model fuel units per time step]
    sol_FB_fuel = extract_segmented(
        model.fuel_FB, model.FB, model.segment_FB
    )
    # Installation status
    sol_FB_installed = extract_installed(
        model.installed_FB, model.FB
    )

# Waste Heat Recovery (WHRE)
if active_WHRE == 1:
    # Recovered thermal power output [kW]
    sol_WHRE_Q_out = extract_segmented(
        model.Q_WHRE_out, model.WHRE, model.segment_WHRE
    )
    # Required exhaust thermal input [kW]
    sol_WHRE_Q_in = extract_segmented(
        model.Q_WHRE_in, model.WHRE, model.segment_WHRE
    )
    # ON/OFF status
    sol_WHRE_onoff = extract_segmented(
        model.onoff_WHRE, model.WHRE, model.segment_WHRE
    )
    # Installation status
    sol_WHRE_installed = extract_installed(
        model.installed_WHRE, model.WHRE
    )

# Heat Pump (HP)
if active_HP == 1:
    # Heating thermal output [kW]
    sol_HP_Q_th = extract_segmented(
        model.Q_HP_th, model.HP, model.segment_HP
    )
    # Cooling output [kW]
    sol_HP_Q_cl = extract_segmented(
        model.Q_HP_cl, model.HP, model.segment_HP
    )
    # Electrical input in heating mode [kW]
    sol_HP_P_in_th = extract_segmented(
        model.P_HP_in_th, model.HP, model.segment_HP
    )
    # Electrical input in cooling mode [kW]
    sol_HP_P_in_cl = extract_segmented(
        model.P_HP_in_cl, model.HP, model.segment_HP
    )
    # Heating ON/OFF status
    sol_HP_onoff_th = extract_segmented(
        model.onoff_HP_th, model.HP, model.segment_HP
    )
    # Cooling ON/OFF status
    sol_HP_onoff_cl = extract_segmented(
        model.onoff_HP_cl, model.HP, model.segment_HP
    )
    # Installation status
    sol_HP_installed = extract_installed(
        model.installed_HP, model.HP
    )

# Organic Rankine Cycle (ORC)
if active_ORC == 1:
    # Electrical power output [kW]
    sol_ORC_P_out = extract_segmented(
        model.P_ORC_out, model.ORC, model.segment_ORC
    )
    # Thermal power input [kW]
    sol_ORC_Q_in = extract_segmented(
        model.Q_ORC_in, model.ORC, model.segment_ORC
    )
    # ON/OFF status
    sol_ORC_onoff = extract_segmented(
        model.onoff_ORC, model.ORC, model.segment_ORC
    )
    # Installation status
    sol_ORC_installed = extract_installed(
        model.installed_ORC, model.ORC
    )

# Compressor Chiller (COMP)
if active_COMP == 1:
    # Cooling power output [kW]
    sol_COMP_Q_out = extract_segmented(
        model.Q_COMP_out, model.COMP, model.segment_COMP
    )
    # Electrical power input [kW]
    sol_COMP_P_in = extract_segmented(
        model.P_COMP_in, model.COMP, model.segment_COMP
    )
    # ON/OFF status
    sol_COMP_onoff = extract_segmented(
        model.onoff_COMP, model.COMP, model.segment_COMP
    )
    # Installation status
    sol_COMP_installed = extract_installed(
        model.installed_COMP, model.COMP
    )

# Absorption Chiller (ABCH)
if active_ABCH == 1:
    # Cooling power output [kW]
    sol_ABCH_Q_out = extract_segmented(
        model.Q_ABCH_out, model.ABCH, model.segment_ABCH
    )
    # Thermal power input [kW]
    sol_ABCH_Q_in = extract_segmented(
        model.Q_ABCH_in, model.ABCH, model.segment_ABCH
    )
    # ON/OFF status
    sol_ABCH_onoff = extract_segmented(
        model.onoff_ABCH, model.ABCH, model.segment_ABCH
    )
    # Installation status
    sol_ABCH_installed = extract_installed(
        model.installed_ABCH, model.ABCH
    )

# ============================================================
# CO2 EMISSIONS
# ============================================================
# Main Engine (MainEng)
if active_MainEng == 1:
    # Total fuel consumption for each main engine [kg/trip]
    MainEng_fuel = np.sum(sol_MainEng_fuel, axis=0)
    # CO2-equivalent emissions for each main engine [kgCO2eq/trip]
    MainEng_CO2 = np.array([
        MainEng_fuel[i]
        * LHV_MainEng.iloc[i]
        * (TtW_MainEng.iloc[i] + WtT_MainEng.iloc[i])
        / 1000
        for i in model.MainEng
    ])

# Auxiliary Engine (AuxEng)
if active_AuxEng == 1:
    # Total fuel consumption for each auxiliary engine [kg/trip]
    AuxEng_fuel = np.sum(sol_AuxEng_fuel, axis=0)
    # CO2-equivalent emissions for each auxiliary engine [kgCO2eq/trip]
    AuxEng_CO2 = np.array([
        AuxEng_fuel[i]
        * LHV_AuxEng.iloc[i]
        * (TtW_AuxEng.iloc[i] + WtT_AuxEng.iloc[i])
        / 1000
        for i in model.AuxEng
    ])

# Fuel Cell (FC)
if active_FC == 1:
    # Total hydrogen consumption for each fuel cell [kg/trip]
    FC_fuel = np.sum(sol_FC_fuel, axis=0)
    # CO2-equivalent emissions for each fuel cell [kgCO2eq/trip]
    FC_CO2 = np.array([
        FC_fuel[i]
        * LHV_FC.iloc[i]
        * (TtW_FC.iloc[i] + WtT_FC.iloc[i])
        / 1000
        for i in model.FC
    ])

# Fired Boiler (FB)
if active_FB == 1:
    # Total fuel consumption for each fired boiler
    FB_fuel = np.sum(sol_FB_fuel, axis=0)
    # CO2-equivalent emissions for each fired boiler [kgCO2eq/trip]
    FB_CO2 = np.array([
        FB_fuel[i]
        * LHV_FB.iloc[i]
        * (TtW_FB.iloc[i] + WtT_FB.iloc[i])
        / 1000
        for i in model.FB
    ])

# ============================================================
# OBJECTIVE VALUES
# ============================================================
# Main Engine (MainEng)
if active_MainEng == 1:
    # Annual fuel cost [€/year]
    obj_fuel_cost_MainEng = ntrip * sum(
        MainEng_fuel[i] * fuel_cost_MainEng.iloc[i]
        for i in model.MainEng)
    # Annual CO2 emission cost [€/year]
    obj_CO2_cost_MainEng = ntrip * sum(MainEng_CO2[i] * CO2_cost / 1000 for i in model.MainEng)
    # Annual maintenance cost [€/year]
    obj_maintenance_cost_MainEng = ntrip * sum(
        sol_MainEng_P[t, i] * time_step * M_cost_MainEng.iloc[i]
        for t in range(len(model.time))
        for i in model.MainEng)
    # Annual startup cost [€/year]
    obj_startup_cost_MainEng = (
        ntrip * np.sum(sol_MainEng_startup_cost))
    # Annualized investment cost [€/year]
    obj_CAPEX_MainEng = np.array([
        sol_MainEng_installed[i]
        * P_max_MainEng.iloc[i]
        * k_cost_MainEng.iloc[i]
        * CRF_MainEng.iloc[i]
        for i in model.MainEng])

# Auxiliary Engine (AuxEng)
if active_AuxEng == 1:
    # Annual fuel cost [€/year]
    obj_fuel_cost_AuxEng = ntrip * sum(
        AuxEng_fuel[i] * fuel_cost_AuxEng.iloc[i]
        for i in model.AuxEng)
    # Annual CO2 emission cost [€/year]
    obj_CO2_cost_AuxEng = ntrip * sum(
        AuxEng_CO2[i] * CO2_cost / 1000
        for i in model.AuxEng)
    # Annual maintenance cost [€/year]
    obj_maintenance_cost_AuxEng = ntrip * sum(
        sol_AuxEng_P[t, i] * time_step * M_cost_AuxEng.iloc[i]
        for t in range(len(model.time))
        for i in model.AuxEng)
    # Annual startup cost [€/year]
    obj_startup_cost_AuxEng = (
        ntrip * np.sum(sol_AuxEng_startup_cost))
    # Annualized investment cost [€/year]
    obj_CAPEX_AuxEng = np.array([
        sol_AuxEng_installed[i]
        * P_max_AuxEng.iloc[i]
        * k_cost_AuxEng.iloc[i]
        * CRF_AuxEng.iloc[i]
        for i in model.AuxEng])

# Fuel Cell (FC)
if active_FC == 1:
    # Annual hydrogen cost [€/year]
    obj_fuel_cost_FC = ntrip * sum(
        FC_fuel[i] * fuel_cost_FC.iloc[i]
        for i in model.FC)
    # Annual CO2 emission cost [€/year]
    obj_CO2_cost_FC = ntrip * sum(
        FC_CO2[i] * CO2_cost / 1000
        for i in model.FC)
    # Annual maintenance cost [€/year]
    obj_maintenance_cost_FC = ntrip * sum(
        sol_FC_P[t, i] * time_step * M_cost_FC.iloc[i]
        for t in range(len(model.time))
        for i in model.FC)
    # Annual startup cost [€/year]
    obj_startup_cost_FC = (
        ntrip * np.sum(sol_FC_startup_cost))
    # Annualized investment cost [€/year]
    obj_CAPEX_FC = np.array([
        sol_FC_installed[i]
        * P_max_FC.iloc[i]
        * k_cost_FC.iloc[i]
        * CRF_FC.iloc[i]
        for i in model.FC])

# Battery Energy Storage System (BESS)
if active_BESS == 1:
    # Annual charging cost [€/year]
    obj_charging_cost_BESS = ntrip * sum(
        sol_BESS_P_charge[t, i]
        * time_step
        * charge_cost_BESS.iloc[i]
        for t in range(len(model.time))
        for i in model.BESS)
    # Annualized investment cost [€/year]
    obj_CAPEX_BESS = np.array([
        sol_BESS_installed[i]
        * capacity_BESS.iloc[i]
        * k_cost_BESS.iloc[i]
        * CRF_BESS.iloc[i]
        for i in model.BESS])

# Fired Boiler (FB)
if active_FB == 1:
    # Annual fuel cost [€/year]
    obj_fuel_cost_FB = ntrip * sum(
        FB_fuel[i] * fuel_cost_FB.iloc[i]
        for i in model.FB)
    # Annual CO2 emission cost [€/year]
    obj_CO2_cost_FB = ntrip * sum(
        FB_CO2[i] * CO2_cost / 1000
        for i in model.FB)
    # Annual maintenance cost [€/year]
    obj_maintenance_cost_FB = ntrip * sum(
        sol_FB_Q[t, i]
        * time_step
        * M_cost_FB.iloc[i]
        for t in range(len(model.time))
        for i in model.FB)
    # Annualized investment cost [€/year]
    obj_CAPEX_FB = np.array([
        sol_FB_installed[i]
        * P_max_FB.iloc[i]
        * k_cost_FB.iloc[i]
        * CRF_FB.iloc[i]
        for i in model.FB])

# Waste Heat Recovery (WHRE)
if active_WHRE == 1:
    # Annualized investment cost [€/year]
    obj_CAPEX_WHRE = np.array([
        sol_WHRE_installed[i]
        * P_max_WHRE.iloc[i]
        * k_cost_WHRE.iloc[i]
        * CRF_WHRE.iloc[i]
        for i in model.WHRE])

# Heat Pump (HP)
if active_HP == 1:
    # Annualized investment cost [€/year]
    obj_CAPEX_HP = np.array([
        sol_HP_installed[i]
        * P_th_max_HP.iloc[i]
        * k_cost_HP.iloc[i]
        * CRF_HP.iloc[i]
        for i in model.HP])

# Organic Rankine Cycle (ORC)
if active_ORC == 1:
    # Annualized investment cost [€/year]
    obj_CAPEX_ORC = np.array([
        sol_ORC_installed[i]
        * P_th_max_ORC.iloc[i]
        * k_cost_ORC.iloc[i]
        * CRF_ORC.iloc[i]
        for i in model.ORC])

# Compressor Chiller (COMP)
if active_COMP == 1:
    # Annual maintenance cost [€/year]
    obj_maintenance_cost_COMP = ntrip * sum(
        sol_COMP_Q_out[t, i]
        * time_step
        * M_cost_COMP.iloc[i]
        for t in range(len(model.time))
        for i in model.COMP)
    # Annualized investment cost [€/year]
    obj_CAPEX_COMP = np.array([
        sol_COMP_installed[i]
        * P_cl_max_COMP.iloc[i]
        * k_cost_COMP.iloc[i]
        * CRF_COMP.iloc[i]
        for i in model.COMP])

# Absorption Chiller (ABCH)
if active_ABCH == 1:
    # Annualized investment cost [€/year]
    obj_CAPEX_ABCH = np.array([
        sol_ABCH_installed[i]
        * P_cl_max_ABCH.iloc[i]
        * k_cost_ABCH.iloc[i]
        * CRF_ABCH.iloc[i]
        for i in model.ABCH])

# ============================================================
# OBJECTIVE FUNCTION VERIFICATION
# ============================================================
# Objective value directly from Pyomo [€/year]
obj_total = pyo.value(model.objective)
print("Total annualized cost [€/year]:", obj_total)

# ============================================================
# ANNUAL RESULTS
# ============================================================
# Main Engine (MainEng)
if active_MainEng == 1:
    MainEng_fuel_annual = ntrip * MainEng_fuel                      # [kg/year]
    MainEng_CO2_annual = ntrip * MainEng_CO2                        # [kgCO2eq/year]
    MainEng_Fuel_cost_annual = obj_fuel_cost_MainEng                # [€/year]
    MainEng_CO2_cost_annual = obj_CO2_cost_MainEng                  # [€/year]
    MainEng_Maintenance_cost_annual = obj_maintenance_cost_MainEng  # [€/year]
    MainEng_Startup_cost_annual = obj_startup_cost_MainEng          # [€/year]
    MainEng_CAPEX_annual = np.sum(obj_CAPEX_MainEng)                # [€/year]
    MainEng_Total_cost_annual = (                                   # [€/year]
        MainEng_Fuel_cost_annual
        + MainEng_CO2_cost_annual
        + MainEng_Maintenance_cost_annual
        + MainEng_Startup_cost_annual
        + MainEng_CAPEX_annual
    )

# Auxiliary Engine (AuxEng)
if active_AuxEng == 1:
    AuxEng_fuel_annual = ntrip * AuxEng_fuel                      # [kg/year]
    AuxEng_CO2_annual = ntrip * AuxEng_CO2                        # [kgCO2eq/year]
    AuxEng_Fuel_cost_annual = obj_fuel_cost_AuxEng                # [€/year]
    AuxEng_CO2_cost_annual = obj_CO2_cost_AuxEng                  # [€/year]
    AuxEng_Maintenance_cost_annual = obj_maintenance_cost_AuxEng  # [€/year]
    AuxEng_Startup_cost_annual = obj_startup_cost_AuxEng          # [€/year]
    AuxEng_CAPEX_annual = np.sum(obj_CAPEX_AuxEng)                # [€/year]
    AuxEng_Total_cost_annual = (                                  # [€/year]
        AuxEng_Fuel_cost_annual
        + AuxEng_CO2_cost_annual
        + AuxEng_Maintenance_cost_annual
        + AuxEng_Startup_cost_annual
        + AuxEng_CAPEX_annual
    )

# Fuel Cell (FC)
if active_FC == 1:
    FC_fuel_annual = ntrip * FC_fuel                         # [kg/year]
    FC_CO2_annual = ntrip * FC_CO2                           # [kgCO2eq/year]
    FC_Fuel_cost_annual = obj_fuel_cost_FC                   # [€/year]
    FC_CO2_cost_annual = obj_CO2_cost_FC                     # [€/year]
    FC_Maintenance_cost_annual = obj_maintenance_cost_FC     # [€/year]
    FC_Startup_cost_annual = obj_startup_cost_FC             # [€/year]
    FC_CAPEX_annual = np.sum(obj_CAPEX_FC)                   # [€/year]
    FC_Total_cost_annual = (                                 # [€/year]
        FC_Fuel_cost_annual
        + FC_CO2_cost_annual
        + FC_Maintenance_cost_annual
        + FC_Startup_cost_annual
        + FC_CAPEX_annual
    )

# Battery Energy Storage System (BESS)
if active_BESS == 1:
    BESS_Charging_cost_annual = obj_charging_cost_BESS       # [€/year]
    BESS_CAPEX_annual = np.sum(obj_CAPEX_BESS)               # [€/year]
    BESS_Total_cost_annual = (                               # [€/year]
        BESS_Charging_cost_annual
        + BESS_CAPEX_annual
    )

# Fired Boiler (FB)
if active_FB == 1:
    FB_fuel_annual = ntrip * FB_fuel                         # [kg/year]
    FB_CO2_annual = ntrip * FB_CO2                           # [kgCO2eq/year]
    FB_Fuel_cost_annual = obj_fuel_cost_FB                   # [€/year]
    FB_CO2_cost_annual = obj_CO2_cost_FB                     # [€/year]
    FB_Maintenance_cost_annual = obj_maintenance_cost_FB     # [€/year]
    FB_CAPEX_annual = np.sum(obj_CAPEX_FB)                   # [€/year]
    FB_Total_cost_annual = (                                 # [€/year]
        FB_Fuel_cost_annual
        + FB_CO2_cost_annual
        + FB_Maintenance_cost_annual
        + FB_CAPEX_annual
    )

# Waste Heat Recovery (WHRE)
if active_WHRE == 1:
    WHRE_CAPEX_annual = np.sum(obj_CAPEX_WHRE)               # [€/year]
    WHRE_Total_cost_annual = WHRE_CAPEX_annual               # [€/year]

# Heat Pump (HP)
if active_HP == 1:
    HP_CAPEX_annual = np.sum(obj_CAPEX_HP)                   # [€/year]
    HP_Total_cost_annual = HP_CAPEX_annual                   # [€/year]

# Organic Rankine Cycle (ORC)
if active_ORC == 1:
    ORC_CAPEX_annual = np.sum(obj_CAPEX_ORC)                 # [€/year]
    ORC_Total_cost_annual = ORC_CAPEX_annual                 # [€/year]

# Compressor Chiller (COMP)
if active_COMP == 1:
    COMP_Maintenance_cost_annual = obj_maintenance_cost_COMP # [€/year]
    COMP_CAPEX_annual = np.sum(obj_CAPEX_COMP)               # [€/year]
    COMP_Total_cost_annual = (                               # [€/year]
        COMP_Maintenance_cost_annual
        + COMP_CAPEX_annual
    )

# Absorption Chiller (ABCH)
if active_ABCH == 1:
    ABCH_CAPEX_annual = np.sum(obj_CAPEX_ABCH)               # [€/year]
    ABCH_Total_cost_annual = ABCH_CAPEX_annual               # [€/year]

# ============================================================
# OBJECTIVE CHECK
# ============================================================
# Initialize reconstructed annual objective [€/year]
objective_check = 0
# Main Engine (MainEng)
if active_MainEng == 1:
    objective_check += MainEng_Total_cost_annual

# Auxiliary Engine (AuxEng)
if active_AuxEng == 1:
    objective_check += AuxEng_Total_cost_annual

# Fuel Cell (FC)
if active_FC == 1:
    objective_check += FC_Total_cost_annual

# Battery Energy Storage System (BESS)
if active_BESS == 1:
    objective_check += BESS_Total_cost_annual

# Fired Boiler (FB)
if active_FB == 1:
    objective_check += FB_Total_cost_annual

# Waste Heat Recovery (WHRE)
if active_WHRE == 1:
    objective_check += WHRE_Total_cost_annual

# Heat Pump (HP)
if active_HP == 1:
    objective_check += HP_Total_cost_annual

# Organic Rankine Cycle (ORC)
if active_ORC == 1:
    objective_check += ORC_Total_cost_annual

# Compressor Chiller (COMP)
if active_COMP == 1:
    objective_check += COMP_Total_cost_annual

# Absorption Chiller (ABCH)
if active_ABCH == 1:
    objective_check += ABCH_Total_cost_annual

# Objective value from Pyomo [€/year]
objective_model = pyo.value(model.objective)
# Difference between reconstructed and model objective [€/year]
objective_difference = objective_check - objective_model
# Absolute difference [€/year]
objective_absolute_difference = abs(objective_difference)
# Check whether both objectives match
objective_match = np.isclose(
    objective_check,
    objective_model,
    rtol=1e-6,
    atol=1e-4
)

# Display results
print(f"Reconstructed annual objective: {objective_check:,.2f} €/year")
print(f"Pyomo annual objective:         {objective_model:,.2f} €/year")
print(f"Objective difference:          {objective_difference:,.6f} €/year")
print(f"Objective check passed:        {objective_match}")


# ============================================================
# ANNUAL FUEL ENERGY CONSUMPTION [GWh/year]
# ============================================================

MainEng_energy_annual = (
    np.sum(MainEng_fuel_annual * LHV_MainEng.to_numpy())
    / 3600000
    if active_MainEng == 1 else 0
)

AuxEng_energy_annual = (
    np.sum(AuxEng_fuel_annual * LHV_AuxEng.to_numpy())
    / 3600000
    if active_AuxEng == 1 else 0
)

FC_energy_annual = (
    np.sum(FC_fuel_annual * LHV_FC.to_numpy())
    / 3600000
    if active_FC == 1 else 0
)

FB_energy_annual = (
    np.sum(FB_fuel_annual * LHV_FB.to_numpy())
    / 3600000
    if active_FB == 1 else 0
)


# ============================================================
# TECHNOLOGY RESULTS
# ============================================================
# Initialize results for all technologies
technology_data = []
# Main Engine (MainEng)
if active_MainEng == 1:
    technology_data.append({
        "Technology": "MainEng",
        "Fuel Consumption [ton/year]": np.sum(MainEng_fuel_annual) / 1000,
        "Energy Consumption [GWh/year]": MainEng_energy_annual,
        "CO2 Emissions [ton/year]": np.sum(MainEng_CO2_annual) / 1000,
        "Fuel Cost [M€/year]": MainEng_Fuel_cost_annual / 1_000_000,
        "CO2 Cost [M€/year]": MainEng_CO2_cost_annual / 1_000_000,
        "Maintenance Cost [M€/year]": MainEng_Maintenance_cost_annual / 1_000_000,
        "Startup Cost [M€/year]": MainEng_Startup_cost_annual / 1_000_000,
        "Charging Cost [M€/year]": 0,
        "CAPEX [M€/year]": MainEng_CAPEX_annual / 1_000_000,
        "Total Cost [M€/year]": MainEng_Total_cost_annual / 1_000_000
    })

# Auxiliary Engine (AuxEng)
if active_AuxEng == 1:
    technology_data.append({
        "Technology": "AuxEng",
        "Fuel Consumption [ton/year]": np.sum(AuxEng_fuel_annual) / 1000,
        "Energy Consumption [GWh/year]": AuxEng_energy_annual,
        "CO2 Emissions [ton/year]": np.sum(AuxEng_CO2_annual) / 1000,
        "Fuel Cost [M€/year]": AuxEng_Fuel_cost_annual / 1_000_000,
        "CO2 Cost [M€/year]": AuxEng_CO2_cost_annual / 1_000_000,
        "Maintenance Cost [M€/year]": AuxEng_Maintenance_cost_annual / 1_000_000,
        "Startup Cost [M€/year]": AuxEng_Startup_cost_annual / 1_000_000,
        "Charging Cost [M€/year]": 0,
        "CAPEX [M€/year]": AuxEng_CAPEX_annual / 1_000_000,
        "Total Cost [M€/year]": AuxEng_Total_cost_annual / 1_000_000
    })

# Fuel Cell (FC)
if active_FC == 1:
    technology_data.append({
        "Technology": "FC",
        "Fuel Consumption [ton/year]": np.sum(FC_fuel_annual) / 1000,
        "Energy Consumption [GWh/year]": FC_energy_annual,
        "CO2 Emissions [ton/year]": np.sum(FC_CO2_annual) / 1000,
        "Fuel Cost [M€/year]": FC_Fuel_cost_annual / 1_000_000,
        "CO2 Cost [M€/year]": FC_CO2_cost_annual / 1_000_000,
        "Maintenance Cost [M€/year]": FC_Maintenance_cost_annual / 1_000_000,
        "Startup Cost [M€/year]": FC_Startup_cost_annual / 1_000_000,
        "Charging Cost [M€/year]": 0,
        "CAPEX [M€/year]": FC_CAPEX_annual / 1_000_000,
        "Total Cost [M€/year]": FC_Total_cost_annual / 1_000_000
    })

# Battery Energy Storage System (BESS)
if active_BESS == 1:
    technology_data.append({
        "Technology": "BESS",
        "Fuel Consumption [ton/year]": 0,
        "Energy Consumption [GWh/year]": 0,
        "CO2 Emissions [ton/year]": 0,
        "Fuel Cost [M€/year]": 0,
        "CO2 Cost [M€/year]": 0,
        "Maintenance Cost [M€/year]": 0,
        "Startup Cost [M€/year]": 0,
        "Charging Cost [M€/year]": BESS_Charging_cost_annual / 1_000_000,
        "CAPEX [M€/year]": BESS_CAPEX_annual / 1_000_000,
        "Total Cost [M€/year]": BESS_Total_cost_annual / 1_000_000
    })

# Fired Boiler (FB)
if active_FB == 1:
    technology_data.append({
        "Technology": "FB",
        "Fuel Consumption [ton/year]": np.sum(FB_fuel_annual) / 1000,
        "Energy Consumption [GWh/year]": FB_energy_annual,
        "CO2 Emissions [ton/year]": np.sum(FB_CO2_annual) / 1000,
        "Fuel Cost [M€/year]": FB_Fuel_cost_annual / 1_000_000,
        "CO2 Cost [M€/year]": FB_CO2_cost_annual / 1_000_000,
        "Maintenance Cost [M€/year]": FB_Maintenance_cost_annual / 1_000_000,
        "Startup Cost [M€/year]": 0,
        "Charging Cost [M€/year]": 0,
        "CAPEX [M€/year]": FB_CAPEX_annual / 1_000_000,
        "Total Cost [M€/year]": FB_Total_cost_annual / 1_000_000
    })

# Waste Heat Recovery (WHRE)
if active_WHRE == 1:
    technology_data.append({
        "Technology": "WHRE",
        "Fuel Consumption [ton/year]": 0,
        "Energy Consumption [GWh/year]": 0,
        "CO2 Emissions [ton/year]": 0,
        "Fuel Cost [M€/year]": 0,
        "CO2 Cost [M€/year]": 0,
        "Maintenance Cost [M€/year]": 0,
        "Startup Cost [M€/year]": 0,
        "Charging Cost [M€/year]": 0,
        "CAPEX [M€/year]": WHRE_CAPEX_annual / 1_000_000,
        "Total Cost [M€/year]": WHRE_Total_cost_annual / 1_000_000
    })

# Heat Pump (HP)
if active_HP == 1:
    technology_data.append({
        "Technology": "HP",
        "Fuel Consumption [ton/year]": 0,
        "Energy Consumption [GWh/year]": 0,
        "CO2 Emissions [ton/year]": 0,
        "Fuel Cost [M€/year]": 0,
        "CO2 Cost [M€/year]": 0,
        "Maintenance Cost [M€/year]": 0,
        "Startup Cost [M€/year]": 0,
        "Charging Cost [M€/year]": 0,
        "CAPEX [M€/year]": HP_CAPEX_annual / 1_000_000,
        "Total Cost [M€/year]": HP_Total_cost_annual / 1_000_000
    })

# Organic Rankine Cycle (ORC)
if active_ORC == 1:
    technology_data.append({
        "Technology": "ORC",
        "Fuel Consumption [ton/year]": 0,
        "Energy Consumption [GWh/year]": 0,
        "CO2 Emissions [ton/year]": 0,
        "Fuel Cost [M€/year]": 0,
        "CO2 Cost [M€/year]": 0,
        "Maintenance Cost [M€/year]": 0,
        "Startup Cost [M€/year]": 0,
        "Charging Cost [M€/year]": 0,
        "CAPEX [M€/year]": ORC_CAPEX_annual / 1_000_000,
        "Total Cost [M€/year]": ORC_Total_cost_annual / 1_000_000
    })

# Compressor Chiller (COMP)
if active_COMP == 1:
    technology_data.append({
        "Technology": "COMP",
        "Fuel Consumption [ton/year]": 0,
        "Energy Consumption [GWh/year]": 0,
        "CO2 Emissions [ton/year]": 0,
        "Fuel Cost [M€/year]": 0,
        "CO2 Cost [M€/year]": 0,
        "Maintenance Cost [M€/year]": COMP_Maintenance_cost_annual / 1_000_000,
        "Startup Cost [M€/year]": 0,
        "Charging Cost [M€/year]": 0,
        "CAPEX [M€/year]": COMP_CAPEX_annual / 1_000_000,
        "Total Cost [M€/year]": COMP_Total_cost_annual / 1_000_000
    })

# Absorption Chiller (ABCH)
if active_ABCH == 1:
    technology_data.append({
        "Technology": "ABCH",
        "Fuel Consumption [ton/year]": 0,
        "Energy Consumption [GWh/year]": 0,
        "CO2 Emissions [ton/year]": 0,
        "Fuel Cost [M€/year]": 0,
        "CO2 Cost [M€/year]": 0,
        "Maintenance Cost [M€/year]": 0,
        "Startup Cost [M€/year]": 0,
        "Charging Cost [M€/year]": 0,
        "CAPEX [M€/year]": ABCH_CAPEX_annual / 1_000_000,
        "Total Cost [M€/year]": ABCH_Total_cost_annual / 1_000_000
    })

# ============================================================
# RESULTS TABLE
# ============================================================
technology_results = pd.DataFrame(
    technology_data,
    columns=[
        "Technology",
        "Fuel Consumption [ton/year]",
        "Energy Consumption [GWh/year]",
        "CO2 Emissions [ton/year]",
        "Fuel Cost [M€/year]",
        "CO2 Cost [M€/year]",
        "Maintenance Cost [M€/year]",
        "Startup Cost [M€/year]",
        "Charging Cost [M€/year]",
        "CAPEX [M€/year]",
        "Total Cost [M€/year]"
    ]
)

# ============================================================
# TOTAL ANNUAL SYSTEM RESULTS
# ============================================================

total_row = {"Technology": "TOTAL"}

for column in technology_results.columns:
    if column != "Technology":
        total_row[column] = technology_results[column].sum()

technology_results = pd.concat(
    [
        technology_results,
        pd.DataFrame([total_row])
    ],
    ignore_index=True
)


# ============================================================
# EXPORT RESULTS
# ============================================================

# Each technology sheet contains one row per time step and unit.
# All operational arrays are already calculated above.

operational_data = {
    "MainEng": (
        active_MainEng,
        {
            "Power [kW]": "sol_MainEng_P",
            "ON/OFF": "sol_MainEng_onoff",
            "Fuel [kg/step]": "sol_MainEng_fuel",
            "Startup Cost [EUR]": "sol_MainEng_startup_cost",
            "Exhaust Heat [kW]": "sol_MainEng_exhaust",
        },
    ),
    "AuxEng": (
        active_AuxEng,
        {
            "Power [kW]": "sol_AuxEng_P",
            "ON/OFF": "sol_AuxEng_onoff",
            "Fuel [kg/step]": "sol_AuxEng_fuel",
            "Startup Cost [EUR]": "sol_AuxEng_startup_cost",
            "Exhaust Heat [kW]": "sol_AuxEng_exhaust",
        },
    ),
    "FC": (
        active_FC,
        {
            "Power [kW]": "sol_FC_P",
            "ON/OFF": "sol_FC_onoff",
            "Hydrogen [kg/step]": "sol_FC_fuel",
            "Startup Cost [EUR]": "sol_FC_startup_cost",
        },
    ),
    "BESS": (
        active_BESS,
        {
            "Charging Power [kW]": "sol_BESS_P_charge",
            "Discharging Power [kW]": "sol_BESS_P_discharge",
            "Charging into Storage [kW]": "sol_BESS_P_charge_system",
            "Discharging from Storage [kW]": "sol_BESS_P_discharge_system",
            "Stored Energy [kWh]": "sol_BESS_SOC",
            "SOC [%]": "sol_BESS_SOC_percent",
            "Charging ON/OFF": "sol_BESS_onoff_charge",
            "Discharging ON/OFF": "sol_BESS_onoff_discharge",
        },
    ),
    "FB": (
        active_FB,
        {
            "Thermal Power [kW]": "sol_FB_Q",
            "ON/OFF": "sol_FB_onoff",
            "Fuel [kg/step]": "sol_FB_fuel",
        },
    ),
    "WHRE": (
        active_WHRE,
        {
            "Thermal Output [kW]": "sol_WHRE_Q_out",
            "Thermal Input [kW]": "sol_WHRE_Q_in",
            "ON/OFF": "sol_WHRE_onoff",
        },
    ),
    "HP": (
        active_HP,
        {
            "Heating Output [kW]": "sol_HP_Q_th",
            "Cooling Output [kW]": "sol_HP_Q_cl",
            "Heating Electrical Input [kW]": "sol_HP_P_in_th",
            "Cooling Electrical Input [kW]": "sol_HP_P_in_cl",
            "Heating ON/OFF": "sol_HP_onoff_th",
            "Cooling ON/OFF": "sol_HP_onoff_cl",
        },
    ),
    "ORC": (
        active_ORC,
        {
            "Electrical Output [kW]": "sol_ORC_P_out",
            "Thermal Input [kW]": "sol_ORC_Q_in",
            "ON/OFF": "sol_ORC_onoff",
        },
    ),
    "COMP": (
        active_COMP,
        {
            "Cooling Output [kW]": "sol_COMP_Q_out",
            "Electrical Input [kW]": "sol_COMP_P_in",
            "ON/OFF": "sol_COMP_onoff",
        },
    ),
    "ABCH": (
        active_ABCH,
        {
            "Cooling Output [kW]": "sol_ABCH_Q_out",
            "Thermal Input [kW]": "sol_ABCH_Q_in",
            "ON/OFF": "sol_ABCH_onoff",
        },
    ),
}


def create_operational_table(variables):
    """Create time-step results for every unit of a technology."""

    arrays = {
        column: np.asarray(globals()[variable_name])
        for column, variable_name in variables.items()
    }

    first_array = next(iter(arrays.values()))
    n_steps, n_units = first_array.shape

    records = []

    for t in range(n_steps):
        for i in range(n_units):
            row = {
                "Time Step": t,
                "Time [h]": t * time_step,
                "Unit": i + 1,
            }

            for column, array in arrays.items():
                row[column] = float(array[t, i])

            records.append(row)

    return pd.DataFrame(records)


with pd.ExcelWriter(
    "Results.xlsx",
    engine="openpyxl"
) as writer:

    # Existing annual results
    technology_results.to_excel(
        writer,
        sheet_name="Results",
        index=False,
        startrow=1
    )

    # Operational results for available technologies
    for technology, (active, variables) in operational_data.items():

        if active == 1:
            operation_table = create_operational_table(variables)

            operation_table.to_excel(
                writer,
                sheet_name=technology,
                index=False
            )

            print(f"Exported operational results: {technology}")

print("Results.xlsx exported successfully.")


# ============================================================
# RETURN RESULTS
# ============================================================
def get_results():
    return technology_results