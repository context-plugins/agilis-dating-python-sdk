from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .offer import Offer, OfferDict
from .page import Page, PageDict


class OffersResponseListOffers(SdkBaseModel):
    data: Optional[list[Offer]] = UNSET
    pagination: Optional[Page] = UNSET
    """Where a list response is in the whole list: the page size, how many items this page has, and the cursor for the
    next page."""


class OffersResponseListOffersDict(TypedDict):
    data: NotRequired[list[OfferDict]]
    pagination: NotRequired[PageDict]
