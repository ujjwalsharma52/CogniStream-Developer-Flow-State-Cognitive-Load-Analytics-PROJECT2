import polars as pl
import pytest

from src.processing.data_validator import validate_activity_events


def create_valid_data():
    return pl.DataFrame({
        "event_id": ["EVT001", "EVT002"],
        "developer_id": ["DEV001", "DEV002"],
        "tool_name": ["VS Code", "Slack"],
        "event_type": ["coding", "message"],
        "event_time": [
            "2026-12-22T09:00:00Z",
            "2026-12-22T09:30:00Z",
        ],
        "duration_seconds": [1200, 120],
        "project_id": ["PROJECT01", "PROJECT02"],
    })


def test_all_records_are_valid():
    df = create_valid_data()

    result = validate_activity_events(df)

    assert result["total_records"] == 2
    assert result["valid_records"] == 2
    assert result["invalid_records"] == 0
    assert result["validation_status"] == "PASSED"


def test_negative_duration_is_invalid():
    df = create_valid_data().with_columns(
        pl.when(pl.col("event_id") == "EVT002")
        .then(pl.lit(-100))
        .otherwise(pl.col("duration_seconds"))
        .alias("duration_seconds")
    )

    result = validate_activity_events(df)

    assert result["invalid_records"] == 1
    assert result["valid_records"] == 1
    assert result["validation_status"] == "FAILED"


def test_empty_required_field_is_invalid():
    df = create_valid_data().with_columns(
        pl.when(pl.col("event_id") == "EVT001")
        .then(pl.lit(""))
        .otherwise(pl.col("event_id"))
        .alias("event_id")
    )

    result = validate_activity_events(df)

    assert result["invalid_records"] == 1
    assert result["validation_status"] == "FAILED"


def test_missing_required_column():
    df = create_valid_data().drop("project_id")

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_activity_events(df)


def test_empty_dataframe():
    df = create_valid_data().head(0)

    result = validate_activity_events(df)

    assert result["total_records"] == 0
    assert result["valid_records"] == 0
    assert result["invalid_records"] == 0
    assert result["validation_status"] == "PASSED"