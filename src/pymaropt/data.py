# Import libraries
import pandas as pd
from pathlib import Path
import numpy as np

# Model settings input data
Model_settings = pd.read_excel("input_data/Model_settings.xlsx",header=1)
Model_settings = Model_settings.set_index("Item")
ntrip = int(Model_settings.loc["ntrip", "Value"])                       # Number of trips per year
time_step = float(Model_settings.loc["Time step [h]", "Value"])         # Time-step duration [h]
ship_life = int(Model_settings.loc["ship LT [year]", "Value"])          # Ship lifetime [years]
CO2_cost = float(Model_settings.loc["CO2 cost [€/tCO2]", "Value"])      # Emission cost €/ton
solver_type = str(Model_settings.loc["Solver type", "Value"]).strip().lower()
solver_time_limit = int(Model_settings.loc["Solver time limit [s]", "Value"])  # Seconds
mip_gap = float(Model_settings.loc["MIP gap [%]", "Value"]) / 100.0            # Convert percentage to fraction

# Technology activation settings
Technology_settings = pd.read_excel("input_data/Model_settings.xlsx",header=9)
Technology_settings = Technology_settings.set_index("technology")
active_MainEng = int(Technology_settings.loc["MainEng", "Active"])
active_AuxEng = int(Technology_settings.loc["AuxEng", "Active"])
active_FC = int(Technology_settings.loc["FC", "Active"])
active_BESS = int(Technology_settings.loc["BESS", "Active"])
active_FB = int(Technology_settings.loc["FB", "Active"])
active_WHRE = int(Technology_settings.loc["WHRE", "Active"])
active_HP = int(Technology_settings.loc["HP", "Active"])
active_ORC = int(Technology_settings.loc["ORC", "Active"])
active_COMP = int(Technology_settings.loc["COMP", "Active"])
active_ABCH = int(Technology_settings.loc["ABCH", "Active"])
n_segments_MainEng = int(Technology_settings.loc["MainEng", "segments"])
n_segments_AuxEng = int(Technology_settings.loc["AuxEng", "segments"])
n_segments_FC = int(Technology_settings.loc["FC", "segments"])
n_segments_BESS = int(Technology_settings.loc["BESS", "segments"])
n_segments_FB = int(Technology_settings.loc["FB", "segments"])
n_segments_WHRE = int(Technology_settings.loc["WHRE", "segments"])
n_segments_HP = int(Technology_settings.loc["HP", "segments"])
n_segments_ORC = int(Technology_settings.loc["ORC", "segments"])
n_segments_COMP = int(Technology_settings.loc["COMP", "segments"])
n_segments_ABCH = int(Technology_settings.loc["ABCH", "segments"])
configuration_MainEng = Technology_settings.loc["MainEng", "Configuration"]
configuration_AuxEng = Technology_settings.loc["AuxEng", "Configuration"]
configuration_FC = Technology_settings.loc["FC", "Configuration"]
configuration_BESS = Technology_settings.loc["BESS", "Configuration"]
configuration_FB = Technology_settings.loc["FB", "Configuration"]
configuration_WHRE = Technology_settings.loc["WHRE", "Configuration"]
configuration_HP = Technology_settings.loc["HP", "Configuration"]
configuration_ORC = Technology_settings.loc["ORC", "Configuration"]
configuration_COMP = Technology_settings.loc["COMP", "Configuration"]
configuration_ABCH = Technology_settings.loc["ABCH", "Configuration"]

# Demand profile
demand = pd.read_excel("input_data/Demand_profile.xlsx")
n_time_steps = len(demand)                 # Determine optimization horizon
P_prop_demand = demand["Prop.Demand [kW]"] # Propulsion power demand [kW]
P_elec_demand = demand["Elec.Demand [kW]"] # Electrical power demand [kW]
P_th_demand = demand["Th.Demand [kW]"]     # Thermal demand [kW]
P_cl_demand = demand["Cl.Demand [kW]"]     # Cooling demand [kW]


# Fuel properties input data
Fuel_properties = pd.read_excel("input_data/Fuel_properties.xlsx",header=1)
Fuel_properties = Fuel_properties.set_index("Fuel Name")

# MainEng input data
if active_MainEng == 1:
    MainEng = pd.read_excel(
        "input_data/Power_units.xlsx",
        sheet_name="MainEng",header=1)
    n_MainEng = len(MainEng)                                         # Determine number of power units
    P_max_MainEng = MainEng["Pow.MAX [kW]"]                          # Extract max power unit
    P_min_MainEng = MainEng["Pow.MIN[kW]"]                           # Extract min power unit
    eta_max_MainEng = MainEng["Eff.Pmax [-]"]                        # Extract max eff.
    eta_th_max_MainEng = MainEng["Eff.thmax [-]"]                    # Extract max thermal eff.
    M_cost_MainEng = MainEng["Mcost  [€/kWh]"]                       # Extract OPEX
    k_cost_MainEng = MainEng["kcost [€/kW]"]                         # Extract CAPEX
    startup_cost_MainEng = MainEng["S.up cost [€/startup]"]          # Extract startup cost
    life_MainEng = MainEng["Useful Life [y]"]                        # Useful life [years]
    discount_rate_MainEng = MainEng["Discount Rate"]                 # Discount rate [-]
    recovery_factor_MainEng = MainEng["Recovery factor"]             # Recovery factor
    supplier_MainEng = MainEng["Supplier"]                           # Engine manufacturer
    model_name_MainEng = MainEng["Model"]                            # Engine model
    fuel_type_MainEng = MainEng["Fuel Type"]                         # Fuel type
    LHV_MainEng = fuel_type_MainEng.map(Fuel_properties["LHV [MJ/kg]"])
    fuel_cost_MainEng = fuel_type_MainEng.map(Fuel_properties["Fuel Cost [€/kg]"])
    TtW_MainEng = fuel_type_MainEng.map(Fuel_properties["TtW [gCO2/MJ]"])
    WtT_MainEng = fuel_type_MainEng.map(Fuel_properties["WtT [gCO2/MJ]"])
    eff_coeff_MainEng = MainEng["nor Eff. coeff"].apply(lambda x: [float(value) for value in x.split(";")])
    eff_th_coeff_MainEng = MainEng["ther. Eff. coeff"].apply(lambda x: [float(value) for value in x.split(";")])
    CRF_MainEng = (discount_rate_MainEng * (1 + discount_rate_MainEng) ** life_MainEng / ((1 + discount_rate_MainEng) ** life_MainEng - 1))

# AuxEng input data
if active_AuxEng == 1:
    AuxEng = pd.read_excel(
        "input_data/Power_units.xlsx",
        sheet_name="AuxEng",header=1)
    n_AuxEng = len(AuxEng)                                         # Determine number of power units
    P_max_AuxEng = AuxEng["Pow.MAX [kW]"]                          # Extract max power unit
    P_min_AuxEng = AuxEng["Pow.MIN[kW]"]                           # Extract min power unit
    eta_max_AuxEng = AuxEng["Eff.Pmax [-]"]                        # Extract max eff.
    eta_th_max_AuxEng = AuxEng["Eff.thmax [-]"]
    recovery_factor_AuxEng = AuxEng["Recovery factor"]
    M_cost_AuxEng = AuxEng["Mcost  [€/kWh]"]                       # Extract OPEX
    k_cost_AuxEng = AuxEng["kcost [€/kW]"]                         # Extract CAPEX
    startup_cost_AuxEng = AuxEng["S.up cost [€/startup]"]          # Extract startup cost
    life_AuxEng = AuxEng["Useful Life [y]"]                        # Useful life [years]
    discount_rate_AuxEng = AuxEng["Discount Rate"]                 # Discount rate [-]
    supplier_AuxEng = AuxEng["Supplier"]                           # Engine manufacturer
    model_name_AuxEng = AuxEng["Model"]                            # Engine model
    fuel_type_AuxEng = AuxEng["Fuel Type"]                         # Fuel type
    LHV_AuxEng = fuel_type_AuxEng.map(Fuel_properties["LHV [MJ/kg]"])
    fuel_cost_AuxEng = fuel_type_AuxEng.map(Fuel_properties["Fuel Cost [€/kg]"])
    TtW_AuxEng = fuel_type_AuxEng.map(Fuel_properties["TtW [gCO2/MJ]"])
    WtT_AuxEng = fuel_type_AuxEng.map(Fuel_properties["WtT [gCO2/MJ]"])
    eff_coeff_AuxEng = AuxEng["nor Eff. coeff"].apply(lambda x: [float(value) for value in x.split(";")])
    eff_th_coeff_AuxEng = AuxEng["ther. Eff. coeff"].apply(lambda x: [float(value) for value in x.split(";")])
    CRF_AuxEng = (discount_rate_AuxEng * (1 + discount_rate_AuxEng) ** life_AuxEng / ((1 + discount_rate_AuxEng) ** life_AuxEng - 1))

# Fuel Cell input data
if active_FC == 1:
    # Read Fuel Cell data from Power_units.xlsx
    FC = pd.read_excel(
        "input_data/Power_units.xlsx",
        sheet_name="FC",
        header=1)
    n_FC = len(FC)                                               # Number of available Fuel Cell units
    P_max_FC = FC["Pow.MAX [kW]"]                                # max Power limits [kW]
    P_min_FC = FC["Pow.MIN[kW]"]                                 # min Power limits [kW]
    eta_max_FC = FC["Eff.Syst.Pmax [-]"]                         # max Efficiency data
    eta_min_FC = FC["Eff.Syst.Pmin [-]"]                         # min Efficiency data
    k_cost_FC = FC["kcost [€/kW]"]                               # Investment cost [€/kW]
    M_cost_FC = FC["Mcost  [€/kWh]"]                             # Maintenance cost [€/kWh]
    startup_cost_FC = FC["S.up cost [€/startup]"]                # Startup cost [€/startup]
    k_grav_FC = FC["kgrav [t/kW]"]                               # Gravimetric coefficients
    k_vol_FC = FC["kvol [m3/kW]"]                                # volumetric coefficients
    life_FC = FC["Useful Life [y]"]                              # Fuel Cell useful life [year]
    discount_rate_FC = FC["Discount Rate"]                       # Discount rate
    supplier_FC = FC["Supplier"]                                 # General information
    model_name_FC = FC["Model"]                                  # General information
    fuel_type_FC = FC["Fuel Type"]
    LHV_FC = fuel_type_FC.map(Fuel_properties["LHV [MJ/kg]"])    # Fuel properties
    fuel_cost_FC = fuel_type_FC.map(Fuel_properties["Fuel Cost [€/kg]"])
    TtW_FC = fuel_type_FC.map(Fuel_properties["TtW [gCO2/MJ]"])
    WtT_FC = fuel_type_FC.map(Fuel_properties["WtT [gCO2/MJ]"])
    eff_coeff_FC = FC["nor Eff. coeff"].apply(lambda x: [float(value) for value in x.split(";")])
    CRF_FC = (discount_rate_FC * (1 + discount_rate_FC) ** life_FC / ((1 + discount_rate_FC) ** life_FC - 1))

# Battery Energy Storage System input data
if active_BESS == 1:
    # Read BESS data from Power_units.xlsx
    BESS = pd.read_excel(
        "input_data/Power_units.xlsx",
        sheet_name="BESS",
        header=1)
    n_BESS = len(BESS)                                       # Number of available battery units
    capacity_BESS = BESS["Capacity [kWh]"]                   # Energy capacity [kWh]
    P_charge_max_BESS = BESS["Pow.MAX Charge [kW]"]          # Maximum charging power [kW]
    P_discharge_max_BESS = BESS["Pow.MAX Discharge [kW]"]    # Maximum discharging power [kW]
    eta_charge_BESS = BESS["Eff.Charge [-]"]                 # Charging and discharging efficiencies
    eta_discharge_BESS = BESS["Eff.Discharge [-]"]           # Charging and discharging efficiencies
    k_cost_BESS = BESS["kcost [€/kWh]"]                      # Investment cost [€/kWh]
    k_grav_BESS = BESS["kgrav [t/kWh]"]                      # Gravimetric coefficient [t/kWh]
    k_vol_BESS = BESS["kvol [m3/kWh]"]                       # Volumetric coefficient [m3/kWh]
    life_BESS = BESS["Useful Life [y]"]                      # Useful life [year]
    discount_rate_BESS = BESS["Discount Rate"]               # Discount rate
    supplier_BESS = BESS["Supplier"]                         # General information
    model_name_BESS = BESS["Model"]                          # General information
    charge_cost_BESS = BESS["Charge cost [$/kWh]"]
    InitialCharge = capacity_BESS.to_numpy()[:, None] * np.array([1, 0.85, 0.5, 0.15])
    nSoC_initial = InitialCharge.shape[1]
    ChargeCost = charge_cost_BESS.to_numpy()[:, None]
    eff_coeff_BESS = BESS["nor Eff. coeff"].apply(lambda x: [float(value) for value in x.split(";")])                      # Normalized efficiency polynomial coefficients
    CRF_BESS = (discount_rate_BESS * (1 + discount_rate_BESS) ** life_BESS / ((1 + discount_rate_BESS) ** life_BESS - 1))  # Capital Recovery Factor

# Organic Rankine Cycle input data
if active_ORC == 1:
    # Read ORC data from Power_units.xlsx
    ORC = pd.read_excel(
        "input_data/Power_units.xlsx",
        sheet_name="ORC",
        header=1
    )
    n_ORC = len(ORC)                                     # Number of available ORC units
    P_th_min_ORC = ORC["thermal.capacity.min [kW]"]    # Thermal input capacity limits [kW]
    P_th_max_ORC = ORC["thermal.capacity.max [kW]"]    # Thermal input capacity limits [kW]
    EER_max_ORC = ORC["EER.Pmax [-]"]                    # EER limits
    EER_min_ORC = ORC["EER.Pmin [-]"]                    # EER limits
    k_cost_ORC = ORC["kcost [€/kW]"]                     # Investment cost [€/kW]
    k_grav_ORC = ORC["kgrav [t/kW]"]                     # Gravimetric and volumetric coefficients
    k_vol_ORC = ORC["kvol [m3/kW]"]                      # Gravimetric and volumetric coefficients
    life_ORC = ORC["Useful Life [y]"]                    # Useful life [year]
    discount_rate_ORC = ORC["Discount Rate"]             # Discount rate
    supplier_ORC = ORC["Supplier"]                       # General information
    model_name_ORC = ORC["Model"]                        # General information
    fitting_coeff_ORC = ORC["Fitting coeff"].apply(lambda x: [float(value) for value in x.split(";")])    # Performance fitting coefficients
    CRF_ORC = (discount_rate_ORC * (1 + discount_rate_ORC) ** life_ORC / ((1 + discount_rate_ORC) ** life_ORC - 1))    # Capital Recovery Factor

# Fired Boiler input data
if active_FB == 1:
    # Read Fired Boiler data from Power_units.xlsx
    FB = pd.read_excel(
        "input_data/Power_units.xlsx",
        sheet_name="FB",
        header=1
    )
    n_FB = len(FB)                            # Number of available Fired Boiler units
    P_max_FB = FB["Pow.MAX [kW]"]             # Thermal power limits [kW]
    P_min_FB = FB["Pow.MIN [kW]"]             # Thermal power limits [kW]
    eta_max_FB = FB["Eff.Pmax [-]"]           # Efficiency data
    eta_min_FB = FB["Eff.Pmin [-]"]           # Efficiency data
    k_cost_FB = FB["kcost [€/kW]"]            # Investment and maintenance costs
    M_cost_FB = FB["Mcost  [€/kWh]"]          # Investment and maintenance costs
    k_grav_FB = FB["kgrav [t/kW]"]            # Gravimetric and volumetric coefficients
    k_vol_FB = FB["kvol [m3/kW]"]             # Gravimetric and volumetric coefficients
    life_FB = FB["Useful Life [y]"]           # Useful life [year]
    discount_rate_FB = FB["Discount Rate"]    # Discount rate
    supplier_FB = FB["Supplier"]              # General information
    model_name_FB = FB["Model"]               # General information
    fuel_type_FB = FB["Fuel Type"]            # Fuel properties
    LHV_FB = fuel_type_FB.map(Fuel_properties["LHV [MJ/kg]"])
    fuel_cost_FB = fuel_type_FB.map(Fuel_properties["Fuel Cost [€/kg]"])
    TtW_FB = fuel_type_FB.map(Fuel_properties["TtW [gCO2/MJ]"])
    WtT_FB = fuel_type_FB.map(Fuel_properties["WtT [gCO2/MJ]"])
    eff_coeff_FB = FB["Fitting coeff"].apply(lambda x: [float(value) for value in x.split(";")])                 # Efficiency fitting coefficients
    CRF_FB = (discount_rate_FB * (1 + discount_rate_FB) ** life_FB / ((1 + discount_rate_FB) ** life_FB - 1))    # Capital Recovery Factor

# Waste Heat Recovery input data
if active_WHRE == 1:
    # Read Waste Heat Recovery data from Power_units.xlsx
    WHRE = pd.read_excel(
        "input_data/Power_units.xlsx",
        sheet_name="WHRE",
        header=1
    )
    n_WHRE = len(WHRE)                            # Number of available WHRE units
    P_max_WHRE = WHRE["Pow.MAX [kW]"]             # Thermal power limits [kW]
    P_min_WHRE = WHRE["Pow.MIN [kW]"]             # Thermal power limits [kW]
    eta_max_WHRE = WHRE["Eff.Pmax [-]"]           # Maximum and minimum efficiencies
    eta_min_WHRE = WHRE["Eff.Pmin [-]"]           # Maximum and minimum efficiencies
    k_cost_WHRE = WHRE["kcost [€/kW]"]            # Investment cost [€/kW]
    k_grav_WHRE = WHRE["kgrav [t/kW]"]            # Gravimetric and volumetric coefficients
    k_vol_WHRE = WHRE["kvol [m3/kW]"]             # Gravimetric and volumetric coefficients
    life_WHRE = WHRE["Useful Life [y]"]           # Useful life [year]
    discount_rate_WHRE = WHRE["Discount Rate"]    # Discount rate
    supplier_WHRE = WHRE["Supplier"]              # General information
    model_name_WHRE = WHRE["Model"]               # General information
    CRF_WHRE = (discount_rate_WHRE * (1 + discount_rate_WHRE) ** life_WHRE / ((1 + discount_rate_WHRE) ** life_WHRE - 1))     # Capital Recovery Factor

# Heat Pump input data
if active_HP == 1:
    # Read Heat Pump data from Power_units.xlsx
    HP = pd.read_excel(
        "input_data/Power_units.xlsx",
        sheet_name="HP",
        header=1
    )
    n_HP = len(HP)                                     # Number of available Heat Pump units
    P_th_min_HP = HP["thermal.capacity.min [kW]"]    # Thermal capacity limits [kW]
    P_th_max_HP = HP["thermal.capacity.max [kW]"]    # Thermal capacity limits [kW]
    P_cl_min_HP = HP["cooling.capacity.min [kW]"]    # Cooling capacity limits [kW]
    P_cl_max_HP = HP["cooling.capacity.max [kW]"]    # Cooling capacity limits [kW]
    EER_max_HP = HP["EER.Pmax [-]"]                    # EER limits
    EER_min_HP = HP["EER.Pmin [-]"]                    # EER limits
    k_cost_HP = HP["kcost [€/kW]"]                     # Investment cost [€/kW]
    k_grav_HP = HP["kgrav [t/kW]"]                     # Gravimetric and volumetric coefficients
    k_vol_HP = HP["kvol [m3/kW]"]                      # Gravimetric and volumetric coefficients
    life_HP = HP["Useful Life [y]"]                    # Useful life [year]
    discount_rate_HP = HP["Discount Rate"]             # Discount rate
    supplier_HP = HP["Supplier"]                       # General information
    model_name_HP = HP["Model"]                        # General information
    fitting_coeff_HP = HP["Fitting coeff"].apply(lambda x: [float(value) for value in x.split(";")])    # Performance fitting coefficients
    CRF_HP = (discount_rate_HP * (1 + discount_rate_HP) ** life_HP / ((1 + discount_rate_HP) ** life_HP - 1))    # Capital Recovery Factor

# Absorption Chiller input data
if active_ABCH == 1:
    # Read Absorption Chiller data from Power_units.xlsx
    ABCH = pd.read_excel(
        "input_data/Power_units.xlsx",
        sheet_name="ABCH",
        header=1
    )
    n_ABCH = len(ABCH)                                     # Number of available Absorption Chiller units
    P_cl_min_ABCH = ABCH["Colling.capacity.min [kW]"]      # Cooling capacity limits [kW]
    P_cl_max_ABCH = ABCH["Colling.capacity.max [kW]"]      # Cooling capacity limits [kW]
    EER_max_ABCH = ABCH["EER.Pmax [-]"]                    # EER limits
    EER_min_ABCH = ABCH["EER.Pmin [-]"]                    # EER limits
    k_cost_ABCH = ABCH["kcost [€/kW]"]                     # Investment cost [€/kW]
    k_grav_ABCH = ABCH["kgrav [t/kW]"]                     # Gravimetric and volumetric coefficients
    k_vol_ABCH = ABCH["kvol [m3/kW]"]                      # Gravimetric and volumetric coefficients
    life_ABCH = ABCH["Useful Life [y]"]                    # Useful life [year]
    discount_rate_ABCH = ABCH["Discount Rate"]             # Discount rate
    supplier_ABCH = ABCH["Supplier"]                       # General information
    model_name_ABCH = ABCH["Model"]                        # General information
    fitting_coeff_ABCH = ABCH["Fitting coeff"].apply(lambda x: [float(value) for value in x.split(";")])    # Performance fitting coefficients
    CRF_ABCH = (discount_rate_ABCH * (1 + discount_rate_ABCH) ** life_ABCH / ((1 + discount_rate_ABCH) ** life_ABCH - 1))    # Capital Recovery Factor

# Compressor Chiller input data
if active_COMP == 1:
    # Read Compressor Chiller data from Power_units.xlsx
    COMP = pd.read_excel(
        "input_data/Power_units.xlsx",
        sheet_name="COMP",
        header=1
    )
    n_COMP = len(COMP)                                     # Number of available Compressor Chiller units
    P_cl_min_COMP = COMP["Colling.capacity.min [kW]"]      # Cooling capacity limits [kW]
    P_cl_max_COMP = COMP["Colling.capacity.max [kW]"]      # Cooling capacity limits [kW]
    EER_max_COMP = COMP["EER.Pmax [-]"]                    # EER limits
    EER_min_COMP = COMP["EER.Pmin [-]"]                    # EER limits
    k_cost_COMP = COMP["kcost [€/kW]"]                     # Investment and maintenance costs
    M_cost_COMP = COMP["Mcost  [€/kWh]"]                   # Investment and maintenance costs
    k_grav_COMP = COMP["kgrav [t/kW]"]                     # Gravimetric and volumetric coefficients
    k_vol_COMP = COMP["kvol [m3/kW]"]                      # Gravimetric and volumetric coefficients
    life_COMP = COMP["Useful Life [y]"]                    # Useful life [year]
    discount_rate_COMP = COMP["Discount Rate"]             # Discount rate
    supplier_COMP = COMP["Supplier"]                       # General information
    model_name_COMP = COMP["Model"]                        # General information
    fitting_coeff_COMP = COMP["Fitting coeff"].apply(lambda x: [float(value) for value in x.split(";")])                     # Performance fitting coefficients
    CRF_COMP = (discount_rate_COMP * (1 + discount_rate_COMP) ** life_COMP / ((1 + discount_rate_COMP) ** life_COMP - 1))    # Capital Recovery Factor
