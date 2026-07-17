from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.operators.trigger_dagrun import TriggerDagRunOperator
from airflow.sensors.time_delta import TimeDeltaSensorAsync

from datetime import datetime, timedelta

from ingestion.discovery import get_datasets

# from ingestion.tasks import upload_dataset_task
from ingestion_framework.metadata.metadata_builder import MetadataBuilder
from factories.ingestion_task_factory import IngestionTaskFactory
from notifications.callbacks import (
    dag_failure_callback,
    dag_success_callback,
)

builder = MetadataBuilder()

with DAG(
    dag_id="daily_ingestion",
    start_date=datetime(2026, 7, 1),
    schedule="@daily",
    catchup=False,
    tags=["ingestion"],
    on_failure_callback=dag_failure_callback,
    on_success_callback=dag_success_callback,
) as dag:

    start = EmptyOperator(task_id="start")

    end = EmptyOperator(task_id="end")

    trigger_dbt = TriggerDagRunOperator(
        task_id="trigger_dbt_pipeline",
        trigger_dag_id="enterprise_dbt",
        wait_for_completion=False,
        conf={
            "execution_date": "{{ ds }}",
            "run_id": "{{ run_id }}",
        },
    )

    wait_for_ingestion_settle = TimeDeltaSensorAsync(
        task_id="wait_5_minutes_before_dbt",
        delta=timedelta(minutes=1),
    )

    datasets = get_datasets()

    # upload_tasks = []

    # for dataset in datasets:

    #     task = PythonOperator(
    #         task_id=f"upload_{dataset}",
    #         python_callable=upload_dataset_task,
    #         op_kwargs={"dataset": dataset, "ds": "{{ ds }}"},
    #     )

    #     upload_tasks.append(task)

    # start >> upload_tasks >> end

    for dataset in datasets:

        metadata = builder.build(dataset)

        upload, wait = IngestionTaskFactory.create(
            dag,
            dataset,
            metadata,
        )

        start >> upload >> wait >> end

    end >> wait_for_ingestion_settle >> trigger_dbt
