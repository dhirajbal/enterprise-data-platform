from ingestion_framework.metadata.metadata_builder import MetadataBuilder

from ingestion_framework.strategies.ingestion.strategy_factory import (
    IngestionStrategyFactory,
)

metadata = MetadataBuilder().build("customers")

strategy = IngestionStrategyFactory.build(
    metadata.load.mode,
)

print(
    metadata.load.mode,
)

for generator in strategy.generators():

    print(generator.__class__.__name__)
