from ingestion_framework.metadata.metadata_builder import MetadataBuilder
from ingestion_framework.clients.snowflake_client import (
    SnowflakeClient,
)

from ingestion_framework.discovery.schema_discovery import (
    SchemaDiscovery,
)

from ingestion_framework.schema_evolution.schema_comparator import (
    SchemaComparator,
)

client = SnowflakeClient()

discovery = SchemaDiscovery(client)

source_schema = discovery.infer_dataset("customers")
metadata = MetadataBuilder().build("customers")

target_schema = discovery.infer_table(metadata)

differences = SchemaComparator().compare(source_schema, target_schema)

print("\nSchema Differences\n")

if not differences:

    print("Schemas are identical.")

else:

    for difference in differences:

        print(difference)

client.close()
