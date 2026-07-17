from dataclasses import dataclass, field


@dataclass
class ReleaseContext:

    metadata: object

    source_schema: object | None = None

    target_schema: object | None = None

    differences: list = field(default_factory=list)

    evolution_plan: list = field(default_factory=list)

    artifacts: list = field(default_factory=list)

    manifest: object | None = None
