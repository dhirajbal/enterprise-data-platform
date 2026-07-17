# Enterprise Data Platform

A production-grade, metadata-driven data engineering platform demonstrating modern medallion architecture implementation using Docker, Apache Airflow, Snowflake, AWS S3, and dbt.

---

## 🏗️ Architecture Overview

This platform implements a robust data lakehouse pattern utilizing Snowflake and AWS S3 as the data warehouse and lake layers, organized using the Medallion Architecture:

```mermaid
graph TD
    subgraph Source & Local
        DG[Mock Data Generator] -->|Local Parquet| LF[data/raw/...]
    end

    subgraph AWS Cloud
        LF -->|Ingestion Uploader| S3[AWS S3 Landing Zone]
    end

    subgraph Snowflake Warehouse
        S3 -->|Snowpipe Auto-Ingest| BRONZE[Bronze Layer - Raw ODS]
        BRONZE -->|Snowflake Streams & Tasks| SILVER[Silver Layer - SCD1/SCD2 Merges]
        SILVER -->|dbt Transformations & Tests| GOLD[Gold Layer - Star Schema Marts]
    end

    subgraph Apache Airflow Orchestration
        DAG1[daily_ingestion DAG] -->|Orchestrates| LF
        DAG1 -->|Monitors| SPS[Snowpipe Sensor]
        DAG1 -->|Triggers| DAG2[enterprise_dbt DAG]
        DAG2 -->|Executes Cosmos Tasks| GOLD
    end
```

---

## 🛠️ Technology Stack

*   **Orchestration:** [Apache Airflow](https://airflow.apache.org/) (running CeleryExecutor on Docker Compose)
*   **Storage & Lakehouse:** [AWS S3](https://aws.amazon.com/s3/) (Landing Zone) & [Snowflake](https://www.snowflake.com/) (Bronze/Silver/Gold layers)
*   **Transformations:** [dbt Core](https://www.getdbt.com/) with `dbt-snowflake`
*   **DAG Integration:** [Astronomer Cosmos](https://astronomer.github.io/astronomer-cosmos/) (executing dbt models dynamically as Airflow tasks)
*   **Infrastructure & Deployment:** [Docker](https://www.docker.com/) (Service orchestration)
*   **Languages & Utilities:** Python 3.12, PyYAML, Pandas, PyArrow, Boto3, Faker, Jinja2

---

## 📂 Repository Structure

```text
enterprise-data-platform/
├── .github/                  # CI/CD Workflows
├── airflow/                   # Airflow configurations, DAGs, and modules
│   ├── config/               # Airflow configurations
│   ├── dags/                 # Orchestration pipelines (daily_ingestion, enterprise_dbt)
│   ├── dbt_cosmos/           # Custom Astronomer Cosmos operator and execution configs
│   ├── factories/            # Factories for dynamic task and sensor generation
│   ├── hooks/                # Custom Airflow hooks
│   ├── notifications/        # SLA and DAG success/failure callback handlers
│   ├── operators/            # Custom Airflow operators
│   └── sensors/              # Custom sensors (e.g. Snowpipe ingestion monitors)
├── configs/                  # Pipeline metadata and dbt environment configurations
│   ├── datasets/             # Metadata configs (YAML) defining Bronze/Silver pipelines
│   └── dbt/                  # dbt configuration environment variables & profiles
├── data/                     # Local partition data storage (ignored by git)
├── dbt_project/              # dbt project configurations, models, seeds, and macros
│   ├── models/               # Medallion layers (Landing, Staging, Core, Dimensions, Facts, Marts)
│   └── snapshots/            # dbt history-tracking snapshots
├── docker/                   # Dockerfiles for custom Airflow & dbt service environments
├── ingestion/                # Local source data discovery & S3 upload utilities
├── ingestion_framework/      # Metadata-driven Snowflake deployment and evolution framework
│   ├── builders/             # Metadata mapping builders
│   ├── clients/              # Snowflake & S3 wrappers
│   ├── deployment/           # Releases engines and schema-evolution executors
│   ├── discovery/            # S3 and Snowflake schema inference
│   ├── generators/           # Jinja SQL builders (Table, Stage, Stream, Pipe, Tasks)
│   ├── manifest/             # Manifest writers and tracking
│   ├── schema_evolution/     # Schema differences and evolution planners
│   └── templates/            # Jinja2 SQL DDL & DML templates (Bronze & Silver)
├── scripts/                  # Synthetic mock data generators
├── snowflake/                # Bootstrap setup files for database/role bootstrapping
└── tests/                    # Comprehensive Pytest suite for framework validation
```

---

## ⚙️ Core Components

### 1. Metadata-Driven Ingestion Framework (`ingestion_framework/`)
Rather than writing boilerplate SQL DDL for every new source table, this framework generates staging areas dynamically from YAML definitions in `configs/datasets/`.
*   **Schema Discovery & Inference:** Reads Parquet file schema metadata directly from S3, maps types to Snowflake equivalents, and infers Snowflake table models dynamically.
*   **Schema Evolution Engine:** Detects column differences (new columns, missing fields) between source Parquet schemas and existing Snowflake tables, generating `ALTER TABLE` statements automatically.
*   **Automatic DDL Generation:** Generates Snowflake File Formats, external Stages, Tables, Streams, Pipes, and Tasks via Jinja templates.
*   **Medallion silver merges:** Incorporates declarative merging strategies (SCD Type 1 & Type 2) using streams, tasks, and watermarking configurations.

### 2. Mock Data Simulation (`scripts/`)
Contains simulation engines to generate date-wise partitioned data simulating active retail transactions:
*   Generates consistent `customer`, `product`, `order`, and `order_item` records.
*   Partitions target files to local paths (`data/raw/<dataset>/YYYY/MM/DD/`).
*   Runs incrementally to simulate daily data arrival patterns.

### 3. Orchestration Pipelines (`airflow/dags/`)
*   **`daily_ingestion.py`**:
    1.  Scans local partition folders using `ingestion.discovery`.
    2.  Uploads files to S3 landing prefixes (`landing/<dataset>/`).
    3.  Leverages a custom asynchronous `SnowpipeSensor` to monitor Snowpipe ingest queues, pausing DAG execution until all files are successfully copied.
    4.  Triggers the downstream `enterprise_dbt` transformation pipeline.
*   **`enterprise_dbt.py`**:
    1.  Uses Astronomer Cosmos to compile the dbt project directly.
    2.  Executes snapshots, run steps, and data quality tests grouped naturally as Airflow task blocks.

---

## 🚀 Setup & Execution Guide

### Prerequisite Checklist
1.  **Docker Desktop** (minimum 4GB memory allocated)
2.  **AWS Account** (S3 Bucket & IAM user credentials with S3 access)
3.  **Snowflake Account** (With permissions to set up databases, warehouses, and storage integrations)

### Step 1: Clone and Configure Environment
1.  Copy the environment template:
    ```bash
    cp .env.example .env
    ```
2.  Fill in the credentials in `.env` with your AWS and Snowflake coordinates.
    > [!IMPORTANT]
    > Ensure that your Snowflake role has access to the configured `STORAGE_INTEGRATION` corresponding to your S3 bucket.

### Step 2: Spin Up Infrastructure
Start the Apache Airflow environment using Docker Compose:
```bash
docker compose up -d
```
Verify all containers (webserver, scheduler, postgres, redis, worker) are running:
```bash
docker compose ps
```
You can access the Airflow UI at `http://localhost:8080` (default login: `admin`/`admin` or configured in `.env`).

### Step 3: Run the Schema & Infrastructure Builder
Run the deployment driver to compile the configuration YAMLs into Snowflake objects and apply them:
```bash
# Executing deployment driver from within the Airflow webserver container
docker compose exec airflow-webserver python /opt/airflow/ingestion_framework/deployment/deployment_driver.py
```
This automatically inspects datasets under `configs/datasets/` and provisions target schemas, tables, stages, and pipes.

### Step 4: Generate Synthetic Transactions
Generate historical and daily simulation data locally:
```bash
docker compose exec airflow-webserver python /opt/airflow/scripts/generate_data_v2.py
```

### Step 5: Test Execution
To run the automated test suite locally:
```bash
# Install test requirements if running outside Docker
pip install pytest pytest-mock
pytest tests/
```

---

## 🔍 Medallion Data flow Configurations

To add a new dataset to the platform, simply add a new YAML configuration under `configs/datasets/<dataset_name>.yml`. Here is an example schema configuration:

```yaml
dataset: customers
layer: bronze

source:
  type: s3
  bucket: enterprise-data-platform-dev
  path: landing/customers/
  stage_name: RAW_STAGE
  storage_integration: S3_INT_ENTERPRISE_PLATFORM

target:
  database: RETAIL_DB
  schema: BRONZE
  table_name: CUSTOMERS
  pipe_name: CUSTOMERS_PIPE

file_format:
  name: PARQUET_FORMAT
  type: PARQUET

load:
  warehouse: COMPUTE_WH
  schedule: "USING CRON 0 * * * * UTC"
  mode: COPY # or AUTO_INGEST
  auto_ingest: true

silver:
  enabled: true
  database: RETAIL_DB
  schema: SILVER
  table_name: CUSTOMERS
  stream_name: CUSTOMERS_STREAM
  load_type: INCREMENTAL
  merge:
    keys:
      - CUSTOMER_ID
    strategy: SCD1
```