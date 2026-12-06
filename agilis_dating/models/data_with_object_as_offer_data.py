from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .offer_data import OfferData, OfferDataDict


class DataWithObjectAsOfferData(SdkBaseModel):
    object_: OfferData = Field(alias="object")
    """The Offer, in the same shape as an item of GET /offers."""


class DataWithObjectAsOfferDataDict(TypedDict):
    object_: OfferDataDict
