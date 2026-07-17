from ingestion_framework.schema_evolution.difference_types import (
    DifferenceType,
)

from ingestion_framework.schema_evolution.evolution_action import (
    EvolutionAction,
)

from ingestion_framework.schema_evolution.evolution_plan import (
    EvolutionPlan,
)


class EvolutionPlanner:

    def build(
        self,
        differences,
    ):

        plans = []

        for difference in differences:

            if difference.difference_type == DifferenceType.ADDED:

                plans.append(
                    EvolutionPlan(
                        action=EvolutionAction.ADD_COLUMN,
                        column_name=difference.column_name,
                        datatype=difference.source_type,
                    )
                )

            elif difference.difference_type == DifferenceType.MODIFIED:

                plans.append(
                    EvolutionPlan(
                        action=EvolutionAction.MODIFY_COLUMN,
                        column_name=difference.column_name,
                        datatype=difference.source_type,
                    )
                )

            elif difference.difference_type == DifferenceType.REMOVED:

                plans.append(
                    EvolutionPlan(
                        action=EvolutionAction.NO_ACTION,
                        column_name=difference.column_name,
                    )
                )

        return plans
