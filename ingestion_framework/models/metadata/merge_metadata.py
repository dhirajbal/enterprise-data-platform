from dataclasses import dataclass, field


@dataclass(frozen=True)
class MergeMetadata:

    keys: list[str]

    update_strategy: str = "ALL"

    exclude_columns: list[str] = field(default_factory=list)

    strategy: str = "SCD1"
