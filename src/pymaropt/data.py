# Import libraries
import pandas as pd
from pathlib import Path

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

# demand load
demand = pd.read_excel("input_data/Electric_demand.xlsx")
n_time_steps = len(demand)          # Determine optimization horizon
P_demand = demand["Prop.Demand [kW]"]

# Fuel properties input data
Fuel_properties = pd.read_excel(
    "input_data/Fuel_properties.xlsx",
    header=1
)
Fuel_properties = Fuel_properties.set_index("Fuel Name")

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