from dataclasses import dataclass


@dataclass(frozen=True)
class TargetMetadata:

    database: str

    schema: str

    table_name: str

    pipe_name: str
