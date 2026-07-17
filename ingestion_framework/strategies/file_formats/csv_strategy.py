from ingestion_framework.strategies.file_formats.base_strategy import FileFormatStrategy


class CsvStrategy(FileFormatStrategy):

    def build_select_columns(self, metadata):

        schema = metadata.schema
        expressions = []

        for index, column in enumerate(schema.columns, start=1):

            expressions.append(f"${index}::{column.datatype} AS {column.name}")

        return expressions
