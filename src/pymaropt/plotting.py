# Import libraries
import matplotlib.pyplot as plt
import numpy as np

# Import input data and optimization results
from .data import *
from .result import *


def plot_results():

    # ============================================================
    # TIME
    # ============================================================
    time = np.arange(n_time_steps) * time_step
    # ============================================================
    # FIGURE 1 - SHIP POWER DEMAND
    # ============================================================
    plt.figure()

    # Propulsion demand
    plt.step(
        time,
        P_prop_demand / 1000,
        where="post",
        label="Propulsion Demand"
    )
    # Electrical demand
    plt.step(
        time,
        P_elec_demand / 1000,
        where="post",
        label="Electrical Demand"
    )
    # Thermal demand
    plt.step(
        time,
        P_th_demand / 1000,
        where="post",
        label="Thermal Demand"
    )
    # Cooling demand
    plt.step(
        time,
        P_cl_demand / 1000,
        where="post",
        label="Cooling Demand"
    )
    plt.xlabel("Time [h]")
    plt.ylabel("Power [MW]")
    plt.title("Ship Power Demand")
    plt.legend()
    plt.grid(True)

    # ============================================================
    # FIGURE 2 - ELECTRICAL POWER BALANCE
    # ============================================================
    plt.figure()
    # Electrical demand, including propulsion if electrically driven
    if configuration_MainEng == "Electrical":
        total_demand = P_prop_demand + P_elec_demand
    else:
        total_demand = P_elec_demand
    # Total demand: positive
    plt.bar(
        time,
        total_demand / 1000,
        width=time_step * 0.9,
        label="Electrical Demand"
    )
    # ELECTRICAL CONSUMPTION - POSITIVE
    bottom_positive = total_demand / 1000
    # BESS charging
    if active_BESS == 1:
        for i in model.BESS:
            charge_power = sol_BESS_P_charge[:, i] / 1000
            plt.bar(
                time,
                charge_power,
                width=time_step * 0.9,
                bottom=bottom_positive,
                label=f"BESS {i + 1} Charging"
            )
            bottom_positive += charge_power
    # Heat Pump electrical consumption
    if active_HP == 1:
        for i in model.HP:
            HP_power = (
                sol_HP_P_in_th[:, i]
                + sol_HP_P_in_cl[:, i]
            ) / 1000
            plt.bar(
                time,
                HP_power,
                width=time_step * 0.9,
                bottom=bottom_positive,
                label=f"Heat Pump {i + 1}"
            )
            bottom_positive += HP_power
    # Compressor Chiller electrical consumption
    if active_COMP == 1:
        for i in model.COMP:
            COMP_power = sol_COMP_P_in[:, i] / 1000
            plt.bar(
                time,
                COMP_power,
                width=time_step * 0.9,
                bottom=bottom_positive,
                label=f"Compressor {i + 1}"
            )
            bottom_positive += COMP_power
    # ELECTRICAL GENERATION - NEGATIVE
    bottom_negative = np.zeros(n_time_steps)
    # MainEng generation
    if active_MainEng == 1 and configuration_MainEng == "Electrical":
        for i in model.MainEng:
            engine_power = -sol_MainEng_P[:, i] / 1000
            plt.bar(
                time,
                engine_power,
               width=time_step * 0.9,
                bottom=bottom_negative,
                label=f"Main Engine {i + 1}"
            )
            bottom_negative += engine_power
    # AuxEng generation
    if active_AuxEng == 1:
        for i in model.AuxEng:
            engine_power = -sol_AuxEng_P[:, i] / 1000
            plt.bar(
                time,
                engine_power,
                width=time_step * 0.9,
                bottom=bottom_negative,
                label=f"Aux Engine {i + 1}"
            )
            bottom_negative += engine_power
    # Fuel Cell generation
    if active_FC == 1:
        for i in model.FC:
            FC_power = -sol_FC_P[:, i] / 1000
            plt.bar(
                time,
                FC_power,
                width=time_step * 0.9,
                bottom=bottom_negative,
                label=f"Fuel Cell {i + 1}"
          )
            bottom_negative += FC_power
    # BESS discharging
    if active_BESS == 1:
        for i in model.BESS:
            discharge_power = -sol_BESS_P_discharge[:, i] / 1000
            plt.bar(
                time,
                discharge_power,
                width=time_step * 0.9,
                bottom=bottom_negative,
                label=f"BESS {i + 1} Discharging"
            )
            bottom_negative += discharge_power
    # ORC electrical generation
    if active_ORC == 1:
        for i in model.ORC:
            ORC_power = -sol_ORC_P_out[:, i] / 1000
            plt.bar(
                time,
                ORC_power,
                width=time_step * 0.9,
                bottom=bottom_negative,
                label=f"ORC {i + 1}"
            )
            bottom_negative += ORC_power
    # FIGURE FORMATTING
    plt.axhline(0, color="black", linewidth=0.8)
    plt.xlabel("Time [h]")
    plt.ylabel("Electrical Power [MW]")
    plt.title("Electrical Power Balance")
    plt.legend()
    plt.grid(True)

    # ============================================================
    # FIGURE 3 - THERMAL POWER BALANCE
    # ============================================================
    plt.figure()
    # Thermal demand: positive
    plt.bar(
        time,
        P_th_demand / 1000,
        width=time_step * 0.9,
        label="Thermal Demand"
    )
    # THERMAL CONSUMPTION - POSITIVE
    bottom_positive = np.array(P_th_demand / 1000, dtype=float).copy()
    # ORC thermal consumption
    if active_ORC == 1:
        for i in model.ORC:

            ORC_heat = sol_ORC_Q_in[:, i] / 1000

            plt.bar(
                time,
                ORC_heat,
                width=time_step * 0.9,
                bottom=bottom_positive,
                label=f"ORC {i + 1}"
            )
            bottom_positive += ORC_heat
    # ABCH thermal consumption
    if active_ABCH == 1:
        for i in model.ABCH:
            ABCH_heat = sol_ABCH_Q_in[:, i] / 1000
            plt.bar(
                time,
                ABCH_heat,
                width=time_step * 0.9,
                bottom=bottom_positive,
                label=f"Absorption Chiller {i + 1}"
            )
            bottom_positive += ABCH_heat
    # THERMAL GENERATION - NEGATIVE
    bottom_negative = np.zeros(n_time_steps)
    # Fired Boiler thermal generation
    if active_FB == 1:
        for i in model.FB:
            FB_heat = -sol_FB_Q[:, i] / 1000
            plt.bar(
                time,
                FB_heat,
                width=time_step * 0.9,
                bottom=bottom_negative,
                label=f"Fired Boiler {i + 1}"
            )
            bottom_negative += FB_heat
    # WHRE thermal generation
    if active_WHRE == 1:
        for i in model.WHRE:

            WHRE_heat = -sol_WHRE_Q_out[:, i] / 1000

            plt.bar(
                time,
                WHRE_heat,
                width=time_step * 0.9,
                bottom=bottom_negative,
                label=f"WHRE {i + 1}"
            )
            bottom_negative += WHRE_heat
    # Heat Pump thermal generation
    if active_HP == 1:
        for i in model.HP:
            HP_heat = -sol_HP_Q_th[:, i] / 1000
            plt.bar(
                time,
                HP_heat,
                width=time_step * 0.9,
                bottom=bottom_negative,
                label=f"Heat Pump {i + 1}"
            )
            bottom_negative += HP_heat
    # FIGURE FORMATTING
    plt.axhline(0, color="black", linewidth=0.8)
    plt.xlabel("Time [h]")
    plt.ylabel("Thermal Power [MW]")
    plt.title("Thermal Power Balance")
    plt.legend()
    plt.grid(True)

    # ============================================================
    # FIGURE 4 - COOLING POWER BALANCE
    # ============================================================
    plt.figure()
    # Cooling demand: positive
    plt.bar(
        time,
        P_cl_demand / 1000,
        width=time_step * 0.9,
        label="Cooling Demand"
    )
    # COOLING GENERATION - NEGATIVE
    bottom_negative = np.zeros(n_time_steps)
    # Compressor Chiller cooling generation
    if active_COMP == 1:
        for i in model.COMP:
            COMP_cooling = -sol_COMP_Q_out[:, i] / 1000
            plt.bar(
                time,
                COMP_cooling,
                width=time_step * 0.9,
                bottom=bottom_negative,
                label=f"Compressor Chiller {i + 1}"
            )
            bottom_negative += COMP_cooling
    # Absorption Chiller cooling generation
    if active_ABCH == 1:
        for i in model.ABCH:
            ABCH_cooling = -sol_ABCH_Q_out[:, i] / 1000
            plt.bar(
                time,
                ABCH_cooling,
                width=time_step * 0.9,
                bottom=bottom_negative,
                label=f"Absorption Chiller {i + 1}"
            )
            bottom_negative += ABCH_cooling
    # FIGURE FORMATTING
    plt.axhline(0, color="black", linewidth=0.8)
    plt.xlabel("Time [h]")
    plt.ylabel("Cooling Power [MW]")
    plt.title("Cooling Power Balance")
    plt.legend()
    plt.grid(True)

    # ============================================================
    # FIGURE 5 - Main ENGINE OPERATION
    # ============================================================
    if active_MainEng == 1:
        plt.figure()
        bottom = np.zeros(n_time_steps)
        for i in model.MainEng:
            engine_power = sol_MainEng_P[:, i] / 1000
            plt.bar(
                time,
                engine_power,
                width=time_step * 0.9,
                bottom=bottom,
                label=f"Main Engine {i + 1}"
            )
            bottom += engine_power
        plt.xlabel("Time [h]")
        plt.ylabel("Power [MW]")
        plt.title("Main Engine Operation")
        plt.legend()
        plt.grid(True)
    # ============================================================
    # FIGURE 6 - AUXILIARY ENGINE OPERATION
    # ============================================================
    if active_AuxEng == 1:
        plt.figure()
        bottom = np.zeros(n_time_steps)
        for i in model.AuxEng:
            engine_power = sol_AuxEng_P[:, i] / 1000
            plt.bar(
                time,
                engine_power,
                width=time_step * 0.9,
                bottom=bottom,
                label=f"Aux Engine {i + 1}"
            )
            bottom += engine_power
        plt.xlabel("Time [h]")
        plt.ylabel("Power [MW]")
        plt.title("Auxiliary Engine Operation")
        plt.legend()
        plt.grid(True)

    # ============================================================
    # FIGURE 7 - FUEL CELL OPERATION
    # ============================================================
    if active_FC == 1:
        plt.figure()
        bottom = np.zeros(n_time_steps)
        for i in model.FC:
            FC_power = sol_FC_P[:, i] / 1000
            plt.bar(
                time,
                FC_power,
                width=time_step * 0.9,
                bottom=bottom,
                label=f"Fuel Cell {i + 1}"
            )
            bottom += FC_power
        plt.xlabel("Time [h]")
        plt.ylabel("Power [MW]")
        plt.title("Fuel Cell Operation")
        plt.legend()
        plt.grid(True)

    # ============================================================
    # FIGURE 8 - BESS OPERATION
    # ============================================================
    if active_BESS == 1:
        plt.figure(figsize=(12, 8))
        # --------------------------------------------------------
        # SUBPLOT 1 - BESS CHARGING / DISCHARGING
        # --------------------------------------------------------
        plt.subplot(2, 1, 1)
        bottom_discharge = np.zeros(n_time_steps)
        bottom_charge = np.zeros(n_time_steps)
        for i in model.BESS:
            discharge_power = sol_BESS_P_discharge[:, i] / 1000
            charge_power = -sol_BESS_P_charge[:, i] / 1000
            plt.bar(
                time,
                discharge_power,
                width=time_step * 0.9,
                bottom=bottom_discharge,
                label=f"BESS {i + 1} Discharging"
            )
            plt.bar(
                time,
                charge_power,
                width=time_step * 0.9,
                bottom=bottom_charge,
                label=f"BESS {i + 1} Charging"
            )
            bottom_discharge += discharge_power
            bottom_charge += charge_power
        plt.axhline(0, color="black", linewidth=0.8)
        plt.xlabel("Time [h]")
        plt.ylabel("Power [MW]")
        plt.title("BESS Operation")
        plt.legend()
        plt.grid(True)
        # --------------------------------------------------------
        # SUBPLOT 2 - BESS STATE OF CHARGE
        # --------------------------------------------------------
        plt.subplot(2, 1, 2)
        for i in model.BESS:
            plt.step(
                time,
                sol_BESS_SOC_percent[:, i],
                where="post",
                linewidth=1.5,
                label=f"BESS {i + 1}"
            )
        plt.xlabel("Time [h]")
        plt.ylabel("SoC [%]")
        plt.title("BESS State of Charge")
        plt.ylim(0, 100)
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
    
    # ============================================================
    # FIGURE 9 - FIRED BOILER OPERATION
    # ============================================================
    if active_FB == 1:
        plt.figure()
        bottom = np.zeros(n_time_steps)
        for i in model.FB:
            FB_heat = sol_FB_Q[:, i] / 1000
            plt.bar(
                time,
                FB_heat,
                width=time_step * 0.9,
                bottom=bottom,
                label=f"Fired Boiler {i + 1}"
            )
            bottom += FB_heat
        plt.xlabel("Time [h]")
        plt.ylabel("Thermal Power [MW]")
        plt.title("Fired Boiler Operation")
        plt.legend()
        plt.grid(True)

    # ============================================================
    # FIGURE 10 - WASTE HEAT RECOVERY OPERATION
    # ============================================================
    if active_WHRE == 1:
        plt.figure()
        bottom = np.zeros(n_time_steps)
        for i in model.WHRE:
            WHRE_heat = sol_WHRE_Q_out[:, i] / 1000
            plt.bar(
                time,
                WHRE_heat,
                width=time_step * 0.9,
                bottom=bottom,
                label=f"WHRE {i + 1}"
            )
            bottom += WHRE_heat
        plt.xlabel("Time [h]")
        plt.ylabel("Thermal Power [MW]")
        plt.title("Waste Heat Recovery Operation")
        plt.legend()
        plt.grid(True)

    # ============================================================
    # FIGURE 11 - HEAT PUMP OPERATION
    # ============================================================
    if active_HP == 1:
        plt.figure()
        bottom = np.zeros(n_time_steps)
        for i in model.HP:
            HP_heat = sol_HP_Q_th[:, i] / 1000
            plt.bar(
                time,
                HP_heat,
                width=time_step * 0.9,
                bottom=bottom,
                label=f"Heat Pump {i + 1}"
            )
            bottom += HP_heat
        plt.xlabel("Time [h]")
        plt.ylabel("Thermal Power [MW]")
        plt.title("Heat Pump Operation")
        plt.legend()
        plt.grid(True)

    # ============================================================
    # FIGURE 12 - ORC OPERATION
    # ============================================================
    if active_ORC == 1:
        plt.figure()
        bottom = np.zeros(n_time_steps)
        for i in model.ORC:
            ORC_power = sol_ORC_P_out[:, i] / 1000
            plt.bar(
                time,
                ORC_power,
                width=time_step * 0.9,
                bottom=bottom,
                label=f"ORC {i + 1}"
            )
            bottom += ORC_power
        plt.xlabel("Time [h]")
        plt.ylabel("Electrical Power [MW]")
        plt.title("ORC Operation")
        plt.legend()
        plt.grid(True)

    # ============================================================
    # FIGURE 13 - COMPRESSOR CHILLER OPERATION
    # ============================================================
    if active_COMP == 1:
        plt.figure()
        bottom = np.zeros(n_time_steps)
        for i in model.COMP:
            COMP_cooling = sol_COMP_Q_out[:, i] / 1000
            plt.bar(
                time,
                COMP_cooling,
                width=time_step * 0.9,
                bottom=bottom,
                label=f"Compressor Chiller {i + 1}"
            )
            bottom += COMP_cooling
        plt.xlabel("Time [h]")
        plt.ylabel("Cooling Power [MW]")
        plt.title("Compressor Chiller Operation")
        plt.legend()
        plt.grid(True)

    # ============================================================
    # FIGURE 14 - ABSORPTION CHILLER OPERATION
    # ============================================================
    if active_ABCH == 1:
        plt.figure()
        bottom = np.zeros(n_time_steps)
        for i in model.ABCH:
            ABCH_cooling = sol_ABCH_Q_out[:, i] / 1000
            plt.bar(
                time,
                ABCH_cooling,
                width=time_step * 0.9,
                bottom=bottom,
                label=f"Absorption Chiller {i + 1}"
            )
            bottom += ABCH_cooling
        plt.xlabel("Time [h]")
        plt.ylabel("Cooling Power [MW]")
        plt.title("Absorption Chiller Operation")
        plt.legend()
        plt.grid(True)

    # ============================================================
    # SHOW ALL FIGURES
    # ============================================================
    plt.show()