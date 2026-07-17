from ingestion_framework.models.metadata.silver_metadata import SilverMetadata
from dataclasses import dataclass

from ingestion_framework.models.metadata.file_format_metadata import (
    FileFormatMetadata,
)

from ingestion_framework.models.metadata.load_metadata import (
    LoadMetadata,
)

from ingestion_framework.models.metadata.source_metadata import (
    SourceMetadata,
)

from ingestion_framework.models.metadata.target_metadata import (
    TargetMetadata,
)


@dataclass(frozen=True)
class DatasetMetadata:

    dataset: str

    layer: str

    source: SourceMetadata

    target: TargetMetadata

    file_format: FileFormatMetadata

    load: LoadMetadata

    # silver: SilverMetadata
