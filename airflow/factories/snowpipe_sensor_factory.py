from sensors.snowpipe_sensor import SnowpipeSensor


class SnowpipeSensorFactory:

    DEFAULT_CONN_ID = "snowflake_default"

    DEFAULT_TIMEOUT = 1800

    DEFAULT_POKE_INTERVAL = 30

    DEFAULT_MODE = "reschedule"

    @classmethod
    def create(
        cls,
        dataset,
        metadata,
    ):

        return SnowpipeSensor(
            task_id=f"wait_{dataset}_snowpipe",
            pipe_name=f"{metadata.target.database}."
            f"{metadata.target.schema}."
            f"{metadata.target.pipe_name}",
            snowflake_conn_id=cls.DEFAULT_CONN_ID,
            poke_interval=cls.DEFAULT_POKE_INTERVAL,
            timeout=cls.DEFAULT_TIMEOUT,
            mode=cls.DEFAULT_MODE,
        )
