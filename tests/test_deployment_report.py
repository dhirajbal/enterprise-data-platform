from datetime import datetime

from ingestion_framework.models.deployment.deployment_report import (
    DeploymentReport,
)

from ingestion_framework.models.deployment.deployment_result import (
    DeploymentResult,
)

from ingestion_framework.models.deployment.deployment_status import DeploymentStatus
from ingestion_framework.models.deployment.deployment_summary import (
    DeploymentSummary,
)

from ingestion_framework.models.sql_artifact import SQLArtifact

artifact = SQLArtifact(
    layer="bronze",
    object_type="tables",
    object_name="CUSTOMERS",
    sql="CREATE TABLE ...",
    output_file="bronze/tables/customers.sql",
    deployment_order=30,
)

report = DeploymentReport()

report.add(
    DeploymentResult(
        artifact=artifact,
        status=DeploymentStatus.SUCCESS,
        started_at=datetime.now(),
        completed_at=datetime.now(),
        duration=0.42,
    )
)

DeploymentSummary.print(report)
