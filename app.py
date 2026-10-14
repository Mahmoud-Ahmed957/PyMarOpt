import base64
from pathlib import Path
from textwrap import dedent
import streamlit as st
import pandas as pd
import openpyxl
import subprocess
import sys
# ==========================================
# PyMarOpt GUI - Single Page Dashboard
# ==========================================

st.set_page_config(
    page_title="PyMarOpt",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==========================================
# READ MODEL SETTINGS FROM EXCEL
# ==========================================

MODEL_SETTINGS_FILE = Path("input_data/Model_settings.xlsx")

def load_model_settings():
    df = pd.read_excel(
        MODEL_SETTINGS_FILE,
        header=1
    )

    df = df.set_index("Item")

    return {
        "solver": str(df.loc["Solver type", "Value"]).strip().lower(),
        "trips": int(df.loc["ntrip", "Value"]),
        "time_step": float(df.loc["Time step [h]", "Value"]),
        "co2_cost": float(df.loc["CO2 cost [€/tCO2]", "Value"]),
        "solver_time_limit": int(df.loc["Solver time limit [s]", "Value"]),
        "mip_gap": float(df.loc["MIP gap [%]", "Value"]),
    }

# ==========================================
# READ TECHNOLOGY SETTINGS FROM EXCEL
# ==========================================

def load_technology_settings():
    df = pd.read_excel(
        MODEL_SETTINGS_FILE,
        header=9
    )

    df = df.dropna(subset=["technology"])

    return df

# ==========================================
# LOAD RESULTS SUMMARY
# ==========================================

RESULTS_FILE = Path("Results.xlsx")

def load_results_summary():
    df = pd.read_excel(
        RESULTS_FILE,
        sheet_name="Results",
        header=1
    )

    total = df.loc[df["Technology"] == "TOTAL"].iloc[0]

    return {
        "annual_cost": float(total["Total Cost [M€/year]"]),
        "fuel_consumption": float(
            total["Fuel Consumption [ton/year]"]
        ) / 1000,
        "co2_emissions": float(
            total["CO2 Emissions [ton/year]"]
        ) / 1000,
        "energy_consumption": float(
            total["Energy Consumption [GWh/year]"]
        ),
    }

# ==========================================
# EDITABLE INPUT DATA PARAMETERS
# ==========================================

EDITABLE_PARAMETERS = {
    "MainEng": [
        "Supplier", "Fuel Type", "Pow.MAX [kW]",
        "kcost [€/kW]"
    ],
    "AuxEng": [
        "Supplier", "Fuel Type", "Pow.MAX [kW]",
        "kcost [€/kW]"
    ],
    "FC": [
        "Supplier", "Pow.MAX [kW]", "Fuel Type",
        "kcost [€/kW]"
    ],
    "BESS": [
        "Supplier", "Capacity [kWh]",
        "Pow.MAX Discharge [kW]", "kcost [€/kWh]"
    ],
    "FB": [
        "Supplier", "Pow.MAX [kW]", "Fuel Type",
        "kcost [€/kW]"
    ],
    "WHRE": [
        "Supplier", "Pow.MAX [kW]",
        "kcost [€/kW]", "Model"
    ],
    "HP": [
        "Supplier", "thermal.capacity.min [kW]",
        "cooling.capacity.max [kW]", "kcost [€/kW]"
    ],
    "ORC": [
        "Supplier", "thermal.capacity.max [kW]",
        "EER.Pmax [-]", "kcost [€/kW]"
    ],
    "COMP": [
        "Supplier", "Colling.capacity.min [kW]",
        "EER.Pmax [-]", "kcost [€/kW]"
    ],
    "ABCH": [
        "Supplier", "Colling.capacity.min [kW]",
        "EER.Pmax [-]", "kcost [€/kW]"
    ],
}

# Hide default Streamlit header and sidebar
st.markdown(
    """
    <style>
    [data-testid="stHeader"] {
        display: none;
    }

    [data-testid="stSidebar"] {
        display: none;
    }

    .block-container {
        padding-top: 1rem;
        padding-bottom: 2rem;
        max-width: 100%;
    }

    .pymaropt-header {
        background: linear-gradient(90deg, #102B4E, #174A78);
        padding: 16px 25px;
        border-radius: 10px;
        color: white;
        margin-bottom: 20px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 20px;
        box-sizing: border-box;
    }

    .header-left {
        display: flex;
        align-items: center;
        gap: 14px;
    }

    .header-logo {
        font-size: 38px;
        line-height: 1;
    }

    .pymaropt-header h1 {
        color: white;
        font-size: 30px;
        font-weight: 750;
        margin: 0;
        line-height: 1.2;
    }

    .pymaropt-header p {
        color: #DCEAF7;
        margin: 4px 0 0;
        font-size: 14px;
    }

    .header-right {
        display: flex;
        align-items: center;
        gap: 24px;
        font-size: 13px;
        color: white;
        white-space: nowrap;
    }


    @media (max-width: 850px) {
        .pymaropt-header {
            flex-direction: column;
            align-items: flex-start;
        }

        .header-right {
            flex-wrap: wrap;
            gap: 15px;
        }
    }

    /* =========================================
       WHITE INPUT FIELDS
       ========================================= */

    div[data-testid="stNumberInput"] input,
    div[data-testid="stTextInput"] input,
    div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
    }

    /* Number input +/- buttons */
    div[data-testid="stNumberInput"] button {
        background-color: #FFFFFF !important;
    }

    /* =========================================
       WHITE RESULTS METRIC BOXES
       ========================================= */

    div[data-testid="stMetric"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E1E6ED;
        border-radius: 8px;
        padding: 12px 16px;
    }

    /* Rounded input fields */
    div[data-testid="stNumberInput"] input,
    div[data-testid="stTextInput"] input {
        border-radius: 6px;
    }

    </style>

    """,
    unsafe_allow_html=True,
)

# ==========================================
# TOP HEADER
# ==========================================

st.html(
    """
    <div class="pymaropt-header">
        <div class="header-left">
            <div class="header-logo">🚢</div>
            <div>
                <h1>PyMarOpt</h1>
                <p>Maritime Energy System Optimization</p>
            </div>
        </div>

        <div class="header-right">
            <span>❔ Help</span>
            <span>📄 Documentation</span>
            <span>ℹ️ v0.1.0</span>
        </div>
    </div>
    """
)

# ==========================================
# TWO-COLUMN DASHBOARD
# ==========================================

left_col, right_col = st.columns(
    [1, 1],
    gap="medium",
)

with left_col:
    # ==========================================
    # WELCOME BANNER WITH SHIP BACKGROUND
    # ==========================================
    image_path = Path("docs/figures/GUI_framework.png")
    if image_path.exists():
        image_base64 = base64.b64encode(
            image_path.read_bytes()
        ).decode("utf-8")

        st.html(
            dedent(f"""
            <style>
            .welcome-banner {{
                background-image:
                    linear-gradient(
                        90deg,
                        rgba(5, 30, 65, 0.72) 0%,
                        rgba(5, 30, 65, 0.35) 48%,
                        rgba(5, 30, 65, 0.00) 85%
                    ),
                    url("data:image/png;base64,{image_base64}");

                background-size: cover;
                background-position: center;
                border-radius: 12px;
                min-height: 290px;
                padding: 25px 25px 20px;
                color: white;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                box-sizing: border-box;
            }}

            .welcome-banner h2 {{
                color: white;
                font-size: 30px;
                font-weight: 750;
                margin: 0 0 12px 0;
                line-height: 1.2;
            }}

            .welcome-banner p {{
                color: white;
                font-size: 16px;
                font-weight: 450;
                max-width: 390px;
                line-height: 1.5;
                margin: 0;
            }}

            .welcome-content {{
                margin-bottom: 40px;
            }}

            .welcome-features {{
                display: grid;
                grid-template-columns: repeat(4, minmax(0, 1fr));
                gap: 12px;
                width: 100%;
                padding: 12px 0 2px;
                border-top: 1px solid rgba(255, 255, 255, 0.25);
            }}

            .welcome-feature {{
                display: flex;
                align-items: center;
                gap: 9px;
                color: white;
                font-size: 12px;
                font-weight: 550;
                line-height: 1.4;
                min-width: 0;
            }}

            .feature-icon {{
                display: flex;
                align-items: center;
                justify-content: center;
                background: white;
                color: #1674C3;
                border-radius: 50%;
                width: 38px;
                height: 38px;
                min-width: 38px;
                font-size: 20px;
                flex-shrink: 0;
            }}

            @media (max-width: 1100px) {{
                .welcome-features {{
                    grid-template-columns: repeat(2, minmax(0, 1fr));
                    row-gap: 12px;
                }}
            }}
            </style>

            <div class="welcome-banner">
                <div class="welcome-content">
                    <h2>Welcome to PyMarOpt</h2>
                    <p>
                        Design and operate maritime energy systems
                        with minimum cost and emissions.
                    </p>
                </div>

                <div class="welcome-features">
                    <div class="welcome-feature"><span class="feature-icon">🌿</span><span>Multi-energy<br>systems</span></div>
                    <div class="welcome-feature"><span class="feature-icon">💲</span><span>Cost-optimal<br>design and operation</span></div>
                    <div class="welcome-feature"><span class="feature-icon">⚙️</span><span>Flexible technology<br>configurations</span></div>
                    <div class="welcome-feature"><span class="feature-icon">📊</span><span>Interactive<br>results and plots</span></div>
                </div>

            </div>
            """),
        )

    else:
        st.error(
            "Welcome banner image not found: "
            "docs/figures/GUI_framework.png"
        )


    st.divider()
    
    # ==========================================
    # MODEL SETTINGS AND TECHNOLOGIES COLUMNS
    # ==========================================

    model_col, tech_col = st.columns(
        [1, 1.2],
        gap="small"
    )


    # ==========================================
    # MODEL SETTINGS
    # ==========================================
    
    excel_settings = load_model_settings()

    with model_col:
        with st.container(border=True):
            st.markdown("#### ⚙️ Model Settings")

            # Compact Model Settings layout

            def setting_row(label, widget_function):
                label_col, input_col = st.columns(
                    [1, 1.4],
                    gap="small",
                    vertical_alignment="center"
                )

                with label_col:
                    st.markdown(
                        f"<div style='font-size:14px;'>{label}</div>",
                        unsafe_allow_html=True
                    )

                with input_col:
                    return widget_function()


            solver_options = ["Gurobi", "HiGHS"]
            excel_solver = excel_settings["solver"]

            solver = setting_row(
                "Solver",
                lambda: st.selectbox(
                    "Solver",
                    solver_options,
                    index=["gurobi", "highs"].index(excel_solver),
                    label_visibility="collapsed",
                    key="gui_solver"
                )
            )


            trips = setting_row(
                "Trips per year",
                lambda: st.number_input(
                    "Trips per year",
                    min_value=1,
                    value=excel_settings["trips"],
                    step=1,
                    label_visibility="collapsed",
                    key="gui_trips"
                )
            )

            time_step = setting_row(
                "Time step (h)",
                lambda: st.number_input(
                    "Time step",
                    min_value=0.1,
                    value=excel_settings["time_step"],
                    step=0.5,
                    label_visibility="collapsed",
                    key="gui_time_step"
                )
            )

            co2_cost = setting_row(
                "CO₂ cost (€/tCO₂)",
                lambda: st.number_input(
                    "CO₂ emission cost",
                    min_value=0.0,
                    value=excel_settings["co2_cost"],
                    step=10.0,
                    label_visibility="collapsed",
                    key="gui_co2_cost"
                )
            )

            objective = setting_row(
                "Optimization objective",
                lambda: st.selectbox(
                    "Optimization objective",
                    ["Total annualized cost"],
                    label_visibility="collapsed",
                    key="gui_objective"
                )
            )

            solver_time_limit = setting_row(
                "Solver time limit (s)",
                lambda: st.number_input(
                    "Solver time limit",
                    min_value=1,
                    value=excel_settings["solver_time_limit"],
                    step=60,
                    label_visibility="collapsed",
                    key="gui_time_limit"
                )
            )

            mip_gap = setting_row(
                "MIP gap (%)",
                lambda: st.number_input(
                    "MIP gap",
                    min_value=0.0,
                    max_value=100.0,
                    value=excel_settings["mip_gap"],
                    step=0.5,
                    label_visibility="collapsed",
                    key="gui_mip_gap"
                )
            )

            # ==========================================
            # SAVE MODEL SETTINGS TO EXCEL
            # ==========================================

            if st.button(
                "💾 Save Settings",
                use_container_width=True,
                key="save_model_settings"
            ):
                try:
                    workbook = openpyxl.load_workbook(MODEL_SETTINGS_FILE)
                    worksheet = workbook.active

                    updated_settings = {
                        "ntrip": trips,
                        "Time step [h]": time_step,
                        "CO2 cost [€/tCO2]": co2_cost,
                        "Solver type": solver.lower(),
                        "Solver time limit [s]": solver_time_limit,
                        "MIP gap [%]": mip_gap,
                    }

                    for row in worksheet.iter_rows(min_row=3):
                        item = row[0].value

                        if item in updated_settings:
                            worksheet.cell(
                                row=row[0].row,
                                column=2,
                                value=updated_settings[item]
                            )

                    workbook.save(MODEL_SETTINGS_FILE)
                    workbook.close()

                    st.success("Model settings saved successfully!")

                except Exception as e:
                    st.error(f"Failed to save model settings: {e}")


    # ==========================================
    # TECHNOLOGIES
    # ==========================================

    with tech_col:
        with st.container(border=True):
            st.markdown("#### 🔋 Technologies")

            technology_settings = load_technology_settings()

            # Convert Active values (0/1) to ON/OFF
            technology_settings["Active"] = (
                technology_settings["Active"].astype(int).astype(bool)
            )

            st.markdown(
                """
                <style>
                [data-testid="stDataEditor"] [role="gridcell"] {
                    text-align: center !important;
                }
                </style>
                """,
                unsafe_allow_html=True
            )

            edited_technologies = st.data_editor(
                technology_settings[
                    ["technology", "Active", "segments", "Configuration"]
                ],
                hide_index=True,
                use_container_width=True,
                num_rows="fixed",
                column_config={
                    "technology": st.column_config.TextColumn(
                        "Technology",
                        disabled=True
                    ),
                    "Active": st.column_config.CheckboxColumn(
                        "💡 Active",
                        help="Checked = 1, Unchecked = 0",
                        required=True
                    ),
                    "segments": st.column_config.NumberColumn(
                        "Segments",
                        min_value=1,
                        step=1
                    ),
                    "Configuration": st.column_config.TextColumn(
                        "Configuration",
                        disabled=False
                    )
                },
                key="technology_editor"
            )

            # ==========================================
            # SAVE TECHNOLOGY SETTINGS TO EXCEL
            # ==========================================

            if st.button(
                "💾 Save Technologies",
                use_container_width=True,
                key="save_technologies"
            ):
                try:
                    workbook = openpyxl.load_workbook(MODEL_SETTINGS_FILE)
                    worksheet = workbook.active

                    # Map technology names to edited GUI values
                    updated_technologies = {}

                    for _, tech in edited_technologies.iterrows():
                        updated_technologies[str(tech["technology"]).strip()] = {
                            "Active": int(tech["Active"]),
                            "segments": int(tech["segments"]),
                            "Configuration": str(tech["Configuration"]).strip()
                        }

                    # Technology data starts at Excel row 11
                    for row in range(11, worksheet.max_row + 1):
                        technology_name = worksheet.cell(
                            row=row, column=1
                        ).value

                        if technology_name in updated_technologies:
                            values = updated_technologies[technology_name]

                            worksheet.cell(
                                row=row, column=2,
                                value=values["Active"]
                            )

                            worksheet.cell(
                                row=row, column=3,
                                value=values["segments"]
                            )

                            worksheet.cell(
                                row=row, column=4,
                                value=values["Configuration"]
                            )

                    workbook.save(MODEL_SETTINGS_FILE)
                    workbook.close()

                    st.success("Technology settings saved successfully!")

                except Exception as e:
                    st.error(f"Failed to save technologies: {e}")



    # ==========================================
    # INPUT DATA
    # ==========================================

    with st.container(border=True):
        st.markdown("#### 📁 Input Data")

        selected_technology = st.selectbox(
            "Select Technology",
            options=list(EDITABLE_PARAMETERS.keys()),
            key="input_technology"
        )

        power_units_file = Path("input_data/Power_units.xlsx")

        technology_data = pd.read_excel(
            power_units_file,
            sheet_name=selected_technology,
            header=1
        )

        selected_columns = EDITABLE_PARAMETERS[selected_technology]


        edited_input_data = st.data_editor(
            technology_data[selected_columns].copy(),
            hide_index=True,
            use_container_width=True,
            num_rows="fixed",
            key=f"input_editor_{selected_technology}"
        )

        # ==========================================
        # SAVE INPUT DATA TO EXCEL
        # ==========================================

        if st.button(
            "💾 Save Input Data",
            use_container_width=True,
            key="save_input_data"
        ):
            try:
                workbook = openpyxl.load_workbook(power_units_file)
                worksheet = workbook[selected_technology]

                # Find Excel columns using row 2 headers
                excel_columns = {
                    str(cell.value).strip(): cell.column
                    for cell in worksheet[2]
                    if cell.value is not None
                }

                # Update only selected parameters
                for row_index, (_, data_row) in enumerate(
                    edited_input_data.iterrows(),
                    start=3
                ):
                    for parameter in selected_columns:
                        column_index = excel_columns[parameter]

                        new_value = data_row[parameter]

                        if pd.isna(new_value):
                            new_value = None
                        elif hasattr(new_value, "item"):
                            new_value = new_value.item()

                        worksheet.cell(
                            row=row_index,
                            column=column_index
                        ).value = new_value

                workbook.save(power_units_file)
                workbook.close()

                st.success(
                    f"{selected_technology} input data saved successfully!"
                )

            except Exception as e:
                st.error(f"Failed to save input data: {e}")



    # ==========================================
    # RUN OPTIMIZATION
    # ==========================================

    if st.button(
        "▶ Run Optimization",
        type="primary",
        use_container_width=True,
        key="run_optimization"
    ):
        with st.spinner("Running PyMarOpt optimization..."):

            result = subprocess.run(
                [
                    sys.executable,
                    "-c",
                    (
                        "from pymaropt.model import solve_model; "
                        "solve_model(); "
                        "import pymaropt.result; "
                        "from pymaropt.plotting import plot_results; "
                        "plot_results()"
                    )
                ],
                cwd=Path(__file__).resolve().parent,
                capture_output=True,
                text=True
            )

        if result.returncode == 0:
            st.session_state["optimization_completed"] = True
            st.success("Optimization completed successfully!")

        else:
            st.session_state["optimization_completed"] = False
            st.error("Optimization failed.")
            st.code(result.stderr or result.stdout)


with right_col:

    # ==========================================
    # RESULTS SUMMARY
    # ==========================================

    with st.container(border=True):
        st.markdown("#### 📊 Results Summary")

        if st.session_state.get("optimization_completed", False) and RESULTS_FILE.exists():
            try:
                summary = load_results_summary()

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "💶 Total Annual [Cost M€/year]",
                        f"{summary['annual_cost']:,.2f}"
                    )

                    st.metric(
                        "🌍 CO₂ Emissions [ktCO₂eq/year]",
                        f"{summary['co2_emissions']:,.2f}"
                    )

                with col2:
                    st.metric(
                        "⛽ Fuel Consumption [kt/year]",
                        f"{summary['fuel_consumption']:,.2f} "
                    )

                    st.metric(
                        "⚡ Fuel Energy Consumption [GWh/year]",
                        f"{summary['energy_consumption']:,.2f}"
                    )

            except Exception as e:
                st.warning(f"Unable to load results: {e}")

        else:
            st.info("Run optimization to display results.")

    # ============================================================
    # ENEGY BALANCE
    # ============================================================
    st.subheader("⚡ Energy Balance")

    selected_balance = st.segmented_control(
        "Select Energy Balance",
        options=[
            "Power demand",
            "Electrical",
            "Thermal",
            "Cooling"
            
        ],
        default="Electrical",
        label_visibility="collapsed",
        key="energy_balance_selection"
    )

    # Map each energy balance to its saved figure
    balance_figures = {
        "Power demand": "Ship_Power_Demand.png",
        "Electrical": "Electrical_Power_Balance.png",
        "Thermal": "Thermal_Power_Balance.png",
        "Cooling": "Cooling_Power_Balance.png"
    }

    # Get the selected figure
    figure_name = balance_figures.get(selected_balance)

    if st.session_state.get("optimization_completed", False):

        figure_path = Path("docs/figures") / figure_name

        if figure_path.exists():
            st.image(
                str(figure_path)
            )
        else:
            st.warning("Figure not found. Please run optimization again.")

    else:
        st.info("Run optimization to display Energy Balance results.")


    # ============================================================
    # TECHNOLOGY OPERATION
    # ============================================================

    st.subheader("📈 Technology Operation")
    # Read technology activation settings
    technology_settings = load_technology_settings()
    # Get active technologies (Active = 1)
    active_technologies = technology_settings.loc[
        pd.to_numeric(
            technology_settings["Active"],
            errors="coerce"
        ).eq(1),
        "technology"
    ].astype(str).str.strip().tolist()

    # Technology figures
    technology_figures = {
        "MainEng": "MainEng_Operation.png",
        "AuxEng": "AuxEng_Operation.png",
        "FC": "FC_Operation.png",
        "BESS": "BESS_Operation.png",
        "FB": "FB_Operation.png",
        "WHRE": "WHRE_Operation.png",
        "HP": "HP_Operation.png",
        "ORC": "ORC_Operation.png",
        "COMP": "COMP_Operation.png",
        "ABCH": "ABCH_Operation.png"
    }
    # Filter technologies based on Active status
    active_technologies = [
        tech for tech in technology_figures
        if tech in active_technologies
    ]
    # Display technology selector
    if active_technologies:

        selected_technology_plot = st.segmented_control(
            "Select Technology",
            options=active_technologies,
            default=active_technologies[0],
            label_visibility="collapsed",
            key="technology_operation_selection"
        )
        # Display selected technology figure
        if st.session_state.get("optimization_completed", False):

            figure_name = technology_figures.get(
                selected_technology_plot
            )
            figure_path = Path("docs/figures") / figure_name

            if figure_path.exists():
                st.image(
                    str(figure_path),
                )
            else:
                st.warning(
                    "Figure not found. Please run optimization again."
                )
        else:
            st.info(
                "Run optimization to display Technology Operation results."
            )
    else:
        st.info("No active technologies available.")