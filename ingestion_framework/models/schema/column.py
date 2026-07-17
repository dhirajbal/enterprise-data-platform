from dataclasses import dataclass


@dataclass
class Column:

    name: str

    datatype: str

    nullable: bool

    ordinal_position: int | None = None
