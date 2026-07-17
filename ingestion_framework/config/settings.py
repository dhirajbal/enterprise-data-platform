"""
Framework configuration.

Loads configuration from environment variables and
validates mandatory settings.
"""

import os
from pathlib import Path
from dataclasses import dataclass

# ----------------------------------------------------
# Exceptions
# ----------------------------------------------------


class ConfigurationError(Exception):
    """Raised when required configuration is missing."""

    pass


# ----------------------------------------------------
# Settings
# ----------------------------------------------------


@dataclass(frozen=True)
class Settings:

    # -----------------------------
    # Snowflake
    # -----------------------------

    account: str
    user: str
    password: str

    warehouse: str
    database: str
    schema: str
    role: str

    stage_name: str

    # -----------------------------
    # AWS
    # -----------------------------

    s3_bucket: str
    s3_bucket_url: str
    storage_integration: str

    # -----------------------------
    # Project Paths
    # -----------------------------

    project_root: Path
    snowflake_root: Path

    @classmethod
    def load(cls):

        project_root = Path(__file__).resolve().parents[2]

        settings = cls(
            # Snowflake
            account=os.getenv("SNOWFLAKE_ACCOUNT"),
            user=os.getenv("SNOWFLAKE_USER"),
            password=os.getenv("SNOWFLAKE_PASSWORD"),
            warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
            database=os.getenv("SNOWFLAKE_DATABASE"),
            schema=os.getenv("SNOWFLAKE_SCHEMA"),
            role=os.getenv("SNOWFLAKE_ROLE"),
            stage_name=os.getenv(
                "SNOWFLAKE_STAGE",
                "RAW_STAGE",
            ),
            # AWS
            s3_bucket=os.getenv("S3_BUCKET"),
            s3_bucket_url=f"s3://{os.getenv('S3_BUCKET')}",
            storage_integration=os.getenv("STORAGE_INTEGRATION"),
            # Paths
            project_root=project_root,
            snowflake_root=(project_root / "snowflake"),
        )

        settings.validate()

        return settings

    def validate(self):

        required = {
            "SNOWFLAKE_ACCOUNT": self.account,
            "SNOWFLAKE_USER": self.user,
            "SNOWFLAKE_PASSWORD": self.password,
            "SNOWFLAKE_WAREHOUSE": self.warehouse,
            "SNOWFLAKE_DATABASE": self.database,
            "SNOWFLAKE_SCHEMA": self.schema,
            "SNOWFLAKE_ROLE": self.role,
            "S3_BUCKET": self.s3_bucket,
        }

        missing = [key for key, value in required.items() if not value]

        if missing:

            raise ConfigurationError(
                f"Missing environment variables: {', '.join(missing)}"
            )


# ----------------------------------------------------
# Singleton
# ----------------------------------------------------

settings = Settings.load()
