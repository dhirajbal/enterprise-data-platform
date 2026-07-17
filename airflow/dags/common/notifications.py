def task_failure_callback(context):
    task = context["task_instance"].task_id
    dag = context["dag"].dag_id

    print(f"Task {task} failed in DAG {dag}")