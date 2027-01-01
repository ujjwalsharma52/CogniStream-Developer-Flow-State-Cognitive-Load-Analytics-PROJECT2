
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


def clean_activity_events(df: pl.DataFrame) -> pl.DataFrame:
    """Clean and validate developer activity events."""

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    cleaned_df = (
        df
        .with_columns(
            pl.col("event_time")
            .str.to_datetime(
                format="%Y-%m-%dT%H:%M:%SZ",
                time_zone="UTC",
                strict=False,
            )
        )
        .with_columns(
            pl.col("duration_seconds").cast(pl.Float64, strict=False)
        )
        .drop_nulls(
            subset=[
                "event_id",
                "developer_id",
                "tool_name",
                "event_type",
                "event_time",
                "project_id",
            ]
        )
        .filter(
            (pl.col("event_id").str.strip_chars() != "")
            & (pl.col("developer_id").str.strip_chars() != "")
            & (pl.col("tool_name").str.strip_chars() != "")
            & (pl.col("event_type").str.strip_chars() != "")
            & (pl.col("project_id").str.strip_chars() != "")
        )
        .filter(
            pl.col("duration_seconds").is_null()
            | (pl.col("duration_seconds") >= 0)
        )
        .unique(subset=["event_id"], keep="first")
        .sort(["developer_id", "event_time"])
    )

    return cleaned_df
