class GenerationPipeline:

    def __init__(
        self,
        generators,
    ):
        self.generators = generators

    def run(
        self,
        metadata,
        schema,
    ):

        artifacts = []

        for generator in self.generators:

            print(f"Running {generator.__class__.__name__}")

            if generator.requires_schema:

                generated = generator.generate(
                    metadata,
                    schema,
                )

            else:

                generated = generator.generate(
                    metadata,
                )

            if not isinstance(
                generated,
                list,
            ):
                generated = [generated]

            artifacts.extend(
                generated,
            )

        return artifacts
