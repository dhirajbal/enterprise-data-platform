from pathlib import Path
import yaml

# Try Docker path first, fall back to local development path
DOCKER_CONFIG = Path("/opt/airflow/configs/generator_config.yaml")
LOCAL_CONFIG = Path(__file__).parent.parent.parent / "configs" / "generator_config.yaml"

CONFIG_FILE = DOCKER_CONFIG if DOCKER_CONFIG.exists() else LOCAL_CONFIG


def load_config():
    """Load configuration from YAML file.

    Tries Docker path first, then falls back to local development path.
    """
    if not CONFIG_FILE.exists():
        raise FileNotFoundError(f"Configuration file not found at {CONFIG_FILE}")

    with open(CONFIG_FILE, "r") as f:
        return yaml.safe_load(f)
