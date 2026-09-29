# Import libraries
import matplotlib.pyplot as plt
import numpy as np

# Import input data and optimization results
from .data import *
from .result import *


def plot_results():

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

    # ============================================================
    # Propulsion power balance
    # ============================================================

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

    # ============================================================
    # MDO engine operation
    # ============================================================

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

    # Show all figures
    plt.show()