from dataclasses import dataclass


@dataclass(frozen=True)
class AuditColumn:

    name: str

    datatype: str

    metadata_field: str


AUDIT_COLUMNS = [
    AuditColumn(
        name="SOURCE_FILE",
        datatype="STRING",
        metadata_field="METADATA$FILENAME",
    ),
    # AuditColumn(
    #     name="INGESTION_DATE",
    #     datatype="DATE",
    #     metadata_field="CURRENT_DATE()",
    # ),
    AuditColumn(
        name="LOAD_TIMESTAMP",
        datatype="TIMESTAMP_NTZ",
        metadata_field="METADATA$START_SCAN_TIME",
    ),
    # AuditColumn(
    #     name="BATCH_ID",
    #     datatype="STRING",
    #     metadata_field="'UNKNOWN'",
    # ),
    # AuditColumn(
    #     name="ROW_HASH",
    #     datatype="STRING",
    #     metadata_field="FNV1A_64(CONCAT_WS('|', col1, col2, col3))",
    # ),
]
