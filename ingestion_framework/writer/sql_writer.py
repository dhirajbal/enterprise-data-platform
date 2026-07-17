from pathlib import Path

from ingestion_framework.config.settings import settings
from ingestion_framework.models.sql_artifact import SQLArtifact


class SQLWriter:

    def __init__(self):

        self.root = settings.snowflake_root

    def write(
        self,
        artifact: SQLArtifact,
    ) -> Path:

        directory = self.root / artifact.layer / artifact.object_type

        directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        output_file = directory / f"{artifact.object_name}.sql"

        output_file.write_text(artifact.sql)

        print(f"\nGenerated:\n{output_file}\n")

        return output_file
