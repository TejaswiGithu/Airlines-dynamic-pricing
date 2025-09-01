from __future__ import annotations
from typing import Optional
import pandas as pd
import numpy as np
from ..utils.config import BuyUpConfig, FloorConfig

CABIN_COL = "cabin"

def _buyup_pct(cabin: str, cfg: BuyUpConfig) -> float:
    c = (cabin or "").strip().lower()
    return {
        "economy": cfg.economy,
        "flex": cfg.flex,
        "premium": cfg.premium,
        "business": cfg.business,
    }.get(c, cfg.economy)

def apply_buyups_and_floors(
    fares: pd.DataFrame,
    cfg: BuyUpConfig = BuyUpConfig(),
    floor_cfg: FloorConfig = FloorConfig(),
    in_col: str = "fare_usd",
    out_col: str = "fare_usd_adj",
) -> pd.DataFrame:
    """Apply cabin-specific buy-up percentages and fare floors."""
    fares = fares.copy()
    if in_col not in fares:
        raise ValueError(f"Column '{in_col}' not found. Did you run currency conversion?")
    fares["buyup_pct"] = fares[CABIN_COL].apply(lambda x: _buyup_pct(x, cfg))
    fares[out_col] = (fares[in_col] * (1.0 + fares["buyup_pct"])).round(2)

    def floor_val(cabin: str) -> float:
        c = (cabin or '').strip().lower()
        return {
            "economy": floor_cfg.economy,
            "flex": floor_cfg.flex,
            "premium": floor_cfg.premium,
            "business": floor_cfg.business,
        }.get(c, floor_cfg.economy)

    floors = fares[CABIN_COL].apply(floor_val)
    fares[out_col] = fares[[out_col]].stack().clip(lower=floors).unstack().round(2)
    return fares

def apply_min_max_limits(
    fares: pd.DataFrame,
    in_col: str = "fare_usd_adj",
    min_col: str = "min_fare_usd",
    max_col: str = "max_fare_usd",
    out_col: str = "fare_usd_capped",
) -> pd.DataFrame:
    """Cap fares within market attribute min/max bounds."""
    fares = fares.copy()
    fares[out_col] = fares[in_col]
    if min_col in fares:
        fares[out_col] = fares[out_col].where(fares[min_col].isna(), fares[out_col].clip(lower=fares[min_col]))
    if max_col in fares:
        fares[out_col] = fares[out_col].where(fares[max_col].isna(), fares[out_col].clip(upper=fares[max_col]))
    fares[out_col] = fares[out_col].round(2)
    return fares
