
from pathlib import Path

import pandas as pd


def read_data(file_path: str | Path) -> pd.DataFrame:
    """Read CSV, JSON or Parquet data into a DataFrame."""

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = file_path.suffix.lower()

    if extension == ".csv":
        return pd.read_csv(file_path)

    elif extension == ".json":
        return pd.read_json(file_path)

    elif extension == ".parquet":
        return pd.read_parquet(file_path)

    else:
        raise ValueError(f"Unsupported file format: {extension}")
