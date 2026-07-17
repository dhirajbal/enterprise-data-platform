from datetime import datetime

from ingestion_framework.clients.snowflake_client import SnowflakeClient

from ingestion_framework.models.deployment.deployment_report import (
    DeploymentReport,
)

from ingestion_framework.models.deployment.deployment_result import (
    DeploymentResult,
)

from ingestion_framework.models.deployment.deployment_status import (
    DeploymentStatus,
)


class DeploymentExecutor:

    def __init__(
        self,
        client,
    ):

        self.client = client

    # -----------------------------------------------------

    def execute(
        self,
        artifacts,
    ):

        report = DeploymentReport()

        artifacts = sorted(
            artifacts,
            key=lambda x: x.deployment_order,
        )

        for artifact in artifacts:

            result = self.execute_artifact(
                artifact,
            )

            report.add(
                result,
            )

            if result.status == DeploymentStatus.FAILED:
                break

        # self.client.close()

        return report

    # -----------------------------------------------------

    def execute_artifact(
        self,
        artifact,
    ):

        started_at = datetime.now()

        try:

            self.client.execute(
                artifact.sql,
            )

            completed_at = datetime.now()

            return DeploymentResult(
                artifact=artifact,
                status=DeploymentStatus.SUCCESS,
                started_at=started_at,
                completed_at=completed_at,
                duration=(completed_at - started_at).total_seconds(),
                message="Executed successfully",
            )

        except Exception as ex:

            print("\nDeployment Failed")

            print("-----------------------")

            print(artifact.object_type)

            print(artifact.object_name)

            print(ex)

            completed_at = datetime.now()

            return DeploymentResult(
                artifact=artifact,
                status=DeploymentStatus.FAILED,
                started_at=started_at,
                completed_at=completed_at,
                duration=(completed_at - started_at).total_seconds(),
                message="Execution failed",
                error=str(ex),
            )
