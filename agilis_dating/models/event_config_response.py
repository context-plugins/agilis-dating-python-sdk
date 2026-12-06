from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_agilis_advertising_rest_api_reference import (
    ImageAgilisAdvertisingRestApiReference,
    ImageAgilisAdvertisingRestApiReferenceDict,
)


class EventConfigResponse(SdkBaseModel):
    listing_fee: Optional[int] = UNSET
    currency: Optional[str] = UNSET
    exchange_rate_per_gbp: Optional[int] = UNSET
    exchange_rate_date: Optional[Any] = UNSET
    """Can be null."""

    environment: Optional[str] = UNSET
    balance: Optional[float] = UNSET
    organisation_balance: Optional[float] = UNSET
    live_publishing_open: Optional[bool] = UNSET
    currencies: Optional[list[str]] = UNSET
    image: Optional[ImageAgilisAdvertisingRestApiReference] = UNSET
    max_years_ahead: Optional[int] = UNSET


class EventConfigResponseDict(TypedDict):
    listing_fee: NotRequired[int]
    currency: NotRequired[str]
    exchange_rate_per_gbp: NotRequired[int]
    exchange_rate_date: NotRequired[Any]
    environment: NotRequired[str]
    balance: NotRequired[float]
    organisation_balance: NotRequired[float]
    live_publishing_open: NotRequired[bool]
    currencies: NotRequired[list[str]]
    image: NotRequired[ImageAgilisAdvertisingRestApiReferenceDict]
    max_years_ahead: NotRequired[int]
