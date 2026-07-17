from ingestion_framework.clients.snowflake_client import SnowflakeClient
from ingestion_framework.discovery.schema_discovery import SchemaDiscovery
from ingestion_framework.generators.copy_generator import CopyGenerator
from ingestion_framework.metadata.metadata_builder import MetadataBuilder

with SnowflakeClient() as client:

    discovery = SchemaDiscovery(client)

    schema = discovery.infer_dataset("employees")

metadata = MetadataBuilder().build("employees")

generator = CopyGenerator()

artifact = generator.generate(metadata, schema)

generator.write(artifact)

# ----------------------------------------
# Print SQL
# ----------------------------------------

print("\n" + "=" * 80)
print("Generated COPY SQL")
print("=" * 80)
print(artifact.sql)
print("=" * 80)
