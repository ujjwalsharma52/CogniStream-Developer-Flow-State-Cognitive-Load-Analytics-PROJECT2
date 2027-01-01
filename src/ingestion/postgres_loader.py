from src.ingestion.database import get_db_connection


INSERT_QUERY = """
    INSERT INTO activity_events (
        event_id,
        developer_id,
        tool_name,
        event_type,
        event_time,
        duration_seconds,
        project_id
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    ON CONFLICT (event_id) DO NOTHING
"""


def insert_activity_events(df) -> int:
    """Insert cleaned activity events into PostgreSQL."""

    inserted_count = 0

    with get_db_connection() as connection:
        with connection.cursor() as cursor:

            for row in df.iter_rows(named=True):
                cursor.execute(
                    INSERT_QUERY,
                    (
                        row["event_id"],
                        row["developer_id"],
                        row["tool_name"],
                        row["event_type"],
                        row["event_time"],
                        row["duration_seconds"],
                        row["project_id"],
                    ),
                )

                inserted_count += cursor.rowcount

    return inserted_count
