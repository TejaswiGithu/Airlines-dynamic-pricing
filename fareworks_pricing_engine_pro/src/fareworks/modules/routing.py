from __future__ import annotations
import numpy as np
import pandas as pd

def assign_routing_numbers(fares: pd.DataFrame) -> pd.DataFrame:
    """Assign routing numbers based on domestic/international market."""
    fares = fares.copy()
    prefix = np.where(fares["market"].str.upper() == "DOM", "D-", "I-")
    fares["routing_number"] = prefix + fares["origin"].str.upper() + fares["destination"].str.upper()
    return fares

def derive_market_attributes(fares: pd.DataFrame, market_attrs: pd.DataFrame) -> pd.DataFrame:
    """Join market attribute table to fares."""
    fares = fares.copy()
    key = ["origin","destination","market"]
    return fares.merge(market_attrs, on=key, how="left")
