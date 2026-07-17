from dataclasses import dataclass


@dataclass(frozen=True)
class SourceMetadata:

    type: str

    bucket: str

    path: str

    stage_name: str

    storage_integration: str

    @property
    def stage_path(self):

        return f"@{self.stage_name}/{self.path}"
