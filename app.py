import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="EcoPulse AI",
    page_icon="⚡",
    layout="wide"
)

# Load trained ML model
@st.cache_resource
def load_model():
    path = Path(__file__).parent / "ecopulse_model.pkl"
    return joblib.load(path)

# Custom dashboard styling
st.markdown("""
<style>
.stApp {
    background-color: #0d1017;
    color: #ffffff;
    font-family: 'Inter', 'Segoe UI', sans-serif;
}

[data-testid="stSidebar"] {
    background-color: #161923;
}

h1, h2, h3 {
    color: #ec8ab7 !important;
}

[data-testid="stMetric"] {
    background-color: #191c25;
    border: 1px solid #34303e;
    padding: 22px;
    border-radius: 14px;
}

.stButton > button {
    background-color: #be427d;
    color: white;
    border: none;
    border-radius: 10px;
    width: 100%;
    font-weight: 600;
    padding: 12px;
}

.stButton > button:hover {
    background-color: #db2777;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.caption("ENERGY INTELLIGENCE / MACHINE LEARNING")

st.title("⚡ EcoPulse AI")

st.write(
    "Intelligent IoT Energy Prediction "
    "and Battery Lifetime Estimation"
)

st.divider()

# Sidebar controls
st.sidebar.header("Device Configuration")

voltage = st.sidebar.slider(
    "Voltage (V)", 3.0, 4.2, 3.7, 0.1
)

current = st.sidebar.slider(
    "Current (mA)", 10, 250, 120
)

temperature = st.sidebar.slider(
    "Temperature (°C)", 20, 50, 30
)

battery = st.sidebar.slider(
    "Battery Level (%)", 5, 100, 80
)

active_time = st.sidebar.slider(
    "Active Time (min)", 1, 60, 45
)

capacity = st.sidebar.number_input(
    "Battery Capacity (mAh)",
    min_value=100,
    max_value=20000,
    value=2000,
    step=100
)

st.sidebar.divider()

predict = st.sidebar.button("Run Prediction")

# Prediction
if predict:

    model = load_model()

    device = pd.DataFrame({
        "Voltage_V": [voltage],
        "Current_mA": [current],
        "Temperature_C": [temperature],
        "Battery_Level_Percent": [battery],
        "Active_Time_Min": [active_time]
    })

    energy = float(model.predict(device)[0])

    power = energy / (active_time / 60)

    available = (
        capacity / 1000 * 3.7 * battery / 100
    )

    lifetime = available / power if power > 0 else 0

    st.subheader("Prediction Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Energy Consumption",
        f"{energy:.4f} Wh"
    )

    col2.metric(
        "Average Power",
        f"{power:.4f} W"
    )

    col3.metric(
        "Estimated Battery Life",
        f"{lifetime:.2f} hrs"
    )

    st.subheader("Battery Status")

    st.progress(battery / 100)

    st.write(f"Remaining charge: {battery}%")
    st.write(f"Available energy: {available:.2f} Wh")

    st.success("Prediction completed successfully.")

else:
    st.info(
        "Configure your IoT device in the sidebar "
        "and click Run Prediction."
    )

st.divider()

st.subheader("About EcoPulse AI")

st.write("""
EcoPulse AI is a machine learning prototype
designed to estimate IoT energy consumption
and remaining battery lifetime.

The system uses a Random Forest Regression
model trained on 2,000 synthetic IoT records.
""")

st.caption(
    "Research prototype | Synthetic data | "
    "Battery estimates assume constant power "
    "and a nominal battery voltage of 3.7 V."
)

st.markdown(
    "Developed by **Nishkha Ansi P** | "
    "[GitHub](https://github.com/nishkha-ansi)"
)