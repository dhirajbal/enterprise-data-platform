from dataclasses import dataclass


@dataclass(frozen=True)
class LoadMetadata:

    warehouse: str

    schedule: str

    task_name: str

    mode: str = "COPY"

    auto_ingest: bool = False

    notification_integration: str | None = None

    enabled: bool = True

    pattern: str | None = None

    force: bool = False

    purge: bool = False

    size_limit: int | None = None

    validation_mode: str | None = None

    truncate_columns: bool = False

    match_by_column_name: str = "CASE_INSENSITIVE"

    on_error: str = "CONTINUE"
