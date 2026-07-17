from __future__ import annotations

import logging
from contextlib import contextmanager

import snowflake.connector

from airflow.hooks.base import BaseHook


logger = logging.getLogger(__name__)


class SnowflakeHook:
    """
    Lightweight Snowflake Hook.

    Uses Airflow Connections instead of hardcoded credentials.

    Connection Type:
        Snowflake

    Conn Id:
        snowflake_default
    """

    def __init__(self, conn_id: str = "snowflake_default"):

        self.conn_id = conn_id

        self.connection = None

    # ---------------------------------------------------------

    def connect(self):

        if self.connection is not None:
            return self.connection

        conn = BaseHook.get_connection(self.conn_id)

        extra = conn.extra_dejson

        self.connection = snowflake.connector.connect(
            account=extra["account"],
            user=conn.login,
            password=conn.password,
            warehouse=extra["warehouse"],
            database=extra["database"],
            schema=conn.schema,
            role=extra["role"],
        )

        logger.info("Connected to Snowflake.")

        return self.connection

    # ---------------------------------------------------------

    @contextmanager
    def cursor(self):

        conn = self.connect()

        cursor = conn.cursor()

        try:

            yield cursor

        finally:

            cursor.close()

    # ---------------------------------------------------------

    def execute(self, sql: str):

        logger.info(sql)

        with self.cursor() as cursor:

            cursor.execute(sql)

    # ---------------------------------------------------------

    def fetch_one(self, sql: str):

        logger.info(sql)

        with self.cursor() as cursor:

            cursor.execute(sql)

            return cursor.fetchone()

    # ---------------------------------------------------------

    def fetch_all(self, sql: str):

        logger.info(sql)

        with self.cursor() as cursor:

            cursor.execute(sql)

            return cursor.fetchall()

    # ---------------------------------------------------------

    def close(self):

        if self.connection:

            self.connection.close()

            logger.info("Snowflake connection closed.")

            self.connection = None
