from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resumed_by import ResumedByOrStr
from .offer_data import OfferData, OfferDataDict


class DataOfferResumedRequest(SdkBaseModel):
    object_: OfferData = Field(alias="object")
    """The Offer, in the same shape as an item of GET /offers."""

    resumed_by: Optional[ResumedByOrStr] = UNSET
    """Who resumed it: your organisation, or Agilis."""


class DataOfferResumedRequestDict(TypedDict):
    object_: OfferDataDict
    resumed_by: NotRequired[ResumedByOrStr]
