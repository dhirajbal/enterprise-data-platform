from ingestion_framework.frameworks.bronze_framework import BronzeReleaseManager
from ingestion_framework.deployment.deployment_mode import DeploymentMode

framework = BronzeReleaseManager()

datasets = [
    "customers",
    "employees",
    "products",
    "stores",
    "orders",
    "order_items",
]

try:

    for dataset in datasets:

        print(f"\nDeploying {dataset}")

        framework.run(
            dataset=dataset,
            mode=DeploymentMode.GENERATE_AND_DEPLOY,
        )

finally:

    framework.client.close()
