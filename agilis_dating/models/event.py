from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .category import Category, CategoryDict


class Event(SdkBaseModel):
    """An Event listing shown in the Events tab of the Agilis apps, in the mode of the API key that reads it."""

    event_id: Optional[int] = UNSET
    title: Optional[str] = UNSET
    description: Optional[str] = UNSET
    category: Optional[Category] = UNSET
    """An Offer category, or an Event category."""

    venue_name: Optional[str] = UNSET
    address: Optional[str] = UNSET
    city: Optional[str] = UNSET
    country_code: Optional[str] = UNSET
    latitude: Optional[float] = UNSET
    longitude: Optional[float] = UNSET
    starts_at: Optional[str] = UNSET
    ends_at: Optional[str] = UNSET
    url: Optional[str] = UNSET
    advertised_name: Optional[Any] = UNSET
    """Can be null."""

    price_min: Optional[int] = UNSET
    price_max: Optional[int] = UNSET
    currency: Optional[str] = UNSET
    image: Optional[str] = UNSET
    image_large: Optional[str] = UNSET
    image_thumb: Optional[str] = UNSET
    event_status: Optional[str] = UNSET
    attendees: Optional[str] = UNSET
    owner: Optional[dict[str, Any]] = UNSET
    environment: Optional[str] = UNSET
    reschedule_count: Optional[int] = UNSET
    cloned_from_event_id: Optional[Any] = UNSET
    """Can be null."""

    creation_datetime: Optional[str] = UNSET
    last_edited_at: Optional[Any] = UNSET
    """Can be null."""


class EventDict(TypedDict):
    event_id: NotRequired[int]
    title: NotRequired[str]
    description: NotRequired[str]
    category: NotRequired[CategoryDict]
    venue_name: NotRequired[str]
    address: NotRequired[str]
    city: NotRequired[str]
    country_code: NotRequired[str]
    latitude: NotRequired[float]
    longitude: NotRequired[float]
    starts_at: NotRequired[str]
    ends_at: NotRequired[str]
    url: NotRequired[str]
    advertised_name: NotRequired[Any]
    price_min: NotRequired[int]
    price_max: NotRequired[int]
    currency: NotRequired[str]
    image: NotRequired[str]
    image_large: NotRequired[str]
    image_thumb: NotRequired[str]
    event_status: NotRequired[str]
    attendees: NotRequired[str]
    owner: NotRequired[dict[str, Any]]
    environment: NotRequired[str]
    reschedule_count: NotRequired[int]
    cloned_from_event_id: NotRequired[Any]
    creation_datetime: NotRequired[str]
    last_edited_at: NotRequired[Any]
