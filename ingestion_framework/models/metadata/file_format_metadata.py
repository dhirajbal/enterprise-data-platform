from dataclasses import dataclass


@dataclass(frozen=True)
class FileFormatMetadata:

    name: str

    type: str

    compression: str = "AUTO"

    match_by_column_name: str = "CASE_INSENSITIVE"

    on_error: str = "CONTINUE"
