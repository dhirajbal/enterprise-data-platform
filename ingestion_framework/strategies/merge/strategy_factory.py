from ingestion_framework.strategies.merge.scd1_strategy import (
    SCD1Strategy,
)

from ingestion_framework.strategies.merge.scd2_strategy import (
    SCD2Strategy,
)


class MergeStrategyFactory:

    @staticmethod
    def get(metadata):

        strategy = metadata.silver.merge.strategy.upper()

        if strategy == "SCD1":
            return SCD1Strategy()

        if strategy == "SCD2":
            return SCD2Strategy()

        raise ValueError(f"Unsupported merge strategy: {strategy}")
