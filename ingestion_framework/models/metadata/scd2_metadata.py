from dataclasses import dataclass


@dataclass(frozen=True)
class SCD2Metadata:

    surrogate_key: str

    surrogate_sequence: str

    valid_from: str

    valid_to: str

    current_flag: str

    hash_column: str
