
import polars as pl
import pytest

from src.analytics.cognitive_load import (
    generate_cognitive_load_summary,
)


def sample_activity_data():
    return pl.DataFrame(
        {
            "developer_id": ["DEV1", "DEV1", "DEV1", "DEV2"],
            "tool_name": [
                "VS Code",
                "GitHub",
                "VS Code",
                "Jira",
            ],
            "event_time": [
                "2026-12-26T10:00:00Z",
                "2026-12-26T10:05:00Z",
                "2026-12-26T10:10:00Z",
                "2026-12-26T11:00:00Z",
            ],
            "duration_seconds": [
                300.0,
                300.0,
                300.0,
                400.0,
            ],
        }
    )


def test_generate_cognitive_load_summary():
    result = generate_cognitive_load_summary(
        sample_activity_data()
    )

    assert result.height == 2

    dev1 = result.filter(
        pl.col("developer_id") == "DEV1"
    )

    assert dev1["total_events"][0] == 3
    assert dev1["tool_switches"][0] == 2
    assert dev1["unique_tools"][0] == 2
    assert 0 <= dev1["estimated_load_score"][0] <= 100


def test_summary_for_multiple_developers():
    result = generate_cognitive_load_summary(
        sample_activity_data()
    )

    assert result["developer_id"].to_list() == [
        "DEV1",
        "DEV2",
    ]


def test_empty_dataframe_returns_empty_summary():
    df = sample_activity_data().head(0)

    result = generate_cognitive_load_summary(df)

    assert result.is_empty()
    assert "estimated_load_score" in result.columns


def test_missing_column_raises_error():
    df = sample_activity_data().drop("tool_name")

    with pytest.raises(
        ValueError,
        match="Missing required columns",
    ):
        generate_cognitive_load_summary(df)


def test_negative_inactivity_threshold_raises_error():
    with pytest.raises(
        ValueError,
        match="cannot be negative",
    ):
        generate_cognitive_load_summary(
            sample_activity_data(),
            inactivity_threshold_seconds=-1,
        )


def test_estimated_score_is_bounded():
    result = generate_cognitive_load_summary(
        sample_activity_data()
    )

    assert result["estimated_load_score"].min() >= 0
    assert result["estimated_load_score"].max() <= 100
