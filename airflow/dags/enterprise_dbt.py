from datetime import datetime

from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.utils.trigger_rule import TriggerRule

from dbt_cosmos.config import DBT_PIPELINE
from dbt_cosmos.operators import (
    create_dbt_run_task,
    create_snapshot_task,
    create_test_task,
)
from notifications.callbacks import (
    dag_failure_callback,
    dag_success_callback,
)

with DAG(
    dag_id="enterprise_dbt",
    start_date=datetime(2026, 7, 1),
    schedule=None,
    catchup=False,
    tags=["dbt"],
    on_failure_callback=dag_failure_callback,
    on_success_callback=dag_success_callback,
) as dag:

    start = EmptyOperator(task_id="start")

    previous = start

    for step in DBT_PIPELINE:

        if step["type"] == "run":

            task = create_dbt_run_task(
                task_id=step["task_id"],
                select=step["select"],
            )

        elif step["type"] == "snapshot":

            task = create_snapshot_task(
                # task_id=step["task_id"],
            )

        elif step["type"] == "test":

            task = create_test_task(
                # task_id=step["task_id"],
            )

        previous >> task
        previous = task

    end = EmptyOperator(
        task_id="end",
        trigger_rule=TriggerRule.ALL_DONE,
    )

    previous >> end
