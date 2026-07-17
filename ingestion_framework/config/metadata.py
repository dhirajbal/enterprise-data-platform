"""
Standard metadata columns
added to every Bronze table.
"""

METADATA_COLUMNS = [
    {"name": "source_file", "type": "STRING"},
    {"name": "ingestion_date", "type": "DATE"},
    {"name": "load_timestamp", "type": "TIMESTAMP_NTZ"},
    {"name": "batch_id", "type": "STRING"},
    {
        "name": "ROW_HASH",
        "type": "STRING",
    },
]
