# FareWorks Pricing Engine (Professional Demo)

A production-style **Python package** that demonstrates real backend modules used for airline pricing:

- **Fare floor & buy-up** per cabin (economy / flex / premium / business)
- **Routing number assignment** & **market attribute merge**
- **Currency flip** & **currency adjustments**
- **FBC overrides**, **min/max limits**, and **surcharges**

## Why this looks professional
- Proper Python packaging with `pyproject.toml`
- Type hints, docstrings, and unit tests
- Logging + config-driven pipeline (`config/*.yaml`)
- Linting (ruff), type-checking (mypy), CI (GitHub Actions)
- Dockerfile + Makefile + CLI (`fareworks`)

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
make run-sample
```

## CLI Examples
```bash
fareworks run   --fares data/sample/fares.csv   --market-attrs data/sample/market_attributes.csv   --currency-rates data/sample/currency_rates.csv   --fbc-overrides data/sample/fbc_overrides.csv   --surcharges data/sample/surcharges.csv   --out data/sample/output_fares.csv
```

## Tests
```bash
make test
```

## Airflow
See `dags/fareworks_dag.py` for a simple DAG invoking the CLI.

---

**Note:** This repository contains synthetic sample data. Replace with your own redacted test data for interviews.
