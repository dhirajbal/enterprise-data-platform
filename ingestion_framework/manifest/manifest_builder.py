from ingestion_framework.manifest.checksum import Checksum

from ingestion_framework.models.artifacts.manifest import Manifest

from ingestion_framework.models.artifacts.manifest_artifact import (
    ManifestArtifact,
)


class ManifestBuilder:

    FRAMEWORK_VERSION = "1.0.0"

    def build(
        self,
        metadata,
        artifacts,
    ) -> Manifest:

        manifest = Manifest(
            dataset=metadata.dataset,
            layer=metadata.layer,
            framework_version=self.FRAMEWORK_VERSION,
        )

        for artifact in artifacts:

            manifest.artifacts.append(
                ManifestArtifact(
                    object_name=artifact.object_name,
                    object_type=artifact.object_type,
                    path=str(artifact.output_file),
                    deployment_order=artifact.deployment_order,
                    checksum=Checksum.generate(artifact.sql),
                )
            )

        return manifest
