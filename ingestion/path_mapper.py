from pathlib import Path

from ingestion.config import (
    LOCAL_DATA_ROOT,
    S3_ROOT_PREFIX,
)


def local_to_s3_key(local_file: Path) -> str:

    local_file = Path(local_file)

    relative = local_file.relative_to(LOCAL_DATA_ROOT)

    parts = relative.parts

    if len(parts) != 5:
        raise ValueError(f"Unexpected path structure: {local_file}")

    dataset, year, month, day, filename = parts

    return (
        f"{S3_ROOT_PREFIX}/"
        f"{dataset}/"
        f"ingestion_date={year}-{month}-{day}/"
        f"{filename}"
    )
