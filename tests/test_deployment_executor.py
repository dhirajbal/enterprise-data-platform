from ingestion_framework.frameworks.bronze_framework import (
    BronzeReleaseManager,
)

from ingestion_framework.deployment.deployment_executor import (
    DeploymentExecutor,
)

from ingestion_framework.models.deployment.deployment_summary import (
    DeploymentSummary,
)

# --------------------------------------------------

framework = BronzeReleaseManager()

metadata = framework.builder.build(
    "customers",
)

schema = framework.discovery.infer_dataset(
    "customers",
)

artifacts, manifest = framework.orchestrator.generate(
    metadata=metadata,
    schema=schema,
)

# --------------------------------------------------

executor = DeploymentExecutor(
    framework.client,
)

report = executor.execute(
    artifacts,
)

DeploymentSummary.print(
    report,
)
