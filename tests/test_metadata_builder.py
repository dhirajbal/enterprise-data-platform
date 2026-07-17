from ingestion_framework.metadata.metadata_builder import MetadataBuilder

builder = MetadataBuilder()

datasets = [
    "customers",
    "employees",
    "products",
    "stores",
    "orders",
    "order_items",
]

for dataset in datasets:
    metadata = builder.build(dataset)
    print(f"✓ {metadata.dataset}")
