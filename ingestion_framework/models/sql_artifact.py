from dataclasses import dataclass, field
from datetime import datetime, UTC
from pathlib import Path


@dataclass(frozen=True)
class SQLArtifact:
    object_name: str
    object_type: str
    layer: str
    sql: str
    generated_at: datetime = datetime.now(UTC)
    output_file: Path | None = None
    relative_path: str | None = None
    deployment_order: int = 100
    dependencies: list[str] = field(default_factory=list)
    operation: str = ""
