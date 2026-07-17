from ingestion_framework.generators.file_format_generator import FileFormatGenerator
from ingestion_framework.metadata.metadata_builder import MetadataBuilder

generator = FileFormatGenerator()

metadata = MetadataBuilder().build("customers")

artifact = generator.generate(
    metadata,
)

generator.write(
    artifact,
)

print(artifact.sql)
