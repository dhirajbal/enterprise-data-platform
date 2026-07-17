from ingestion_framework.clients.snowflake_client import SnowflakeClient
from ingestion_framework.discovery.schema_discovery import SchemaDiscovery

with SnowflakeClient() as client:

    discovery = SchemaDiscovery(client)

    schema = discovery.infer_dataset("customers")

    print("=" * 80)
    print(schema.dataset)
    print(schema.table_name)
    print(schema.column_count)
    print("=" * 80)

    for column in schema.columns:

        print(column)
