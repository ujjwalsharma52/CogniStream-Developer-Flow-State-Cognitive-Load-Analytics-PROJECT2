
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


def generate_developer_summary(df: pl.DataFrame) -> pl.DataFrame:
    """
    Generate activity summary for each developer.

    Metrics:
    - Total activity events
    - Total recorded duration
    - Average event duration
    - Unique tools used
    - Unique projects worked on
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
                "total_duration_seconds": pl.Float64,
                "average_duration_seconds": pl.Float64,
                "unique_tools": pl.UInt32,
                "unique_projects": pl.UInt32,
            }
        )

    summary = (
        df.group_by("developer_id")
        .agg(
            pl.len().alias("total_events"),
            pl.col("duration_seconds")
            .sum()
            .alias("total_duration_seconds"),
            pl.col("duration_seconds")
            .mean()
            .alias("average_duration_seconds"),
            pl.col("tool_name")
            .n_unique()
            .alias("unique_tools"),
            pl.col("project_id")
            .n_unique()
            .alias("unique_projects"),
        )
        .sort("developer_id")
    )

    return summary
