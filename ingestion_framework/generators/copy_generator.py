from importlib import metadata
from ingestion_framework.base.base_generator import BaseGenerator
from ingestion_framework.config.audit_columns import AUDIT_COLUMNS
from ingestion_framework.constants.object_types import COPY

from ingestion_framework.strategies.file_formats.strategy_factory import (
    FileFormatStrategyFactory,
)


class CopyGenerator(BaseGenerator):

    object_type = COPY

    template_name = "bronze/copy/copy_into.sql.j2"

    deployment_order = 40

    requires_schema = True

    operation = "COPY INTO"

    def generate(
        self,
        metadata,
        schema,
    ):

        strategy = FileFormatStrategyFactory.get(
            metadata.file_format.type,
        )

        select_columns = strategy.build_select_columns(
            schema,
        )

        include_metadata = {}

        for column in AUDIT_COLUMNS:

            include_metadata[column.name] = column.metadata_field

        sql = self.render(
            self.template_name,
            target=metadata.target,
            source=metadata.source,
            file_format=metadata.file_format,
            load=metadata.load,
            # select_columns=select_columns,
            # audit_columns=AUDIT_COLUMNS,
            include_metadata=include_metadata,
        )

        return self.create_artifact(
            metadata=metadata,
            sql=sql,
            operation=self.operation,
        )
