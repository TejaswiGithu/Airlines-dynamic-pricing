from __future__ import annotations
import pandas as pd

def flip_to_target_currency(fares: pd.DataFrame, rates: pd.DataFrame, target: str = "USD") -> pd.DataFrame:
    """Convert all fares to target currency using provided FX table (rate_to_usd)."""
    rates = rates.copy()
    if "rate_to_usd" not in rates.columns:
        raise ValueError("rates must include 'rate_to_usd' column")
    fares = fares.copy()
    fares = fares.merge(rates[["currency","rate_to_usd"]], on="currency", how="left")
    fares["rate_to_usd"] = fares["rate_to_usd"].fillna(1.0)
    fares[f"fare_{target.lower()}"] = (fares["base_fare"] * fares["rate_to_usd"]).round(2)
    fares["target_currency"] = target
    return fares

def adjust_currency_rounding(fares: pd.DataFrame, step: float = 1.0, col: str = "fare_usd") -> pd.DataFrame:
    """Round to the nearest *step* (e.g., whole dollar)."""
    fares = fares.copy()
    if col in fares:
        fares[col] = ((fares[col] / step).round(0) * step).round(2)
    return fares
