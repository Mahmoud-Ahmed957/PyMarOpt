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

# MainEng piecewise linearization
if active_MainEng == 1:
    power_breakpoints_MainEng = [np.linspace(P_min_MainEng[i],P_max_MainEng[i],n_segments_MainEng + 1) for i in range(n_MainEng)]
    normalized_load_MainEng = [power_breakpoints_MainEng[i] / P_max_MainEng[i] for i in range(n_MainEng)]
    normalized_efficiency_MainEng = [np.polyval(eff_coeff_MainEng[i],normalized_load_MainEng[i]) for i in range(n_MainEng)]
    efficiency_MainEng = [eta_max_MainEng[i] * normalized_efficiency_MainEng[i] for i in range(n_MainEng)]
    fuel_consumption_MainEng = [(power_breakpoints_MainEng[i] * 3.6) / (LHV_MainEng[i] * efficiency_MainEng[i]) for i in range(n_MainEng)]
    normalized_th_efficiency_MainEng = [np.polyval(eff_th_coeff_MainEng[i], normalized_load_MainEng[i]) for i in range(n_MainEng)]
    efficiency_th_MainEng = [eta_th_max_MainEng[i] * normalized_th_efficiency_MainEng[i] for i in range(n_MainEng)]
    Q_ex_MainEng = [(power_breakpoints_MainEng[i] / efficiency_MainEng[i]) * efficiency_th_MainEng[i] * recovery_factor_MainEng[i] for i in range(n_MainEng)]     # Recoverable thermal power
    a_MainEng = [np.diff(fuel_consumption_MainEng[i]) / np.diff(power_breakpoints_MainEng[i]) for i in range(n_MainEng)]
    b_MainEng = [fuel_consumption_MainEng[i][:-1] - a_MainEng[i] * power_breakpoints_MainEng[i][:-1] for i in range(n_MainEng)]
    a_MainEng_th = [np.diff(Q_ex_MainEng[i]) / np.diff(fuel_consumption_MainEng[i]) for i in range(n_MainEng)]
    b_MainEng_th = [Q_ex_MainEng[i][:-1] - a_MainEng_th[i] * fuel_consumption_MainEng[i][:-1] for i in range(n_MainEng)]

# AuxEng piecewise linearization
if active_AuxEng == 1:
    power_breakpoints_AuxEng = [np.linspace(P_min_AuxEng[i],P_max_AuxEng[i],n_segments_AuxEng + 1) for i in range(n_AuxEng)]
    normalized_load_AuxEng = [power_breakpoints_AuxEng[i] / P_max_AuxEng[i] for i in range(n_AuxEng)]
    normalized_efficiency_AuxEng = [np.polyval(eff_coeff_AuxEng[i],normalized_load_AuxEng[i]) for i in range(n_AuxEng)]
    efficiency_AuxEng = [eta_max_AuxEng[i] * normalized_efficiency_AuxEng[i] for i in range(n_AuxEng)]
    fuel_consumption_AuxEng = [(power_breakpoints_AuxEng[i] * 3.6) / (LHV_AuxEng[i] * efficiency_AuxEng[i]) for i in range(n_AuxEng)]
    normalized_th_efficiency_AuxEng = [np.polyval(eff_th_coeff_AuxEng[i], normalized_load_AuxEng[i]) for i in range(n_AuxEng)]
    efficiency_th_AuxEng = [eta_th_max_AuxEng[i] * normalized_th_efficiency_AuxEng[i] for i in range(n_AuxEng)]    
    Q_ex_AuxEng = [(power_breakpoints_AuxEng[i] / efficiency_AuxEng[i]) * efficiency_th_AuxEng[i] * recovery_factor_AuxEng[i] for i in range(n_AuxEng)] # Recoverable thermal power
    a_AuxEng = [np.diff(fuel_consumption_AuxEng[i]) / np.diff(power_breakpoints_AuxEng[i]) for i in range(n_AuxEng)]
    b_AuxEng = [fuel_consumption_AuxEng[i][:-1] - a_AuxEng[i] * power_breakpoints_AuxEng[i][:-1] for i in range(n_AuxEng)]
    a_AuxEng_th = [np.diff(Q_ex_AuxEng[i]) / np.diff(fuel_consumption_AuxEng[i]) for i in range(n_AuxEng)]
    b_AuxEng_th = [Q_ex_AuxEng[i][:-1] - a_AuxEng_th[i] * fuel_consumption_AuxEng[i][:-1] for i in range(n_AuxEng)]
    
# Fuel Cell piecewise linearization
if active_FC == 1:
    power_breakpoints_FC = [np.linspace(P_min_FC[i],P_max_FC[i],n_segments_FC + 1) for i in range(n_FC)]
    normalized_load_FC = [power_breakpoints_FC[i] / P_max_FC[i] for i in range(n_FC)]
    normalized_efficiency_FC = [np.polyval(eff_coeff_FC[i],normalized_load_FC[i]) for i in range(n_FC)]
    efficiency_FC = [eta_max_FC[i] * normalized_efficiency_FC[i] for i in range(n_FC)]
    fuel_consumption_FC = [(power_breakpoints_FC[i] * 3.6) / (LHV_FC[i] * efficiency_FC[i]) for i in range(n_FC)]
    a_FC = [np.diff(fuel_consumption_FC[i]) / np.diff(power_breakpoints_FC[i]) for i in range(n_FC)]
    b_FC = [fuel_consumption_FC[i][:-1] - a_FC[i] * power_breakpoints_FC[i][:-1] for i in range(n_FC)]

# BESS piecewise linearization
if active_BESS == 1:
    # Load-factor breakpoints
    load_factor_BESS = np.linspace(0,1,n_segments_BESS + 1)
    power_discharge_BESS = [P_discharge_max_BESS[i] * load_factor_BESS for i in range(n_BESS)]
    power_charge_BESS = [P_charge_max_BESS[i] * load_factor_BESS for i in range(n_BESS)]
    normalized_efficiency_BESS = [np.polyval(eff_coeff_BESS[i],load_factor_BESS) for i in range(n_BESS)]
    efficiency_charge_BESS = [eta_charge_BESS[i] * normalized_efficiency_BESS[i] for i in range(n_BESS)]
    efficiency_discharge_BESS = [eta_discharge_BESS[i] * normalized_efficiency_BESS[i] for i in range(n_BESS)]
    power_charge_system_BESS = [power_charge_BESS[i] * efficiency_charge_BESS[i] for i in range(n_BESS)]
    power_discharge_system_BESS = [power_discharge_BESS[i] / efficiency_discharge_BESS[i] for i in range(n_BESS)]
    a_BESS_ch = [np.diff(power_charge_system_BESS[i]) / np.diff(power_charge_BESS[i]) for i in range(n_BESS)]
    b_BESS_ch = [power_charge_system_BESS[i][:-1] - a_BESS_ch[i] * power_charge_BESS[i][:-1] for i in range(n_BESS)]
    a_BESS_disch = [np.diff(power_discharge_system_BESS[i]) / np.diff(power_discharge_BESS[i]) for i in range(n_BESS)]
    b_BESS_disch = [power_discharge_system_BESS[i][:-1] - a_BESS_disch[i] * power_discharge_BESS[i][:-1] for i in range(n_BESS)]

# Fired Boiler piecewise linearization
if active_FB == 1:
    power_breakpoints_FB = [np.linspace(P_min_FB[i],P_max_FB[i],n_segments_FB + 1) for i in range(n_FB)]
    normalized_load_FB = [power_breakpoints_FB[i] / P_max_FB[i] for i in range(n_FB)]
    normalized_efficiency_FB = [np.polyval(eff_coeff_FB[i],normalized_load_FB[i]) for i in range(n_FB)]
    efficiency_FB = [eta_max_FB[i] * normalized_efficiency_FB[i] for i in range(n_FB)]
    fuel_consumption_FB = [(power_breakpoints_FB[i] * 3.6) / (LHV_FB[i] * efficiency_FB[i]) for i in range(n_FB)]
    a_FB = [np.diff(fuel_consumption_FB[i]) / np.diff(power_breakpoints_FB[i]) for i in range(n_FB)]
    b_FB = [fuel_consumption_FB[i][:-1] - a_FB[i] * power_breakpoints_FB[i][:-1] for i in range(n_FB)]

# WHRE piecewise linearization
if active_WHRE == 1:
    efficiency_WHRE = [np.array([eta_min_WHRE[i],eta_max_WHRE[i]]) for i in range(n_WHRE)]
    Q_WHRE_out = [np.array([P_min_WHRE[i],P_max_WHRE[i]]) for i in range(n_WHRE)]
    Q_WHRE_in = [Q_WHRE_out[i] / efficiency_WHRE[i] for i in range(n_WHRE)]
    a_WHRE = [np.diff(Q_WHRE_in[i]) / np.diff(Q_WHRE_out[i]) for i in range(n_WHRE)]
    b_WHRE = [Q_WHRE_in[i][:-1] - a_WHRE[i] * Q_WHRE_out[i][:-1] for i in range(n_WHRE)]

# ORC piecewise linearization
if active_ORC == 1:
    thermal_breakpoints_ORC = [np.linspace(P_th_min_ORC[i],P_th_max_ORC[i],n_segments_ORC + 1) for i in range(n_ORC)]
    normalized_load_ORC = [thermal_breakpoints_ORC[i] / P_th_max_ORC[i] for i in range(n_ORC)]
    normalized_EER_ORC = [np.polyval(fitting_coeff_ORC[i],normalized_load_ORC[i]) for i in range(n_ORC)]
    EER_ORC = [EER_max_ORC[i] * normalized_EER_ORC[i] for i in range(n_ORC)]
    Q_ORC_in = [thermal_breakpoints_ORC[i] for i in range(n_ORC)]
    P_ORC_out = [Q_ORC_in[i] * EER_ORC[i] for i in range(n_ORC)]
    a_ORC = [np.diff(Q_ORC_in[i]) / np.diff(P_ORC_out[i]) for i in range(n_ORC)]
    b_ORC = [Q_ORC_in[i][:-1] - a_ORC[i] * P_ORC_out[i][:-1] for i in range(n_ORC)]

# Heat Pump piecewise linearization
if active_HP == 1:
    # Heating mode
    thermal_breakpoints_HP = [np.linspace(P_th_min_HP[i],P_th_max_HP[i],n_segments_HP + 1) for i in range(n_HP)]
    normalized_load_th_HP = [thermal_breakpoints_HP[i] / P_th_max_HP[i] for i in range(n_HP)]
    normalized_EER_th_HP = [np.polyval(fitting_coeff_HP[i],normalized_load_th_HP[i]) for i in range(n_HP)]
    EER_th_HP = [EER_max_HP[i] * normalized_EER_th_HP[i] for i in range(n_HP)]
    P_HP_in_th = [thermal_breakpoints_HP[i] / EER_th_HP[i] for i in range(n_HP)]
    Q_HP_th_out = [thermal_breakpoints_HP[i] for i in range(n_HP)]
    a_HP_th = [np.diff(P_HP_in_th[i]) / np.diff(Q_HP_th_out[i]) for i in range(n_HP)]
    b_HP_th = [P_HP_in_th[i][:-1] - a_HP_th[i] * Q_HP_th_out[i][:-1] for i in range(n_HP)]
    # Cooling mode
    cooling_breakpoints_HP = [np.linspace(P_cl_min_HP[i],P_cl_max_HP[i],n_segments_HP + 1) for i in range(n_HP)]
    normalized_load_cl_HP = [cooling_breakpoints_HP[i] / P_cl_max_HP[i] for i in range(n_HP)]
    normalized_EER_cl_HP = [np.polyval(fitting_coeff_HP[i],normalized_load_cl_HP[i]) for i in range(n_HP)]
    EER_cl_HP = [EER_max_HP[i] * normalized_EER_cl_HP[i] for i in range(n_HP)]
    P_HP_in_cl = [cooling_breakpoints_HP[i] / EER_cl_HP[i] for i in range(n_HP)]
    Q_HP_cl_out = [cooling_breakpoints_HP[i] for i in range(n_HP)]
    a_HP_cl = [np.diff(P_HP_in_cl[i]) / np.diff(Q_HP_cl_out[i]) for i in range(n_HP)]
    b_HP_cl = [P_HP_in_cl[i][:-1] - a_HP_cl[i] * Q_HP_cl_out[i][:-1] for i in range(n_HP)]

# Absorption Chiller (ABCH) piecewise linearization
if active_ABCH == 1:
    cooling_breakpoints_ABCH = [np.linspace(P_cl_min_ABCH[i],P_cl_max_ABCH[i],n_segments_ABCH + 1) for i in range(n_ABCH)]
    normalized_load_ABCH = [cooling_breakpoints_ABCH[i] / P_cl_max_ABCH[i] for i in range(n_ABCH)]
    normalized_EER_ABCH = [np.polyval(fitting_coeff_ABCH[i],normalized_load_ABCH[i]) for i in range(n_ABCH)]
    EER_ABCH = [EER_max_ABCH[i] * normalized_EER_ABCH[i] for i in range(n_ABCH)]
    Q_ABCH_in = [cooling_breakpoints_ABCH[i] / EER_ABCH[i] for i in range(n_ABCH)]
    Q_ABCH_out = [cooling_breakpoints_ABCH[i] for i in range(n_ABCH)]
    a_ABCH = [np.diff(Q_ABCH_in[i]) / np.diff(Q_ABCH_out[i]) for i in range(n_ABCH)]
    b_ABCH = [Q_ABCH_in[i][:-1] - a_ABCH[i] * Q_ABCH_out[i][:-1] for i in range(n_ABCH)]

# Compressor Chiller (COMP) piecewise linearization
if active_COMP == 1:
    cooling_breakpoints_COMP = [np.linspace(P_cl_min_COMP[i],P_cl_max_COMP[i],n_segments_COMP + 1) for i in range(n_COMP)]
    normalized_load_COMP = [cooling_breakpoints_COMP[i] / P_cl_max_COMP[i] for i in range(n_COMP)]
    normalized_EER_COMP = [np.polyval(fitting_coeff_COMP[i],normalized_load_COMP[i]) for i in range(n_COMP)]
    EER_COMP = [EER_max_COMP[i] * normalized_EER_COMP[i] for i in range(n_COMP)]
    P_COMP_in = [cooling_breakpoints_COMP[i] / EER_COMP[i] for i in range(n_COMP)]
    Q_COMP_out = [cooling_breakpoints_COMP[i] for i in range(n_COMP)]
    a_COMP = [np.diff(P_COMP_in[i]) / np.diff(Q_COMP_out[i]) for i in range(n_COMP)]
    b_COMP = [P_COMP_in[i][:-1] - a_COMP[i] * Q_COMP_out[i][:-1] for i in range(n_COMP)]
#
#
#
# ============================================================
#                        Pyomo Sets
# ============================================================

# Time set
model.time = pyo.RangeSet(0, n_time_steps - 1)

# MainEng sets
if active_MainEng == 1:
    model.MainEng = pyo.RangeSet(0, n_MainEng - 1)
    model.segment_MainEng = pyo.RangeSet(0, n_segments_MainEng - 1)

# AuxEng sets
if active_AuxEng == 1:
    model.AuxEng = pyo.RangeSet(0, n_AuxEng - 1)
    model.segment_AuxEng = pyo.RangeSet(0, n_segments_AuxEng - 1)

# FC sets
if active_FC == 1:
    model.FC = pyo.RangeSet(0, n_FC - 1)
    model.segment_FC = pyo.RangeSet(0, n_segments_FC - 1)

# BESS sets
if active_BESS == 1:
    model.BESS = pyo.RangeSet(0, n_BESS - 1)
    model.segment_BESS = pyo.RangeSet(0, n_segments_BESS - 1)

# FB sets
if active_FB == 1:
    model.FB = pyo.RangeSet(0, n_FB - 1)
    model.segment_FB = pyo.RangeSet(0, n_segments_FB - 1)

# WHRE sets
if active_WHRE == 1:
    model.WHRE = pyo.RangeSet(0, n_WHRE - 1)
    model.segment_WHRE = pyo.RangeSet(0, 0)

# HP sets
if active_HP == 1:
    model.HP = pyo.RangeSet(0, n_HP - 1)
    model.segment_HP = pyo.RangeSet(0, n_segments_HP - 1)

# ORC sets
if active_ORC == 1:
    model.ORC = pyo.RangeSet(0, n_ORC - 1)
    model.segment_ORC = pyo.RangeSet(0, n_segments_ORC - 1)

# COMP sets
if active_COMP == 1:
    model.COMP = pyo.RangeSet(0, n_COMP - 1)
    model.segment_COMP = pyo.RangeSet(0, n_segments_COMP - 1)

# ABCH sets
if active_ABCH == 1:
    model.ABCH = pyo.RangeSet(0, n_ABCH - 1)
    model.segment_ABCH = pyo.RangeSet(0, n_segments_ABCH - 1)
#
#
#
# ============================================================
# Decision Variables
# ============================================================
# MainEng decision variables
if active_MainEng == 1:
    model.P_MainEng = pyo.Var(model.MainEng,model.time,model.segment_MainEng,domain=pyo.NonNegativeReals)
    model.onoff_MainEng = pyo.Var(model.MainEng,model.time,model.segment_MainEng,domain=pyo.Binary)
    model.fuel_MainEng = pyo.Var(model.MainEng,model.time,model.segment_MainEng,domain=pyo.NonNegativeReals)
    model.startup_MainEng = pyo.Var(model.MainEng,model.time,domain=pyo.Binary)
    model.installed_MainEng = pyo.Var(model.MainEng,domain=pyo.Binary)
    model.P_exhaust_th_MainEng = pyo.Var(model.MainEng,model.time,model.segment_MainEng,domain=pyo.NonNegativeReals)

# AuxEng decision variables
if active_AuxEng == 1:
    model.P_AuxEng = pyo.Var(model.AuxEng,model.time,model.segment_AuxEng,domain=pyo.NonNegativeReals)
    model.onoff_AuxEng = pyo.Var(model.AuxEng,model.time,model.segment_AuxEng,domain=pyo.Binary)
    model.fuel_AuxEng = pyo.Var(model.AuxEng,model.time,model.segment_AuxEng,domain=pyo.NonNegativeReals)
    model.startup_AuxEng = pyo.Var(model.AuxEng,model.time,domain=pyo.Binary)
    model.installed_AuxEng = pyo.Var(model.AuxEng,domain=pyo.Binary)
    model.P_exhaust_th_AuxEng = pyo.Var(model.AuxEng,model.time,model.segment_AuxEng,domain=pyo.NonNegativeReals)

# FC decision variables
if active_FC == 1:
    model.P_FC = pyo.Var(model.FC,model.time,model.segment_FC,domain=pyo.NonNegativeReals)
    model.onoff_FC = pyo.Var(model.FC,model.time,model.segment_FC,domain=pyo.Binary)
    model.fuel_FC = pyo.Var(model.FC,model.time,model.segment_FC,domain=pyo.NonNegativeReals)
    model.startup_FC = pyo.Var(model.FC,model.time,domain=pyo.Binary)
    model.installed_FC = pyo.Var(model.FC,domain=pyo.Binary)

# BESS decision variables
if active_BESS == 1:
    model.P_charge_BESS = pyo.Var(model.BESS, model.time, model.segment_BESS,domain=pyo.NonNegativeReals)
    model.P_discharge_BESS = pyo.Var(model.BESS, model.time, model.segment_BESS,domain=pyo.NonNegativeReals)
    model.onoff_charge_BESS = pyo.Var(model.BESS, model.time, model.segment_BESS,domain=pyo.Binary)
    model.onoff_discharge_BESS = pyo.Var(model.BESS, model.time, model.segment_BESS,domain=pyo.Binary) 
    model.installed_BESS = pyo.Var(model.BESS,domain=pyo.Binary)
    model.initial_charge_BESS = pyo.Var(model.BESS,range(nSoC_initial),domain=pyo.Binary) 
    model.SOC_BESS = pyo.Var(model.BESS, model.time,domain=pyo.NonNegativeReals)
    model.P_charge_system_BESS = pyo.Var(model.BESS, model.time, model.segment_BESS,domain=pyo.NonNegativeReals)
    model.P_discharge_system_BESS = pyo.Var(model.BESS, model.time, model.segment_BESS,domain=pyo.NonNegativeReals)

# FB decision variables
if active_FB == 1:
    model.Q_FB = pyo.Var(model.FB, model.time, model.segment_FB,domain=pyo.NonNegativeReals)
    model.onoff_FB = pyo.Var(model.FB, model.time, model.segment_FB,domain=pyo.Binary)
    model.fuel_FB = pyo.Var(model.FB, model.time, model.segment_FB,domain=pyo.NonNegativeReals)
    model.installed_FB = pyo.Var(model.FB,domain=pyo.Binary)

# WHRE decision variables
if active_WHRE == 1:
    model.Q_WHRE_out = pyo.Var(model.WHRE, model.time, model.segment_WHRE, domain=pyo.NonNegativeReals)
    model.Q_WHRE_in = pyo.Var(model.WHRE, model.time, model.segment_WHRE, domain=pyo.NonNegativeReals)
    model.onoff_WHRE = pyo.Var(model.WHRE, model.time, model.segment_WHRE, domain=pyo.Binary)
    model.installed_WHRE = pyo.Var(model.WHRE, domain=pyo.Binary)

# HP decision variables
if active_HP == 1:
    model.Q_HP_th = pyo.Var(model.HP, model.time, model.segment_HP,domain=pyo.NonNegativeReals)
    model.Q_HP_cl = pyo.Var(model.HP, model.time, model.segment_HP,domain=pyo.NonNegativeReals)
    model.P_HP_in_th = pyo.Var(model.HP, model.time, model.segment_HP,domain=pyo.NonNegativeReals)
    model.P_HP_in_cl = pyo.Var(model.HP, model.time, model.segment_HP,domain=pyo.NonNegativeReals)
    model.onoff_HP_th = pyo.Var(model.HP, model.time, model.segment_HP,domain=pyo.Binary)
    model.onoff_HP_cl = pyo.Var(model.HP, model.time, model.segment_HP,domain=pyo.Binary)
    model.installed_HP = pyo.Var(model.HP,domain=pyo.Binary)

# ORC decision variables
# ============================================================
if active_ORC == 1:
    model.P_ORC_out = pyo.Var(model.ORC, model.time, model.segment_ORC,domain=pyo.NonNegativeReals)
    model.Q_ORC_in = pyo.Var(model.ORC, model.time, model.segment_ORC,domain=pyo.NonNegativeReals)
    model.onoff_ORC = pyo.Var(model.ORC, model.time, model.segment_ORC,domain=pyo.Binary)
    model.installed_ORC = pyo.Var(model.ORC,domain=pyo.Binary)

# COMP decision variables
# ============================================================
if active_COMP == 1:
    model.Q_COMP_out = pyo.Var(model.COMP, model.time, model.segment_COMP,domain=pyo.NonNegativeReals)
    model.P_COMP_in = pyo.Var(model.COMP, model.time, model.segment_COMP,domain=pyo.NonNegativeReals)
    model.onoff_COMP = pyo.Var(model.COMP, model.time, model.segment_COMP,domain=pyo.Binary)
    model.installed_COMP = pyo.Var(model.COMP,domain=pyo.Binary)

# ABCH decision variables
# ============================================================
if active_ABCH == 1:
    model.Q_ABCH_out = pyo.Var(model.ABCH, model.time, model.segment_ABCH,domain=pyo.NonNegativeReals)
    model.Q_ABCH_in = pyo.Var(model.ABCH, model.time, model.segment_ABCH,domain=pyo.NonNegativeReals)
    model.onoff_ABCH = pyo.Var(model.ABCH, model.time, model.segment_ABCH,domain=pyo.Binary)
    model.installed_ABCH = pyo.Var(model.ABCH,domain=pyo.Binary)
#
#
#
# ============================================================
# Constraints
# ============================================================
# MainEng constraints
if active_MainEng == 1:
    # Lower power limit for each piecewise segment
    def power_lower_rule_MainEng(model, i, t, s):
        return model.P_MainEng[i, t, s] >= (power_breakpoints_MainEng[i][s] * model.onoff_MainEng[i, t, s])
    model.power_lower_MainEng = pyo.Constraint(model.MainEng,model.time,model.segment_MainEng,rule=power_lower_rule_MainEng)

    # Upper power limit for each piecewise segment
    def power_upper_rule_MainEng(model, i, t, s):
        return model.P_MainEng[i, t, s] <= (power_breakpoints_MainEng[i][s + 1] * model.onoff_MainEng[i, t, s])
    model.power_upper_MainEng = pyo.Constraint(model.MainEng,model.time,model.segment_MainEng,rule=power_upper_rule_MainEng)
    
    # Fuel consumption for each piecewise segment
    def fuel_consumption_rule_MainEng(model, i, t, s):
        return model.fuel_MainEng[i, t, s] == time_step * (a_MainEng[i][s] * model.P_MainEng[i, t, s] + b_MainEng[i][s] * model.onoff_MainEng[i, t, s])
    model.fuel_consumption_constraint_MainEng = pyo.Constraint(model.MainEng,model.time,model.segment_MainEng,rule=fuel_consumption_rule_MainEng)
    
    # Recoverable exhaust thermal power from MainEng
    def exhaust_heat_rule_MainEng(model, i, t, s):
        return model.P_exhaust_th_MainEng[i, t, s] == (a_MainEng_th[i][s] * model.fuel_MainEng[i, t, s] / time_step + b_MainEng_th[i][s] * model.onoff_MainEng[i, t, s])
    model.exhaust_heat_constraint_MainEng = pyo.Constraint(model.MainEng,model.time,model.segment_MainEng,rule=exhaust_heat_rule_MainEng)

    # Maximum one active piecewise segment per engine and time step
    def one_segment_rule_MainEng(model, i, t):
        return sum(model.onoff_MainEng[i, t, s] for s in model.segment_MainEng) <= 1
    model.one_segment_MainEng = pyo.Constraint(model.MainEng,model.time,rule=one_segment_rule_MainEng)

    # Engine can operate only if it is installed
    def installed_rule_MainEng(model, i, t):
        return sum(model.onoff_MainEng[i, t, s] for s in model.segment_MainEng) <= model.installed_MainEng[i]
    model.installed_constraint_MainEng = pyo.Constraint(model.MainEng,model.time,rule=installed_rule_MainEng)

    # Startup constraint
    def startup_rule_MainEng(model, i, t):
        # First time step: assume engine was initially OFF
        if t == model.time.first():
            return model.startup_MainEng[i, t] >= sum(model.onoff_MainEng[i, t, s] for s in model.segment_MainEng)
        # Other time steps
        return model.startup_MainEng[i, t] >= (sum(model.onoff_MainEng[i, t, s] for s in model.segment_MainEng) - sum(model.onoff_MainEng[i, t - 1, s] for s in model.segment_MainEng))
    # Apply the startup rule to every engine and every time step
    model.startup_constraint_MainEng = pyo.Constraint(model.MainEng,model.time,rule=startup_rule_MainEng)

# AuxEng constraints
if active_AuxEng == 1:
    # Lower power limit for each piecewise segment
    def power_lower_rule_AuxEng(model, i, t, s):
        return model.P_AuxEng[i, t, s] >= (power_breakpoints_AuxEng[i][s] * model.onoff_AuxEng[i, t, s])
    model.power_lower_AuxEng = pyo.Constraint(model.AuxEng,model.time,model.segment_AuxEng,rule=power_lower_rule_AuxEng)

    # Upper power limit for each piecewise segment
    def power_upper_rule_AuxEng(model, i, t, s):
        return model.P_AuxEng[i, t, s] <= (power_breakpoints_AuxEng[i][s + 1] * model.onoff_AuxEng[i, t, s])
    model.power_upper_AuxEng = pyo.Constraint(model.AuxEng,model.time,model.segment_AuxEng,rule=power_upper_rule_AuxEng)

    # Fuel consumption for each piecewise segment
    def fuel_consumption_rule_AuxEng(model, i, t, s):
        return model.fuel_AuxEng[i, t, s] == time_step * (a_AuxEng[i][s] * model.P_AuxEng[i, t, s] + b_AuxEng[i][s] * model.onoff_AuxEng[i, t, s])
    model.fuel_consumption_constraint_AuxEng = pyo.Constraint(model.AuxEng,model.time,model.segment_AuxEng,rule=fuel_consumption_rule_AuxEng)
    
    # Recoverable exhaust thermal power from AuxEng
    def exhaust_heat_rule_AuxEng(model, i, t, s):
        return model.P_exhaust_th_AuxEng[i, t, s] == (a_AuxEng_th[i][s] * model.fuel_AuxEng[i, t, s] / time_step + b_AuxEng_th[i][s] * model.onoff_AuxEng[i, t, s])
    model.exhaust_heat_constraint_AuxEng = pyo.Constraint(model.AuxEng,model.time,model.segment_AuxEng,rule=exhaust_heat_rule_AuxEng)

    # Maximum one active piecewise segment per engine and time step
    def one_segment_rule_AuxEng(model, i, t):
        return sum(model.onoff_AuxEng[i, t, s] for s in model.segment_AuxEng) <= 1
    model.one_segment_AuxEng = pyo.Constraint(model.AuxEng,model.time,rule=one_segment_rule_AuxEng)

    # Engine can operate only if it is installed
    def installed_rule_AuxEng(model, i, t):
        return sum(model.onoff_AuxEng[i, t, s] for s in model.segment_AuxEng) <= model.installed_AuxEng[i]
    model.installed_constraint_AuxEng = pyo.Constraint(model.AuxEng,model.time,rule=installed_rule_AuxEng)

    # Startup constraint
    def startup_rule_AuxEng(model, i, t):
        # First time step: assume engine was initially OFF
        if t == model.time.first():
            return model.startup_AuxEng[i, t] >= sum(model.onoff_AuxEng[i, t, s] for s in model.segment_AuxEng)
        # Other time steps
        return model.startup_AuxEng[i, t] >= (sum(model.onoff_AuxEng[i, t, s] for s in model.segment_AuxEng) - sum(model.onoff_AuxEng[i, t - 1, s] for s in model.segment_AuxEng))
    # Apply the startup rule to every engine and every time step
    model.startup_constraint_AuxEng = pyo.Constraint(model.AuxEng,model.time,rule=startup_rule_AuxEng)

# FC constraints
if active_FC == 1:
    # Lower power limit for each piecewise segment
    def power_lower_rule_FC(model, i, t, s):
        return model.P_FC[i, t, s] >= (power_breakpoints_FC[i][s] * model.onoff_FC[i, t, s])
    model.power_lower_FC = pyo.Constraint(model.FC,model.time,model.segment_FC,rule=power_lower_rule_FC)

    # Upper power limit for each piecewise segment
    def power_upper_rule_FC(model, i, t, s):
        return model.P_FC[i, t, s] <= (power_breakpoints_FC[i][s + 1] * model.onoff_FC[i, t, s])
    model.power_upper_FC = pyo.Constraint(model.FC,model.time,model.segment_FC,rule=power_upper_rule_FC)

    # Hydrogen consumption for each piecewise segment
    def fuel_consumption_rule_FC(model, i, t, s):
        return model.fuel_FC[i, t, s] == time_step * (a_FC[i][s] * model.P_FC[i, t, s] + b_FC[i][s] * model.onoff_FC[i, t, s])
    model.fuel_consumption_constraint_FC = pyo.Constraint(model.FC,model.time,model.segment_FC,rule=fuel_consumption_rule_FC)

    # Maximum one active piecewise segment per fuel cell and time step
    def one_segment_rule_FC(model, i, t):
        return sum(model.onoff_FC[i, t, s] for s in model.segment_FC) <= 1
    model.one_segment_FC = pyo.Constraint(model.FC,model.time,rule=one_segment_rule_FC)

    # Fuel cell can operate only if it is installed
    def installed_rule_FC(model, i, t):
        return sum(model.onoff_FC[i, t, s] for s in model.segment_FC) <= model.installed_FC[i]
    model.installed_constraint_FC = pyo.Constraint(model.FC,model.time,rule=installed_rule_FC)

    # Startup constraint
    def startup_rule_FC(model, i, t):
        # First time step: assume fuel cell was initially OFF
        if t == model.time.first():
            return model.startup_FC[i, t] >= sum(model.onoff_FC[i, t, s] for s in model.segment_FC)
        # Other time steps
        return model.startup_FC[i, t] >= (sum(model.onoff_FC[i, t, s] for s in model.segment_FC) - sum(model.onoff_FC[i, t - 1, s] for s in model.segment_FC))
    model.startup_constraint_FC = pyo.Constraint(model.FC,model.time,rule=startup_rule_FC)

# BESS constraints
if active_BESS == 1:
    # Lower discharging power limit for each piecewise segment (c1)
    def discharge_lower_rule_BESS(model, i, t, s):
        return model.P_discharge_BESS[i, t, s] >= (power_discharge_BESS[i][s] * model.onoff_discharge_BESS[i, t, s])
    model.discharge_lower_BESS = pyo.Constraint(model.BESS, model.time, model.segment_BESS, rule=discharge_lower_rule_BESS)

    # Upper discharging power limit for each piecewise segment (c1)
    def discharge_upper_rule_BESS(model, i, t, s):
        return model.P_discharge_BESS[i, t, s] <= (power_discharge_BESS[i][s + 1] * model.onoff_discharge_BESS[i, t, s])
    model.discharge_upper_BESS = pyo.Constraint(model.BESS, model.time, model.segment_BESS, rule=discharge_upper_rule_BESS)

    # Lower charging power limit for each piecewise segment (c2)
    def charge_lower_rule_BESS(model, i, t, s):
        return model.P_charge_BESS[i, t, s] >= (power_charge_BESS[i][s] * model.onoff_charge_BESS[i, t, s])
    model.charge_lower_BESS = pyo.Constraint(model.BESS, model.time, model.segment_BESS, rule=charge_lower_rule_BESS)

    # Upper charging power limit for each piecewise segment (c2)
    def charge_upper_rule_BESS(model, i, t, s):
        return model.P_charge_BESS[i, t, s] <= (power_charge_BESS[i][s + 1] * model.onoff_charge_BESS[i, t, s])
    model.charge_upper_BESS = pyo.Constraint(model.BESS, model.time, model.segment_BESS, rule=charge_upper_rule_BESS)

    # Discharging power including efficiency losses (c3)
    def discharge_system_rule_BESS(model, i, t, s):
        return model.P_discharge_system_BESS[i, t, s] == (a_BESS_disch[i][s] * model.P_discharge_BESS[i, t, s] + b_BESS_disch[i][s] * model.onoff_discharge_BESS[i, t, s])
    model.discharge_system_constraint_BESS = pyo.Constraint(model.BESS, model.time, model.segment_BESS, rule=discharge_system_rule_BESS)

    # Charging power including efficiency losses (c4)
    def charge_system_rule_BESS(model, i, t, s):
        return model.P_charge_system_BESS[i, t, s] == (a_BESS_ch[i][s] * model.P_charge_BESS[i, t, s] + b_BESS_ch[i][s] * model.onoff_charge_BESS[i, t, s])
    model.charge_system_constraint_BESS = pyo.Constraint(model.BESS, model.time, model.segment_BESS, rule=charge_system_rule_BESS)

    # Maximum battery stored energy (c5)
    def SOC_upper_rule_BESS(model, i, t):
        return model.SOC_BESS[i, t] <= capacity_BESS.iloc[i]
    model.SOC_upper_BESS = pyo.Constraint(model.BESS, model.time, rule=SOC_upper_rule_BESS)

    # Minimum battery stored energy (c6)
    def SOC_lower_rule_BESS(model, i, t):
        return model.SOC_BESS[i, t] >= 0
    model.SOC_lower_BESS = pyo.Constraint(model.BESS, model.time, rule=SOC_lower_rule_BESS)

    # Maximum one active charging or discharging segment;
    # battery can operate only if installed (c7)
    def installed_rule_BESS(model, i, t):
        return sum(model.onoff_charge_BESS[i, t, s] + model.onoff_discharge_BESS[i, t, s] for s in model.segment_BESS) <= model.installed_BESS[i]
    model.installed_constraint_BESS = pyo.Constraint(model.BESS, model.time, rule=installed_rule_BESS)

    # Battery energy balance at the first time step (c8)
    def initial_SOC_rule_BESS(model, i):
        t = model.time.first()
        return model.SOC_BESS[i, t] == (sum(model.initial_charge_BESS[i, j] * InitialCharge[i, j] for j in range(nSoC_initial)) - time_step * (sum(model.P_discharge_system_BESS[i, t, s] for s in model.segment_BESS) - sum(model.P_charge_system_BESS[i, t, s] for s in model.segment_BESS)))
    model.initial_SOC_constraint_BESS = pyo.Constraint(model.BESS, rule=initial_SOC_rule_BESS)

    # Battery energy balance for subsequent time steps (c9)
    def SOC_balance_rule_BESS(model, i, t):
        if t == model.time.first():
            return pyo.Constraint.Skip
        return model.SOC_BESS[i, t] == (model.SOC_BESS[i, t - 1] - time_step * (sum(model.P_discharge_system_BESS[i, t, s] for s in model.segment_BESS) - sum(model.P_charge_system_BESS[i, t, s] for s in model.segment_BESS)))
    model.SOC_balance_BESS = pyo.Constraint(model.BESS, model.time, rule=SOC_balance_rule_BESS)

    # Initial charge selection only if battery is installed (c11)
    def initial_charge_selection_rule_BESS(model, i):
        return sum(model.initial_charge_BESS[i, j] for j in range(nSoC_initial)) <= model.installed_BESS[i]
    model.initial_charge_selection_BESS = pyo.Constraint(model.BESS, rule=initial_charge_selection_rule_BESS)

    # Battery charging cannot exceed available electricity generation
    def charging_supply_rule_BESS(model, t):
        P_MDO = (
            sum(model.P_MainEng[i, t, s]
                for i in model.MainEng
                for s in model.segment_MainEng)
            if active_MainEng == 1 and configuration_MainEng == "Electrical" else 0
        )
        P_AUX = (
            sum(model.P_AuxEng[i, t, s]
                for i in model.AuxEng
                for s in model.segment_AuxEng)
            if active_AuxEng == 1 else 0
        )
        P_FC = (
            sum(model.P_FC[i, t, s]
                for i in model.FC
                for s in model.segment_FC)
            if active_FC == 1 else 0
        )
        P_BESS_charge = sum(
            model.P_charge_BESS[i, t, s]
            for i in model.BESS
            for s in model.segment_BESS
        )
        return P_BESS_charge <= P_MDO + P_AUX + P_FC
    model.charging_supply_constraint_BESS = pyo.Constraint(model.time, rule=charging_supply_rule_BESS)
    
# FB constraints
if active_FB == 1:
    # Lower thermal power limit for each piecewise segment
    def power_lower_rule_FB(model, i, t, s):
        return model.Q_FB[i, t, s] >= (power_breakpoints_FB[i][s] * model.onoff_FB[i, t, s])
    model.power_lower_FB = pyo.Constraint(model.FB, model.time, model.segment_FB, rule=power_lower_rule_FB)

    # Upper thermal power limit for each piecewise segment
    def power_upper_rule_FB(model, i, t, s):
        return model.Q_FB[i, t, s] <= (power_breakpoints_FB[i][s + 1] * model.onoff_FB[i, t, s])
    model.power_upper_FB = pyo.Constraint(model.FB, model.time, model.segment_FB, rule=power_upper_rule_FB)

    # Fuel consumption for each piecewise segment
    def fuel_consumption_rule_FB(model, i, t, s):
        return model.fuel_FB[i, t, s] == (a_FB[i][s] * model.Q_FB[i, t, s] + b_FB[i][s] * model.onoff_FB[i, t, s])
    model.fuel_consumption_constraint_FB = pyo.Constraint(model.FB, model.time, model.segment_FB, rule=fuel_consumption_rule_FB)

    # Maximum one active piecewise segment per boiler and time step
    def one_segment_rule_FB(model, i, t):
        return sum(model.onoff_FB[i, t, s] for s in model.segment_FB) <= 1
    model.one_segment_FB = pyo.Constraint(model.FB, model.time, rule=one_segment_rule_FB)

    # Boiler can operate only if it is installed
    def installed_rule_FB(model, i, t):
        return sum(model.onoff_FB[i, t, s] for s in model.segment_FB) <= model.installed_FB[i]
    model.installed_constraint_FB = pyo.Constraint(model.FB, model.time, rule=installed_rule_FB)

# WHRE constraints
if active_WHRE == 1:
    # Lower thermal output limit
    def power_lower_rule_WHRE(model, i, t, s):
        return model.Q_WHRE_out[i, t, s] >= (P_min_WHRE.iloc[i] * model.onoff_WHRE[i, t, s])
    model.power_lower_WHRE = pyo.Constraint(model.WHRE, model.time, model.segment_WHRE,rule=power_lower_rule_WHRE)

    # Upper thermal output limit
    def power_upper_rule_WHRE(model, i, t, s):
        return model.Q_WHRE_out[i, t, s] <= (P_max_WHRE.iloc[i] * model.onoff_WHRE[i, t, s])
    model.power_upper_WHRE = pyo.Constraint(model.WHRE, model.time, model.segment_WHRE,rule=power_upper_rule_WHRE)

    # Required exhaust thermal input
    def thermal_input_rule_WHRE(model, i, t, s):
        return model.Q_WHRE_in[i, t, s] == (a_WHRE[i][s] * model.Q_WHRE_out[i, t, s] + b_WHRE[i][s] * model.onoff_WHRE[i, t, s])
    model.thermal_input_constraint_WHRE = pyo.Constraint(model.WHRE, model.time, model.segment_WHRE,rule=thermal_input_rule_WHRE)

    # WHRE can operate only if installed
    def installed_rule_WHRE(model, i, t):
        return sum(model.onoff_WHRE[i, t, s] for s in model.segment_WHRE) <= model.installed_WHRE[i]
    model.installed_constraint_WHRE = pyo.Constraint(model.WHRE, model.time,rule=installed_rule_WHRE)

    # Maximum one active segment per WHRE and time step
    def one_segment_rule_WHRE(model, i, t):
        return sum(model.onoff_WHRE[i, t, s] for s in model.segment_WHRE) <= 1
    model.one_segment_WHRE = pyo.Constraint(model.WHRE, model.time,rule=one_segment_rule_WHRE)

    # WHRE thermal input cannot exceed available engine exhaust heat
    def exhaust_heat_limit_rule_WHRE(model, t):
        exhaust_MainEng = (
            sum(
                model.P_exhaust_th_MainEng[i, t, s]
                for i in model.MainEng
                for s in model.segment_MainEng
            )
            if active_MainEng == 1 else 0
        )
        exhaust_AuxEng = (
            sum(
                model.P_exhaust_th_AuxEng[i, t, s]
                for i in model.AuxEng
                for s in model.segment_AuxEng
            )
            if active_AuxEng == 1 else 0
        )
        return sum(
            model.Q_WHRE_in[i, t, s]
            for i in model.WHRE
            for s in model.segment_WHRE
        ) <= exhaust_MainEng + exhaust_AuxEng
    model.exhaust_heat_limit_WHRE = pyo.Constraint(model.time,rule=exhaust_heat_limit_rule_WHRE)

# HP constraints
if active_HP == 1:
    # Lower heating power limit for each piecewise segment
    def heating_lower_rule_HP(model, i, t, s):
        return model.Q_HP_th[i, t, s] >= (thermal_breakpoints_HP[i][s] * model.onoff_HP_th[i, t, s])
    model.heating_lower_HP = pyo.Constraint(model.HP, model.time, model.segment_HP,rule=heating_lower_rule_HP)

    # Upper heating power limit for each piecewise segment
    def heating_upper_rule_HP(model, i, t, s):
        return model.Q_HP_th[i, t, s] <= (thermal_breakpoints_HP[i][s + 1] * model.onoff_HP_th[i, t, s])
    model.heating_upper_HP = pyo.Constraint(model.HP, model.time, model.segment_HP,rule=heating_upper_rule_HP)

    # Lower cooling power limit for each piecewise segment
    def cooling_lower_rule_HP(model, i, t, s):
        return model.Q_HP_cl[i, t, s] >= (cooling_breakpoints_HP[i][s] * model.onoff_HP_cl[i, t, s])
    model.cooling_lower_HP = pyo.Constraint(model.HP, model.time, model.segment_HP,rule=cooling_lower_rule_HP)

    # Upper cooling power limit for each piecewise segment
    def cooling_upper_rule_HP(model, i, t, s):
        return model.Q_HP_cl[i, t, s] <= (cooling_breakpoints_HP[i][s + 1] * model.onoff_HP_cl[i, t, s])
    model.cooling_upper_HP = pyo.Constraint(model.HP, model.time, model.segment_HP,rule=cooling_upper_rule_HP)

    # Electrical input required for heating
    def heating_input_rule_HP(model, i, t, s):
        return model.P_HP_in_th[i, t, s] == (a_HP_th[i][s] * model.Q_HP_th[i, t, s] + b_HP_th[i][s] * model.onoff_HP_th[i, t, s])
    model.heating_input_constraint_HP = pyo.Constraint(model.HP, model.time, model.segment_HP,rule=heating_input_rule_HP)

    # Electrical input required for cooling
    def cooling_input_rule_HP(model, i, t, s):
        return model.P_HP_in_cl[i, t, s] == (a_HP_cl[i][s] * model.Q_HP_cl[i, t, s] + b_HP_cl[i][s] * model.onoff_HP_cl[i, t, s])
    model.cooling_input_constraint_HP = pyo.Constraint(model.HP, model.time, model.segment_HP,rule=cooling_input_rule_HP)

    # Maximum one active segment and operating mode at each time step
    def one_mode_rule_HP(model, i, t):
        return sum(model.onoff_HP_th[i, t, s] + model.onoff_HP_cl[i, t, s] for s in model.segment_HP) <= 1
    model.one_mode_HP = pyo.Constraint(model.HP, model.time,rule=one_mode_rule_HP)

    # Heat pump can operate only if installed
    def installed_rule_HP(model, i, t):
        return sum(model.onoff_HP_th[i, t, s] + model.onoff_HP_cl[i, t, s] for s in model.segment_HP) <= model.installed_HP[i]
    model.installed_constraint_HP = pyo.Constraint(model.HP, model.time,rule=installed_rule_HP)

    # HP electricity consumption cannot exceed electricity generated by MainEng, AuxEng and FC
    def electricity_supply_rule_HP(model, t):
        P_MDO = (
            sum(model.P_MainEng[i, t, s]
                for i in model.MainEng
                for s in model.segment_MainEng)
            if active_MainEng == 1 and configuration_MainEng == "Electrical" else 0
        )
        P_AUX = (
            sum(model.P_AuxEng[i, t, s]
                for i in model.AuxEng
                for s in model.segment_AuxEng)
            if active_AuxEng == 1 else 0
        )
        P_FC = (
            sum(model.P_FC[i, t, s]
                for i in model.FC
                for s in model.segment_FC)
            if active_FC == 1 else 0
        )
        P_HP_in = sum(
            model.P_HP_in_th[i, t, s] + model.P_HP_in_cl[i, t, s]
            for i in model.HP
            for s in model.segment_HP
        )
        return P_HP_in <= P_MDO + P_AUX + P_FC
    model.electricity_supply_constraint_HP = pyo.Constraint(model.time, rule=electricity_supply_rule_HP)

# ORC constraints
if active_ORC == 1:
    # Lower electrical output limit for each piecewise segment
    def power_lower_rule_ORC(model, i, t, s):
        return model.P_ORC_out[i, t, s] >= (P_ORC_out[i][s] * model.onoff_ORC[i, t, s])
    model.power_lower_ORC = pyo.Constraint(model.ORC, model.time, model.segment_ORC,rule=power_lower_rule_ORC)

    # Upper electrical output limit for each piecewise segment
    def power_upper_rule_ORC(model, i, t, s):
        return model.P_ORC_out[i, t, s] <= (P_ORC_out[i][s + 1] * model.onoff_ORC[i, t, s])
    model.power_upper_ORC = pyo.Constraint(model.ORC, model.time, model.segment_ORC,rule=power_upper_rule_ORC)

    # Thermal input required to generate electrical power
    def thermal_input_rule_ORC(model, i, t, s):
        return model.Q_ORC_in[i, t, s] == (a_ORC[i][s] * model.P_ORC_out[i, t, s] + b_ORC[i][s] * model.onoff_ORC[i, t, s])
    model.thermal_input_constraint_ORC = pyo.Constraint(model.ORC, model.time, model.segment_ORC,rule=thermal_input_rule_ORC)

    # Maximum one active piecewise segment per ORC and time step
    def one_segment_rule_ORC(model, i, t):
        return sum(model.onoff_ORC[i, t, s] for s in model.segment_ORC) <= 1
    model.one_segment_ORC = pyo.Constraint(model.ORC, model.time,rule=one_segment_rule_ORC)

    # ORC can operate only if it is installed
    def installed_rule_ORC(model, i, t):
        return sum(model.onoff_ORC[i, t, s] for s in model.segment_ORC) <= model.installed_ORC[i]
    model.installed_constraint_ORC = pyo.Constraint(model.ORC, model.time,rule=installed_rule_ORC)

    # ORC thermal input must be supplied by WHRE
    def ORC_heat_supply_rule(model, t):
        total_ORC_heat = sum(
            model.Q_ORC_in[i, t, s]
            for i in model.ORC
            for s in model.segment_ORC)

        total_WHRE_heat = (
            sum(
                model.Q_WHRE_out[i, t, s]
                for i in model.WHRE
                for s in model.segment_WHRE)
            if active_WHRE == 1 else 0)

        return total_ORC_heat <= total_WHRE_heat
    model.ORC_heat_supply_constraint = pyo.Constraint(model.time,rule=ORC_heat_supply_rule)

# COMP constraints
if active_COMP == 1:
    # Lower cooling power limit for each piecewise segment
    def cooling_lower_rule_COMP(model, i, t, s):
        return model.Q_COMP_out[i, t, s] >= (cooling_breakpoints_COMP[i][s] * model.onoff_COMP[i, t, s])
    model.cooling_lower_COMP = pyo.Constraint(model.COMP, model.time, model.segment_COMP, rule=cooling_lower_rule_COMP)

    # Upper cooling power limit for each piecewise segment
    def cooling_upper_rule_COMP(model, i, t, s):
        return model.Q_COMP_out[i, t, s] <= (cooling_breakpoints_COMP[i][s + 1] * model.onoff_COMP[i, t, s])
    model.cooling_upper_COMP = pyo.Constraint(model.COMP, model.time, model.segment_COMP, rule=cooling_upper_rule_COMP)

    # Electrical input required to produce cooling
    def electricity_input_rule_COMP(model, i, t, s):
        return model.P_COMP_in[i, t, s] == (a_COMP[i][s] * model.Q_COMP_out[i, t, s] + b_COMP[i][s] * model.onoff_COMP[i, t, s])
    model.electricity_input_constraint_COMP = pyo.Constraint(model.COMP, model.time, model.segment_COMP, rule=electricity_input_rule_COMP)

    # Maximum one active piecewise segment per compressor and time step
    def one_segment_rule_COMP(model, i, t):
        return sum(model.onoff_COMP[i, t, s] for s in model.segment_COMP) <= 1
    model.one_segment_COMP = pyo.Constraint(model.COMP, model.time, rule=one_segment_rule_COMP)

    # Compressor can operate only if installed
    def installed_rule_COMP(model, i, t):
        return sum(model.onoff_COMP[i, t, s] for s in model.segment_COMP) <= model.installed_COMP[i]
    model.installed_constraint_COMP = pyo.Constraint(model.COMP, model.time, rule=installed_rule_COMP)

    # COMP electricity consumption cannot exceed electricity generated by MainEng, AuxEng and FC
    def electricity_supply_rule_COMP(model, t):
        P_MDO = (
            sum(model.P_MainEng[i, t, s]
                for i in model.MainEng
                for s in model.segment_MainEng)
            if active_MainEng == 1 and configuration_MainEng == "Electrical" else 0
        )
        P_AUX = (
            sum(model.P_AuxEng[i, t, s]
                for i in model.AuxEng
                for s in model.segment_AuxEng)
            if active_AuxEng == 1 else 0
        )
        P_FC = (
            sum(model.P_FC[i, t, s]
                for i in model.FC
                for s in model.segment_FC)
            if active_FC == 1 else 0
        )
        P_COMP = sum(
            model.P_COMP_in[i, t, s]
            for i in model.COMP
            for s in model.segment_COMP
        )
        return P_COMP <= P_MDO + P_AUX + P_FC
    model.electricity_supply_constraint_COMP = pyo.Constraint(model.time, rule=electricity_supply_rule_COMP)

# ABCH constraints
if active_ABCH == 1:
    # Lower cooling power limit for each piecewise segment
    def cooling_lower_rule_ABCH(model, i, t, s):
        return model.Q_ABCH_out[i, t, s] >= (cooling_breakpoints_ABCH[i][s] * model.onoff_ABCH[i, t, s])
    model.cooling_lower_ABCH = pyo.Constraint(model.ABCH, model.time, model.segment_ABCH, rule=cooling_lower_rule_ABCH)

    # Upper cooling power limit for each piecewise segment
    def cooling_upper_rule_ABCH(model, i, t, s):
        return model.Q_ABCH_out[i, t, s] <= (cooling_breakpoints_ABCH[i][s + 1] * model.onoff_ABCH[i, t, s])
    model.cooling_upper_ABCH = pyo.Constraint(model.ABCH, model.time, model.segment_ABCH, rule=cooling_upper_rule_ABCH)

    # Thermal input required to produce cooling
    def thermal_input_rule_ABCH(model, i, t, s):
        return model.Q_ABCH_in[i, t, s] == (a_ABCH[i][s] * model.Q_ABCH_out[i, t, s] + b_ABCH[i][s] * model.onoff_ABCH[i, t, s])
    model.thermal_input_constraint_ABCH = pyo.Constraint(model.ABCH, model.time, model.segment_ABCH, rule=thermal_input_rule_ABCH)

    # Maximum one active piecewise segment per absorption chiller and time step
    def one_segment_rule_ABCH(model, i, t):
        return sum(model.onoff_ABCH[i, t, s] for s in model.segment_ABCH) <= 1
    model.one_segment_ABCH = pyo.Constraint(model.ABCH, model.time, rule=one_segment_rule_ABCH)

    # Absorption chiller can operate only if installed
    def installed_rule_ABCH(model, i, t):
        return sum(model.onoff_ABCH[i, t, s] for s in model.segment_ABCH) <= model.installed_ABCH[i]
    model.installed_constraint_ABCH = pyo.Constraint(model.ABCH, model.time, rule=installed_rule_ABCH)

    # ABCH thermal input cannot exceed heat recovered by WHRE
    def thermal_supply_rule_ABCH(model, t):
        Q_WHRE = (
            sum(
                model.Q_WHRE_out[i, t, s]
                for i in model.WHRE
                for s in model.segment_WHRE
            )
            if active_WHRE == 1 else 0
        )
        Q_ABCH = sum(
            model.Q_ABCH_in[i, t, s]
            for i in model.ABCH
            for s in model.segment_ABCH
        )
        return Q_ABCH <= Q_WHRE
    model.thermal_supply_constraint_ABCH = pyo.Constraint(model.time, rule=thermal_supply_rule_ABCH)
#
#
#
# ============================================================
# General Constraints
# ============================================================
# Power Balance Constraints
# AuxEng must be electrically connected
if active_AuxEng == 1 and configuration_AuxEng != "Electrical":
    raise ValueError("Unsuitable configuration: AuxEng must be 'Electrical'.")
# ------------------------------------------------------------
# Electrical power from available technologies
# ------------------------------------------------------------
def electrical_sources(model, t):

    P_MDO = (
        sum(model.P_MainEng[i, t, s]
            for i in model.MainEng
            for s in model.segment_MainEng)
        if active_MainEng == 1 else 0)
    P_AUX = (
        sum(model.P_AuxEng[i, t, s]
            for i in model.AuxEng
            for s in model.segment_AuxEng)
        if active_AuxEng == 1 else 0)
    P_FC = (
        sum(model.P_FC[i, t, s]
            for i in model.FC
            for s in model.segment_FC)
        if active_FC == 1 else 0)
    P_BESS_discharge = (
        sum(model.P_discharge_BESS[i, t, s]
            for i in model.BESS
            for s in model.segment_BESS)
        if active_BESS == 1 else 0)
    P_ORC = (
        sum(model.P_ORC_out[i, t, s]
            for i in model.ORC
            for s in model.segment_ORC)
        if active_ORC == 1 else 0)
    return P_MDO, P_AUX, P_FC, P_BESS_discharge, P_ORC
# ------------------------------------------------------------
# Electrical consumption from available technologies
# ------------------------------------------------------------
def electrical_consumers(model, t):
    P_BESS_charge = (
        sum(model.P_charge_BESS[i, t, s]
            for i in model.BESS
            for s in model.segment_BESS)
        if active_BESS == 1 else 0)
    P_HP = (
        sum(
            model.P_HP_in_th[i, t, s]
            + model.P_HP_in_cl[i, t, s]
            for i in model.HP
            for s in model.segment_HP
        )
        if active_HP == 1 else 0)
    P_COMP = (
        sum(model.P_COMP_in[i, t, s]
            for i in model.COMP
            for s in model.segment_COMP)
        if active_COMP == 1 else 0)
    return P_BESS_charge + P_HP + P_COMP
# ------------------------------------------------------------
# Mechanical propulsion configuration
# ------------------------------------------------------------
if configuration_MainEng == "Mechanical":
    # MainEng must be active
    if active_MainEng != 1:
        raise ValueError(
            "Unsuitable configuration: Mechanical propulsion "
            "requires MainEng to be active.")

    # MainEng supplies propulsion demand
    def propulsion_balance_rule(model, t):
        return sum(
            model.P_MainEng[i, t, s]
            for i in model.MainEng
            for s in model.segment_MainEng
        ) >= P_prop_demand[t]
    model.propulsion_balance = pyo.Constraint(model.time, rule=propulsion_balance_rule)

    # Available electrical sources supply electrical demand
    def electrical_balance_rule(model, t):
        P_MDO, P_AUX, P_FC, P_BESS, P_ORC = (
            electrical_sources(model, t))
        P_consumers = electrical_consumers(model, t)
        return (
            P_AUX + P_FC + P_BESS + P_ORC
            >= P_elec_demand[t] + P_consumers
        )
    model.electrical_balance = pyo.Constraint(model.time, rule=electrical_balance_rule)
# ------------------------------------------------------------
# Electrical propulsion configuration
# ------------------------------------------------------------
elif configuration_MainEng == "Electrical":
    # MainEng is optional (active_MainEng = 0 or 1)
    def electrical_balance_rule(model, t):
        P_MDO, P_AUX, P_FC, P_BESS, P_ORC = (
            electrical_sources(model, t))
        P_consumers = electrical_consumers(model, t)
        return (
            P_MDO + P_AUX + P_FC + P_BESS + P_ORC
            >= P_prop_demand[t]
            + P_elec_demand[t]
            + P_consumers)
    model.electrical_balance = pyo.Constraint(model.time, rule=electrical_balance_rule)


# ------------------------------------------------------------
# Invalid MainEng configuration
# ------------------------------------------------------------
else:
    raise ValueError(
        "Invalid MainEng configuration: "
        "use 'Mechanical' or 'Electrical'."
    )


# ============================================================
# Thermal Balance Constraints
# ============================================================
def thermal_balance_rule(model, t):
    Q_FB = (
        sum(model.Q_FB[i, t, s]
            for i in model.FB
            for s in model.segment_FB)
        if active_FB == 1 else 0
    )
    Q_WHRE = (
        sum(model.Q_WHRE_out[i, t, s]
            for i in model.WHRE
            for s in model.segment_WHRE)
        if active_WHRE == 1 else 0
    )
    Q_HP = (
        sum(model.Q_HP_th[i, t, s]
            for i in model.HP
            for s in model.segment_HP)
        if active_HP == 1 else 0
    )
    Q_ORC = (
        sum(model.Q_ORC_in[i, t, s]
            for i in model.ORC
            for s in model.segment_ORC)
        if active_ORC == 1 else 0
    )
    Q_ABCH = (
        sum(model.Q_ABCH_in[i, t, s]
            for i in model.ABCH
            for s in model.segment_ABCH)
        if active_ABCH == 1 else 0
    )
    return (
        Q_FB + Q_WHRE + Q_HP
        >= P_th_demand[t] + Q_ORC + Q_ABCH
    )
if sum(P_th_demand) > 0:
    model.thermal_balance = pyo.Constraint(model.time, rule=thermal_balance_rule)
# ------------------------------------------------------------
# WHRE heat allocation to ORC and ABCH
# ------------------------------------------------------------
def WHRE_heat_allocation_rule(model, t):

    Q_WHRE = (
        sum(model.Q_WHRE_out[i, t, s]
            for i in model.WHRE
            for s in model.segment_WHRE)
        if active_WHRE == 1 else 0
    )
    Q_ORC = (
        sum(model.Q_ORC_in[i, t, s]
            for i in model.ORC
            for s in model.segment_ORC)
        if active_ORC == 1 else 0
    )
    Q_ABCH = (
        sum(model.Q_ABCH_in[i, t, s]
            for i in model.ABCH
            for s in model.segment_ABCH)
        if active_ABCH == 1 else 0
    )
    return Q_ORC + Q_ABCH <= Q_WHRE
# Create WHRE heat allocation only when relevant technologies are active
if active_WHRE == 1 or active_ORC == 1 or active_ABCH == 1:
    model.WHRE_heat_allocation = pyo.Constraint(
        model.time,rule=WHRE_heat_allocation_rule)

# ============================================================
# Cooling Balance Constraints
# ============================================================
def cooling_balance_rule(model, t):
    # Cooling supplied by Heat Pumps
    Q_HP = (
        sum(model.Q_HP_cl[i, t, s]
            for i in model.HP
            for s in model.segment_HP)
        if active_HP == 1 else 0
    )
    # Cooling supplied by Compressor Chillers
    Q_COMP = (
        sum(model.Q_COMP_out[i, t, s]
            for i in model.COMP
            for s in model.segment_COMP)
        if active_COMP == 1 else 0
    )
    # Cooling supplied by Absorption Chillers
    Q_ABCH = (
        sum(model.Q_ABCH_out[i, t, s]
            for i in model.ABCH
            for s in model.segment_ABCH)
        if active_ABCH == 1 else 0
    )
    # Available technologies must cover cooling demand
    return (
        Q_HP + Q_COMP + Q_ABCH
        >= P_cl_demand[t]
    )
if sum(P_cl_demand) > 0:
    model.cooling_balance = pyo.Constraint(model.time, rule=cooling_balance_rule)
#
#
#
# ============================================================
# Objective Function
# ============================================================
# Initialize total annual cost
total_annual_cost = 0

# ------------------------------------------------------------
# 1. MainEng annual costs
# ------------------------------------------------------------
if active_MainEng == 1:
    annual_fuel_cost_MainEng = ntrip * sum(
        model.fuel_MainEng[i, t, s] * fuel_cost_MainEng.iloc[i]
        for i in model.MainEng
        for t in model.time
        for s in model.segment_MainEng
    )
    annual_emission_cost_MainEng = ntrip * sum(
        model.fuel_MainEng[i, t, s]
        * LHV_MainEng.iloc[i]
        * (TtW_MainEng.iloc[i] + WtT_MainEng.iloc[i])
        / 1_000_000
        * CO2_cost
        for i in model.MainEng
        for t in model.time
        for s in model.segment_MainEng
    )
    annual_maintenance_cost_MainEng = ntrip * sum(
        model.P_MainEng[i, t, s]
        * time_step
        * M_cost_MainEng.iloc[i]
        for i in model.MainEng
        for t in model.time
        for s in model.segment_MainEng
    )
    annual_startup_cost_MainEng = ntrip * sum(
        model.startup_MainEng[i, t]
        * startup_cost_MainEng.iloc[i]
        for i in model.MainEng
        for t in model.time
    )
    annual_investment_cost_MainEng = sum(
        model.installed_MainEng[i]
        * P_max_MainEng.iloc[i]
        * k_cost_MainEng.iloc[i]
        * CRF_MainEng.iloc[i]
        for i in model.MainEng
    )
    total_annual_cost += (
        annual_fuel_cost_MainEng
        + annual_emission_cost_MainEng
        + annual_maintenance_cost_MainEng
        + annual_startup_cost_MainEng
        + annual_investment_cost_MainEng
    )
# ------------------------------------------------------------
# 2. AuxEng annual costs
# ------------------------------------------------------------
if active_AuxEng == 1:
    annual_fuel_cost_AuxEng = ntrip * sum(
        model.fuel_AuxEng[i, t, s] * fuel_cost_AuxEng.iloc[i]
        for i in model.AuxEng
        for t in model.time
        for s in model.segment_AuxEng
    )
    annual_emission_cost_AuxEng = ntrip * sum(
        model.fuel_AuxEng[i, t, s]
        * LHV_AuxEng.iloc[i]
        * (TtW_AuxEng.iloc[i] + WtT_AuxEng.iloc[i])
        / 1_000_000
        * CO2_cost
        for i in model.AuxEng
        for t in model.time
        for s in model.segment_AuxEng
    )
    annual_maintenance_cost_AuxEng = ntrip * sum(
        model.P_AuxEng[i, t, s]
        * time_step
        * M_cost_AuxEng.iloc[i]
        for i in model.AuxEng
        for t in model.time
        for s in model.segment_AuxEng
    )
    annual_startup_cost_AuxEng = ntrip * sum(
        model.startup_AuxEng[i, t]
        * startup_cost_AuxEng.iloc[i]
        for i in model.AuxEng
        for t in model.time
    )
    annual_investment_cost_AuxEng = sum(
        model.installed_AuxEng[i]
        * P_max_AuxEng.iloc[i]
        * k_cost_AuxEng.iloc[i]
        * CRF_AuxEng.iloc[i]
        for i in model.AuxEng
    )
    total_annual_cost += (
        annual_fuel_cost_AuxEng
        + annual_emission_cost_AuxEng
        + annual_maintenance_cost_AuxEng
        + annual_startup_cost_AuxEng
        + annual_investment_cost_AuxEng
    )
# ------------------------------------------------------------
# 3. Fuel Cell annual costs
# ------------------------------------------------------------
if active_FC == 1:
    annual_fuel_cost_FC = ntrip * sum(
        model.fuel_FC[i, t, s] * fuel_cost_FC.iloc[i]
        for i in model.FC
        for t in model.time
        for s in model.segment_FC
    )
    annual_emission_cost_FC = ntrip * sum(
        model.fuel_FC[i, t, s]
        * LHV_FC.iloc[i]
        * (TtW_FC.iloc[i] + WtT_FC.iloc[i])
        / 1_000_000
        * CO2_cost
        for i in model.FC
        for t in model.time
        for s in model.segment_FC
    )
    annual_maintenance_cost_FC = ntrip * sum(
        model.P_FC[i, t, s]
        * time_step
        * M_cost_FC.iloc[i]
        for i in model.FC
        for t in model.time
        for s in model.segment_FC
    )
    annual_startup_cost_FC = ntrip * sum(
        model.startup_FC[i, t]
        * startup_cost_FC.iloc[i]
        for i in model.FC
        for t in model.time
    )
    annual_investment_cost_FC = sum(
        model.installed_FC[i]
        * P_max_FC.iloc[i]
        * k_cost_FC.iloc[i]
        * CRF_FC.iloc[i]
        for i in model.FC
    )
    total_annual_cost += (
        annual_fuel_cost_FC
        + annual_emission_cost_FC
        + annual_maintenance_cost_FC
        + annual_startup_cost_FC
        + annual_investment_cost_FC
    )
# ------------------------------------------------------------
# 4. Battery Energy Storage System annual costs
# ------------------------------------------------------------
if active_BESS == 1:
    # Charging cost: assuming cost is per kWh charged
    annual_charging_cost_BESS = ntrip * sum(
        model.P_charge_BESS[i, t, s]
        * time_step
        * charge_cost_BESS.iloc[i]
        for i in model.BESS
        for t in model.time
        for s in model.segment_BESS
    )
    annual_investment_cost_BESS = sum(
        model.installed_BESS[i]
        * capacity_BESS.iloc[i]
        * k_cost_BESS.iloc[i]
        * CRF_BESS.iloc[i]
        for i in model.BESS
    )
    total_annual_cost += (
        annual_charging_cost_BESS
        + annual_investment_cost_BESS
    )
# ------------------------------------------------------------
# 5. Fired Boiler annual costs
# ------------------------------------------------------------
if active_FB == 1:
    annual_fuel_cost_FB = ntrip * sum(
        model.fuel_FB[i, t, s] * fuel_cost_FB.iloc[i]
        for i in model.FB
        for t in model.time
        for s in model.segment_FB
    )
    annual_emission_cost_FB = ntrip * sum(
        model.fuel_FB[i, t, s]
        * LHV_FB.iloc[i]
        * (TtW_FB.iloc[i] + WtT_FB.iloc[i])
        / 1_000_000
        * CO2_cost
        for i in model.FB
        for t in model.time
        for s in model.segment_FB
    )
    annual_maintenance_cost_FB = ntrip * sum(
        model.Q_FB[i, t, s]
        * time_step
        * M_cost_FB.iloc[i]
        for i in model.FB
        for t in model.time
        for s in model.segment_FB
    )
    annual_investment_cost_FB = sum(
        model.installed_FB[i]
        * P_max_FB.iloc[i]
        * k_cost_FB.iloc[i]
        * CRF_FB.iloc[i]
        for i in model.FB
    )
    total_annual_cost += (
        annual_fuel_cost_FB
        + annual_emission_cost_FB
        + annual_maintenance_cost_FB
        + annual_investment_cost_FB
    )
# ------------------------------------------------------------
# 6. Waste Heat Recovery annual costs
# ------------------------------------------------------------
if active_WHRE == 1:
    annual_investment_cost_WHRE = sum(
        model.installed_WHRE[i]
        * P_max_WHRE.iloc[i]
        * k_cost_WHRE.iloc[i]
        * CRF_WHRE.iloc[i]
        for i in model.WHRE
    )
    total_annual_cost += annual_investment_cost_WHRE
# ------------------------------------------------------------
# 7. Heat Pump annual costs
# ------------------------------------------------------------
if active_HP == 1:
    # Rated heating capacity used for investment cost
    annual_investment_cost_HP = sum(
        model.installed_HP[i]
        * P_th_max_HP.iloc[i]
        * k_cost_HP.iloc[i]
        * CRF_HP.iloc[i]
        for i in model.HP
    )
    total_annual_cost += annual_investment_cost_HP
# ------------------------------------------------------------
# 8. Organic Rankine Cycle annual costs
# ------------------------------------------------------------
if active_ORC == 1:
    # Rated thermal input capacity used for investment cost
    annual_investment_cost_ORC = sum(
        model.installed_ORC[i]
        * P_th_max_ORC.iloc[i]
        * k_cost_ORC.iloc[i]
        * CRF_ORC.iloc[i]
        for i in model.ORC
    )
    total_annual_cost += annual_investment_cost_ORC
# ------------------------------------------------------------
# 9. Compressor Chiller annual costs
# ------------------------------------------------------------
if active_COMP == 1:
    annual_maintenance_cost_COMP = ntrip * sum(
        model.Q_COMP_out[i, t, s]
        * time_step
        * M_cost_COMP.iloc[i]
        for i in model.COMP
        for t in model.time
        for s in model.segment_COMP
    )
    annual_investment_cost_COMP = sum(
        model.installed_COMP[i]
        * P_cl_max_COMP.iloc[i]
        * k_cost_COMP.iloc[i]
        * CRF_COMP.iloc[i]
        for i in model.COMP
    )
    total_annual_cost += (
        annual_maintenance_cost_COMP
        + annual_investment_cost_COMP
    )
# ------------------------------------------------------------
# 10. Absorption Chiller annual costs
# ------------------------------------------------------------
if active_ABCH == 1:
    annual_investment_cost_ABCH = sum(
        model.installed_ABCH[i]
        * P_cl_max_ABCH.iloc[i]
        * k_cost_ABCH.iloc[i]
        * CRF_ABCH.iloc[i]
        for i in model.ABCH
    )

    total_annual_cost += annual_investment_cost_ABCH
# ------------------------------------------------------------
# Minimize total annualized cost
# ------------------------------------------------------------
model.objective = pyo.Objective(
    expr=total_annual_cost,
    sense=pyo.minimize
)
#
#
# ============================================================
# Model Check and Solver
# ============================================================
def solve_model():
    # Initialize solver
    solver = pyo.SolverFactory(solver_type)
    # Configure solver options
    if solver_type == "highs":
        solver.options["time_limit"] = solver_time_limit
        solver.options["mip_rel_gap"] = mip_gap
    elif solver_type == "gurobi":
        solver.options["TimeLimit"] = solver_time_limit
        solver.options["MIPGap"] = mip_gap
    else:
        raise ValueError(f"Unsupported solver: {solver_type}")

    # Solve optimization model
    results = solver.solve(
        model,
        tee=True,
        load_solutions=False
    )
    # Load solution only if optimization succeeded
    if results.solver.termination_condition == pyo.TerminationCondition.optimal:
        model.solutions.load_from(results)
        print("\nMODEL SOLVED SUCCESSFULLY")
        print("Total Annualized Cost [€/year]:", pyo.value(model.objective))
    else:
        print("Solver termination:", results.solver.termination_condition)
    return results