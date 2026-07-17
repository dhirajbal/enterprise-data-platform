from ingestion_framework.schema_evolution.schema_difference import (
    SchemaDifference,
)

from ingestion_framework.schema_evolution.difference_types import (
    DifferenceType,
)


class SchemaComparator:

    def compare(
        self,
        source_schema,
        target_schema,
    ):

        differences = []

        source_columns = {
            column.name.upper(): column for column in source_schema.columns
        }

        target_columns = {
            column.name.upper(): column for column in target_schema.columns
        }

        # -------------------------
        # Added Columns
        # -------------------------

        for name, column in source_columns.items():

            if name not in target_columns:

                differences.append(
                    SchemaDifference(
                        column_name=name,
                        source_type=column.datatype,
                        target_type=None,
                        difference_type=DifferenceType.ADDED,
                    )
                )

        # -------------------------
        # Removed Columns
        # -------------------------

        for name, column in target_columns.items():

            if name not in source_columns:

                differences.append(
                    SchemaDifference(
                        column_name=name,
                        source_type=None,
                        target_type=column.datatype,
                        difference_type=DifferenceType.REMOVED,
                    )
                )

        # -------------------------
        # Modified Datatypes
        # -------------------------

        for name in source_columns.keys() & target_columns.keys():

            source = source_columns[name]

            target = target_columns[name]

            if source.datatype.upper() != target.datatype.upper():

                differences.append(
                    SchemaDifference(
                        column_name=name,
                        source_type=source.datatype,
                        target_type=target.datatype,
                        difference_type=DifferenceType.MODIFIED,
                    )
                )

        return differences
