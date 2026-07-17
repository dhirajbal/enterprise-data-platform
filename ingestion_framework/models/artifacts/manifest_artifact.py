from dataclasses import dataclass


@dataclass
class ManifestArtifact:

    object_name: str

    object_type: str

    path: str

    deployment_order: int

    checksum: str
