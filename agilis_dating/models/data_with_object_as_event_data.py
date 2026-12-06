from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .event_data import EventData, EventDataDict


class DataWithObjectAsEventData(SdkBaseModel):
    object_: EventData = Field(alias="object")
    """The Event, in the same shape as an item of GET /events."""


class DataWithObjectAsEventDataDict(TypedDict):
    object_: EventDataDict
