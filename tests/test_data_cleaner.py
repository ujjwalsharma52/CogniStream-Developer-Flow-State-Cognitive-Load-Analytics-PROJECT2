import polars as pl
import pytest

from src.processing.data_cleaner import clean_activity_events


def create_sample_data():
    return pl.DataFrame({
        "event_id": ["EVT001", "EVT002", "EVT003"],
        "developer_id": ["DEV001", "DEV001", "DEV002"],
        "tool_name": ["VS Code", "Slack", "GitHub"],
        "event_type": ["coding", "message", "commit"],
        "event_time": [
            "2026-12-22T09:00:00Z",
            "2026-12-22T09:30:00Z",
            "2026-12-22T09:15:00Z",
        ],
        "duration_seconds": [1200, 120, 180],
        "project_id": ["PROJECT01", "PROJECT01", "PROJECT02"],
    })


def test_clean_valid_data():
    df = create_sample_data()

    cleaned_df = clean_activity_events(df)

    assert cleaned_df.height == 3
    assert cleaned_df["event_id"].n_unique() == 3


def test_remove_duplicate_events():
    df = pl.concat([
        create_sample_data(),
        create_sample_data().head(1),
    ])

    cleaned_df = clean_activity_events(df)

    assert cleaned_df.height == 3


def test_remove_negative_duration():
    df = create_sample_data().with_columns(
        pl.when(pl.col("event_id") == "EVT002")
        .then(pl.lit(-100))
        .otherwise(pl.col("duration_seconds"))
        .alias("duration_seconds")
    )

    cleaned_df = clean_activity_events(df)

    assert cleaned_df.height == 2


def test_sort_events_by_developer_and_time():
    df = create_sample_data()

    cleaned_df = clean_activity_events(df)

    dev001_events = cleaned_df.filter(
        pl.col("developer_id") == "DEV001"
    )

    assert dev001_events["event_time"].is_sorted()


def test_missing_required_column():
    df = create_sample_data().drop("project_id")

    with pytest.raises(ValueError, match="Missing required columns"):
        clean_activity_events(df)