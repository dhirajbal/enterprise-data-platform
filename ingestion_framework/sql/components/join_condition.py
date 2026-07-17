from ingestion_framework.utils.sql_formatter import (
    SqlFormatter,
)


class JoinCondition:

    def __init__(
        self,
        keys,
    ):
        self.keys = keys

    def render(self):

        conditions = [f"TARGET.{key} = SOURCE.{key}" for key in self.keys]

        return SqlFormatter.and_list(
            conditions,
        )
