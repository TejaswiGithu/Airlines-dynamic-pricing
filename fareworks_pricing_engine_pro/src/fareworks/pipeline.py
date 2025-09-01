from __future__ import annotations
import pandas as pd
from .utils.validators import ensure_required_columns, coerce_types
from .modules.currency import flip_to_target_currency, adjust_currency_rounding
from .modules.routing import assign_routing_numbers, derive_market_attributes
from .modules.fare_adjustments import apply_buyups_and_floors, apply_min_max_limits
from .modules.fbc_overrides import apply_fbc_overrides
from .modules.surcharges import apply_surcharges
from .utils.logging import get_logger

logger = get_logger(__name__)

def run_pipeline(
    fares_path: str,
    market_attrs_path: str,
    currency_rates_path: str,
    fbc_overrides_path: str,
    surcharges_path: str,
    out_path: str,
) -> None:
    logger.info("Loading inputs")
    fares = pd.read_csv(fares_path)
    market_attrs = pd.read_csv(market_attrs_path)
    rates = pd.read_csv(currency_rates_path)
    overrides = pd.read_csv(fbc_overrides_path)
    sur = pd.read_csv(surcharges_path)

    logger.info("Validating & coercing types")
    fares = ensure_required_columns(fares)
    fares = coerce_types(fares)

    logger.info("Currency conversion -> USD")
    fares = flip_to_target_currency(fares, rates, target="USD")
    fares = adjust_currency_rounding(fares, step=1.0, col="fare_usd")

    logger.info("Routing + market attributes")
    fares = assign_routing_numbers(fares)
    fares = derive_market_attributes(fares, market_attrs)

    logger.info("Buy-ups/floors + min/max limits")
    fares = apply_buyups_and_floors(fares, in_col="fare_usd", out_col="fare_usd_adj")
    fares = apply_min_max_limits(fares, in_col="fare_usd_adj", out_col="fare_usd_capped")

    logger.info("FBC overrides + surcharges")
    fares = apply_fbc_overrides(fares, overrides, fare_col="fare_usd_capped", out_col="fare_usd_fbc")
    fares = apply_surcharges(fares, sur, base_col="fare_usd_fbc", out_col="fare_usd_total")

    logger.info("Writing output -> %s", out_path)
    fares.to_csv(out_path, index=False)
    logger.info("Done.")
