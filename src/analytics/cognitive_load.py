import polars as pl


REQUIRED_COLUMNS = [
    "developer_id",
    "event_time",
    "duration_seconds",
    "tool_name",
]

DEFAULT_INACTIVITY_THRESHOLD_SECONDS = 900
SHORT_SESSION_THRESHOLD_SECONDS = 600


def generate_cognitive_load_summary(
    df: pl.DataFrame,
    inactivity_threshold_seconds: int = DEFAULT_INACTIVITY_THRESHOLD_SECONDS,
) -> pl.DataFrame:
    """
    Generate estimated workflow-load indicators for each developer.

    The score is a heuristic based on activity intensity,
    context switching, and task fragmentation.

    It does not measure actual psychological cognitive load.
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
            "Inactivity threshold cannot be negative"
        )

    output_schema = {
        "developer_id": pl.String,
        "total_events": pl.UInt32,
        "active_duration_seconds": pl.Float64,
        "observation_duration_seconds": pl.Float64,
        "activity_intensity": pl.Float64,
        "tool_switches": pl.UInt32,
        "switch_rate": pl.Float64,
        "unique_tools": pl.UInt32,
        "total_sessions": pl.UInt32,
        "short_sessions": pl.UInt32,
        "fragmentation_rate": pl.Float64,
        "estimated_load_score": pl.Float64,
    }

    if df.is_empty():
        return pl.DataFrame(schema=output_schema)

    data = df.with_columns(
        pl.col("event_time")
        .cast(pl.String)
        .str.to_datetime(strict=False, time_zone="UTC"),

        pl.col("duration_seconds")
        .cast(pl.Float64)
        .fill_null(0.0),

        pl.col("tool_name").cast(pl.String),
        pl.col("developer_id").cast(pl.String),
    ).drop_nulls(
        ["developer_id", "event_time", "tool_name"]
    )

    if data.is_empty():
        return pl.DataFrame(schema=output_schema)

    results = []

    for developer_id in data["developer_id"].unique().to_list():

        developer_data = (
            data.filter(
                pl.col("developer_id") == developer_id
            )
            .sort("event_time")
        )

        total_events = developer_data.height

        durations = developer_data[
            "duration_seconds"
        ].to_list()

        tools = developer_data["tool_name"].to_list()

        event_times = developer_data[
            "event_time"
        ].to_list()

        active_duration = sum(durations)

        unique_tools = len(set(tools))

        # Calculate consecutive tool changes.
        tool_switches = sum(
            1
            for i in range(1, total_events)
            if tools[i] != tools[i - 1]
        )

        switch_rate = (
            tool_switches / (total_events - 1)
            if total_events > 1
            else 0.0
        )

        # Identify work sessions.
        sessions = []
        current_session = [0]

        for i in range(1, total_events):

            previous_end = (
                event_times[i - 1]
                + __import__("datetime").timedelta(
                    seconds=durations[i - 1]
                )
            )

            inactivity_gap = (
                event_times[i] - previous_end
            ).total_seconds()

            if inactivity_gap > inactivity_threshold_seconds:
                sessions.append(current_session)
                current_session = [i]
            else:
                current_session.append(i)

        sessions.append(current_session)

        total_sessions = len(sessions)

        short_sessions = 0

        for session in sessions:

            session_start = event_times[session[0]]

            session_end = max(
                event_times[index]
                + __import__("datetime").timedelta(
                    seconds=durations[index]
                )
                for index in session
            )

            session_duration = (
                session_end - session_start
            ).total_seconds()

            if session_duration < SHORT_SESSION_THRESHOLD_SECONDS:
                short_sessions += 1

        fragmentation_rate = (
            short_sessions / total_sessions
            if total_sessions > 0
            else 0.0
        )

        # Calculate observation window.
        observation_start = min(event_times)

        observation_end = max(
            event_times[i]
            + __import__("datetime").timedelta(
                seconds=durations[i]
            )
            for i in range(total_events)
        )

        observation_duration = max(
            (observation_end - observation_start).total_seconds(),
            0.0,
        )

        activity_intensity = (
            min(active_duration / observation_duration, 1.0)
            if observation_duration > 0
            else 0.0
        )

        # Transparent heuristic score (0–100).
        estimated_load_score = (
            activity_intensity * 35
            + switch_rate * 35
            + fragmentation_rate * 30
        )

        results.append({
            "developer_id": developer_id,
            "total_events": total_events,
            "active_duration_seconds": active_duration,
            "observation_duration_seconds": observation_duration,
            "activity_intensity": activity_intensity,
            "tool_switches": tool_switches,
            "switch_rate": switch_rate,
            "unique_tools": unique_tools,
            "total_sessions": total_sessions,
            "short_sessions": short_sessions,
            "fragmentation_rate": fragmentation_rate,
            "estimated_load_score": estimated_load_score,
        })

    return pl.DataFrame(
        results,
        schema=output_schema,
    ).sort("developer_id")