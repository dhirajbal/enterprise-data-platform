from ingestion_framework.generators.stage_generator import StageGenerator
from ingestion_framework.metadata.metadata_builder import MetadataBuilder

generator = StageGenerator()

metadata = MetadataBuilder().build("customers")

artifact = generator.generate(
    metadata,
)

generator.write(
    artifact,
)

print(artifact.sql)
