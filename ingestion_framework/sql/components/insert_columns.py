from ingestion_framework.utils.sql_formatter import (
    SqlFormatter,
)


class InsertColumns:

    def __init__(
        self,
        columns,
    ):
        self.columns = columns

    def render(self):

        items = [column.name for column in self.columns]

        items.append("UPDATED_AT")

        return SqlFormatter.comma_list(
            items,
        )
