from ingestion_framework.generators.silver.merge_generator import (
    MergeGenerator,
)

from ingestion_framework.metadata.metadata_builder import (
    MetadataBuilder,
)

from ingestion_framework.discovery.schema_discovery import (
    SchemaDiscovery,
)

from ingestion_framework.clients.snowflake_client import (
    SnowflakeClient,
)

metadata = MetadataBuilder().build(
    "customers",
)

schema = SchemaDiscovery(
    SnowflakeClient(),
).infer_dataset(
    "customers",
)

generator = MergeGenerator()

artifact = generator.generate(
    metadata,
    schema,
)

generator.write(
    artifact,
)

print(artifact.sql)
