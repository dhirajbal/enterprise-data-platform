from ingestion_framework.clients.snowflake_client import SnowflakeClient

from ingestion_framework.discovery.schema_discovery import SchemaDiscovery

from ingestion_framework.generators.table_generator import TableGenerator

from ingestion_framework.metadata.metadata_builder import MetadataBuilder
from ingestion_framework.writer.sql_writer import SQLWriter

with SnowflakeClient() as client:

    discovery = SchemaDiscovery(client)

    # Infer schema from customers dataset
    customers_schema = discovery.infer_dataset("customers")

    # Infer schema from orders dataset
    orders_schema = discovery.infer_dataset("orders")

customer_metadata = MetadataBuilder().build("customers")
orders_metadata = MetadataBuilder().build("orders")

generator = TableGenerator()

# Generate SQL for customers table
customers_artifact = generator.generate(customer_metadata, customers_schema)

# Generate SQL for orders table
orders_artifact = generator.generate(orders_metadata, orders_schema)

writer = SQLWriter()

# Write customers table
writer.write(customers_artifact)

# Write orders table
writer.write(orders_artifact)

print("Customers SQL:")
print(customers_artifact.sql)
print("\nOrders SQL:")
print(orders_artifact.sql)
