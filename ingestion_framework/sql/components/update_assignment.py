from ingestion_framework.utils.sql_formatter import (
    SqlFormatter,
)


class UpdateAssignments:

    def __init__(
        self,
        columns,
        excluded=None,
    ):

        self.columns = columns

        self.excluded = set(excluded or [])

    def render(self):

        assignments = []

        for column in self.columns:

            if column.name in self.excluded:
                continue

            assignments.append(f"TARGET.{column.name} = SOURCE.{column.name}")

        assignments.append("TARGET.UPDATED_AT = CURRENT_TIMESTAMP()")

        return SqlFormatter.comma_list(
            assignments,
        )
