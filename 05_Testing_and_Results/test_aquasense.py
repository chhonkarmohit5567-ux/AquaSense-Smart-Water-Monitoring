import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "03_Source_Code_and_Implementation")))

import pandas as pd
from leak_detector import detect_leaks


def test_night_leak_detection():
    df = pd.DataFrame([
        {"Timestamp": "2026-12-01 02:00:00", "Hour": 2, "Zone": "Hostel Block B", "Expected_Flow_LPH": 217.0, "Actual_Flow_LPH": 950.0, "Pressure_Bar": 2.25},
        {"Timestamp": "2026-12-01 02:00:00", "Hour": 2, "Zone": "Academic Block A", "Expected_Flow_LPH": 147.0, "Actual_Flow_LPH": 150.0, "Pressure_Bar": 3.40},
    ])
    res = detect_leaks(df, z_threshold=2.1, night_flow_limit=400.0)
    assert bool(res.loc[0, "Leak_Alert"]) is True, "Night leak in Hostel Block B should trigger alert"
    assert bool(res.loc[1, "Leak_Alert"]) is False, "Normal night flow in Academic Block A should not trigger alert"
    assert res.loc[0, "Excess_Water_Liters"] > 700.0
    print("All leak detection unit tests passed successfully!")


if __name__ == "__main__":
    test_night_leak_detection()
