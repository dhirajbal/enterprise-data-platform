from ingestion_framework.models.deployment.deployment_status import DeploymentStatus


class DeploymentSummary:

    @staticmethod
    def print(
        report,
    ):

        print()

        print("=" * 70)

        print("Deployment Summary")

        print("=" * 70)

        print()

        for result in report.results:

            if result.status == DeploymentStatus.SUCCESS:
                icon = "✔"

            elif result.status == DeploymentStatus.FAILED:
                icon = "✘"

            elif result.status == DeploymentStatus.SKIPPED:
                icon = "➜"

            elif result.status == DeploymentStatus.RUNNING:
                icon = "⟳"

            else:
                icon = "•"

            print(
                f"{icon:<2}"
                f"{result.artifact.object_type:<18}"
                f"{result.artifact.object_name:<30}"
                f"{result.duration:.2f}s"
            )

            if result.error:
                print(f"    ERROR: {result.error}")

        print()

        print("-" * 70)

        print(f"Succeeded : {report.succeeded}")

        print(f"Failed    : {report.failed}")

        print(f"Total     : {report.total}")

        print(f"Duration  : {report.duration:.2f}s")

        print("=" * 70)

        print()
