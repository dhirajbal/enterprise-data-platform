from pathlib import Path

PROJECT_ROOT = Path("/opt/airflow")

DBT_ROOT = PROJECT_ROOT / "dbt"

CONFIG_DIR = PROJECT_ROOT / "include" / "configs"

SQL_DIR = PROJECT_ROOT / "include" / "sql"