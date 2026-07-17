from ingestion.discovery import *

print("=" * 60)

print(get_datasets())

print("=" * 60)

print(get_available_dates("customers")[:5])

print("=" * 60)

print(
    get_partition_file(
        "customers",
        "2025-01-01",
    )
)

print("=" * 60)

print(get_files_for_date("customers", "2025-01-01"))

print("=" * 60)

print(len(get_dataset_files("customers")))

print("=" * 60)

print(len(get_all_files()))
