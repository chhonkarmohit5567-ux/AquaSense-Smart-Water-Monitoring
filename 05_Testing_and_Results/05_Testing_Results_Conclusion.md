# 05. Testing, Validation Results, Conclusion & Future Work

## 1. Test Cases & Validation Summary
| Test ID | Scenario | Input Condition | Expected Output | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Normal Daytime Peak | Academic Block A @ 11:00 AM, `1010 LPH`, `3.4 bar` | No Alert (`Leak_Alert = False`) | `Leak_Alert = False` | **PASS** |
| **TC-02** | Silent Night Pipe Leak | Hostel Block B @ 02:00 AM, `950 LPH`, `2.25 bar` | Alert Triggered (`Leak_Alert = True`) | `Leak_Alert = True` | **PASS** |
| **TC-03** | Sudden Daytime Burst | Cafeteria @ 03:00 PM, `Z-Score = 2.85`, `+120%` flow | Alert Triggered + Excess LPH logged | Alert Triggered | **PASS** |
| **TC-04** | Custom CSV Upload | `sample_telemetry.csv` uploaded in Tab 4 | Parses schema & renders diagnostics | Parsed 7 rows cleanly | **PASS** |

## 2. Quantitative Results (14-Day Benchmark Run)
- **Total Monitored Campus Volume:** `1,134.8 kL` across 5 zones (`1,685` hourly records).
- **Injected Leak Isolation Time:** `< 1 hour` from leak onset in *Hostel Block B*.
- **Recoverable Water Loss Quantified:** `~21,450 Liters` over a 36-hour leak window.
- **Sustainability Impact:**
  - Pumping Electricity Saved: `9.65 kWh` (at `0.45 kWh/kL`)
  - Prevented Carbon Emissions: `7.91 kg CO2` (at `0.82 kg CO2/kWh`)
  - Projected Annualized Savings (if caught early across campus): `~217.5 kL/year` (`~₹14,135/year` at institutional utility rates).

## 3. Conclusion & Future Scope
**Conclusion:** AquaSense proves that combining statistical Z-Score thresholds with Minimum Night Flow pressure analytics provides a fast, low-cost software layer to eliminate hidden water waste and advance **UN SDG-6** targets on university campuses.

**Future Work:**
1. **Hardware IoT Integration:** Connect ESP32 microcontrollers with YF-S201 Hall-effect flow sensors and SEN0257 pressure transducers via MQTT.
2. **Automated Maintenance Dispatch:** Trigger instant WhatsApp/Telegram alerts with zone valve maps to campus plumbing staff.
3. **Predictive Demand Forecasting:** Train an LSTM/Prophet model on semester occupancy calendars to dynamically adjust baseline thresholds.
