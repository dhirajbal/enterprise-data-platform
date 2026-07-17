from jinja2 import Environment
from jinja2 import FileSystemLoader

from ingestion_framework.config.settings import settings
from ingestion_framework.models.sql_artifact import SQLArtifact
from ingestion_framework.writer.sql_writer import SQLWriter


class BaseGenerator:

    requires_schema = False

    object_type = None

    deployment_order = 0

    template_name = None

    operation = ""

    def __init__(self):

        template_root = settings.project_root / "ingestion_framework" / "templates"

        self.environment = Environment(
            loader=FileSystemLoader(template_root),
            trim_blocks=True,
            lstrip_blocks=True,
        )

        self.writer = SQLWriter()

    # ---------------------------------------------------------

    def render(
        self,
        template_name,
        **kwargs,
    ):

        template = self.environment.get_template(
            template_name,
        )

        return template.render(**kwargs)

    # ---------------------------------------------------------

    def write(
        self,
        artifact,
    ):

        return self.writer.write(
            artifact,
        )

    # ---------------------------------------------------------

    def build_artifact(
        self,
        metadata,
        object_type,
        sql,
        deployment_order,
        object_name=None,
        operation="",
    ):

        return SQLArtifact(
            object_name=object_name or metadata.dataset,
            object_type=object_type,
            layer=metadata.layer,
            sql=sql,
            deployment_order=deployment_order,
            operation=operation,
        )

    # ---------------------------------------------------------

    def create_artifact(
        self,
        metadata,
        sql,
        object_name=None,
        deployment_order=None,
        operation="",
    ):

        return self.build_artifact(
            metadata=metadata,
            object_type=self.object_type,
            sql=sql,
            deployment_order=(
                deployment_order
                if deployment_order is not None
                else self.deployment_order
            ),
            object_name=object_name,
            operation=operation,
        )
