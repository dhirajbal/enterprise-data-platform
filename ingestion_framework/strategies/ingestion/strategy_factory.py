from ingestion_framework.strategies.ingestion.copy_strategy import (
    CopyStrategy,
)

from ingestion_framework.strategies.ingestion.snowpipe_strategy import (
    SnowpipeStrategy,
)


class IngestionStrategyFactory:

    @staticmethod
    def build(mode: str):

        mode = mode.upper()

        if mode == "COPY":

            return CopyStrategy()

        elif mode == "SNOWPIPE":

            return SnowpipeStrategy()

        raise ValueError(f"Unsupported ingestion mode: {mode}")
