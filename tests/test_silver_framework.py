from ingestion_framework.metadata.metadata_builder import MetadataBuilder
from ingestion_framework.discovery.schema_discovery import SchemaDiscovery
from ingestion_framework.clients.snowflake_client import SnowflakeClient

from ingestion_framework.frameworks.silver_framework import (
    SilverFramework,
)

metadata = MetadataBuilder().build(
    "customers",
)

schema = SchemaDiscovery(
    SnowflakeClient(),
).infer_dataset(
    "customers",
)

framework = SilverFramework()

artifacts = framework.generate(
    metadata,
    schema,
)

for artifact in artifacts:

    print("\n---------------------------------\n")

    print(artifact.output_file)

    print()

    print(artifact.sql)
