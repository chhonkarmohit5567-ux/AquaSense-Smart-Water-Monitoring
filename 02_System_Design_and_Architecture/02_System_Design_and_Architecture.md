# 02. System Design and Architecture

## 1. Four-Tier System Architecture
```
+-----------------------------------------------------------------------+
| TIER 1: DATA INGESTION & TELEMETRY LAYER                              |
|  - Synthetic Campus Zone Generator (5 Zones, Hourly LPH & Bar)        |
|  - Custom Facility CSV Flow-Meter Uploader (sample_telemetry.csv)     |
+-----------------------------------+-----------------------------------+
                                    |
                                    v
+-----------------------------------------------------------------------+
| TIER 2: BASELINE & FEATURE ENGINEERING LAYER (Pandas / NumPy)         |
|  - Diurnal Baseline Profile (Peak Hours vs. Night Window 01:00-04:00) |
|  - Rolling Zone Mean (mu) & Standard Deviation (sigma)                |
+-----------------------------------+-----------------------------------+
                                    |
                                    v
+-----------------------------------------------------------------------+
| TIER 3: DUAL-RULE LEAK & ANOMALY DETECTION ENGINE                     |
|  - Rule 1 (Spike): Z-Score > 2.1 AND Flow Deviation > 45%             |
|  - Rule 2 (Silent Night Leak): 01:00-04:00 Flow > 400 LPH & P < 2.8bar|
+-----------------------------------+-----------------------------------+
                                    |
                                    v
+-----------------------------------------------------------------------+
| TIER 4: PRESENTATION & SDG-6 SUSTAINABILITY DASHBOARD (Streamlit/Plotly)|
|  - KPI Summary Cards & Active Red Leak Alert Banner                   |
|  - Tab 1: Live Flow vs. Baseline & Diurnal Night-Window Charts        |
|  - Tab 2: Timestamped Maintenance Alerts Log                          |
|  - Tab 3: SDG-6 Water-Energy-Carbon Calculator & Efficiency Gauge     |
|  - Tab 4: Live CSV Diagnostics Uploader                               |
+-----------------------------------------------------------------------+
```

## 2. Major Software Modules
1. **`generate_campus_water_data()`**: Models realistic diurnal demand curves for *Academic Block A*, *Hostel Block A*, *Hostel Block B*, *Central Cafeteria*, and *Campus Landscaping*, with configurable leak injection.
2. **`detect_leaks()`**: Applies statistical Z-score filtering and Minimum Night Flow pressure-drop heuristics to flag anomalies and calculate `Excess_Water_Liters`.
3. **Sustainability & ROI Engine**: Computes pumping energy saved (`kWh`), carbon footprint reduced (`kg CO2`), annual financial savings (`INR`), and the `0–100 Campus Water Efficiency Index`.
