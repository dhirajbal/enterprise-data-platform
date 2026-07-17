from ingestion_framework.frameworks.bronze_framework import (
    BronzeReleaseManager,
)

from ingestion_framework.deployment.deployment_mode import (
    DeploymentMode,
)

framework = BronzeReleaseManager()

report = framework.run(
    dataset="customers",
    mode=DeploymentMode.GENERATE_AND_DEPLOY,
)

print()

print(f"Deployment Success : {report.success}")
print(f"Artifacts          : {report.total}")
print(f"Succeeded         : {report.succeeded}")
print(f"Failed            : {report.failed}")

print()

for result in report.results:

    print(
        f"{result.artifact.object_type:<15}"
        f"{result.artifact.object_name:<30}"
        f"{result.status.value:<10}"
        f"{result.duration:.2f}s"
    )

assert report.success
