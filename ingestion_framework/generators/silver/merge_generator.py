from ingestion_framework.strategies.merge.strategy_factory import MergeStrategyFactory
from importlib import metadata
from ingestion_framework.base.base_generator import (
    BaseGenerator,
)

from ingestion_framework.builders.merge_builder import (
    MergeBuilder,
)

from ingestion_framework.constants.object_types import (
    MERGE,
)


class MergeGenerator(BaseGenerator):

    requires_schema = True

    object_type = MERGE

    deployment_order = 20

    template_name = "silver/merge/merge.sql.j2"

    operation = "MERGE"

    # --------------------------------------------

    def generate(
        self,
        metadata,
        schema,
    ):

        strategy = MergeStrategyFactory.get(
            metadata,
        )

        merge = strategy.build(
            MergeBuilder(
                metadata,
                schema,
            )
        )

        sql = self.render(
            self.template_name,
            silver=metadata.silver,
            target=metadata.target,
            merge=merge,
        )

        return self.create_artifact(
            metadata=metadata,
            sql=sql,
        )
