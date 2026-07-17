from cosmos import ProjectConfig

from dbt_cosmos.constants import DBT_PROJECT_DIR


PROJECT_CONFIG = ProjectConfig(dbt_project_path=str(DBT_PROJECT_DIR))
PROJECT_DIR = DBT_PROJECT_DIR
