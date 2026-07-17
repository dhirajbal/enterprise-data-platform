from airflow.operators.python import PythonOperator

from ingestion.tasks import upload_dataset_task

from factories.snowpipe_sensor_factory import SnowpipeSensorFactory


class IngestionTaskFactory:

    @staticmethod
    def create(
        dag,
        dataset,
        metadata,
    ):

        upload = PythonOperator(
            task_id=f"upload_{dataset}",
            python_callable=upload_dataset_task,
            op_kwargs={
                "dataset": dataset,
                "ds": "{{ ds }}",
            },
            dag=dag,
        )

        wait = SnowpipeSensorFactory.create(
            dataset,
            metadata,
        )

        upload >> wait

        return upload, wait
