from dataclasses import dataclass

from ingestion_framework.models.artifacts.manifest import Manifest


@dataclass
class Release:

    manifest: Manifest
