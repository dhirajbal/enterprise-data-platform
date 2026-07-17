from dataclasses import dataclass
from datetime import datetime


@dataclass
class UploadResult:
    run_id: str
    execution_date: str
    dataset: str
    local_file: str
    s3_key: str
    bucket: str
    status: str
    file_size_mb: float
    upload_duration_seconds: float
    upload_timestamp: datetime


@dataclass
class UploadSummary:
    run_id: str
    execution_date: str
    total_files: int
    uploaded_files: int
    skipped_files: int
    failed_files: int
    total_size_mb: float
    total_duration_seconds: float
