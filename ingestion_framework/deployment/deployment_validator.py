class DeploymentValidator:

    def validate(
        self,
        manifest,
    ):

        if not manifest.artifacts:

            raise ValueError("Manifest contains no artifacts.")

        return True
