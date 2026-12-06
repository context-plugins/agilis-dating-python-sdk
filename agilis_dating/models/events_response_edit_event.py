from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .category import Category, CategoryDict


class EventsResponseEditEvent(SdkBaseModel):
    return_code: Optional[str] = UNSET
    message: Optional[str] = UNSET
    event_id: Optional[int] = UNSET
    status: Optional[str] = UNSET
    category: Optional[Category] = UNSET
    """An Offer category, or an Event category."""

    changed_fields: Optional[list[str]] = UNSET
    image: Optional[str] = UNSET
    image_large: Optional[str] = UNSET
    venue_changed: Optional[bool] = UNSET


class EventsResponseEditEventDict(TypedDict):
    return_code: NotRequired[str]
    message: NotRequired[str]
    event_id: NotRequired[int]
    status: NotRequired[str]
    category: NotRequired[CategoryDict]
    changed_fields: NotRequired[list[str]]
    image: NotRequired[str]
    image_large: NotRequired[str]
    venue_changed: NotRequired[bool]
