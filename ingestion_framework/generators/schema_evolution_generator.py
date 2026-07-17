from ingestion_framework.base.base_generator import BaseGenerator

from ingestion_framework.constants.object_types import (
    SCHEMA_EVOLUTION,
)

from ingestion_framework.schema_evolution.evolution_action import (
    EvolutionAction,
)


class SchemaEvolutionGenerator(BaseGenerator):

    object_type = SCHEMA_EVOLUTION

    deployment_order = 25

    template_name = "schema_evolution/alter_table_add_columns.sql.j2"

    requires_schema = False

    operation = "ALTER TABLE"

    def generate(
        self,
        metadata,
        plans,
    ):

        add_columns = [
            plan for plan in plans if plan.action == EvolutionAction.ADD_COLUMN
        ]

        if not add_columns:

            return []

        sql = self.render(
            self.template_name,
            target=metadata.target,
            columns=add_columns,
        )

        artifact = self.create_artifact(
            metadata=metadata,
            sql=sql,
            object_name=metadata.target.table_name,
            operation=self.operation,
        )

        return [artifact]
