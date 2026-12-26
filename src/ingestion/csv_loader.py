
from pathlib import Path

import polars as pl


REQUIRED_COLUMNS = [
    "event_id",
    "developer_id",
    "tool_name",
    "event_type",
    "event_time",
    "duration_seconds",
    "project_id",
]


def load_activity_events(file_path: str | Path) -> pl.DataFrame:
    """Load developer activity events from a CSV file."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    dataframe = pl.read_csv(path)

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in dataframe.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    return dataframe
