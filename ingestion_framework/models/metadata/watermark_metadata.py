from dataclasses import dataclass


@dataclass(frozen=True)
class WatermarkMetadata:

    enabled: bool

    database: str

    schema: str

    table: str

    pipeline_name: str

    column: str
