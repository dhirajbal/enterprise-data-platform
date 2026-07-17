from pathlib import Path

# Mounted inside Airflow container
DBT_PROJECT_DIR = Path("/opt/airflow/dbt_project")

# dbt executable installed in Airflow image
DBT_EXECUTABLE = "dbt"

# Airflow Connection ID
SNOWFLAKE_CONN_ID = "snowflake_default"

# dbt profile name
DBT_PROFILE_NAME = "enterprise_data_platform"
