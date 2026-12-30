
import polars as pl


REQUIRED_COLUMNS = [
    "developer_id",
    "tool_name",
    "event_time",
]


def generate_context_switch_summary(df: pl.DataFrame) -> pl.DataFrame:
    """
    Estimate developer context switching from consecutive tool changes.

    A context switch is counted when a developer changes from
    one tool to another in chronological event order.
    """

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if df.is_empty():
        return pl.DataFrame(
            schema={
                "developer_id": pl.String,
                "total_events": pl.UInt32,
                "tool_switches": pl.UInt32,
                "unique_tools": pl.UInt32,
                "switch_rate": pl.Float64,
            }
        )

    ordered_df = df.sort(
        ["developer_id", "event_time"]
    )

    summary = (
        ordered_df
        .with_columns(
            pl.col("tool_name")
            .shift(1)
            .over("developer_id")
            .alias("previous_tool")
        )
        .with_columns(
            (
                (pl.col("tool_name") != pl.col("previous_tool"))
                & pl.col("previous_tool").is_not_null()
            )
            .cast(pl.UInt32)
            .alias("is_tool_switch")
        )
        .group_by("developer_id")
        .agg(
            pl.len().alias("total_events"),
            pl.col("is_tool_switch")
            .sum()
            .alias("tool_switches"),
            pl.col("tool_name")
            .n_unique()
            .alias("unique_tools"),
        )
        .with_columns(
            (
                pl.col("tool_switches")
                / (pl.col("total_events") - 1).clip(lower_bound=1)
            )
            .alias("switch_rate")
        )
        .sort("developer_id")
    )

    return summary
