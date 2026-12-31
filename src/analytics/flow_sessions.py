
import polars as pl


REQUIRED_COLUMNS = [
    "developer_id",
    "event_time",
    "duration_seconds",
    "tool_name",
]


DEFAULT_INACTIVITY_THRESHOLD_SECONDS = 900


def generate_flow_session_summary(
    df: pl.DataFrame,
    inactivity_threshold_seconds: int = DEFAULT_INACTIVITY_THRESHOLD_SECONDS,
) -> pl.DataFrame:
    """
    Identify estimated developer work sessions using activity timestamps.

    A new session starts when the inactivity gap between the
    previous event's end and the next event's start exceeds
    the configured threshold.

    These sessions are workflow indicators, not proof of
    a developer's actual psychological flow state.
    """

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if inactivity_threshold_seconds < 0:
        raise ValueError(
            "Inactivity threshold cannot be negative."
        )

    if df.is_empty():
        return pl.DataFrame(
            schema={
                "developer_id": pl.String,
                "session_number": pl.UInt32,
                "session_start": pl.Datetime,
                "session_end": pl.Datetime,
                "session_duration_seconds": pl.Float64,
                "active_duration_seconds": pl.Float64,
                "total_events": pl.UInt32,
                "unique_tools": pl.UInt32,
            }
        )

    ordered_df = (
        df.with_columns(
            pl.col("duration_seconds")
            .fill_null(0)
            .cast(pl.Float64)
        )
        .sort(["developer_id", "event_time"])
    )

    ordered_df = ordered_df.with_columns(
        pl.col("event_time")
        .shift(1)
        .over("developer_id")
        .alias("previous_event_time"),

        pl.col("duration_seconds")
        .shift(1)
        .over("developer_id")
        .fill_null(0)
        .alias("previous_duration"),
    )

    ordered_df = ordered_df.with_columns(
        (
            pl.col("event_time")
            - pl.col("previous_event_time")
        )
        .dt.total_seconds()
        .alias("time_difference_seconds")
    )

    ordered_df = ordered_df.with_columns(
        (
            pl.col("previous_event_time").is_null()
            |
            (
                pl.col("time_difference_seconds")
                - pl.col("previous_duration")
                > inactivity_threshold_seconds
            )
        )
        .cast(pl.UInt32)
        .alias("new_session")
    )

    ordered_df = ordered_df.with_columns(
        pl.col("new_session")
        .cum_sum()
        .over("developer_id")
        .alias("session_number")
    )

    ordered_df = ordered_df.with_columns(
        (
            pl.col("event_time")
            + pl.duration(
                seconds=pl.col("duration_seconds")
            )
        ).alias("event_end")
    )

    summary = (
        ordered_df
        .group_by(["developer_id", "session_number"])
        .agg(
            pl.col("event_time")
            .min()
            .alias("session_start"),

            pl.col("event_end")
            .max()
            .alias("session_end"),

            pl.col("duration_seconds")
            .sum()
            .alias("active_duration_seconds"),

            pl.len()
            .alias("total_events"),

            pl.col("tool_name")
            .n_unique()
            .alias("unique_tools"),
        )
        .with_columns(
            (
                pl.col("session_end")
                - pl.col("session_start")
            )
            .dt.total_seconds()
            .cast(pl.Float64)
            .alias("session_duration_seconds")
        )
        .sort(["developer_id", "session_number"])
    )

    return summary
