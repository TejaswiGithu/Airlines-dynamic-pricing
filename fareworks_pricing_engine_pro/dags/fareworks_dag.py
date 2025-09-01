from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {"owner": "fareworks", "retries": 1, "retry_delay": timedelta(minutes=5)}

with DAG(
    dag_id="fareworks_pricing_engine_demo",
    default_args=default_args,
    schedule_interval="@daily",
    start_date=datetime(2024, 1, 1),
    catchup=False,
):
    run = BashOperator(
        task_id="run_pipeline",
        bash_command=(
            "python -m fareworks.cli run "
            "--fares /opt/airflow/project/data/sample/fares.csv "
            "--market-attrs /opt/airflow/project/data/sample/market_attributes.csv "
            "--currency-rates /opt/airflow/project/data/sample/currency_rates.csv "
            "--fbc-overrides /opt/airflow/project/data/sample/fbc_overrides.csv "
            "--surcharges /opt/airflow/project/data/sample/surcharges.csv "
            "--out /opt/airflow/project/data/sample/output_fares.csv"
        ),
    )
