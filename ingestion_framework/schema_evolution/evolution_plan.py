from dataclasses import dataclass

from ingestion_framework.schema_evolution.evolution_action import (
    EvolutionAction,
)


@dataclass(frozen=True)
class EvolutionPlan:

    action: EvolutionAction

    column_name: str

    datatype: str | None = None
