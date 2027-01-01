
import polars as pl
from src.analytics.flow_sessions import generate_flow_session_summary
from src.analytics.cognitive_load import generate_cognitive_load_summary

from fastapi import FastAPI, HTTPException, Query

from src.ingestion.database import get_db_connection
from src.analytics.developer_analytics import generate_developer_summary


app = FastAPI(
    title="CogniStream API",
    description="Developer Flow-State and Cognitive Load Analytics API",
    version="1.0.0",
)


@app.get("/")
def root():
    """Welcome endpoint."""
    return {
        "message": "Welcome to CogniStream API",
        "status": "running",
    }


@app.get("/api/health")
def health_check():
    """Check API and PostgreSQL database connection."""
    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()

        return {
            "api_status": "healthy",
            "database_status": "connected",
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail={
                "api_status": "unhealthy",
                "database_status": "disconnected",
            },
        )


@app.get("/api/events")
def get_activity_events(
    limit: int = Query(default=100, ge=1, le=1000)
):
    """Fetch recent developer activity events."""
    query = """
        SELECT
            event_id,
            developer_id,
            tool_name,
            event_type,
            event_time,
            duration_seconds,
            project_id
        FROM activity_events
        ORDER BY event_time DESC
        LIMIT %s
    """

    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(query, (limit,))
                rows = cursor.fetchall()
                columns = [
                    column.name for column in cursor.description
                ]
                events = [
                    dict(zip(columns, row))
                    for row in rows
                ]

        return {
            "total_events": len(events),
            "events": events,
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Unable to fetch activity events",
        )


@app.get("/api/analytics/developers")
def get_developer_analytics():
    """Generate activity analytics for each developer."""

    query = """
        SELECT
            event_id,
            developer_id,
            tool_name,
            event_type,
            event_time,
            duration_seconds,
            project_id
        FROM activity_events
    """

    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(query)
                rows = cursor.fetchall()

                columns = [
                    column.name for column in cursor.description
                ]

                events = [
                    dict(zip(columns, row))
                    for row in rows
                ]

        df = pl.DataFrame(
            events,
            schema_overrides={
                "event_id": pl.String,
                "developer_id": pl.String,
                "tool_name": pl.String,
                "event_type": pl.String,
                "project_id": pl.String,
            },
        )

        summary = generate_developer_summary(df)

        return {
            "total_developers": summary.height,
            "developers": summary.to_dicts(),
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Unable to generate developer analytics",
        )
@app.get("/api/analytics/flow-sessions")
def get_flow_session_analytics(
    inactivity_threshold_seconds: int = Query(
        default=900,
        ge=0,
        le=86400,
    )
):
    """Generate estimated work session analytics for developers."""

    query = """
        SELECT
            developer_id,
            tool_name,
            event_time,
            duration_seconds
        FROM activity_events
        ORDER BY developer_id, event_time
    """

    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(query)
                rows = cursor.fetchall()

                columns = [
                    column.name for column in cursor.description
                ]

                events = [
                    dict(zip(columns, row))
                    for row in rows
                ]

        if not events:
            return {
                "total_sessions": 0,
                "sessions": [],
            }

        df = pl.DataFrame(
            events,
            schema_overrides={
                "developer_id": pl.String,
                "tool_name": pl.String,
                "duration_seconds": pl.Float64,
            },
        )

        summary = generate_flow_session_summary(
            df,
            inactivity_threshold_seconds=inactivity_threshold_seconds,
        )

        return {
            "total_sessions": summary.height,
            "sessions": summary.to_dicts(),
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Unable to generate flow session analytics",
        )
        
    
@app.get("/api/analytics/cognitive-load")
def get_cognitive_load_analytics(
    inactivity_threshold_seconds: int = Query(
        default=900,
        ge=0,
        le=86400,
    )
):
    """Generate estimated workflow-load indicators for developers."""

    query = """
        SELECT
            developer_id,
            tool_name,
            event_time,
            duration_seconds
        FROM activity_events
        ORDER BY developer_id, event_time
    """

    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(query)
                rows = cursor.fetchall()

                columns = [
                    column.name for column in cursor.description
                ]

                events = [
                    dict(zip(columns, row))
                    for row in rows
                ]

        if not events:
            return {
                "total_developers": 0,
                "developers": [],
            }

        df = pl.DataFrame(
            events,
            schema_overrides={
                "developer_id": pl.String,
                "tool_name": pl.String,
                "duration_seconds": pl.Float64,
            },
        )

        summary = generate_cognitive_load_summary(
            df,
            inactivity_threshold_seconds=inactivity_threshold_seconds,
        )

        return {
            "total_developers": summary.height,
            "developers": summary.to_dicts(),
            "note": (
                "Estimated workflow-load indicators only; "
                "not a direct measurement of psychological "
                "cognitive load."
            ),
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Unable to generate cognitive load analytics",
        )
