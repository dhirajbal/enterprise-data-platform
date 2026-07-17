from ingestion_framework.base.base_generator import BaseGenerator

from ingestion_framework.constants.object_types import (
    PIPE,
)


class PipeGenerator(BaseGenerator):

    requires_schema = False

    object_type = PIPE

    deployment_order = 35

    template_name = "bronze/pipes/create_pipe.sql.j2"

    operation = "CREATE PIPE"

    # -----------------------------------------

    def generate(
        self,
        metadata,
    ):

        sql = self.render(
            self.template_name,
            source=metadata.source,
            target=metadata.target,
            load=metadata.load,
            file_format=metadata.file_format,
        )

        return self.create_artifact(
            metadata=metadata,
            sql=sql,
            operation=self.operation,
        )
