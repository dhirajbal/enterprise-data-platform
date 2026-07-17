from ingestion_framework.generators.schema_evolution_generator import (
    SchemaEvolutionGenerator,
)

from ingestion_framework.metadata.metadata_builder import (
    MetadataBuilder,
)

from ingestion_framework.schema_evolution.evolution_planner import (
    EvolutionPlanner,
)

from ingestion_framework.schema_evolution.schema_comparator import (
    SchemaComparator,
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

client = SnowflakeClient()

discovery = SchemaDiscovery(client)

source = discovery.infer_dataset(
    "customers",
)

target = discovery.infer_table(
    metadata,
)

differences = SchemaComparator().compare(
    source,
    target,
)

plans = EvolutionPlanner().build(
    differences,
)

generator = SchemaEvolutionGenerator()

artifacts = generator.generate(
    metadata,
    plans,
)

for artifact in artifacts:

    generator.write(
        artifact,
    )

    print(artifact.sql)

client.close()
