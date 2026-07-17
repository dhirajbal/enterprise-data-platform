from ingestion_framework.generators.task_generator import (
    TaskGenerator,
)

from ingestion_framework.metadata.metadata_builder import (
    MetadataBuilder,
)

generator = TaskGenerator()

metadata = MetadataBuilder().build(
    "customers",
)

artifact = generator.generate(
    metadata,
)

generator.write(
    artifact,
)

print(artifact.sql)
