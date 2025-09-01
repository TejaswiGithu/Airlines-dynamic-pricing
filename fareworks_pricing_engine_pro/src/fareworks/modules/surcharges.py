from __future__ import annotations
import pandas as pd

def apply_surcharges(
    fares: pd.DataFrame,
    table: pd.DataFrame,
    base_col: str = "fare_usd_fbc",
    out_col: str = "fare_usd_total",
) -> pd.DataFrame:
    """Apply per-condition surcharges (already in USD for demo)."""
    fares = fares.copy()
    table = table.copy()
    fares[out_col] = fares[base_col]
    for _, row in table.iterrows():
        key = row["condition_key"]
        val = row["condition_val"]
        applies_to = str(row.get("applies_to","ALL")).upper()
        mask = fares[key].astype(str).str.upper().eq(str(val).upper())
        if applies_to in ("DOM","INTL"):
            mask &= fares["market"].str.upper().eq(applies_to)
        fares.loc[mask, out_col] = (fares.loc[mask, out_col] + float(row["amount"])).round(2)
    return fares
