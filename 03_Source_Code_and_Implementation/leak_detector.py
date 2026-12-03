import numpy as np
import pandas as pd


def detect_leaks(df: pd.DataFrame, z_threshold: float = 2.1, night_flow_limit: float = 400.0) -> pd.DataFrame:
    """
    Dual-Rule Leak Detection Engine:
    Rule 1: Statistical Z-Score > z_threshold with > 45% baseline deviation.
    Rule 2: Minimum Night Flow (1 AM - 4 AM) > night_flow_limit LPH with pressure < 2.8 bar.
    """
    result = df.copy()
    if "Expected_Flow_LPH" not in result.columns:
        zone_hourly_median = result.groupby(["Zone", "Hour"])["Actual_Flow_LPH"].transform("median")
        result["Expected_Flow_LPH"] = zone_hourly_median

    result["Deviation_Pct"] = (
        (result["Actual_Flow_LPH"] - result["Expected_Flow_LPH"]) / (result["Expected_Flow_LPH"] + 1e-5)
    ) * 100.0

    zone_stats = result.groupby("Zone")["Actual_Flow_LPH"].agg(["mean", "std"]).reset_index()
    result = result.merge(zone_stats, on="Zone", suffixes=("", "_zone"))
    result["Z_Score"] = (result["Actual_Flow_LPH"] - result["mean"]) / (result["std"] + 1e-5)

    if "Is_Night_Flow" not in result.columns:
        result["Is_Night_Flow"] = result["Hour"].between(1, 4)

    result["Leak_Alert"] = (
        ((result["Z_Score"] > z_threshold) & (result["Deviation_Pct"] > 45.0))
        | ((result["Is_Night_Flow"]) & (result["Actual_Flow_LPH"] > night_flow_limit) & (result["Pressure_Bar"] < 2.8))
    )
    result["Excess_Water_Liters"] = np.where(
        result["Leak_Alert"],
        np.maximum(0.0, result["Actual_Flow_LPH"] - result["Expected_Flow_LPH"]),
        0.0,
    )
    return result
