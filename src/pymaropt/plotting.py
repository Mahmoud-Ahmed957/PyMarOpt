# Import libraries
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Import input data and optimization results
from .data import *
from .result import *



def plot_results():

    # ============================================================
    # FIGURE OUTPUT DIRECTORY
    # ============================================================
    figures_dir = (
        Path(__file__).resolve().parents[2]
        / "docs"
        / "figures"
    )
    figures_dir.mkdir(parents=True, exist_ok=True)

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

    # FIGURE FORMATTING
    plt.xlabel("Time [h]", fontsize=11)
    plt.ylabel("Power [MW]", fontsize=11)

    # Move legend below the plotting area
    plt.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.15),
        ncol=2,
        fontsize=9,
        frameon=False
    )


    # Remove grid
    plt.grid(False)

    # Remove upper and right borders
    ax = plt.gca()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Adjust spacing
    plt.tight_layout()

    # Save figure
    plt.savefig(
        figures_dir / "Ship_Power_Demand.png",
        dpi=300,
        bbox_inches="tight"
    )

    # ============================================================
    # FIGURE 2 - ELECTRICAL POWER BALANCE
    # ============================================================
    plt.figure()
    # Total demand: electrical + propulsion
    total_demand = P_prop_demand + P_elec_demand

    # Total demand: positive
    plt.bar(
        time,
        total_demand / 1000,
        width=time_step * 0.9,
        label="Elec. + Pro. Demand"
    )

    # ELECTRICAL CONSUMPTION - POSITIVE
    bottom_positive = np.array(total_demand / 1000, dtype=float).copy()

    # BESS charging (all units combined)
    if active_BESS == 1:
        charge_power = np.sum(sol_BESS_P_charge, axis=1) / 1000
        plt.bar(
            time,
            charge_power,
            width=time_step * 0.9,
            bottom=bottom_positive,
            label="BESS Charging"
        )
        bottom_positive += charge_power

    # Heat Pump electrical consumption (all units combined)
    if active_HP == 1:
        HP_power = np.sum(
            sol_HP_P_in_th + sol_HP_P_in_cl,
            axis=1
        ) / 1000
        plt.bar(
            time,
            HP_power,
            width=time_step * 0.9,
            bottom=bottom_positive,
            label="Heat Pump (HP)"
        )
        bottom_positive += HP_power

    # Compressor Chiller electrical consumption (all units combined)
    if active_COMP == 1:
        COMP_power = np.sum(sol_COMP_P_in, axis=1) / 1000
        plt.bar(
            time,
            COMP_power,
            width=time_step * 0.9,
            bottom=bottom_positive,
            label="Compressor Chiller (COMP)"
        )
        bottom_positive += COMP_power


    # ELECTRICAL GENERATION - NEGATIVE
    bottom_negative = np.zeros(n_time_steps)

    # Main Engine generation (all units combined)
    if active_MainEng == 1:
        engine_power = -np.sum(sol_MainEng_P, axis=1) / 1000
        plt.bar(
            time,
            engine_power,
            width=time_step * 0.9,
            bottom=bottom_negative,
            label="Main Engine (MainEng)"
        )
        bottom_negative += engine_power

    # Auxiliary Engine generation (all units combined)
    if active_AuxEng == 1:
        engine_power = -np.sum(sol_AuxEng_P, axis=1) / 1000
        plt.bar(
            time,
            engine_power,
            width=time_step * 0.9,
            bottom=bottom_negative,
            label="Auxiliary Engine (AuxEng)"
        )
        bottom_negative += engine_power

    # Fuel Cell generation (all units combined)
    if active_FC == 1:
        FC_power = -np.sum(sol_FC_P, axis=1) / 1000
        plt.bar(
            time,
            FC_power,
            width=time_step * 0.9,
            bottom=bottom_negative,
            label="Fuel Cell (FC)"
        )
        bottom_negative += FC_power

    # BESS discharging (all units combined)
    if active_BESS == 1:
        discharge_power = -np.sum(
            sol_BESS_P_discharge,
            axis=1
        ) / 1000
        plt.bar(
            time,
            discharge_power,
            width=time_step * 0.9,
            bottom=bottom_negative,
            label="BESS Discharging"
        )
        bottom_negative += discharge_power

    # ORC electrical generation (all units combined)
    if active_ORC == 1:
        ORC_power = -np.sum(sol_ORC_P_out, axis=1) / 1000
        plt.bar(
            time,
            ORC_power,
            width=time_step * 0.9,
            bottom=bottom_negative,
            label="Organic Rankine Cycle (ORC)"
        )
        bottom_negative += ORC_power

    # FIGURE FORMATTING

    plt.axhline(0, color="black", linewidth=0.8)
    plt.xlabel("Time [h]", fontsize=11)
    plt.ylabel("Electrical Power [MW]", fontsize=11)
    # Move legend outside the plotting area
    plt.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.15),
        ncol=3,
        fontsize=9,
        frameon=False
    )
    # Remove grid
    plt.grid(False)
    # Remove upper and right borders
    ax = plt.gca()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    # Adjust spacing to accommodate the legend
    plt.tight_layout()

    # Save figure
    plt.savefig(
        figures_dir / "Electrical_Power_Balance.png",
        dpi=300,
        bbox_inches="tight"
    )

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

    # ORC thermal consumption (all units combined)
    if active_ORC == 1:
        ORC_heat = np.sum(sol_ORC_Q_in, axis=1) / 1000
        plt.bar(
            time,
            ORC_heat,
            width=time_step * 0.9,
            bottom=bottom_positive,
            label="Organic Rankine Cycle (ORC)"
        )
        bottom_positive += ORC_heat

    # Absorption Chiller thermal consumption (all units combined)
    if active_ABCH == 1:
        ABCH_heat = np.sum(sol_ABCH_Q_in, axis=1) / 1000
        plt.bar(
            time,
            ABCH_heat,
            width=time_step * 0.9,
            bottom=bottom_positive,
            label="Absorption Chiller (ABCH)"
        )
        bottom_positive += ABCH_heat

    # THERMAL GENERATION - NEGATIVE
    bottom_negative = np.zeros(n_time_steps)

    # Fired Boiler thermal generation (all units combined)
    if active_FB == 1:
        FB_heat = -np.sum(sol_FB_Q, axis=1) / 1000
        plt.bar(
            time,
            FB_heat,
            width=time_step * 0.9,
            bottom=bottom_negative,
            label="Fired Boiler (FB)"
        )
        bottom_negative += FB_heat

    # Waste Heat Recovery thermal generation (all units combined)
    if active_WHRE == 1:
        WHRE_heat = -np.sum(sol_WHRE_Q_out, axis=1) / 1000
        plt.bar(
            time,
            WHRE_heat,
            width=time_step * 0.9,
            bottom=bottom_negative,
            label="Waste Heat Recovery (WHRE)"
        )
        bottom_negative += WHRE_heat

    # Heat Pump thermal generation (all units combined)
    if active_HP == 1:
        HP_heat = -np.sum(sol_HP_Q_th, axis=1) / 1000
        plt.bar(
            time,
            HP_heat,
            width=time_step * 0.9,
            bottom=bottom_negative,
            label="Heat Pump (HP)"
        )
        bottom_negative += HP_heat

    # FIGURE FORMATTING

    plt.axhline(0, color="black", linewidth=0.8)

    plt.xlabel("Time [h]", fontsize=11)
    plt.ylabel("Thermal Power [MW]", fontsize=11)

    # Move legend outside the plotting area
    plt.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.15),
        ncol=3,
        fontsize=9,
        frameon=False
    )

    # Remove grid
    plt.grid(False)

    # Remove upper and right borders
    ax = plt.gca()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Adjust spacing
    plt.tight_layout()

    # Save figure
    plt.savefig(
        figures_dir / "Thermal_Power_Balance.png",
        dpi=300,
        bbox_inches="tight"
    )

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

    # Compressor Chiller cooling generation (all units combined)
    if active_COMP == 1:
        COMP_cooling = -np.sum(sol_COMP_Q_out, axis=1) / 1000
        plt.bar(
            time,
            COMP_cooling,
            width=time_step * 0.9,
            bottom=bottom_negative,
            label="Compressor Chiller (COMP)"
        )
        bottom_negative += COMP_cooling

    # Absorption Chiller cooling generation (all units combined)
    if active_ABCH == 1:
        ABCH_cooling = -np.sum(sol_ABCH_Q_out, axis=1) / 1000
        plt.bar(
            time,
            ABCH_cooling,
            width=time_step * 0.9,
            bottom=bottom_negative,
            label="Absorption Chiller (ABCH)"
        )
        bottom_negative += ABCH_cooling

    # FIGURE FORMATTING

    plt.axhline(0, color="black", linewidth=0.8)

    plt.xlabel("Time [h]", fontsize=11)
    plt.ylabel("Cooling Power [MW]", fontsize=11)

    # Move legend outside the plotting area
    plt.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.15),
        ncol=3,
        fontsize=9,
        frameon=False
    )

    # Remove grid
    plt.grid(False)

    # Remove upper and right borders
    ax = plt.gca()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Adjust spacing
    plt.tight_layout()

    # Save figure
    plt.savefig(
        figures_dir / "Cooling_Power_Balance.png",
        dpi=300,
        bbox_inches="tight"
    )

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

        # FIGURE FORMATTING
        plt.xlabel("Time [h]", fontsize=11)
        plt.ylabel("Power [MW]", fontsize=11)
        # Legend below the plot
        plt.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.15),
            ncol=2,
            fontsize=9,
            frameon=False
        )

        # Remove grid
        plt.grid(False)

        # Remove upper and right borders
        ax = plt.gca()
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        # Improve axis appearance
        ax.tick_params(axis="both", labelsize=10)

        # Adjust layout
        plt.tight_layout()

        # Save high-resolution figure
        plt.savefig(
            figures_dir / "MainEng_Operation.png",
            dpi=400,
            bbox_inches="tight"
        )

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

        # FIGURE FORMATTING
        plt.xlabel("Time [h]", fontsize=11)
        plt.ylabel("Power [MW]", fontsize=11)
        # Legend below the plot
        plt.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.15),
            ncol=2,
            fontsize=9,
            frameon=False
        )

        # Remove grid
        plt.grid(False)

        # Remove upper and right borders
        ax = plt.gca()
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        # Improve axis appearance
        ax.tick_params(axis="both", labelsize=10)

        # Adjust layout
        plt.tight_layout()

        # Save high-resolution figure
        plt.savefig(
            figures_dir / "AuxEng_Operation.png",
            dpi=400,
            bbox_inches="tight"
        )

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

        # FIGURE FORMATTING
        plt.xlabel("Time [h]", fontsize=11)
        plt.ylabel("Power [MW]", fontsize=11)
        # Legend below the plot
        plt.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.15),
            ncol=2,
            fontsize=9,
            frameon=False
        )

        # Remove grid
        plt.grid(False)

        # Remove upper and right borders
        ax = plt.gca()
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        # Improve axis appearance
        ax.tick_params(axis="both", labelsize=10)

        # Adjust layout
        plt.tight_layout()

        # Save high-resolution figure
        plt.savefig(
            figures_dir / "FC_Operation.png",
            dpi=400,
            bbox_inches="tight"
        )
    # ============================================================
    # FIGURE 8 - BESS OPERATION
    # ============================================================

    if active_BESS == 1:
        fig, (ax1, ax2) = plt.subplots(
            2, 1,
            figsize=(12, 8),
            sharex=True
        )

        # SUBPLOT 1 - BESS CHARGING / DISCHARGING
        bottom_discharge = np.zeros(n_time_steps)
        bottom_charge = np.zeros(n_time_steps)

        for i in model.BESS:
            discharge_power = sol_BESS_P_discharge[:, i] / 1000
            charge_power = -sol_BESS_P_charge[:, i] / 1000

            ax1.bar(
                time,
                discharge_power,
                width=time_step * 0.9,
                bottom=bottom_discharge,
                label=f"BESS {i + 1} Discharging"
            )

            ax1.bar(
                time,
                charge_power,
                width=time_step * 0.9,
                bottom=bottom_charge,
                label=f"BESS {i + 1} Charging"
            )

            bottom_discharge += discharge_power
            bottom_charge += charge_power

        ax1.axhline(0, color="black", linewidth=0.8)
        ax1.set_ylabel("Power [MW]", fontsize=11)
        ax1.set_title(
            "BESS Charging and Discharging",
            fontsize=14,
            fontweight="bold"
        )
        ax1.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.12),
            ncol=2,
            fontsize=9,
            frameon=False
        )

        # SUBPLOT 2 - BESS STATE OF CHARGE
        for i in model.BESS:

            ax2.step(
                time,
                sol_BESS_SOC_percent[:, i],
                where="post",
                linewidth=1.8,
                label=f"BESS {i + 1}"
            )

        ax2.set_xlabel("Time [h]", fontsize=11)
        ax2.set_ylabel("SoC [%]", fontsize=11)
        ax2.set_title(
            "BESS State of Charge",
            fontsize=14,
            fontweight="bold"
        )

        ax2.set_ylim(0, 100)

        ax2.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.20),
            ncol=2,
            fontsize=9,
            frameon=False
        )

        # COMMON FIGURE FORMATTING
        for ax in (ax1, ax2):

            ax.grid(False)

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)

            ax.tick_params(
                axis="both",
                labelsize=10
            )

        # Space between subplots for the first legend
        fig.subplots_adjust(
            hspace=0.75,
            bottom=0.15
        )

        # SAVE FIGURE
        fig.savefig(
            figures_dir / "BESS_Operation.png",
            dpi=400,
            bbox_inches="tight"
        )
    

    # ============================================================
    # FIGURE 9 - FIRED BOILER OPERATION
    # ============================================================

    if active_FB == 1:

        plt.figure(figsize=(10, 5))

        bottom = np.zeros(n_time_steps)

        # Fired Boiler thermal generation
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

        # FIGURE FORMATTING
        plt.xlabel("Time [h]", fontsize=11)
        plt.ylabel("Thermal Power [MW]", fontsize=11)
        # Legend below the plot
        plt.legend(loc="upper center",bbox_to_anchor=(0.5, -0.15),ncol=2,fontsize=9,frameon=False)
        # Remove grid
        plt.grid(False)
        # Remove upper and right borders
        ax = plt.gca()
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        # Improve axis appearance
        ax.tick_params(axis="both",labelsize=10)
        # Adjust layout
        plt.tight_layout()
        # Save high-resolution figure
        plt.savefig(figures_dir / "FB_Operation.png",dpi=400,bbox_inches="tight")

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

        # FIGURE FORMATTING
        plt.xlabel("Time [h]", fontsize=11)
        plt.ylabel("Thermal Power [MW]", fontsize=11)
        # Legend below the plot
        plt.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.15),
            ncol=2,
            fontsize=9,
            frameon=False
        )
        # Remove grid
        plt.grid(False)
        # Remove upper and right borders
        ax = plt.gca()
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        # Improve axis appearance
        ax.tick_params(
            axis="both",
            labelsize=10
        )
        # Adjust layout
        plt.tight_layout()
        # Save high-resolution figure
        plt.savefig(
            figures_dir / "WHRE_Operation.png",
            dpi=400,
            bbox_inches="tight"
        )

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
        # FIGURE FORMATTING
        plt.xlabel("Time [h]", fontsize=11)
        plt.ylabel("Thermal Power [MW]", fontsize=11)
        # Legend below the plot
        plt.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.15),
            ncol=2,
            fontsize=9,
            frameon=False
        )
        # Remove grid
        plt.grid(False)
        # Remove upper and right borders
        ax = plt.gca()
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        # Improve axis appearance
        ax.tick_params(
            axis="both",
            labelsize=10
        )
        # Adjust layout
        plt.tight_layout()
        # Save high-resolution figure
        plt.savefig(
            figures_dir / "HP_Operation.png",
            dpi=400,
            bbox_inches="tight"
        )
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
        # FIGURE FORMATTING
        plt.xlabel("Time [h]", fontsize=11)
        plt.ylabel("Electrical Power [MW]", fontsize=11)
        # Legend below the plot
        plt.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.15),
            ncol=2,
            fontsize=9,
            frameon=False
        )
        # Remove grid
        plt.grid(False)
        # Remove upper and right borders
        ax = plt.gca()
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        # Improve axis appearance
        ax.tick_params(
            axis="both",
            labelsize=10
        )
        # Adjust layout
        plt.tight_layout()
        # Save high-resolution figure
        plt.savefig(
            figures_dir / "ORC_Operation.png",
            dpi=400,
            bbox_inches="tight"
        )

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

        # FIGURE FORMATTING
        plt.xlabel("Time [h]", fontsize=11)
        plt.ylabel("Cooling Power [MW]", fontsize=11)
        # Legend below the plot
        plt.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.15),
            ncol=2,
            fontsize=9,
            frameon=False
        )
        # Remove grid
        plt.grid(False)
        # Remove upper and right borders
        ax = plt.gca()
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        # Improve axis appearance
        ax.tick_params(
            axis="both",
            labelsize=10
        )
        # Adjust layout
        plt.tight_layout()
        # Save high-resolution figure
        plt.savefig(
            figures_dir / "COMP_Operation.png",
            dpi=400,
            bbox_inches="tight"
        )
        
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
        # FIGURE FORMATTING
        plt.xlabel("Time [h]", fontsize=11)
        plt.ylabel("Cooling Power [MW]", fontsize=11)
        # Legend below the plot
        plt.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.15),
            ncol=2,
            fontsize=9,
            frameon=False
        )
        # Remove grid
        plt.grid(False)
        # Remove upper and right borders
        ax = plt.gca()
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        # Improve axis appearance
        ax.tick_params(
            axis="both",
            labelsize=10
        )
        # Adjust layout
        plt.tight_layout()
        # Save high-resolution figure
        plt.savefig(
            figures_dir / "ABCH_Operation.png",
            dpi=400,
            bbox_inches="tight"
        )

    # ============================================================
    # SHOW ALL FIGURES
    # ============================================================
    plt.show()