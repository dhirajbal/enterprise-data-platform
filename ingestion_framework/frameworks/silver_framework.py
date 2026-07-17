from ingestion_framework.pipeline.generation_pipeline import GenerationPipeline

from ingestion_framework.generators.silver.table_generator import (
    SilverTableGenerator,
)



class SilverFramework:

    def __init__(self):

        self.pipeline = GenerationPipeline(
            [
                SilverTableGenerator(),
                # MergeGenerator(),
            ]
        )

    def generate(
        self,
        metadata,
        schema,
    ):

        return self.pipeline.run(
            metadata,
            schema,
        )
