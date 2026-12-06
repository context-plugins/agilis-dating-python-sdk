from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.reason import ReasonOrStr
from .offer_data import OfferData, OfferDataDict


class DataOfferPaymentFailedRequest(SdkBaseModel):
    object_: OfferData = Field(alias="object")
    """The Offer, in the same shape as an item of GET /offers."""

    reason: Optional[ReasonOrStr] = UNSET
    """declined: the card was declined (the payer can try again); failed: the payment failed; expired: the payment link
    expired."""

    amount_due: OptionalNullable[float] = UNSET
    """The amount that was due."""

    currency: Optional[str] = UNSET
    """ISO 4217 code of the amounts, your billing currency. Example: GBP"""


class DataOfferPaymentFailedRequestDict(TypedDict):
    object_: OfferDataDict
    reason: NotRequired[ReasonOrStr]
    amount_due: NotRequired[float | None]
    currency: NotRequired[str]
