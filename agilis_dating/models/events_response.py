from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .category import Category, CategoryDict


class EventsResponse(SdkBaseModel):
    return_code: Optional[str] = UNSET
    event_id: Optional[int] = UNSET
    status: Optional[str] = UNSET
    payment_url: Optional[Any] = UNSET
    """Can be null."""

    amount_charged: Optional[int] = UNSET
    currency: Optional[str] = UNSET
    category: Optional[Category] = UNSET
    """An Offer category, or an Event category."""


class EventsResponseDict(TypedDict):
    return_code: NotRequired[str]
    event_id: NotRequired[int]
    status: NotRequired[str]
    payment_url: NotRequired[Any]
    amount_charged: NotRequired[int]
    currency: NotRequired[str]
    category: NotRequired[CategoryDict]
