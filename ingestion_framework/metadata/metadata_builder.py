from ingestion_framework.models.metadata.scd2_metadata import SCD2Metadata
from ingestion_framework.models.metadata.watermark_metadata import WatermarkMetadata
from ingestion_framework.models.metadata.merge_metadata import MergeMetadata
from ingestion_framework.metadata.metadata_loader import MetadataLoader

from ingestion_framework.models.metadata.dataset_metadata import (
    DatasetMetadata,
)

from ingestion_framework.models.metadata.file_format_metadata import (
    FileFormatMetadata,
)

from ingestion_framework.models.metadata.load_metadata import (
    LoadMetadata,
)

from ingestion_framework.models.metadata.source_metadata import (
    SourceMetadata,
)

from ingestion_framework.models.metadata.target_metadata import (
    TargetMetadata,
)

from ingestion_framework.models.metadata.silver_metadata import (
    SilverMetadata,
)


class MetadataBuilder:

    def __init__(self):

        self.loader = MetadataLoader()

    # -------------------------------------

    def build(
        self,
        dataset,
    ) -> DatasetMetadata:

        metadata = self.loader.load(dataset)

        # silver_config = metadata["silver"]

        # scd2 = None

        # if silver_config["merge"]["strategy"].upper() == "SCD2":
        #     scd2 = SCD2Metadata(**silver_config["scd2"])

        # silver = SilverMetadata(
        #     enabled=silver_config["enabled"],
        #     database=silver_config["database"],
        #     schema=silver_config["schema"],
        #     table_name=silver_config["table_name"],
        #     stream_name=silver_config["stream_name"],
        #     load_type=silver_config["load_type"],
        #     merge=MergeMetadata(
        #         **silver_config["merge"],
        #     ),
        #     watermark=WatermarkMetadata(**silver_config["watermark"]),
        #     scd2=scd2,
        # )

        return DatasetMetadata(
            dataset=metadata["dataset"],
            layer=metadata["layer"],
            source=SourceMetadata(
                **metadata["source"],
            ),
            target=TargetMetadata(
                **metadata["target"],
            ),
            file_format=FileFormatMetadata(
                **metadata["file_format"],
            ),
            load=LoadMetadata(
                **metadata["load"],
            ),
            # silver=silver,
        )
