import os
from cosmos.config import ProfileConfig
from cosmos.profiles import SnowflakeUserPasswordProfileMapping

from dbt_cosmos.constants import (
    DBT_PROFILE_NAME,
    SNOWFLAKE_CONN_ID,
)

DBT_TARGET_NAME = os.getenv("DBT_TARGET_NAME", "dev")
SNOWFLAKE_DATABASE = os.getenv("SNOWFLAKE_DATABASE", "RETAIL_DB")
SNOWFLAKE_SCHEMA = os.getenv("SNOWFLAKE_SCHEMA", "BRONZE")
SNOWFLAKE_WAREHOUSE = os.getenv("SNOWFLAKE_WAREHOUSE", "COMPUTE_WH")
SNOWFLAKE_ROLE = os.getenv("SNOWFLAKE_ROLE", "ACCOUNTADMIN")

PROFILE_CONFIG = ProfileConfig(
    profile_name=DBT_PROFILE_NAME,
    target_name=DBT_TARGET_NAME,
    profile_mapping=SnowflakeUserPasswordProfileMapping(
        conn_id=SNOWFLAKE_CONN_ID,
        profile_args={
            "database": SNOWFLAKE_DATABASE,
            "schema": SNOWFLAKE_SCHEMA,
            "warehouse": SNOWFLAKE_WAREHOUSE,
            "role": SNOWFLAKE_ROLE,
        },
    ),
)
