from pathlib import Path

from ingestion.config import LOCAL_DATA_ROOT


def get_datasets() -> list[str]:
    """
    Return all datasets present under data/raw.
    """

    return sorted([d.name for d in LOCAL_DATA_ROOT.iterdir() if d.is_dir()])


def get_dataset_files(dataset: str) -> list[Path]:
    """
    Return all parquet files for a dataset.
    """

    dataset_path = LOCAL_DATA_ROOT / dataset

    if not dataset_path.exists():
        raise FileNotFoundError(dataset)

    return sorted(dataset_path.rglob("*.parquet"))


def get_all_files() -> list[Path]:
    """
    Return every parquet file.
    """

    return sorted(LOCAL_DATA_ROOT.rglob("*.parquet"))


def get_available_dates(dataset: str) -> list[str]:

    dates = []

    for file in get_dataset_files(dataset):

        parts = file.relative_to(LOCAL_DATA_ROOT).parts

        print(file)
        print(parts)
        print("-" * 60)

        if len(parts) != 5:
            raise Exception(f"Unexpected path: {file}")

        year, month, day = parts[1], parts[2], parts[3]

        dates.append(f"{year}-{month}-{day}")

    return sorted(dates)


def get_partition_file(
    dataset: str,
    date: str,
) -> Path:

    year, month, day = date.split("-")

    file = LOCAL_DATA_ROOT / dataset / year / month / day / f"{dataset}.parquet"

    if not file.exists():
        raise FileNotFoundError(file)

    return file


def get_files_for_date(dataset: str, date: str) -> list[Path]:
    """
    Returns all files for a dataset for a given date.

    Example:
        dataset = "customers"
        date = "2025-01-15"

    Returns:
        [
            Path(.../customers/2025/01/15/customers.parquet)
        ]
    """

    year, month, day = date.split("-")

    partition_path = (
        LOCAL_DATA_ROOT
        / dataset
        / year
        / month
        / day
    )
    print(f"\npartition_path: {partition_path}")
    
    if not partition_path.exists():
        print(f"Partition path does not exist: {partition_path}")
        return []

    return sorted(partition_path.glob("*.parquet"))