from datetime import datetime

from factory.dag_factory import create_dag

print("FILE LOADED")

dag = create_dag(
    dag_id="customer_pipeline",
    schedule="@daily",
    start_date=datetime(2025, 1, 1),
)

globals()["customer_pipeline"] = dag

print("GLOBAL DAG:", globals().keys())
