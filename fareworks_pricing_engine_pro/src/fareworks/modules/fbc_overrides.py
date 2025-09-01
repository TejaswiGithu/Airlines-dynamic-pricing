from __future__ import annotations
import pandas as pd

def apply_fbc_overrides(
    fares: pd.DataFrame,
    overrides: pd.DataFrame,
    fare_col: str = "fare_usd_capped",
    out_col: str = "fare_usd_fbc",
) -> pd.DataFrame:
    """Apply FBC overrides (percent or absolute) by fare_group_code."""
    fares = fares.copy()
    merged = fares.merge(overrides, on="fare_group_code", how="left")
    def adjust(row):
        val = row[fare_col]
        adj_type = row.get("adj_type")
        if pd.isna(adj_type):
            return val
        if adj_type == "pct":
            return round(val * (1.0 + float(row["value"])), 2)
        if adj_type == "abs":
            return round(val + float(row["value"]), 2)
        return val
    merged[out_col] = merged.apply(adjust, axis=1)
    return merged
