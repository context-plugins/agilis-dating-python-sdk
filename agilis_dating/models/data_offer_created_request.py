from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.payment_method_agilis_advertising_rest_api_webhooks import (
    PaymentMethodAgilisAdvertisingRestApiWebhooksOrStr,
)
from .offer_data import OfferData, OfferDataDict


class DataOfferCreatedRequest(SdkBaseModel):
    object_: OfferData = Field(alias="object")
    """The Offer, in the same shape as an item of GET /offers."""

    payment_method: Optional[PaymentMethodAgilisAdvertisingRestApiWebhooksOrStr] = UNSET
    """B: paid from your balance. E: awaiting payment by Stripe link."""

    amount_charged: Optional[float] = UNSET
    """What was deducted from your balance (payment_method B only)."""

    amount_due: Optional[float] = UNSET
    """What the payment link asks for, before any VAT (payment_method E only)."""

    currency: Optional[str] = UNSET
    """ISO 4217 code of the amounts, your billing currency. Example: GBP"""


class DataOfferCreatedRequestDict(TypedDict):
    object_: OfferDataDict
    payment_method: NotRequired[PaymentMethodAgilisAdvertisingRestApiWebhooksOrStr]
    amount_charged: NotRequired[float]
    amount_due: NotRequired[float]
    currency: NotRequired[str]
