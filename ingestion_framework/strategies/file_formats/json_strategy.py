from ingestion_framework.strategies.file_formats.base_strategy import FileFormatStrategy


class JsonStrategy(FileFormatStrategy):

    def build_select_columns(self, metadata):

        schema = metadata.schema
        expressions = []

        for column in schema.columns:

            expressions.append(f"$1:{column.name}::{column.datatype} AS {column.name}")

        return expressions
