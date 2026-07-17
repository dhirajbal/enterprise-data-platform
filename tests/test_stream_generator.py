from ingestion_framework.metadata.metadata_builder import MetadataBuilder
from ingestion_framework.generators.stream_generator import StreamGenerator

builder = MetadataBuilder()

metadata = builder.build("customers")

generator = StreamGenerator()

artifact = generator.generate(metadata)

generator.write(artifact)

print(artifact.sql)
