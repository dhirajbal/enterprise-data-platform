from pathlib import Path

from ingestion.path_mapper import local_to_s3_key

sample = Path("data/raw/customers/2025/03/15/customers.parquet")

print(local_to_s3_key(sample))
