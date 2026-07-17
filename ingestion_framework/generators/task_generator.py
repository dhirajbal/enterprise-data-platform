from ingestion_framework.base.base_generator import BaseGenerator

from ingestion_framework.constants.object_types import TASK


class TaskGenerator(BaseGenerator):

    requires_schema = False

    object_type = TASK

    deployment_order = 60

    template_name = "bronze/tasks/create_task.sql.j2"

    operation = "CREATE TASK"

    def generate(
        self,
        metadata,
    ):

        sql = self.render(
            self.template_name,
            metadata=metadata,
        )

        return self.create_artifact(
            metadata=metadata,
            sql=sql,
            operation=self.operation,
        )
