locals {

  airflow_environment = {

    AIRFLOW__CORE__EXECUTOR = "LocalExecutor"

    AIRFLOW__DATABASE__SQL_ALCHEMY_CONN = "postgresql+psycopg2://airflow:${var.postgres_password}@${module.rds.endpoint}:5432/airflow"

    # AIRFLOW__CELERY__RESULT_BACKEND = "db+postgresql://airflow:${var.postgres_password}@${module.rds.endpoint}:5432/airflow"

    # AIRFLOW__CELERY__BROKER_URL = "redis://${var.redis_endpoint}:6379/0"

    AIRFLOW__CORE__LOAD_EXAMPLES = "False"

    AIRFLOW__WEBSERVER__EXPOSE_CONFIG = "False"

    AIRFLOW__CORE__FERNET_KEY = var.fernet_key

    AIRFLOW__WEBSERVER__SECRET_KEY = var.webserver_secret_key

    AIRFLOW__SCHEDULER__ENABLE_HEALTH_CHECK = "True"

    AIRFLOW__CORE__DEFAULT_TIMEZONE = "UTC"

    AIRFLOW__CORE__DAGS_ARE_PAUSED_AT_CREATION = "False"

    AIRFLOW__LOGGING__REMOTE_LOGGING = "False"

    AIRFLOW__CORE__DAGS_FOLDER = "/opt/airflow/dags"

    AIRFLOW_HOME = "/opt/airflow"


    AIRFLOW_ADMIN_USERNAME  = "admin"
    AIRFLOW_ADMIN_PASSWORD  = var.airflow_admin_password
    AIRFLOW_ADMIN_FIRSTNAME = "Admin"
    AIRFLOW_ADMIN_LASTNAME  = "User"
    AIRFLOW_ADMIN_EMAIL     = "admin@example.com"
  }

}
