from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.paused_by import PausedByOrStr
from .offer_data import OfferData, OfferDataDict


class DataOfferPausedRequest(SdkBaseModel):
    object_: OfferData = Field(alias="object")
    """The Offer, in the same shape as an item of GET /offers."""

    paused_by: Optional[PausedByOrStr] = UNSET
    """Who paused it: your organisation, or Agilis."""


class DataOfferPausedRequestDict(TypedDict):
    object_: OfferDataDict
    paused_by: NotRequired[PausedByOrStr]
