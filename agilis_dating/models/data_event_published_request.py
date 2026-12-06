from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_data import EventData, EventDataDict


class DataEventPublishedRequest(SdkBaseModel):
    object_: EventData = Field(alias="object")
    """The Event, in the same shape as an item of GET /events."""

    amount_charged: Optional[float] = UNSET
    """The listing fee taken from your balance (0 for a TEST event)."""

    currency: Optional[str] = UNSET
    """ISO 4217 code of the amounts, your billing currency. Example: GBP"""


class DataEventPublishedRequestDict(TypedDict):
    object_: EventDataDict
    amount_charged: NotRequired[float]
    currency: NotRequired[str]
