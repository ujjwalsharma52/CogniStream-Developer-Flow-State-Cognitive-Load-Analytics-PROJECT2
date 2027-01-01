
from datetime import datetime, timezone
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class ActivityEvent(BaseModel):
    """Represents an individual developer activity event."""

    model_config = ConfigDict(extra="forbid")

    event_id: str = Field(min_length=1)
    developer_id: str = Field(min_length=1)
    tool_name: str = Field(min_length=1)
    event_type: str = Field(min_length=1)

    event_time: datetime
    duration_seconds: Optional[float] = Field(default=None, ge=0)

    project_id: Optional[str] = None

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
