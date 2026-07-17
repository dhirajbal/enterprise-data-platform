from ingestion_framework.clients.snowflake_client import SnowflakeClient

from ingestion_framework.discovery.schema_discovery import SchemaDiscovery

from ingestion_framework.generators.table_generator import TableGenerator

from ingestion_framework.metadata.metadata_builder import MetadataBuilder
from ingestion_framework.writer.sql_writer import SQLWriter

from ingestion_framework.config.settings import settings

with SnowflakeClient() as client:

    discovery = SchemaDiscovery(client)

    schema = discovery.infer_dataset("customers")

metadata = MetadataBuilder().build("customers")

generator = TableGenerator()

artifact = generator.generate(
    metadata,
    schema,
)

writer = SQLWriter()

writer.write(artifact)

print(artifact.sql)
