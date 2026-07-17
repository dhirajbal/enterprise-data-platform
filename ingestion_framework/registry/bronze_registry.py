from ingestion_framework.generators.file_format_generator import FileFormatGenerator
from ingestion_framework.generators.stage_generator import StageGenerator
from ingestion_framework.generators.table_generator import TableGenerator
from ingestion_framework.generators.copy_generator import CopyGenerator
from ingestion_framework.generators.stream_generator import StreamGenerator
from ingestion_framework.generators.task_generator import TaskGenerator


class BronzeRegistry:

    @staticmethod
    def generators():

        return [
            StageGenerator(),
            FileFormatGenerator(),
            TableGenerator(),
            CopyGenerator(),
            StreamGenerator(),
            TaskGenerator(),
        ]
