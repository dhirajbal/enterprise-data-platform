from ingestion_framework.base.base_generator import BaseGenerator
from ingestion_framework.models.schema.column import Column
from ingestion_framework.constants.object_types import TABLE
from ingestion_framework.config.metadata import METADATA_COLUMNS


class SilverTableGenerator(BaseGenerator):

    requires_schema = True

    object_type = TABLE

    deployment_order = 10

    template_name = "silver/tables/create_table.sql.j2"

    operation = "CREATE SILVER TABLE"

    def generate(
        self,
        metadata,
        schema,
    ):
        columns = list(schema.columns)
        if metadata.silver.merge.strategy.upper() == "SCD2":

            scd2 = metadata.silver.scd2

            columns.insert(
                0,
                Column(
                    name=scd2.surrogate_key,
                    datatype="NUMBER",
                ),
            )

            columns.extend(
                [
                    Column(
                        name=scd2.valid_from,
                        datatype="TIMESTAMP_NTZ",
                    ),
                    Column(
                        name=scd2.valid_to,
                        datatype="TIMESTAMP_NTZ",
                    ),
                    Column(
                        name=scd2.current_flag,
                        datatype="BOOLEAN",
                    ),
                    Column(
                        name=scd2.hash_column,
                        datatype="STRING",
                    ),
                ]
            )

        sql = self.render(
            self.template_name,
            silver=metadata.silver,
            columns=columns,
            metadata_columns=METADATA_COLUMNS,
        )

        return self.create_artifact(
            metadata=metadata,
            sql=sql,
        )
