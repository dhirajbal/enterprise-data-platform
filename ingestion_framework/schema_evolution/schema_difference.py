from dataclasses import dataclass

from ingestion_framework.schema_evolution.difference_types import (
    DifferenceType,
)


@dataclass(frozen=True)
class SchemaDifference:

    column_name: str

    source_type: str | None

    target_type: str | None

    difference_type: DifferenceType
