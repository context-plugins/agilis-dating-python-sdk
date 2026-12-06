from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .offer_data import OfferData, OfferDataDict


class DataOfferPaymentSucceededRequest(SdkBaseModel):
    object_: OfferData = Field(alias="object")
    """The Offer, in the same shape as an item of GET /offers."""

    amount_paid: OptionalNullable[float] = UNSET
    """The amount paid."""

    currency: Optional[str] = UNSET
    """ISO 4217 code of the amounts, your billing currency. Example: GBP"""


class DataOfferPaymentSucceededRequestDict(TypedDict):
    object_: OfferDataDict
    amount_paid: NotRequired[float | None]
    currency: NotRequired[str]
