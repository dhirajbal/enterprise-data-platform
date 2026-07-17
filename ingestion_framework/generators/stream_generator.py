from ingestion_framework.base.base_generator import BaseGenerator
from ingestion_framework.models.sql_artifact import SQLArtifact
from ingestion_framework.constants.object_types import STREAM


class StreamGenerator(BaseGenerator):
    requires_schema = False

    object_type = STREAM

    deployment_order = 50

    template_name = "bronze/streams/create_stream.sql.j2"

    operation = "CREATE STREAM"

    def generate(
        self,
        metadata,
    ):

        sql = self.render(
            self.template_name,
            target=metadata.target,
        )

        return self.create_artifact(
            metadata=metadata,
            sql=sql,
            operation=self.operation,
        )
