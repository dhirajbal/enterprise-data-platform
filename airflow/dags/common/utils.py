from airflow.models import Variable

def get_env():
    return Variable.get("environment", default_var="dev")