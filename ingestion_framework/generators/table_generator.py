from ingestion_framework.base.base_generator import BaseGenerator
from ingestion_framework.config.audit_columns import AUDIT_COLUMNS
from ingestion_framework.constants.object_types import TABLE


class TableGenerator(BaseGenerator):
    requires_schema = True
    object_type = TABLE
    deployment_order = 30
    template_name = "bronze/tables/create_table.sql.j2"

    operation = "CREATE TABLE"

    def generate(
        self,
        metadata,
        schema,
    ):

        sql = self.render(
            self.template_name,
            target=metadata.target,
            columns=schema.columns,
            audit_columns=AUDIT_COLUMNS,
        )

        return self.create_artifact(
            metadata=metadata,
            sql=sql,
            operation=self.operation,
        )
