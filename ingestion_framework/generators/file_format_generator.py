from ingestion_framework.base.base_generator import BaseGenerator

from ingestion_framework.constants.object_types import FILE_FORMAT


class FileFormatGenerator(BaseGenerator):

    requires_schema = False

    object_type = FILE_FORMAT

    deployment_order = 20

    template_name = "bronze/file_formats/create_file_format.sql.j2"

    operation = "CREATE FILE FORMAT"

    def generate(
        self,
        metadata,
    ):

        sql = self.render(
            self.template_name,
            file_format=metadata.file_format,
        )

        return self.create_artifact(
            metadata=metadata,
            sql=sql,
            operation=self.operation,
        )
