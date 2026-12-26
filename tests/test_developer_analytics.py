
import polars as pl
import pytest

from src.analytics.developer_analytics import (
    generate_developer_summary,
)


def sample_activity_data():
    return pl.DataFrame(
        {
            "event_id": ["E1", "E2", "E3", "E4"],
            "developer_id": ["DEV1", "DEV1", "DEV2", "DEV2"],
            "tool_name": ["VS Code", "GitHub", "VS Code", "Jira"],
            "event_type": ["coding", "commit", "coding", "task"],
            "event_time": [
                "2026-12-26T10:00:00Z",
                "2026-12-26T10:10:00Z",
                "2026-12-26T11:00:00Z",
                "2026-12-26T11:15:00Z",
            ],
            "duration_seconds": [300.0, 600.0, 400.0, 800.0],
            "project_id": ["P1", "P1", "P2", "P3"],
        }
    )


def test_generate_developer_summary():
    df = sample_activity_data()

    result = generate_developer_summary(df)

    assert result.height == 2

    dev1 = result.filter(
        pl.col("developer_id") == "DEV1"
    )

    assert dev1["total_events"][0] == 2
    assert dev1["total_duration_seconds"][0] == 900.0
    assert dev1["average_duration_seconds"][0] == 450.0
    assert dev1["unique_tools"][0] == 2
    assert dev1["unique_projects"][0] == 1


def test_summary_for_multiple_developers():
    result = generate_developer_summary(sample_activity_data())

    assert result["developer_id"].to_list() == ["DEV1", "DEV2"]


def test_empty_dataframe_returns_empty_summary():
    df = sample_activity_data().head(0)

    result = generate_developer_summary(df)

    assert result.is_empty()
    assert "total_events" in result.columns


def test_missing_column_raises_error():
    df = sample_activity_data().drop("tool_name")

    with pytest.raises(ValueError, match="Missing required columns"):
        generate_developer_summary(df)
