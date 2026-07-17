from ingestion_framework.strategies.file_formats.csv_strategy import CsvStrategy
from ingestion_framework.strategies.file_formats.json_strategy import JsonStrategy
from ingestion_framework.strategies.file_formats.parquet_strategy import (
    ParquetStrategy,
)


class FileFormatStrategyFactory:

    @staticmethod
    def get(file_type):

        strategies = {
            "CSV": CsvStrategy(),
            "JSON": JsonStrategy(),
            "PARQUET": ParquetStrategy(),
        }

        return strategies[file_type.upper()]
