from __future__ import annotations

import json
import logging

from airflow.sensors.base import BaseSensorOperator

from hooks.snowflake_hook import SnowflakeHook


logger = logging.getLogger(__name__)


class SnowpipeSensor(BaseSensorOperator):
    """
    Wait until Snowpipe finishes ingesting files.

    Sensor succeeds when

        pendingFileCount == 0

    and

        executionState == RUNNING
    """

    template_fields = ("pipe_name",)

    def __init__(
        self,
        pipe_name: str,
        snowflake_conn_id: str = "snowflake_default",
        **kwargs,
    ):

        super().__init__(**kwargs)

        self.pipe_name = pipe_name

        self.conn_id = snowflake_conn_id

    # -----------------------------------------------------

    def poke(self, context):

        hook = SnowflakeHook(self.conn_id)

        sql = f"""

        SELECT SYSTEM$PIPE_STATUS('{self.pipe_name}')

        """

        result = hook.fetch_one(sql)

        hook.close()

        if result is None:

            self.log.warning("Pipe status returned nothing.")

            return False

        status = json.loads(result[0])

        self.log.info(status)

        execution_state = status.get("executionState")

        pending = status.get("pendingFileCount", 0)

        error = status.get("error")

        last_received = status.get("lastReceivedMessageTimestamp")

        self.log.info(
            "Pipe=%s state=%s pending=%s last_message=%s",
            self.pipe_name,
            execution_state,
            pending,
            last_received,
        )

        if error:

            raise RuntimeError(error)

        if execution_state != "RUNNING":

            self.log.warning(
                "Snowpipe %s is not running.",
                self.pipe_name,
            )

            return False

        return pending == 0
