import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from leak_detector import detect_leaks

st.set_page_config(
    page_title="AquaSense | Smart Water Usage & Leak Monitoring",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .alert-box {
        background-color: #ffe5e5;
        border-left: 5px solid #d90429;
        padding: 12px;
        border-radius: 6px;
        color: #800000;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def generate_campus_water_data(days=14, leak_zone="Hostel Block B", leak_severity=1.8):
    np.random.seed(42)
    zones = {
        "Academic Block A": {"base_lph": 420, "peak_hours": range(9, 18), "multiplier": 2.4},
        "Hostel Block A": {"base_lph": 650, "peak_hours": list(range(6, 10)) + list(range(19, 24)), "multiplier": 2.8},
        "Hostel Block B": {"base_lph": 620, "peak_hours": list(range(6, 10)) + list(range(19, 24)), "multiplier": 2.7},
        "Central Cafeteria": {"base_lph": 310, "peak_hours": [8, 9, 12, 13, 14, 20, 21], "multiplier": 3.5},
        "Campus Landscaping": {"base_lph": 150, "peak_hours": [5, 6, 17, 18], "multiplier": 4.0},
    }

    end_time = datetime.now().replace(minute=0, second=0, microsecond=0)
    start_time = end_time - timedelta(days=days)
    timestamps = pd.date_range(start=start_time, end=end_time, freq="1h")

    records = []
    for ts in timestamps:
        hour = ts.hour
        is_night = 1 <= hour <= 4
        for zone_name, cfg in zones.items():
            expected_flow = cfg["base_lph"] * (cfg["multiplier"] if hour in cfg["peak_hours"] else 0.35 if is_night else 1.0)
            noise = np.random.normal(0, expected_flow * 0.08)
            actual_flow = max(10.0, expected_flow + noise)

            hours_from_end = (end_time - ts).total_seconds() / 3600.0
            is_leak = False
            if zone_name == leak_zone and hours_from_end <= 36:
                actual_flow = actual_flow * leak_severity + (380 if is_night else 250)
                is_leak = True

            pressure_bar = round(np.random.normal(3.4 if not is_leak else 2.3, 0.12), 2)

            records.append({
                "Timestamp": ts,
                "Date": ts.date(),
                "Hour": hour,
                "Zone": zone_name,
                "Expected_Flow_LPH": round(expected_flow, 2),
                "Actual_Flow_LPH": round(actual_flow, 2),
                "Pressure_Bar": pressure_bar,
                "Is_Night_Flow": is_night,
                "Injected_Leak": is_leak
            })

    return pd.DataFrame(records)

st.sidebar.title("AquaSense Control Panel")
st.sidebar.caption("Technology & Sustainability [2026CSAE102]")

days_window = st.sidebar.slider("Monitoring Window (Days)", min_value=3, max_value=30, value=14)
sim_leak_zone = st.sidebar.selectbox(
    "Simulate Leak in Campus Zone",
    ["Hostel Block B", "Academic Block A", "Hostel Block A", "Central Cafeteria", "Campus Landscaping"]
)
sim_severity = st.sidebar.slider("Leak Flow Multiplier", min_value=1.2, max_value=2.5, value=1.8, step=0.1)
z_thresh = st.sidebar.slider("Anomaly Sensitivity (Z-Score)", min_value=1.5, max_value=3.5, value=2.1, step=0.1)

st.sidebar.markdown("---")
st.sidebar.subheader("Project Team (6 Members)")
st.sidebar.markdown("""
- **Aarav Verma** (Leader - S26CSEU2900)
- **Mohit Kumar** (S26CSEU3145)
- **Aarush** (S26CSEU3086)
- **Medhansh** (S26CSEU3039)
- **Shaurya** (S26CSEU3625)
- **Nandini** (S26CSEU3072)
- **Priyanshu** (S26CSEU3063)
""")

raw_df = generate_campus_water_data(days=days_window, leak_zone=sim_leak_zone, leak_severity=sim_severity)
df = detect_leaks(raw_df, z_threshold=z_thresh)

st.title("💧 AquaSense: Smart Water Usage & Leak Monitoring System")
st.markdown("**Real-Time IoT Flow Analytics, Automated Anomaly Detection & SDG-6 Sustainability Impact Tracker**")

total_water_kl = df["Actual_Flow_LPH"].sum() / 1000.0
wasted_water_liters = df["Excess_Water_Liters"].sum()
active_alerts = df[df["Timestamp"] >= df["Timestamp"].max() - timedelta(hours=24)]["Leak_Alert"].sum()
energy_saved_kwh = (wasted_water_liters / 1000.0) * 0.45
co2_saved_kg = energy_saved_kwh * 0.82

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Campus Usage", f"{total_water_kl:,.1f} kL", f"{days_window}-Day Window")
col2.metric("Detected Leak Loss", f"{wasted_water_liters:,.0f} L", "-Recoverable via Early Alert", delta_color="inverse")
col3.metric("24h Leak Alerts Triggered", f"{int(active_alerts)} Events", f"Primary: {sim_leak_zone}", delta_color="inverse")
col4.metric("Preventable CO₂ Footprint", f"{co2_saved_kg:,.2f} kg", f"{energy_saved_kwh:,.2f} kWh Pumping Saved")

if active_alerts > 0:
    st.markdown(
        f'<div class="alert-box">🚨 <b>ACTIVE LEAK ALERT:</b> Abnormal continuous night-time flow and pressure drop (2.3 bar) detected in <b>{sim_leak_zone}</b>. Estimated loss: <b>{wasted_water_liters:,.0f} Liters</b>. Immediate valve inspection recommended.</div>',
        unsafe_allow_html=True
    )

st.markdown("---")
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Live Flow & Zone Analytics",
    "🚨 Leak Detection & Alerts Log",
    "🌱 SDG-6 Sustainability & ROI",
    "📥 Manual Sensor / CSV Upload"
])

with tab1:
    selected_zone = st.selectbox("Filter Zone for Detailed Telemetry", ["All Zones"] + list(df["Zone"].unique()))
    hourly_agg = df.groupby("Timestamp")[["Actual_Flow_LPH", "Expected_Flow_LPH"]].sum().reset_index() if selected_zone == "All Zones" else df[df["Zone"] == selected_zone]
    fig_flow = go.Figure()
    fig_flow.add_trace(go.Scatter(x=hourly_agg["Timestamp"], y=hourly_agg["Actual_Flow_LPH"], mode="lines", name="Actual Flow (LPH)", line=dict(color="#0077b6", width=2.5)))
    fig_flow.add_trace(go.Scatter(x=hourly_agg["Timestamp"], y=hourly_agg["Expected_Flow_LPH"], mode="lines", name="Expected Baseline (LPH)", line=dict(color="#90e0ef", width=2, dash="dash")))
    fig_flow.update_layout(title=f"Water Flow Telemetry ({selected_zone})", xaxis_title="Timestamp", yaxis_title="Flow Rate (Liters / Hour)", hovermode="x unified", height=380)
    st.plotly_chart(fig_flow, use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        zone_totals = df.groupby("Zone")["Actual_Flow_LPH"].sum().reset_index()
        zone_totals["Total_kL"] = zone_totals["Actual_Flow_LPH"] / 1000.0
        st.plotly_chart(px.pie(zone_totals, values="Total_kL", names="Zone", title="Campus Water Distribution by Zone (kL)"), use_container_width=True)
    with c2:
        hourly_profile = df.groupby(["Hour", "Zone"])["Actual_Flow_LPH"].mean().reset_index()
        fig_bar = px.line(hourly_profile, x="Hour", y="Actual_Flow_LPH", color="Zone", title="Diurnal Usage Pattern (Minimum Night Flow Window)")
        fig_bar.add_vrect(x0=1, x1=4, fillcolor="red", opacity=0.1, annotation_text="Night Leak Window")
        st.plotly_chart(fig_bar, use_container_width=True)

with tab2:
    alerts_df = df[df["Leak_Alert"]].sort_values(by="Timestamp", ascending=False)
    st.dataframe(alerts_df[["Timestamp", "Zone", "Actual_Flow_LPH", "Expected_Flow_LPH", "Pressure_Bar", "Z_Score", "Excess_Water_Liters"]].head(50), use_container_width=True)

with tab3:
    annual_projected_liters = wasted_water_liters * (365 / days_window)
    annual_cost_saved_inr = (annual_projected_liters / 1000.0) * 65.0
    s1, s2, s3 = st.columns(3)
    s1.metric("Projected Annual Water Saved", f"{annual_projected_liters / 1000:,.1f} kL / yr")
    s2.metric("Estimated Annual Cost Savings", f"₹ {annual_cost_saved_inr:,.0f} / yr")
    s3.metric("Equivalent Households Supplied", f"{int(annual_projected_liters / (135 * 4 * 365))} Families / yr")

    efficiency_score = max(0, min(100, int(100 - (wasted_water_liters / df["Actual_Flow_LPH"].sum()) * 100 * 3)))
    fig_gauge = go.Figure(go.Indicator(mode="gauge+number", value=efficiency_score, title={"text": "Campus Water Efficiency Index (0-100)"}, gauge={"axis": {"range": [0, 100]}, "bar": {"color": "#0077b6"}}))
    st.plotly_chart(fig_gauge, use_container_width=True)

with tab4:
    uploaded_file = st.file_uploader("Upload CSV (Timestamp, Zone, Actual_Flow_LPH, Pressure_Bar)", type=["csv"])
    if uploaded_file is not None:
        user_df = pd.read_csv(uploaded_file)
        st.success(f"Loaded {len(user_df)} telemetry rows!")
        st.dataframe(user_df.head(20), use_container_width=True)
