from ingestion_framework.deployment.deployment_executor import DeploymentExecutor
from ingestion_framework.deployment.deployment_validator import DeploymentValidator
from ingestion_framework.models.deployment.deployment_summary import DeploymentSummary


class DeploymentEngine:

    def __init__(
        self,
        client,
    ):

        self.validator = DeploymentValidator()

        self.executor = DeploymentExecutor(
            client,
        )

    # ------------------------------------------

    def deploy(
        self,
        artifacts,
        manifest,
    ):

        self.validator.validate(
            manifest,
        )

        report = self.executor.execute(
            artifacts,
        )

        DeploymentSummary.print(
            report,
        )

        return report
