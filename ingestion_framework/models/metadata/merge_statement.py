from dataclasses import dataclass


@dataclass(frozen=True)
class MergeStatement:

    source_clause: str

    join_condition: str

    update_clause: str

    insert_columns: str

    insert_values: str
