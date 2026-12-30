
import polars as pl
import pytest

from src.analytics.context_switching import (
    generate_context_switch_summary,
)


def sample_events():
    return pl.DataFrame({
        "developer_id": ["dev1", "dev1", "dev1", "dev1", "dev2", "dev2"],
        "tool_name": ["VS Code", "VS Code", "GitHub", "Slack", "VS Code", "GitHub"],
        "event_time": [
            "2026-12-30 09:00:00",
            "2026-12-30 09:05:00",
            "2026-12-30 09:10:00",
            "2026-12-30 09:15:00",
            "2026-12-30 10:00:00",
            "2026-12-30 10:05:00",
        ],
    }).with_columns(
        pl.col("event_time").str.to_datetime()
    )


def test_context_switch_count():
    result = generate_context_switch_summary(sample_events())

    dev1 = result.filter(
        pl.col("developer_id") == "dev1"
    )

    assert dev1["tool_switches"][0] == 2
    assert dev1["total_events"][0] == 4
    assert dev1["unique_tools"][0] == 3


def test_multiple_developers():
    result = generate_context_switch_summary(sample_events())

    assert result.height == 2

    dev2 = result.filter(
        pl.col("developer_id") == "dev2"
    )

    assert dev2["tool_switches"][0] == 1


def test_empty_dataframe():
    empty_df = pl.DataFrame({
        "developer_id": [],
        "tool_name": [],
        "event_time": [],
    })

    result = generate_context_switch_summary(empty_df)

    assert result.is_empty()
    assert "tool_switches" in result.columns


def test_missing_required_columns():
    invalid_df = pl.DataFrame({
        "developer_id": ["dev1"],
        "tool_name": ["VS Code"],
    })

    with pytest.raises(ValueError, match="Missing required columns"):
        generate_context_switch_summary(invalid_df)
