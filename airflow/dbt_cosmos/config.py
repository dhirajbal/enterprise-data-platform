DBT_PIPELINE = [
    {
        "task_id": "landing",
        "type": "run",
        "select": "landing",
    },
    {
        "task_id": "staging",
        "type": "run",
        "select": "staging",
    },
    {
        "task_id": "core",
        "type": "run",
        "select": "core",
    },
    {
        "task_id": "snapshots",
        "type": "snapshot",
    },
    {
        "task_id": "dimensions",
        "type": "run",
        "select": "dimensions",
    },
    {
        "task_id": "facts",
        "type": "run",
        "select": "facts",
    },
    {
        "task_id": "marts",
        "type": "run",
        "select": "marts",
    },
    {
        "task_id": "tests",
        "type": "test",
    },
]
