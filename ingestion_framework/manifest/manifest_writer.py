import json
from dataclasses import asdict

from ingestion_framework.config.settings import settings


class ManifestWriter:

    def write(
        self,
        manifest,
    ):

        output_file = settings.snowflake_root / manifest.layer / "manifest.json"

        output_file.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        output_file.write_text(
            json.dumps(
                asdict(manifest),
                indent=4,
                default=str,
            )
        )

        print(f"Manifest generated:\n{output_file}")

        return output_file
