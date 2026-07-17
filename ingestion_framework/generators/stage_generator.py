from ingestion_framework.base.base_generator import BaseGenerator

from ingestion_framework.constants.object_types import STAGE


class StageGenerator(BaseGenerator):

    requires_schema = False

    object_type = STAGE

    deployment_order = 10

    template_name = "bronze/stages/create_stage.sql.j2"

    operation = "CREATE STAGE"

    def generate(
        self,
        metadata,
    ):

        sql = self.render(
            self.template_name,
            source=metadata.source,
            file_format=metadata.file_format,
        )

        return self.create_artifact(
            metadata=metadata,
            sql=sql,
            operation=self.operation,
        )
