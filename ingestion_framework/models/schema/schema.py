from dataclasses import dataclass, field

from ingestion_framework.models.schema.column import Column


@dataclass
class Schema:

    dataset: str

    columns: list[Column] = field(default_factory=list)

    @property
    def table_name(self):

        return f"BRONZE_{self.dataset.upper()}"

    @property
    def column_count(self):

        return len(self.columns)