from dataclasses import dataclass
from datetime import datetime

from ingestion_framework.models.deployment.deployment_status import (
    DeploymentStatus,
)

from ingestion_framework.models.sql_artifact import SQLArtifact


@dataclass
class DeploymentResult:

    artifact: SQLArtifact

    status: DeploymentStatus

    started_at: datetime

    completed_at: datetime

    duration: float

    message: str = ""

    error: str | None = None
