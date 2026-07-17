from ingestion_framework.models.metadata.merge_statement import (
    MergeStatement,
)
from ingestion_framework.utils.sql_formatter import (
    SqlFormatter,
)

from ingestion_framework.sql.components.join_condition import (
    JoinCondition,
)

from ingestion_framework.sql.components.update_assignment import (
    UpdateAssignments,
)

from ingestion_framework.sql.components.insert_columns import (
    InsertColumns,
)

from ingestion_framework.sql.components.insert_values import (
    InsertValues,
)


class MergeBuilder:

    def __init__(
        self,
        metadata,
        schema,
    ):
        self.metadata = metadata
        self.schema = schema

    # --------------------------------------------------

    def build_join_condition(self):

        clauses = []

        for key in self.metadata.silver.merge.keys:

            clauses.append(f"TARGET.{key} = SOURCE.{key}")

        return SqlFormatter.and_list(
            clauses,
        )

    # --------------------------------------------------

    def build_update_clause(self):

        updates = []

        excluded = set(self.metadata.silver.merge.exclude_columns)

        for column in self.schema.columns:

            if column.name in excluded:
                continue

            updates.append(f"TARGET.{column.name} = SOURCE.{column.name}")

        updates.append("TARGET.UPDATED_AT = CURRENT_TIMESTAMP()")

        return SqlFormatter.comma_list(
            updates,
        )

    # --------------------------------------------------

    def build_insert_columns(self):

        columns = [column.name for column in self.schema.columns]

        columns.append(
            "UPDATED_AT",
        )

        return SqlFormatter.comma_list(
            columns,
        )

    # --------------------------------------------------

    def build_insert_values(self):

        values = [f"SOURCE.{column.name}" for column in self.schema.columns]

        values.append(
            "CURRENT_TIMESTAMP()",
        )

        return SqlFormatter.comma_list(
            values,
        )

    # --------------------------------------------------

    def build_scd1(self):

        return MergeStatement(
            source_clause=self.build_source_clause(),
            join_condition=JoinCondition(
                self.metadata.silver.merge.keys,
            ).render(),
            update_clause=UpdateAssignments(
                self.schema.columns,
                self.metadata.silver.merge.exclude_columns,
            ).render(),
            insert_columns=InsertColumns(
                self.schema.columns,
            ).render(),
            insert_values=InsertValues(
                self.schema.columns,
            ).render(),
        )

    def build_scd2(self):

        return self.build_scd1()

    def build_source_clause(self):

        watermark = self.metadata.silver.watermark

        stream = (
            f"{self.metadata.target.database}."
            f"{self.metadata.target.schema}."
            f"{self.metadata.silver.stream_name}"
        )

        hash_columns = [column.name for column in self.schema.columns]

        concat_expression = ", ".join(
            f"COALESCE({column}, '')" for column in hash_columns
        )

        source_query = f"""

        SELECT

            *,

            MD5(

                CONCAT_WS(

                    '|',

                    {concat_expression}

                )

            ) AS {self.metadata.silver.scd2.hash_column}

                FROM {stream}

                """
        if not watermark.enabled:

            return f"(\n{source_query}\n)"

        return f"""
        (

        {source_query}

        WHERE {watermark.column} >

        (

                SELECT LAST_WATERMARK

                FROM
                {watermark.database}.{watermark.schema}.{watermark.table}

                WHERE PIPELINE_NAME =
                '{watermark.pipeline_name}'

                )

                )
                """
