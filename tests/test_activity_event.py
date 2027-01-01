
from datetime import datetime, timezone

import pytest
from pydantic import ValidationError

from src.models.activity_event import ActivityEvent


def test_activity_event_creation():
    event = ActivityEvent(
        event_id="EVT001",
        developer_id="DEV001",
        tool_name="VS Code",
        event_type="coding",
        event_time=datetime.now(timezone.utc),
        duration_seconds=300,
        project_id="CogniStream",
    )

    assert event.event_id == "EVT001"
    assert event.tool_name == "VS Code"
    assert event.duration_seconds == 300


def test_negative_duration_is_rejected():
    with pytest.raises(ValidationError):
        ActivityEvent(
            event_id="EVT002",
            developer_id="DEV001",
            tool_name="VS Code",
            event_type="coding",
            event_time=datetime.now(timezone.utc),
            duration_seconds=-10,
        )


def test_missing_event_id_is_rejected():
    with pytest.raises(ValidationError):
        ActivityEvent(
            developer_id="DEV001",
            tool_name="VS Code",
            event_type="coding",
            event_time=datetime.now(timezone.utc),
        )
