from airflow.utils.log.logging_mixin import LoggingMixin

log = LoggingMixin().log


def dag_success_callback(context):
    dag_id = context["dag"].dag_id
    run_id = context["run_id"]

    log.info(f"SUCCESS | DAG={dag_id} | RUN={run_id}")


def dag_failure_callback(context):
    dag_id = context["dag"].dag_id
    task_id = context["task_instance"].task_id
    run_id = context["run_id"]

    log.error(f"FAILED | DAG={dag_id} | TASK={task_id} | RUN={run_id}")
