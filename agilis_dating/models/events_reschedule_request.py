from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class EventsRescheduleRequest(SdkBaseModel):
    starts_at: RFC3339DateTime
    """ISO 8601, UTC only. In the future, no more than 5 years ahead."""

    ends_at: RFC3339DateTime
    """ISO 8601, UTC only. After ``starts_at``."""


class EventsRescheduleRequestDict(TypedDict):
    starts_at: RFC3339DateTime
    ends_at: RFC3339DateTime
