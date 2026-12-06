from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .category import Category, CategoryDict
from .image import Image, ImageDict


class EventsPreviewResponse(SdkBaseModel):
    return_code: Optional[str] = UNSET
    category: Optional[Category] = UNSET
    """An Offer category, or an Event category."""

    listing_fee: Optional[int] = UNSET
    currency: Optional[str] = UNSET
    balance: Optional[float] = UNSET
    balance_after: Optional[float] = UNSET
    balance_sufficient: Optional[bool] = UNSET
    live_publishing_open: Optional[bool] = UNSET
    price_gbp: Optional[int] = UNSET
    image: Optional[Image] = UNSET


class EventsPreviewResponseDict(TypedDict):
    return_code: NotRequired[str]
    category: NotRequired[CategoryDict]
    listing_fee: NotRequired[int]
    currency: NotRequired[str]
    balance: NotRequired[float]
    balance_after: NotRequired[float]
    balance_sufficient: NotRequired[bool]
    live_publishing_open: NotRequired[bool]
    price_gbp: NotRequired[int]
    image: NotRequired[ImageDict]
