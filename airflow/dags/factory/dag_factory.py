print("========== DAG FACTORY LOADED ==========")

from airflow import DAG
from airflow.operators.empty import EmptyOperator

def create_dag(dag_id, schedule, start_date):
    print("========== CREATING DAG ==========", dag_id)
    dag = DAG(
        dag_id=dag_id,
        schedule=schedule,
        start_date=start_date,
        catchup=False,
    )

    start = EmptyOperator(task_id="start", dag=dag)
    end = EmptyOperator(task_id="end", dag=dag)

    start >> end

    return dag