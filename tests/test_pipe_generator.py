from ingestion_framework.generators.pipe_generator import (
    PipeGenerator,
)

from ingestion_framework.metadata.metadata_builder import (
    MetadataBuilder,
)

datasets = [
    "customers",
    "employees",
    "products",
    "stores",
    "orders",
    "order_items",
]

for dataset in datasets:
    metadata = MetadataBuilder().build(
        dataset,
    )

    generator = PipeGenerator()

    artifact = generator.generate(
        metadata,
    )

    generator.write(
        artifact,
    )

    print(
        artifact.sql,
    )
