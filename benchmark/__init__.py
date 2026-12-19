import os
from pathlib import Path

# Base directory point to the main directory of the project, so all the data
# loaded from files can refer to it as a root directory

BASE_DIRECTORY = Path(__file__).parent.parent
WORKSPACE_DIR = Path(os.environ.get("BENCHMARK_WORKSPACE_DIR", str(BASE_DIRECTORY.parent)))
# Datasets are centralized under <workspace>/datasets/.
DATASETS_DIR = Path(
    os.environ.get("VECTOR_DB_BENCHMARK_DATASETS_DIR", str(WORKSPACE_DIR / "datasets"))
)
# Dataset config JSON stays in the project.
DATASETS_CONFIG_DIR = BASE_DIRECTORY / "datasets"
CODE_DIR = os.path.dirname(__file__)
ROOT_DIR = Path(os.path.dirname(CODE_DIR))
# Results are centralized under <workspace>/results/vector-db-benchmark/.
RESULTS_DIR = Path(
    os.environ.get(
        "VECTOR_DB_BENCHMARK_RESULTS_DIR",
        str(WORKSPACE_DIR / "results" / "vector-db-benchmark"),
    )
)
