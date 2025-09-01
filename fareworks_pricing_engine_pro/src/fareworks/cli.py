from __future__ import annotations
import typer
from .pipeline import run_pipeline

app = typer.Typer(help="FareWorks Pricing Engine CLI")

@app.command()
def run(
    fares: str = typer.Option(..., help="Path to fares CSV"),
    market_attrs: str = typer.Option(..., help="Path to market attributes CSV"),
    currency_rates: str = typer.Option(..., help="Path to currency rates CSV"),
    fbc_overrides: str = typer.Option(..., help="Path to FBC overrides CSV"),
    surcharges: str = typer.Option(..., help="Path to surcharges CSV"),
    out: str = typer.Option(..., help="Output CSV path"),
):
    run_pipeline(fares, market_attrs, currency_rates, fbc_overrides, surcharges, out)

def main():
    app()

if __name__ == "__main__":
    main()
