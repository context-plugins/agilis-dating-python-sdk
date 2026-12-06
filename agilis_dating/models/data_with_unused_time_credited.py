from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .offer_data import OfferData, OfferDataDict


class DataWithUnusedTimeCredited(SdkBaseModel):
    object_: OfferData = Field(alias="object")
    """The Offer, in the same shape as an item of GET /offers."""

    unused_time_credited: Optional[float] = UNSET
    """Credited to your balance for time the Offer did not run (0 if none)."""

    currency: Optional[str] = UNSET
    """ISO 4217 code of the amounts, your billing currency. Example: GBP"""


class DataWithUnusedTimeCreditedDict(TypedDict):
    object_: OfferDataDict
    unused_time_credited: NotRequired[float]
    currency: NotRequired[str]
