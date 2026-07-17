from ingestion_framework.strategies.ingestion.strategy_factory import (
    IngestionStrategyFactory,
)
from ingestion_framework.release.release_context import ReleaseContext
from ingestion_framework.release import release_context
from importlib import metadata
from ingestion_framework.clients.snowflake_client import SnowflakeClient

from ingestion_framework.deployment.deployment_engine import (
    DeploymentEngine,
)

from ingestion_framework.deployment.deployment_mode import (
    DeploymentMode,
)

from ingestion_framework.discovery.schema_discovery import (
    SchemaDiscovery,
)

from ingestion_framework.manifest.manifest_builder import (
    ManifestBuilder,
)

from ingestion_framework.manifest.manifest_writer import (
    ManifestWriter,
)

from ingestion_framework.metadata.metadata_builder import (
    MetadataBuilder,
)

from ingestion_framework.orchestration.generation_orchestrator import (
    GenerationOrchestrator,
)

from ingestion_framework.pipeline.generation_pipeline import (
    GenerationPipeline,
)

from ingestion_framework.writer.sql_writer import (
    SQLWriter,
)

from ingestion_framework.schema_evolution.schema_comparator import (
    SchemaComparator,
)

from ingestion_framework.schema_evolution.evolution_planner import (
    EvolutionPlanner,
)

from ingestion_framework.generators.schema_evolution_generator import (
    SchemaEvolutionGenerator,
)


class BronzeReleaseManager:

    def __init__(self):

        # -------------------------------------
        # Infrastructure
        # -------------------------------------

        self.client = SnowflakeClient()

        self.deployment_engine = DeploymentEngine(
            self.client,
        )

        # -------------------------------------
        # Metadata & Discovery
        # -------------------------------------

        self.builder = MetadataBuilder()

        self.discovery = SchemaDiscovery(
            self.client,
        )

        # -------------------------------------
        # Generation Pipeline
        # -------------------------------------

        # self.strategy = IngestionStrategyFactory.build(
        #     self.builder.load.mode,
        # )

        # self.pipeline = GenerationPipeline(
        #     self.strategy.generators(),
        # )

        # -------------------------------------
        # Orchestrator
        # -------------------------------------

        self.orchestrator = GenerationOrchestrator(
            # pipeline=self.pipeline,
            sql_writer=SQLWriter(),
            manifest_builder=ManifestBuilder(),
            manifest_writer=ManifestWriter(),
        )

        self.schema_comparator = SchemaComparator()

        self.evolution_planner = EvolutionPlanner()

        self.evolution_generator = SchemaEvolutionGenerator()

    # -------------------------------------------------

    def run(
        self,
        dataset,
        mode=DeploymentMode.GENERATE,
    ):

        context = self._build_release(
            dataset,
        )

        if mode == DeploymentMode.GENERATE:

            return context.manifest

        if mode in (
            DeploymentMode.DEPLOY,
            DeploymentMode.GENERATE_AND_DEPLOY,
        ):

            return self.deployment_engine.deploy(
                context.artifacts,
                context.manifest,
            )

        raise ValueError(f"Unsupported deployment mode: {mode}")

    def _build_release(
        self,
        dataset,
    ):

        metadata = self.builder.build(
            dataset,
        )

        strategy = IngestionStrategyFactory.build(
            metadata.load.mode,
        )

        pipeline = GenerationPipeline(
            strategy.generators(),
        )
        # -----------------------------------------
        # Discover Source Schema
        # -----------------------------------------

        source_schema = self.discovery.infer_dataset(
            dataset,
        )

        # -----------------------------------------
        # Discover Existing Table
        # -----------------------------------------

        target_schema = self.discovery.infer_table(
            metadata,
        )

        is_new_table = len(target_schema.columns) == 0

        # -----------------------------------------
        # Compare
        # -----------------------------------------

        differences = self.schema_comparator.compare(
            source_schema,
            target_schema,
        )

        # -----------------------------------------
        # Build Evolution Plan
        # -----------------------------------------

        plans = self.evolution_planner.build(
            differences,
        )

        # -----------------------------------------
        # Generate Evolution SQL
        # -----------------------------------------

        if not is_new_table:

            evolution_artifacts = self.evolution_generator.generate(
                metadata,
                plans,
            )

        else:

            evolution_artifacts = []

        # -----------------------------------------
        # Generate Standard SQL
        # -----------------------------------------

        artifacts = pipeline.run(
            metadata,
            source_schema,
        )

        # -----------------------------------------
        # Merge
        # -----------------------------------------

        all_artifacts = evolution_artifacts + artifacts

        context = ReleaseContext(
            metadata=metadata,
        )

        context.source_schema = source_schema

        context.target_schema = target_schema

        context.differences = differences

        context.evolution_plan = plans

        context.artifacts = all_artifacts

        context = self.orchestrator.generate(
            context,
        )

        return context
