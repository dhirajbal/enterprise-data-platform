from ingestion_framework.manifest import manifest_builder
from ingestion_framework.manifest.manifest_builder import ManifestBuilder
from ingestion_framework.manifest.manifest_writer import ManifestWriter
from ingestion_framework.writer.sql_writer import SQLWriter


class GenerationOrchestrator:

    def __init__(
        self,
        # pipeline,
        sql_writer: SQLWriter,
        manifest_builder: ManifestBuilder,
        manifest_writer: ManifestWriter,
    ):

        # self.pipeline = pipeline
        self.sql_writer = sql_writer
        self.manifest_builder = manifest_builder
        self.manifest_writer = manifest_writer

    # -------------------------------------------------

    def generate(
        self,
        context,
    ):

        for artifact in context.artifacts:

            self.sql_writer.write(
                artifact,
            )

        manifest = self.manifest_builder.build(
            metadata=context.metadata,
            artifacts=context.artifacts,
        )

        context.manifest = manifest

        self.manifest_writer.write(
            manifest,
        )

        return context
