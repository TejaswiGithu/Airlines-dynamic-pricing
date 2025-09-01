import pandas as pd
from src.fareworks.pipeline import run_pipeline

def test_pipeline_end_to_end(tmp_path):
    out = tmp_path / "out.csv"
    run_pipeline(
        fares_path="data/sample/fares.csv",
        market_attrs_path="data/sample/market_attributes.csv",
        currency_rates_path="data/sample/currency_rates.csv",
        fbc_overrides_path="data/sample/fbc_overrides.csv",
        surcharges_path="data/sample/surcharges.csv",
        out_path=str(out),
    )
    df = pd.read_csv(out)
    assert "fare_usd_total" in df.columns
    assert len(df) == 5
