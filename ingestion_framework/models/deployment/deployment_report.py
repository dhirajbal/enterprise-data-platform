from dataclasses import dataclass, field

from ingestion_framework.models.deployment.deployment_result import (
    DeploymentResult,
)

from ingestion_framework.models.deployment.deployment_status import (
    DeploymentStatus,
)


@dataclass
class DeploymentReport:

    results: list[DeploymentResult] = field(default_factory=list)

    def add(
        self,
        result: DeploymentResult,
    ):
        self.results.append(result)

    @property
    def total(self):
        return len(self.results)

    @property
    def succeeded(self):
        return len([r for r in self.results if r.status == DeploymentStatus.SUCCESS])

    @property
    def failed(self):
        return len([r for r in self.results if r.status == DeploymentStatus.FAILED])

    @property
    def skipped(self):
        return len([r for r in self.results if r.status == DeploymentStatus.SKIPPED])

    @property
    def duration(self):
        return sum(r.duration for r in self.results)

    @property
    def success(self):
        return self.failed == 0
