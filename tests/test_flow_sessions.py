
import polars as pl
import pytest

from src.analytics.flow_sessions import (
    generate_flow_session_summary,
)


def sample_events():
    return pl.DataFrame({
        "developer_id": [
            "DEV001", "DEV001", "DEV001",
            "DEV002", "DEV002",
        ],
        "tool_name": [
            "VS Code", "GitHub", "Slack",
            "VS Code", "GitHub",
        ],
        "event_time": [
            "2026-12-31 09:00:00",
            "2026-12-31 09:15:00",
            "2026-12-31 10:00:00",
            "2026-12-31 09:00:00",
            "2026-12-31 09:10:00",
        ],
        "duration_seconds": [
            600, 600, 600, 300, 300,
        ],
    }).with_columns(
        pl.col("event_time").str.to_datetime()
    )


def test_flow_session_detection():
    result = generate_flow_session_summary(sample_events())

    dev1 = result.filter(
        pl.col("developer_id") == "DEV001"
    )

    assert dev1.height == 2
    assert dev1["total_events"].to_list() == [2, 1]
    assert dev1["active_duration_seconds"].to_list() == [
        1200.0, 600.0
    ]


def test_multiple_developers():
    result = generate_flow_session_summary(sample_events())

    dev1 = result.filter(
        pl.col("developer_id") == "DEV001"
    )

    dev2 = result.filter(
        pl.col("developer_id") == "DEV002"
    )

    assert dev1.height == 2
    assert dev2.height == 1
    assert dev2["total_events"][0] == 2


def test_empty_dataframe():
    empty_df = pl.DataFrame({
        "developer_id": [],
        "event_time": [],
        "duration_seconds": [],
        "tool_name": [],
    })

    result = generate_flow_session_summary(empty_df)

    assert result.is_empty()
    assert "session_duration_seconds" in result.columns


def test_missing_required_columns():
    invalid_df = pl.DataFrame({
        "developer_id": ["DEV001"],
        "tool_name": ["VS Code"],
    })

    with pytest.raises(
        ValueError,
        match="Missing required columns"
    ):
        generate_flow_session_summary(invalid_df)


def test_custom_inactivity_threshold():
    result = generate_flow_session_summary(
        sample_events(),
        inactivity_threshold_seconds=299,
    )

    dev2 = result.filter(
        pl.col("developer_id") == "DEV002"
    )

    assert dev2.height == 2


def test_negative_inactivity_threshold():
    with pytest.raises(
        ValueError,
        match="Inactivity threshold cannot be negative"
    ):
        generate_flow_session_summary(
            sample_events(),
            inactivity_threshold_seconds=-1,
        )
