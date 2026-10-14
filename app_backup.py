from pathlib import Path
from openpyxl import load_workbook
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="PyMarOpt",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Sidebar
st.sidebar.title("🚢 PyMarOpt")
st.sidebar.caption("Maritime Energy System Optimization")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Model Settings",
        "Input Data",
        "Technologies",
        "Optimize",
        "Results",
        "Plots",
        "Export",
        "About",
    ],
)

# Main content
if page == "Home":
    st.title("🚢 Welcome to PyMarOpt")
    st.subheader("Maritime Energy System Optimization")

    st.write(
        "PyMarOpt is an open-source optimization framework "
        "for the optimal design and operation of integrated "
        "maritime energy systems."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("⚙️ **Model Settings**\n\nConfigure simulation parameters.")

    with col2:
        st.success("📊 **Input Data**\n\nManage Excel input files.")

    with col3:
        st.warning("▶️ **Optimization**\n\nRun the PyMarOpt model.")

    st.subheader("Simulation Workflow")
    st.write(
        "Prepare Input Data → Configure Technologies → "
        "Run Optimization → Analyze Results"
    )


elif page == "Model Settings":
    st.title("⚙️ Model Settings")
    st.write("Configure the PyMarOpt simulation parameters.")

    settings_path = Path("input_data/Model_settings.xlsx")

    # Read current values from Excel
    workbook = load_workbook(settings_path)
    sheet = workbook["Sheet1"]

    settings = {}
    setting_rows = {}

    for row in range(1, sheet.max_row + 1):
        item = sheet.cell(row, 1).value
        if item is not None:
            settings[item] = sheet.cell(row, 2).value
            setting_rows[item] = row

    with st.form("model_settings_form"):
        col1, col2 = st.columns(2)

        with col1:
            solver = st.selectbox(
                "Optimization Solver",
                ["highs", "gurobi"],
                index=["highs", "gurobi"].index(
                    str(settings["Solver type"]).strip().lower()
                ),
            )

            ntrip = st.number_input(
                "Number of Trips per Year",
                min_value=1,
                value=int(settings["ntrip"]),
                step=1,
            )

            time_step = st.number_input(
                "Time Step [h]",
                min_value=0.01,
                value=float(settings["Time step [h]"]),
                step=0.25,
            )

        with col2:
            ship_life = st.number_input(
                "Ship Lifetime [years]",
                min_value=1,
                value=int(settings["ship LT [year]"]),
                step=1,
            )

            co2_cost = st.number_input(
                "CO₂ Cost [€/tCO₂]",
                min_value=0.0,
                value=float(settings["CO2 cost [€/tCO2]"]),
                step=10.0,
            )

        save_button = st.form_submit_button(
            "💾 Save Settings",
            type="primary",
            use_container_width=True,
        )

    if save_button:
        updated_values = {
            "Solver type": solver,
            "ntrip": ntrip,
            "Time step [h]": time_step,
            "ship LT [year]": ship_life,
            "CO2 cost [€/tCO2]": co2_cost,
        }

        for item, value in updated_values.items():
            sheet.cell(setting_rows[item], 2).value = value

        workbook.save(settings_path)
        st.success("Model settings saved successfully!")

else:
    st.title(page)
    st.info("This section will be developed in the next steps.")
