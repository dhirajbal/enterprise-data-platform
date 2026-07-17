import logging

import snowflake.connector

from ingestion_framework.config.settings import settings

logger = logging.getLogger(__name__)


class SnowflakeClient:

    def __init__(self):

        self.connection = None

        self.connect()

    # ---------------------------------------------------------
    # Connection
    # ---------------------------------------------------------

    def connect(self):

        self.connection = snowflake.connector.connect(
            account=settings.account,
            user=settings.user,
            password=settings.password,
            warehouse=settings.warehouse,
            database=settings.database,
            schema=settings.schema,
            role=settings.role,
        )

        logger.info("Connected to Snowflake.")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):

        if exc_type:
            logger.exception("Snowflake operation failed.")

            try:
                self.connection.rollback()
            except Exception:
                pass

        else:
            try:
                self.connection.commit()
            except Exception:
                pass

        self.close()

    # ---------------------------------------------------------
    # Execute
    # ---------------------------------------------------------

    def execute(self, sql):

        self.ensure_connection()

        cursor = self.connection.cursor()

        try:
            cursor.execute(sql)

        finally:
            cursor.close()

    # ---------------------------------------------------------
    # Fetch All
    # ---------------------------------------------------------

    def fetch_all(self, sql: str):

        logger.info("Fetching rows...")

        cursor = self.connection.cursor()

        try:

            cursor.execute(sql)

            return cursor.fetchall()

        finally:

            cursor.close()

    # ---------------------------------------------------------
    # Fetch One
    # ---------------------------------------------------------

    def fetch_one(self, sql: str):

        logger.info("Fetching single row...")

        cursor = self.connection.cursor()

        try:

            cursor.execute(sql)

            return cursor.fetchone()

        finally:

            cursor.close()

    # ---------------------------------------------------------
    # Execute Script
    # ---------------------------------------------------------

    def execute_script(self, sql_script: str):
        """
        Executes multiple SQL statements.
        """

        statements = [stmt.strip() for stmt in sql_script.split(";") if stmt.strip()]

        for statement in statements:

            self.execute(statement)

    # ---------------------------------------------------------
    # Close
    # ---------------------------------------------------------

    def close(self):

        if self.connection:

            self.connection.close()

            self.connection = None

            logger.info("Snowflake connection closed.")

    def ensure_connection(self):

        if self.connection is None:

            self.connect()

            return

        try:
            self.connection.cursor().close()

        except Exception:

            logger.info("Reconnecting to Snowflake...")

            self.connect()
