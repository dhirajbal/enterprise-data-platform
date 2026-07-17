from ingestion_framework.strategies.file_formats.base_strategy import FileFormatStrategy


class ParquetStrategy(FileFormatStrategy):

    def build_select_columns(self, schema):

        expressions = []

        for column in schema.columns:

            expressions.append(f"{column.name}::{column.datatype} AS {column.name}")

        return expressions
