from pathlib import Path

import yaml


CONFIG_PATH = Path(__file__).parent.parent / "configs" / "datasets"


def load_metadata(dataset):

    file = CONFIG_PATH / f"{dataset}.yml"

    with open(file) as f:

        return yaml.safe_load(f)
