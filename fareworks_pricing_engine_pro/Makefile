install:
	pip install -e .[dev]

lint:
	ruff check .

typecheck:
	mypy src

test:
	pytest -q

format:
	ruff format .

run-sample:
	python -m fareworks.cli run \	  --fares data/sample/fares.csv \	  --market-attrs data/sample/market_attributes.csv \	  --currency-rates data/sample/currency_rates.csv \	  --fbc-overrides data/sample/fbc_overrides.csv \	  --surcharges data/sample/surcharges.csv \	  --out data/sample/output_fares.csv
