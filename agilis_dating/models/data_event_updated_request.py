from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_data import EventData, EventDataDict


class DataEventUpdatedRequest(SdkBaseModel):
    object_: EventData = Field(alias="object")
    """The Event, in the same shape as an item of GET /events."""

    changed_fields: Optional[list[str]] = UNSET
    """The fields that changed."""


class DataEventUpdatedRequestDict(TypedDict):
    object_: EventDataDict
    changed_fields: NotRequired[list[str]]
