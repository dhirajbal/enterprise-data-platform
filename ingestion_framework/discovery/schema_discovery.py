from ingestion_framework.config import settings
from ingestion_framework.clients.snowflake_client import SnowflakeClient
from snowflake.connector.errors import ProgrammingError

from ingestion_framework.models.schema.column import Column
from ingestion_framework.models.schema.schema import Schema

from ingestion_framework.config.settings import settings


class SchemaDiscovery:

    def __init__(self, client: SnowflakeClient):

        self.client = client

    def infer_dataset(
        self,
        dataset: str,
    ) -> Schema:

        sql = f"""
        SELECT
            COLUMN_NAME,
            TYPE,
            NULLABLE
        FROM TABLE(
            INFER_SCHEMA(
                LOCATION => '@{settings.stage_name}/landing/{dataset}/',
                FILE_FORMAT => 'PARQUET_FF'
            )
        )
        """

        rows = self.client.fetch_all(sql)

        schema = Schema(dataset=dataset)

        for row in rows:

            schema.columns.append(Column(name=row[0], datatype=row[1], nullable=row[2]))

        return schema

    def infer_table(
        self,
        metadata,
    ):

        sql = f"""
        DESC TABLE
        {metadata.target.database}.
        {metadata.target.schema}.
        {metadata.target.table_name}
        """

        try:
            rows = self.client.fetch_all(sql)

        except ProgrammingError as ex:

            if ex.errno == 2003:
                return Schema(
                    dataset=metadata.target.table_name.lower(),
                    columns=[],
                )

            raise

        columns = []

        for row in rows:

            columns.append(
                Column(
                    name=row[0],
                    datatype=row[1],
                    nullable=row[3] == "Y",
                )
            )

        return Schema(
            dataset=metadata.target.table_name.lower(),
            columns=columns,
        )

    def table_exists(
        self,
        metadata,
    ) -> bool:

        sql = f"""
        SHOW TABLES LIKE '{metadata.target.table_name}'
        IN SCHEMA
        {metadata.target.database}.{metadata.target.schema}
        """

        rows = self.client.fetch_all(sql)

        return len(rows) > 0
