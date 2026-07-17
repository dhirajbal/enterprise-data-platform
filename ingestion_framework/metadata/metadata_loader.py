from pathlib import Path
import yaml

from ingestion_framework.config.settings import settings


class MetadataLoader:

    def __init__(self):

        self.metadata_root = settings.project_root / "configs" / "datasets"

    def load(self, dataset: str) -> dict:

        metadata_file = self.metadata_root / f"{dataset}.yml"

        if not metadata_file.exists():

            raise FileNotFoundError(f"Metadata file not found: {metadata_file}")

        with open(metadata_file, "r") as f:

            return yaml.safe_load(f)
