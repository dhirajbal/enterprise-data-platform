from ingestion_framework.metadata.metadata_builder import (
    MetadataBuilder,
)

# ----------------------------------------
# Build Metadata
# ----------------------------------------

metadata = MetadataBuilder().build(
    "customers",
)

# ----------------------------------------
# Print Silver Metadata
# ----------------------------------------

print("\n========== SILVER METADATA ==========\n")

print(f"Enabled      : {metadata.silver.enabled}")
print(f"Database     : {metadata.silver.database}")
print(f"Schema       : {metadata.silver.schema}")
print(f"Table        : {metadata.silver.table_name}")
print(f"Stream       : {metadata.silver.stream_name}")
print(f"Merge Keys   : {metadata.silver.merge_key}")
print(f"Load Type    : {metadata.silver.load_type}")

print("\n====================================\n")

# ----------------------------------------
# Assertions
# ----------------------------------------

assert metadata.silver.enabled is True
assert metadata.silver.database
assert metadata.silver.schema
assert metadata.silver.table_name
assert metadata.silver.stream_name
assert len(metadata.silver.merge_key) > 0
assert metadata.silver.load_type in [
    "FULL",
    "INCREMENTAL",
    "SCD1",
    "SCD2",
]

print("✅ Silver metadata loaded successfully.")
