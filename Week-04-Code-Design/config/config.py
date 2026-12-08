
from pathlib import Path

# Project directories
PROJECT_DIR = Path(__file__).resolve().parent.parent
CLE_DIR = PROJECT_DIR.parent

# Dataset paths
INPUT_FILE = (
    CLE_DIR
    / "Week-02-Python"
    / "data"
    / "raw"
    / "yellow_tripdata_sample.csv"
)

OUTPUT_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "yellow_tripdata_cleaned.parquet"
)

# API settings
API_URL = "https://jsonplaceholder.typicode.com/posts"

# Logging settings
LOG_LEVEL = "INFO"
