from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_data import EventData, EventDataDict


class DataEventRescheduledRequest(SdkBaseModel):
    object_: EventData = Field(alias="object")
    """The Event, in the same shape as an item of GET /events."""

    reschedule_count: Optional[int] = UNSET
    """How many times it has been rescheduled."""


class DataEventRescheduledRequestDict(TypedDict):
    object_: EventDataDict
    reschedule_count: NotRequired[int]
