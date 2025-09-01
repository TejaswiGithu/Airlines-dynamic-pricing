from __future__ import annotations
import pandas as pd

REQUIRED_FARE_COLS = [
    "fare_id","origin","destination","cabin","base_fare","currency",
    "market","advance_purchase_days","fare_group_code","fare_category_code"
]

def ensure_required_columns(df: pd.DataFrame, cols=REQUIRED_FARE_COLS) -> pd.DataFrame:
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return df

def coerce_types(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["base_fare"] = pd.to_numeric(df["base_fare"], errors="coerce")
    df["advance_purchase_days"] = pd.to_numeric(df["advance_purchase_days"], errors="coerce").fillna(0).astype(int)
    return df
