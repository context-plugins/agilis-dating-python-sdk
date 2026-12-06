from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .offer import Offer, OfferDict


class Data(SdkBaseModel):
    object_: Optional[Offer] = Field(default=UNSET, alias="object")
    """An Offer: a time-limited deal shown to Agilis members near the business, in the mode of the API key that reads
    it."""


class DataDict(TypedDict):
    object_: NotRequired[OfferDict]
