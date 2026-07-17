from pathlib import Path
import logging
import os
from datetime import datetime, timezone
import time

from ingestion.utils import (
    get_s3_client,
    object_exists,
)
from ingestion.path_mapper import local_to_s3_key
from ingestion.discovery import get_dataset_files
from ingestion.discovery import get_files_for_date
from ingestion.discovery import get_datasets
from ingestion.config import (
    S3_BUCKET,
)
from ingestion.models import UploadResult

logger = logging.getLogger(__name__)


def upload_file(
    local_file: Path,
    execution_date: str,
    run_id: str,
) -> UploadResult:
    """
    Upload a single parquet file to S3.
    
    Returns UploadResult with status SUCCESS, SKIPPED, or FAILED.
    """

    if not local_file.exists():
        raise FileNotFoundError(local_file)

    dataset = local_file.parts[-5]

    s3_key = local_to_s3_key(local_file)

    client = get_s3_client()

    if object_exists(S3_BUCKET, s3_key):

        logger.info("Skipping (already exists): %s", s3_key)

        size_mb = round(os.path.getsize(local_file) / 1024 / 1024, 2)

        return UploadResult(
            run_id=run_id,
            execution_date=execution_date,
            dataset=dataset,
            local_file=str(local_file),
            s3_key=s3_key,
            bucket=S3_BUCKET,
            status="SKIPPED",
            file_size_mb=size_mb,
            upload_duration_seconds=0,
            upload_timestamp=datetime.now(timezone.utc),
        )

    logger.info(
        "Uploading %s -> s3://%s/%s",
        local_file,
        S3_BUCKET,
        s3_key,
    )

    start = time.perf_counter()
    status = "SUCCESS"
    error_msg = None
    
    try:
        client.upload_file(
            Filename=str(local_file),
            Bucket=S3_BUCKET,
            Key=s3_key,
        )
        logger.info("Upload completed.")
    
    except Exception as e:
        status = "FAILED"
        error_msg = str(e)
        logger.error(
            "Upload failed for %s: %s",
            local_file,
            error_msg,
        )
    
    # Calculate metrics after upload attempt
    duration = round(
        time.perf_counter() - start,
        3,
    )
    
    size_mb = round(os.path.getsize(local_file) / 1024 / 1024, 2)

    return UploadResult(
        run_id=run_id,
        execution_date=execution_date,
        dataset=dataset,
        local_file=str(local_file),
        s3_key=s3_key,
        bucket=S3_BUCKET,
        status=status,
        file_size_mb=size_mb,
        upload_duration_seconds=duration,
        upload_timestamp=datetime.now(timezone.utc),
    )


def upload_files(files: list[Path],execution_date: str, run_id: str) -> list[UploadResult]:
    """
    Upload multiple files.
    """

    results = []

    for file in files:
        results.append(upload_file(file, execution_date, run_id))

    return results


def upload_dataset(dataset: str) -> list[UploadResult]:
    """
    Upload all files belonging to one dataset.
    """

    files = get_dataset_files(dataset)

    return upload_files(files)


def upload_dataset_by_date(
    dataset: str,
    date: str,
    run_id="LOCAL",
) -> list[UploadResult]:
    """
    Upload a single day's data.
    """

    files = get_files_for_date(dataset, date)

    if not files:
        logger.warning(
            "No files found for dataset=%s date=%s",
            dataset,
            date,
        )
        return []

    results = upload_files(
        files,
        execution_date=date,
        run_id=run_id,
    )

    print_summary(results)

    return results


def upload_all() -> int:

    total = 0

    for dataset in get_datasets():
        total += upload_dataset(dataset)

    return total


def upload_day(date: str):
    """
    Upload a single day's data for all datasets.

    Args:
        date: Date string in YYYY-MM-DD format

    Returns:
        Total number of uploaded files
    """
    all_results = []

    logger.info("Uploading data for %s", date)

    for dataset in get_datasets():

        results = upload_dataset_by_date(
            dataset=dataset,
            date=date,
        )

        all_results.extend(results)

    print_summary(all_results)

    return all_results


def print_summary(results: list[UploadResult]):

    if not results:
        return

    print("\n" + "=" * 90)
    print("UPLOAD SUMMARY")
    print("=" * 90)

    total_size = 0

    for result in results:

        total_size += result.file_size_mb

        print(
            f"{result.dataset:<15}"
            f"{result.status:<10}"
            f"{result.file_size_mb:>8.2f} MB   "
            f"{result.s3_key}"
        )

    print("-" * 90)
    print(f"Files Uploaded : {len(results)}")
    print(f"Total Size     : {total_size:.2f} MB")
    print("=" * 90 + "\n")
