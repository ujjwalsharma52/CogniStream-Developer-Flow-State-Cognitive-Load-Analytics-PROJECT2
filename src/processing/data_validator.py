import polars as pl


def validate_activity_events(df: pl.DataFrame) -> dict:
    """Validate developer activity event records."""

    required_columns = [
        "event_id",
        "developer_id",
        "tool_name",
        "event_type",
        "event_time",
        "duration_seconds",
        "project_id",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    total_records = df.height

    invalid_records = df.filter(
        pl.col("event_id").is_null()
        | (pl.col("event_id").str.strip_chars() == "")
        | pl.col("developer_id").is_null()
        | (pl.col("developer_id").str.strip_chars() == "")
        | pl.col("tool_name").is_null()
        | (pl.col("tool_name").str.strip_chars() == "")
        | pl.col("event_type").is_null()
        | (pl.col("event_type").str.strip_chars() == "")
        | pl.col("event_time").is_null()
        | pl.col("project_id").is_null()
        | (pl.col("project_id").str.strip_chars() == "")
        | (
            pl.col("duration_seconds").is_not_null()
            & (pl.col("duration_seconds") < 0)
        )
    )

    invalid_count = invalid_records.height

    return {
        "total_records": total_records,
        "valid_records": total_records - invalid_count,
        "invalid_records": invalid_count,
        "validation_status": (
            "PASSED" if invalid_count == 0 else "FAILED"
        ),
    }