from ingestion_framework.utils.sql_formatter import (
    SqlFormatter,
)


class InsertValues:

    def __init__(
        self,
        columns,
    ):
        self.columns = columns

    def render(self):

        values = [f"SOURCE.{column.name}" for column in self.columns]

        values.append("CURRENT_TIMESTAMP()")

        return SqlFormatter.comma_list(
            values,
        )
