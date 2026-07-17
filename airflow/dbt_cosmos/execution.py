from cosmos import ExecutionConfig

from dbt_cosmos.constants import DBT_EXECUTABLE


EXECUTION_CONFIG = ExecutionConfig(
    dbt_executable_path=DBT_EXECUTABLE,
)
