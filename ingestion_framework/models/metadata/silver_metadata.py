from ingestion_framework.models.metadata.scd2_metadata import SCD2Metadata
from ingestion_framework.models.metadata.watermark_metadata import WatermarkMetadata
from dataclasses import dataclass

from ingestion_framework.models.metadata.merge_metadata import (
    MergeMetadata,
)


@dataclass(frozen=True)
class SilverMetadata:

    enabled: bool

    database: str

    schema: str

    table_name: str

    stream_name: str

    load_type: str

    merge: MergeMetadata

    watermark: WatermarkMetadata

    scd2: SCD2Metadata | None = None
