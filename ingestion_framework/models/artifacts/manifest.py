from dataclasses import dataclass, field
from datetime import UTC, datetime

from ingestion_framework.models.artifacts.manifest_artifact import (
    ManifestArtifact,
)


@dataclass
class Manifest:

    dataset: str

    layer: str

    framework_version: str

    generated_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    artifacts: list[ManifestArtifact] = field(default_factory=list)
