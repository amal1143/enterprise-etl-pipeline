from airflow import DAG
from airflow.operators.bash import BashOperator # type: ignore
from datetime import datetime

with DAG(
    dag_id="enterprise_etl_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:

    run_etl = BashOperator(
        task_id="run_etl",
        bash_command="python -m app.main",
    )