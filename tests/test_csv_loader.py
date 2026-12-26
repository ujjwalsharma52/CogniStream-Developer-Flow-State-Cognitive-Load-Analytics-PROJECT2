
from pathlib import Path

import polars as pl
import pytest

from src.ingestion.csv_loader import load_activity_events


def test_load_valid_csv():
    df = load_activity_events("data/activity_events.csv")

    assert isinstance(df, pl.DataFrame)
    assert df.height == 10
    assert "event_id" in df.columns
    assert "developer_id" in df.columns


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_activity_events("data/nonexistent.csv")


def test_missing_required_columns(tmp_path: Path):
    invalid_file = tmp_path / "invalid.csv"

    invalid_file.write_text(
        "event_id,developer_id\nEVT001,DEV001\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Missing required columns"):
        load_activity_events(invalid_file)
